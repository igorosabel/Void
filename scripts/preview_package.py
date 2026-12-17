#!/usr/bin/env python3
"""Create and verify a non-publishable Void Universe preview candidate."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_DIR = ROOT / 'dist/void-preview-package'
ARCHIVE = 'preview.zip'
MANIFEST = 'manifest.json'
MAX_BYTES = 64 * 1024 * 1024
MAX_FILES = 4096
MAX_MANIFEST = 2 * 1024 * 1024
HEX = re.compile(r'[0-9a-f]{64}')
COMMIT = re.compile(r'[0-9a-f]{40}')
VERSION = re.compile(r'[0-9]+\.[0-9]+\.[0-9]+(?:[-+][A-Za-z0-9.-]+)?')
COMPONENT = re.compile(r'[A-Za-z0-9_][A-Za-z0-9_.-]*')
RESERVED = {'CON', 'PRN', 'AUX', 'NUL'} | {
    f'{prefix}{i}' for prefix in ('COM', 'LPT') for i in range(1, 10)
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_path(root: Path, path: Path) -> None:
    require(
        path.is_relative_to(root) and path.resolve() == path
        and not path.is_symlink(),
        f'Linked or redirected path: {path}',
    )


def validate_name(name: str) -> None:
    require(isinstance(name, str) and 0 < len(name) <= 240, 'Invalid file name')
    for part in name.split('/'):
        require(
            bool(COMPONENT.fullmatch(part))
            and not part.endswith('.')
            and part.split('.')[0].upper() not in RESERVED,
            f'Unsafe path: {name}',
        )
    require(
        name not in {ARCHIVE, MANIFEST, '3rdpartylicenses.txt', 'browser-stats.json'}
        and not name.endswith('.map'),
        f'Non-public file: {name}',
    )


def validate_names(names: list[str]) -> None:
    require(0 < len(names) <= MAX_FILES, 'Invalid file count')
    folded = set()
    for name in names:
        validate_name(name)
        key = name.casefold()
        require(key not in folded, f'Duplicate path: {name}')
        folded.add(key)
    for name in folded:
        parts = name.split('/')
        require(
            all('/'.join(parts[:i]) not in folded for i in range(1, len(parts))),
            f'File/directory collision: {name}',
        )


def snapshot(browser: Path) -> dict[str, bytes]:
    require(browser.is_dir() and browser.resolve() == browser, 'Invalid browser directory')
    files = {}
    total = 0
    for path in sorted(browser.rglob('*')):
        safe_path(browser, path)
        if path.is_dir():
            continue
        require(path.is_file(), f'Unexpected file type: {path}')
        name = path.relative_to(browser).as_posix()
        validate_name(name)
        size = path.stat().st_size
        require(0 < size <= MAX_BYTES - total, f'Invalid file size: {name}')
        data = path.read_bytes()
        require(len(data) == size, f'File changed during read: {name}')
        files[name] = data
        total += len(data)
        require(len(files) <= MAX_FILES, 'Too many files')
    validate_names(list(files))
    return files


def assert_unchanged(browser: Path, expected: dict[str, bytes]) -> None:
    require(snapshot(browser) == expected, 'Browser files changed during validation')


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(
        ['git', '-C', str(root), *args], text=True, encoding='utf-8',
    ).strip()


def source_identity(root: Path, require_clean: bool = False) -> dict:
    require(Path(git(root, 'rev-parse', '--show-toplevel')).resolve() == root,
            'Not the repository root')
    commit = git(root, 'rev-parse', 'HEAD')
    dirty = bool(git(root, 'status', '--porcelain', '--untracked-files=normal'))
    package = json.loads((root / 'package.json').read_bytes())
    version = package['version']
    ci_sha = os.environ.get('GITHUB_SHA')
    if require_clean:
        require(not dirty, 'Repository has uncommitted changes')
        if ci_sha:
            require(ci_sha == commit, 'GitHub SHA differs from checked-out commit')
    identity = {
        'commit': commit,
        'dirty': dirty,
        'version': version,
        'lockSha256': sha256((root / 'package-lock.json').read_bytes()),
    }
    validate_source(identity)
    return identity


def validate_source(source: dict) -> None:
    require(isinstance(source, dict) and set(source) == {
        'commit', 'dirty', 'version', 'lockSha256',
    }, 'Invalid source metadata')
    require(isinstance(source['commit'], str) and bool(COMMIT.fullmatch(source['commit'])),
            'Invalid commit SHA')
    require(type(source['dirty']) is bool, 'Invalid dirty flag')
    require(isinstance(source['version'], str) and bool(VERSION.fullmatch(source['version'])),
            'Invalid application version')
    require(isinstance(source['lockSha256'], str) and bool(HEX.fullmatch(source['lockSha256'])),
            'Invalid lockfile SHA-256')


def check_output_available(output: Path) -> None:
    require(output.parent.resolve() == output.parent and not output.is_symlink(),
            'Redirected package directory')
    require(not output.exists(), f'Package directory already exists; move or remove it: {output}')


def record(data: bytes) -> dict:
    return {'bytes': len(data), 'sha256': sha256(data)}


def checked_records(records: object) -> dict[str, dict]:
    require(isinstance(records, list) and 0 < len(records) <= MAX_FILES,
            'Invalid manifest file list')
    names = []
    result = {}
    total = 0
    for item in records:
        require(isinstance(item, dict) and set(item) == {'path', 'bytes', 'sha256'},
                'Invalid file record')
        name = item['path']
        validate_name(name)
        require(type(item['bytes']) is int and 0 < item['bytes'] <= MAX_BYTES,
                f'Invalid file size: {name}')
        require(isinstance(item['sha256'], str) and bool(HEX.fullmatch(item['sha256'])),
                f'Invalid file SHA-256: {name}')
        names.append(name)
        result[name] = {'bytes': item['bytes'], 'sha256': item['sha256']}
        total += item['bytes']
    validate_names(names)
    require(total <= MAX_BYTES, 'Package exceeds size limit')
    require(names == sorted(names), 'Manifest paths not sorted')
    return result


def unique_object(pairs: list[tuple]) -> dict:
    result = {}
    for key, value in pairs:
        require(key not in result, f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def verify_package(
    directory: Path, expected_commit: str | None = None, require_clean: bool = False,
) -> dict:
    directory = directory.absolute()
    require(directory.is_dir() and directory.resolve() == directory,
            'Invalid package directory')
    require({p.name for p in directory.iterdir()} == {ARCHIVE, MANIFEST},
            'Package must contain exactly preview.zip and manifest.json')
    archive = directory / ARCHIVE
    manifest_path = directory / MANIFEST
    for path in (archive, manifest_path):
        safe_path(directory, path)
        require(path.is_file(), f'Invalid package file: {path}')
    require(0 < manifest_path.stat().st_size <= MAX_MANIFEST, 'Invalid manifest size')
    manifest = json.loads(manifest_path.read_bytes(), object_pairs_hook=unique_object)
    require(isinstance(manifest, dict) and set(manifest) == {
        'schemaVersion', 'kind', 'publicationAuthorized', 'source',
        'archive', 'fileCount', 'totalBytes', 'files',
    }, 'Invalid manifest structure')
    require(type(manifest['schemaVersion']) is int and manifest['schemaVersion'] == 1
            and manifest['kind'] == 'preview-candidate'
            and manifest['publicationAuthorized'] is False,
            'Unsupported or unauthorized package kind')
    validate_source(manifest['source'])
    if expected_commit is not None:
        require(manifest['source']['commit'] == expected_commit, 'Unexpected source commit')
    if require_clean:
        require(not manifest['source']['dirty'], 'Candidate from dirty source')
    records = checked_records(manifest['files'])
    require(type(manifest['fileCount']) is int and manifest['fileCount'] == len(records),
            'File count mismatch')
    total = sum(item['bytes'] for item in records.values())
    require(type(manifest['totalBytes']) is int and manifest['totalBytes'] == total,
            'Total size mismatch')
    require(0 < archive.stat().st_size <= MAX_BYTES + 2 * 1024 * 1024,
            'Invalid archive size')
    data = archive.read_bytes()
    require(manifest['archive'] == {'name': ARCHIVE, **record(data)}, 'Archive SHA-256 or size mismatch')
    # Verify the exact bytes that were hashed, without extracting anything.
    import io
    with zipfile.ZipFile(io.BytesIO(data)) as zipped:
        infos = zipped.infolist()
        names = [entry.filename for entry in infos]
        validate_names(names)
        require(names == list(records), 'Archive inventory differs from manifest')
        for entry in infos:
            name = entry.filename
            mode = entry.external_attr >> 16
            require(entry.orig_filename == name and not entry.is_dir()
                    and entry.create_system == 3 and stat.S_ISREG(mode)
                    and entry.compress_type == zipfile.ZIP_STORED
                    and not entry.flag_bits & 1,
                    f'Unexpected archive entry type: {name}')
            require(entry.file_size == records[name]['bytes']
                    and entry.compress_size == entry.file_size,
                    f'Archive entry size mismatch: {name}')
            require(record(zipped.read(entry)) == records[name], f'File hash mismatch: {name}')
    return manifest


def create_package(output: Path, files: dict[str, bytes], source: dict) -> dict:
    output = output.absolute()
    check_output_available(output)
    validate_source(source)
    names = sorted(files)
    validate_names(names)
    records = [{'path': name, **record(files[name])} for name in names]
    checked_records(records)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.preview-package-', dir=output.parent) as temp:
        staging = Path(temp) / 'candidate'
        staging.mkdir()
        archive = staging / ARCHIVE
        with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_STORED) as zipped:
            for name in names:
                entry = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = (stat.S_IFREG | 0o644) << 16
                entry.compress_type = zipfile.ZIP_STORED
                zipped.writestr(entry, files[name])
        manifest = {
            'schemaVersion': 1,
            'kind': 'preview-candidate',
            'publicationAuthorized': False,
            'source': source,
            'archive': {'name': ARCHIVE, **record(archive.read_bytes())},
            'fileCount': len(records),
            'totalBytes': sum(item['bytes'] for item in records),
            'files': records,
        }
        (staging / MANIFEST).write_bytes(
            (json.dumps(manifest, indent=2, ensure_ascii=True) + '\n').encode('utf-8')
        )
        verify_package(staging, expected_commit=source['commit'])
        check_output_available(output)
        staging.rename(output)
    print(f'PACKAGE OK: {len(records)} files, {manifest["totalBytes"]:,} B')
    print(f'Archive SHA-256: {manifest["archive"]["sha256"]}')
    print(f'Candidate only, publication NOT authorized: {output}')
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', nargs='?', type=Path, default=PACKAGE_DIR)
    parser.add_argument('--expected-commit')
    parser.add_argument('--require-clean', action='store_true')
    args = parser.parse_args()
    try:
        manifest = verify_package(args.directory, args.expected_commit, args.require_clean)
        print(f'PACKAGE VERIFIED: {manifest["fileCount"]} files, {manifest["totalBytes"]:,} B')
        print(f'Commit: {manifest["source"]["commit"]}; dirty: {manifest["source"]["dirty"]}')
        print(f'Archive SHA-256: {manifest["archive"]["sha256"]}')
        print('Candidate only; publication NOT authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, RuntimeError) as error:
        print(f'PACKAGE CHECK FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
