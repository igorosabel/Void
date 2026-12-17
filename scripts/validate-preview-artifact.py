#!/usr/bin/env python3
"""Verify the composition and copied resources of the Void preview artifact."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

RACES = (
    'humans', 'nexari', 'varkhan', 'aqualis',
    'elyth', 'kryon', '_nul',
)
LANDING = 'assets/landing'
SOCIAL = 'assets/social/void-universe-1200x630.jpg'
PUBLIC_FILES = {
    'robots.txt',
    'sitemap.xml',
    'i18n/es/public.json',
    'legal/manifest.json',
}
FONTS = {
    f'assets/fonts/{family}/{name}':
        f'node_modules/@fontsource-variable/{family}/{source}'
    for family in ('inter', 'orbitron')
    for name, source in (
        ('LICENSE', 'LICENSE'),
        (
            f'{family}-latin-wght-normal.woff2',
            f'files/{family}-latin-wght-normal.woff2',
        ),
    )
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def inventory(root: Path) -> dict[str, Path]:
    require(
        root.is_dir() and not root.is_symlink(),
        f'Invalid build directory: {root}',
    )
    root = root.resolve()
    files: dict[str, Path] = {}

    for path in root.rglob('*'):
        relative = path.relative_to(root).as_posix()
        require(
            not path.is_symlink() and path.resolve() == path,
            f'Linked or redirected path: {relative}',
        )

        if not path.is_dir():
            require(
                path.is_file(),
                f'Unexpected file type: {relative}',
            )
            files[relative] = path

    return files


def read_json(path: Path) -> dict:
    value = json.loads(path.read_bytes())
    require(
        isinstance(value, dict),
        f'Expected JSON object: {path}',
    )
    return value


def landing_paths() -> set[str]:
    paths = {'favicon.ico'}

    paths.update(
        f'{LANDING}/branding/logo-{size}.webp'
        for size in (320, 640, 1280)
    )

    paths.update(
        f'{LANDING}/branding/symbol-{size}.webp'
        for size in (128, 256)
    )

    for race in RACES:
        base = f'{LANDING}/civilizations/{race}'

        paths.update(
            f'{base}/civilization-{size}.webp'
            for size in (480, 720, 960, 1440)
        )

        paths.update(
            f'{base}/emblem-{size}.webp'
            for size in (96, 128, 192)
        )

    return paths


def validate(root: Path, build: Path) -> None:
    files = inventory(build)

    browser = {
        name.removeprefix('browser/'): path
        for name, path in files.items()
        if name.startswith('browser/')
    }

    def same_bytes(relative: str, source: Path) -> bytes:
        require(
            relative in browser,
            f'Missing browser file: {relative}',
        )

        data = browser[relative].read_bytes()

        require(
            data and data == source.read_bytes(),
            f'Missing or different bytes: {relative}',
        )

        return data

    def verify_public(relative: str, record: dict | None = None) -> None:
        data = same_bytes(relative, root / 'public' / relative)

        if record is not None:
            require(
                len(data) == record['bytes'],
                f'Incorrect size: {relative}',
            )

            require(
                hashlib.sha256(data).hexdigest() == record['sha256'],
                f'Incorrect SHA-256: {relative}',
            )

    landing = read_json(
        root / 'scripts/landing-assets-manifest.json'
    )

    require(
        landing['schema_version'] == 1,
        'Unsupported landing manifest',
    )

    records = [
        output
        for source in landing['sources']
        for output in source['outputs']
    ]

    paths = landing_paths()

    require(
        len(records) == len(paths)
        and {record['path'] for record in records}
        == {f'public/{p}' for p in paths},
        'Landing manifest does not match approved paths',
    )

    for record in records:
        verify_public(
            record['path'].removeprefix('public/'),
            record,
        )

    social = read_json(
        root / 'scripts/social-image-manifest.json'
    )

    require(
        social['schema_version'] == 1
        and social['output']['path'] == f'public/{SOCIAL}',
        'Unexpected social manifest',
    )

    verify_public(SOCIAL, social['output'])

    for relative in PUBLIC_FILES:
        verify_public(relative)

    for relative, source in FONTS.items():
        same_bytes(relative, root / source)

    subprocess.run(
        [
            sys.executable,
            str(root / 'scripts/generate-legal-documents.py'),
            '--root',
            str(root),
            '--check',
        ],
        check=True,
    )

    legal = read_json(root / 'public/legal/manifest.json')
    legal_paths: set[str] = set()

    for kind, document in legal['documents'].items():
        for edition in document['versions']:
            for language, record in edition['languages'].items():
                relative = (
                    f'legal/{kind}/{edition["version"]}/{language}.json'
                )

                require(
                    record['url'] == f'/{relative}',
                    f'Unexpected legal URL: {relative}',
                )

                verify_public(relative, record)
                legal_paths.add(relative)

    expected = (
        paths
        | {SOCIAL, 'index.html', 'app-shell.html'}
        | PUBLIC_FILES
        | set(FONTS)
        | legal_paths
    )

    for pattern, count in (
        (r'main-[A-Za-z0-9]{8}\.js', 1),
        (r'chunk-[A-Za-z0-9]{8}\.js', 3),
        (r'styles-[A-Za-z0-9]{8}\.css', 1),
    ):
        matches = {
            name
            for name in browser
            if re.fullmatch(pattern, name)
        }

        require(
            len(matches) == count,
            f'Expected {count} files matching {pattern}, '
            f'found {len(matches)}',
        )

        expected.update(matches)

    expected_files = {
        f'browser/{name}'
        for name in expected
    } | {
        '3rdpartylicenses.txt',
        'browser-stats.json',
    }

    missing = expected_files - files.keys()
    unexpected = files.keys() - expected_files

    require(
        not missing and not unexpected,
        f'Missing: {sorted(missing)}; '
        f'unexpected: {sorted(unexpected)}',
    )

    for name, path in files.items():
        require(
            path.stat().st_size > 0,
            f'Empty file: {name}',
        )

    print(f'OK: {len(paths)} landing derivatives and 1 social image')
    print(
        f'OK: {len(FONTS)} font and license files; '
        f'{len(legal_paths)} published legal editions'
    )
    print('OK: 1 main, 3 lazy chunks, 1 stylesheet, 2 HTML files')
    print(
        f'Browser: {len(browser)} files, '
        f'{sum(p.stat().st_size for p in browser.values()):,} B'
    )
    print(
        f'Artifact: {len(files)} files, '
        f'{sum(p.stat().st_size for p in files.values()):,} B'
    )
    print('CHECK OK: artifact inventory and resource integrity')


def main() -> int:
    root = Path(__file__).resolve().parents[1]

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--build-dir',
        type=Path,
        default=root / 'dist/void-preview',
    )

    args = parser.parse_args()

    try:
        validate(root, args.build_dir)
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        subprocess.CalledProcessError,
    ) as error:
        print(f'CHECK FAILED: {error}', file=sys.stderr)
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())