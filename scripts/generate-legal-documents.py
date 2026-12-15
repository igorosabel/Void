#!/usr/bin/env python3
"""Validate and export explicitly selected legal editions (Python 3.10+)."""

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from datetime import date
from pathlib import Path

KINDS = ('terms', 'privacy')
CATALOG = 'docs/legal/catalog.json'
PUBLIC = 'public/legal'
MANIFEST = f'{PUBLIC}/manifest.json'
VERSION = re.compile(r'[0-9][0-9a-z._-]{0,31}\Z')
LANGUAGE = re.compile(r'[a-z]{2,3}(?:-[a-z0-9]{2,8})*\Z')
SHA256 = re.compile(r'[0-9a-f]{64}\Z')


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def safe_path(root: Path, relative: str) -> Path:
    path = root / relative
    require(path.is_relative_to(root) and '..' not in Path(relative).parts,
            f'Invalid path: {relative}')
    for component in (path, *path.parents):
        if component == root:
            break
        require(not component.is_symlink(), f'Symlink not allowed: {component}')
    require(path.resolve().is_relative_to(root), f'Path outside repository: {relative}')
    return path


def unique_object(pairs: list[tuple[str, object]]) -> dict:
    result: dict = {}
    for key, value in pairs:
        require(key not in result, f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def reject_constant(value: str) -> None:
    raise ValueError(f'Invalid JSON constant: {value}')


def parse_json(data: bytes, label: str) -> dict:
    require(not data.startswith(b'\xef\xbb\xbf') and b'\r' not in data,
            f'{label}: use UTF-8 without BOM and LF line endings')
    try:
        value = json.loads(data.decode('utf-8'), object_pairs_hook=unique_object,
                           parse_constant=reject_constant)
    except (UnicodeError, ValueError) as error:
        raise ValueError(f'{label}: {error}') from error
    require(isinstance(value, dict), f'{label}: expected JSON object')
    return value


def keys(value: object, expected: set[str], label: str) -> None:
    require(isinstance(value, dict) and set(value) == expected,
            f'{label}: expected fields {", ".join(sorted(expected))}')


def schema(value: object, label: str) -> None:
    require(type(value) is int and value == 1, f'{label}: unsupported schemaVersion')


def text(value: object, label: str) -> None:
    require(isinstance(value, str) and bool(value.strip()), f'{label}: expected non-empty text')
    # Reject invalid Unicode surrogates, including escaped ones in JSON.
    value.encode('utf-8')


def version_id(value: object) -> None:
    require(isinstance(value, str) and VERSION.fullmatch(value) is not None
            and not value.endswith('.') and '..' not in value,
            f'Invalid version identifier: {value!r}')


def language_id(value: object) -> None:
    require(isinstance(value, str) and len(value) <= 16
            and LANGUAGE.fullmatch(value) is not None
            and value not in {'con', 'prn', 'aux', 'nul'},
            f'Invalid language identifier: {value!r}')


def date_value(value: object, label: str) -> date:
    require(isinstance(value, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', value) is not None,
            f'{label}: expected YYYY-MM-DD')
    return date.fromisoformat(value)


def validate_document(doc: dict, kind: str, version: str, language: str, label: str) -> None:
    keys(doc, {'schemaVersion', 'document', 'version', 'language', 'status',
               'publishedAt', 'effectiveAt', 'title', 'sections'}, label)
    schema(doc['schemaVersion'], label)
    require((doc['document'], doc['version'], doc['language']) == (kind, version, language),
            f'{label}: document, version or language does not match path')
    require(doc['status'] == 'published', f'{label}: only published editions may be exported')
    published = date_value(doc['publishedAt'], f'{label}.publishedAt')
    effective = date_value(doc['effectiveAt'], f'{label}.effectiveAt')
    require(effective >= published, f'{label}: effectiveAt precedes publishedAt')
    text(doc['title'], f'{label}.title')
    require(isinstance(doc['sections'], list) and bool(doc['sections']),
            f'{label}: at least one section is required')
    for index, section in enumerate(doc['sections']):
        section_label = f'{label}.sections[{index}]'
        keys(section, {'heading', 'blocks'}, section_label)
        text(section['heading'], f'{section_label}.heading')
        require(isinstance(section['blocks'], list) and bool(section['blocks']),
                f'{section_label}: at least one block is required')
        for block in section['blocks']:
            require(isinstance(block, dict), f'{section_label}: invalid block')
            if block.get('type') == 'paragraph':
                keys(block, {'type', 'text'}, section_label)
                text(block['text'], section_label)
            elif block.get('type') == 'list':
                keys(block, {'type', 'items'}, section_label)
                require(isinstance(block['items'], list) and bool(block['items']),
                        f'{section_label}: expected non-empty list')
                for item in block['items']:
                    text(item, section_label)
            else:
                raise ValueError(f'{section_label}: unsupported block type')


def manifest_bytes(value: dict) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode('utf-8')


def prepare(root: Path) -> tuple[dict, dict[str, bytes]]:
    catalog = parse_json(safe_path(root, CATALOG).read_bytes(), CATALOG)
    keys(catalog, {'schemaVersion', 'documents'}, CATALOG)
    schema(catalog['schemaVersion'], CATALOG)
    keys(catalog['documents'], set(KINDS), 'catalog.documents')
    manifest: dict = {'schemaVersion': 1, 'documents': {}}
    outputs: dict[str, bytes] = {}
    for kind in KINDS:
        source = catalog['documents'][kind]
        keys(source, {'currentVersion', 'versions'}, kind)
        current = source['currentVersion']
        if current is not None:
            version_id(current)
        require(isinstance(source['versions'], list), f'{kind}: expected versions array')
        seen: set[str] = set()
        entries: list[dict] = []
        for entry in source['versions']:
            keys(entry, {'version', 'languages'}, kind)
            version = entry['version']
            version_id(version)
            require(version not in seen, f'{kind}: duplicate version {version}')
            seen.add(version)
            languages = entry['languages']
            require(isinstance(languages, dict) and 'es' in languages,
                    f'{kind}/{version}: Spanish edition required')
            references: dict = {}
            for language, expected in sorted(languages.items()):
                language_id(language)
                require(isinstance(expected, str) and SHA256.fullmatch(expected) is not None,
                        f'{kind}/{version}/{language}: invalid SHA-256')
                source_path = f'docs/legal/{kind}/{version}/{language}.json'
                data = safe_path(root, source_path).read_bytes()
                document = parse_json(data, source_path)
                validate_document(document, kind, version, language, source_path)
                require(hashlib.sha256(data).hexdigest() == expected,
                        f'{source_path}: SHA-256 does not match catalog')
                output = f'{PUBLIC}/{kind}/{version}/{language}.json'
                outputs[output] = data
                references[language] = {
                    'url': '/' + output.removeprefix('public/'),
                    'sha256': expected,
                    'bytes': len(data),
                    'publishedAt': document['publishedAt'],
                    'effectiveAt': document['effectiveAt'],
                }
            entries.append({'version': version, 'languages': references})
        require(current is None or current in seen, f'{kind}: currentVersion is not exported')
        manifest['documents'][kind] = {'currentVersion': current, 'versions': entries}
    return manifest, outputs


def preserve_history(root: Path, manifest: dict) -> None:
    path = safe_path(root, MANIFEST)
    if not path.exists():
        return
    previous = parse_json(path.read_bytes(), MANIFEST)
    keys(previous, {'schemaVersion', 'documents'}, MANIFEST)
    schema(previous['schemaVersion'], MANIFEST)
    keys(previous['documents'], set(KINDS), MANIFEST)
    for kind in KINDS:
        old = previous['documents'][kind]
        keys(old, {'currentVersion', 'versions'}, kind)
        require(isinstance(old['versions'], list), f'{kind}: invalid existing manifest')
        new_versions = {entry['version']: entry['languages']
                        for entry in manifest['documents'][kind]['versions']}
        for entry in old['versions']:
            keys(entry, {'version', 'languages'}, kind)
            version_id(entry['version'])
            require(isinstance(entry['languages'], dict) and bool(entry['languages']),
                    f'{kind}: invalid existing languages')
            for language, reference in entry['languages'].items():
                require(new_versions.get(entry['version'], {}).get(language) == reference,
                        f'Published history cannot change: {kind}/{entry["version"]}/{language}')


def check_output_tree(root: Path, outputs: dict[str, bytes]) -> None:
    directory = safe_path(root, PUBLIC)
    if directory.exists():
        require(directory.is_dir(), f'{PUBLIC}: expected directory')
        for path in directory.rglob('*'):
            relative = path.relative_to(root).as_posix()
            safe_path(root, relative)
            if not path.is_dir():
                require(relative == MANIFEST or relative in outputs,
                        f'Unexpected public file: {relative}')
    for relative, data in outputs.items():
        path = safe_path(root, relative)
        if path.exists():
            require(path.is_file() and path.read_bytes() == data,
                    f'Published bytes cannot change: {relative}')


def publication_gate(manifest: dict) -> None:
    today = date.today()
    for kind in KINDS:
        doc = manifest['documents'][kind]
        require(doc['currentVersion'] is not None, f'{kind}: no current published edition')
        for edition in doc['versions']:
            for ref in edition['languages'].values():
                require(date_value(ref['publishedAt'], kind) <= today,
                        f'{kind}: publication date is in the future')
            if edition['version'] == doc['currentVersion']:
                require(date_value(edition['languages']['es']['effectiveAt'], kind) <= today,
                        f'{kind}: current Spanish edition is not effective yet')


def atomic_manifest(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(data)
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def run(root: Path, check: bool, require_published: bool) -> None:
    manifest, outputs = prepare(root)
    preserve_history(root, manifest)
    check_output_tree(root, outputs)
    if require_published:
        publication_gate(manifest)
    data = manifest_bytes(manifest)
    path = safe_path(root, MANIFEST)
    if check:
        for relative, expected in outputs.items():
            target = safe_path(root, relative)
            require(target.is_file() and target.read_bytes() == expected,
                    f'Missing or outdated output: {relative}')
        require(path.is_file() and path.read_bytes() == data,
                f'Missing or outdated manifest: {MANIFEST}')
    else:
        for relative, expected in outputs.items():
            target = safe_path(root, relative)
            if not target.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                # Exclusive creation: never replace an existing edition.
                with target.open('xb') as handle:
                    handle.write(expected)
        if not path.exists() or path.read_bytes() != data:
            atomic_manifest(path, data)
    print(f'{"Checked" if check else "Generated"}: {len(outputs)} published language editions + manifest')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--check', action='store_true', help='Verify without writing')
    parser.add_argument('--require-published', action='store_true',
                        help='Also require current, effective Spanish editions of both documents')
    args = parser.parse_args()
    try:
        run(args.root.resolve(), args.check, args.require_published)
    except (OSError, ValueError, UnicodeError) as error:
        print(f'Legal documents: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
