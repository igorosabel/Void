#!/usr/bin/env python3
"""Check legal history and preview publication prerequisites without deploying."""
from __future__ import annotations

import argparse
import io
import runpy
import subprocess
import sys
import zipfile
from pathlib import Path

from preview_package import (
    ARCHIVE, COMMIT, sha256, source_identity, verify_package,
)

ROOT = Path(__file__).resolve().parents[1]
LEGAL_MANIFEST = 'public/legal/manifest.json'


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(['git', '-C', str(root), *args])


def require_base(root: Path, base: str) -> None:
    require(bool(COMMIT.fullmatch(base)), 'Base must be a full lowercase commit SHA')
    require(Path(git(root, 'rev-parse', '--show-toplevel').decode().strip()).resolve() == root,
            'Use the repository root')
    require(git(root, 'rev-parse', f'{base}^{{commit}}').decode().strip() == base,
            'Invalid baseline commit')
    subprocess.run(
        ['git', '-C', str(root), 'merge-base', '--is-ancestor', base, 'HEAD'],
        check=True,
    )


def baseline_file(root: Path, base: str, relative: str) -> bytes:
    # Only ordinary tracked files are acceptable, never Git symlinks or submodules.
    entry = git(root, 'ls-tree', '-z', base, '--', relative)
    require(entry.count(b'\x00') == 1, f'Missing or ambiguous baseline file: {relative}')
    metadata, path = entry.rstrip(b'\x00').split(b'\t', 1)
    mode, kind, _ = metadata.split()
    require(mode in (b'100644', b'100755') and kind == b'blob'
            and path.decode('utf-8') == relative, f'Invalid baseline file: {relative}')
    return git(root, 'show', f'{base}:{relative}')


def generator(root: Path) -> dict:
    # Reuse the canonical schema, validation and publication gate.
    return runpy.run_path(str(root / 'scripts/generate-legal-documents.py'))


def editions(manifest: dict, api: dict) -> dict[str, dict]:
    api['keys'](manifest, {'schemaVersion', 'documents'}, 'legal manifest')
    api['schema'](manifest['schemaVersion'], 'legal manifest')
    api['keys'](manifest['documents'], set(api['KINDS']), 'legal documents')
    records = {}
    for kind in api['KINDS']:
        document = manifest['documents'][kind]
        api['keys'](document, {'currentVersion', 'versions'}, kind)
        versions = document['versions']
        require(isinstance(versions, list), f'{kind}: expected versions array')
        seen = set()
        for edition in versions:
            api['keys'](edition, {'version', 'languages'}, kind)
            version = edition['version']
            api['version_id'](version)
            require(version not in seen, f'{kind}: duplicate version {version}')
            seen.add(version)
            languages = edition['languages']
            require(isinstance(languages, dict) and 'es' in languages,
                    f'{kind}/{version}: missing Spanish edition')
            for language, reference in languages.items():
                api['language_id'](language)
                relative = f'legal/{kind}/{version}/{language}.json'
                api['keys'](reference, {'url', 'sha256', 'bytes', 'publishedAt', 'effectiveAt'}, relative)
                require(reference['url'] == '/' + relative, f'Invalid URL: {relative}')
                require(isinstance(reference['sha256'], str)
                        and api['SHA256'].fullmatch(reference['sha256']) is not None,
                        f'Invalid hash: {relative}')
                require(type(reference['bytes']) is int and reference['bytes'] > 0,
                        f'Invalid size: {relative}')
                published = api['date_value'](reference['publishedAt'], relative)
                effective = api['date_value'](reference['effectiveAt'], relative)
                require(effective >= published, f'Invalid dates: {relative}')
                records[relative] = reference
        current = document['currentVersion']
        if current is not None:
            api['version_id'](current)
            require(current in seen, f'{kind}: invalid current version')
    return records


def check_history(root: Path, base: str, api: dict, current: dict) -> int:
    require_base(root, base)
    previous = api['parse_json'](baseline_file(root, base, LEGAL_MANIFEST), 'baseline manifest')
    old = editions(previous, api)
    new = editions(current, api)
    for relative, reference in old.items():
        historical = baseline_file(root, base, 'public/' + relative)
        original = baseline_file(root, base, 'docs/' + relative)
        require(len(historical) == reference['bytes']
                and sha256(historical) == reference['sha256'] and original == historical,
                f'Corrupt baseline edition: {relative}')
        _, kind, version, file_name = relative.split('/')
        old_document = api['parse_json'](historical, relative)
        api['validate_document'](old_document, kind, version, file_name.removesuffix('.json'), relative)
        require((old_document['publishedAt'], old_document['effectiveAt']) ==
                (reference['publishedAt'], reference['effectiveAt']),
                f'Baseline dates differ: {relative}')
        require(new.get(relative) == reference, f'Published history changed or removed: {relative}')
        require(api['safe_path'](root, 'public/' + relative).read_bytes() == historical
                and api['safe_path'](root, 'docs/' + relative).read_bytes() == historical,
                f'Published bytes changed: {relative}')
    print(f'HISTORY OK: {len(old)} preserved editions; base {base}')
    return len(old)


def check_candidate(root: Path, directory: Path, api: dict, current: dict) -> None:
    source = source_identity(root, require_clean=True)
    package = verify_package(directory, expected_commit=source['commit'], require_clean=True)
    require(package['source'] == source, 'Candidate source metadata differs from checkout')
    records = editions(current, api)
    paths = {'legal/manifest.json'} | set(records)
    data = (directory / ARCHIVE).read_bytes()
    require(sha256(data) == package['archive']['sha256'], 'Archive changed during validation')
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        actual = {name for name in archive.namelist() if name.startswith('legal/')}
        require(actual == paths, 'Candidate legal inventory differs from checkout')
        for relative in paths:
            require(archive.read(relative) == api['safe_path'](root, 'public/' + relative).read_bytes(),
                    f'Candidate legal bytes differ: {relative}')
    print(f'CANDIDATE LEGAL CONTENT OK: {len(paths)} files')


def validate(
    root: Path, base: str | None, publication: bool = False,
    first_release: bool = False, package_dir: Path | None = None,
) -> None:
    root = root.resolve()
    require(
        (publication and (bool(base) != first_release) and package_dir is not None)
        or (not publication and bool(base) and not first_release and package_dir is None),
        'History requires --base; publication requires --package-dir and exactly one of --base or --first-release',
    )
    api = generator(root)
    api['run'](root, check=True, require_published=False)
    current, _ = api['prepare'](root)
    if base:
        check_history(root, base, api, current)
    if publication:
        # Passing this gate is a technical prerequisite only, never consent to deploy.
        api['publication_gate'](current)
        if first_release:
            print('FIRST RELEASE declared by operator; external release history must confirm it')
        assert package_dir is not None
        check_candidate(root, package_dir.absolute(), api, current)
        print('PUBLICATION TECHNICAL CHECK PASSED; separate authorization still required')
    else:
        print('LEGAL HISTORY CHECK PASSED; publication not requested')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', help='Exact trusted baseline commit SHA (prior release for publication)')
    parser.add_argument('--publication', action='store_true', help='Require effective legal editions and matching candidate')
    parser.add_argument('--first-release', action='store_true', help='Explicit declaration for a first release only')
    parser.add_argument('--package-dir', type=Path, help='Verified candidate directory')
    args = parser.parse_args()
    try:
        validate(ROOT, args.base, args.publication, args.first_release, args.package_dir)
        return 0
    except (OSError, ValueError, TypeError, KeyError, RuntimeError,
            subprocess.CalledProcessError, zipfile.BadZipFile) as error:
        print(f'PUBLICATION CHECK FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
