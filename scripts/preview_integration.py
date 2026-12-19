#!/usr/bin/env python3
"""Build and optionally send two deterministic synthetic deployment fixtures."""
from __future__ import annotations

import argparse
import hashlib
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_package import ARCHIVE, MANIFEST, create_package
from preview_sender import SYNTHETIC_COMMIT, execute_candidate

SHARED_BUNDLE = 'chunk-A0D6SHRD.js'
EXPECTED_HASHES = {
    'A': ('24cff6a253ac336cf147300ea39d720978994ebce6cb122be50e761cc09c9f50',
          '55b1accf3177be934c9d8da588b83c75ce77ca7302c51667a52ef53917f85edc'),
    'B': ('567a715be10d270a934f5ddb0b250a795f157afbb1819342e8f6f42a5fc01e93',
          'd0c8f282654cddcec1dc1b990c058cc23e5e4578e5b141d9b35c4161d058b876'),
}


def fixture_files(label: str) -> dict[str, bytes]:
    """Two tiny distinct static sites, with versioned and non-versioned probes."""
    if label not in ('A', 'B'):
        raise ValueError('Expected fixture A or B')
    prefix = f'{label}0D6{label * 3}'
    main = f'main-{prefix}1.js'
    lazy = f'chunk-{prefix}2.js'
    styles = f'styles-{prefix}3.css'

    def html(route: str) -> bytes:
        return (
            '<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="robots" content="noindex,nofollow,noarchive">'
            f'<title>Void synthetic {label} {route}</title>'
            f'<link rel="stylesheet" href="/{styles}">'
            '</head><body>'
            f'<h1>VOID SYNTHETIC A08D6 {label} {route}</h1>'
            f'<script type="module" src="/{main}"></script>'
            '</body></html>\n'
        ).encode('ascii')

    color = '#175e91' if label == 'A' else '#69408a'
    return {
        'index.html': html('INDEX'),
        'app-shell.html': html('SHELL'),
        main: (f'import "./{SHARED_BUNDLE}";\n'
               f'export const fixture = "{label}";\n'
               f'export const lazy = () => import("./{lazy}");\n').encode('ascii'),
        lazy: f'export const fixture = "VOID A08D6 {label} LAZY";\n'.encode('ascii'),
        SHARED_BUNDLE: b'export const shared = "VOID A08D6 SHARED";\n',
        styles: f'body {{ color: {color}; }}\n'.encode('ascii'),
        'assets/fixture.txt': f'VOID A08D6 {label} CURRENT ASSET\n'.encode('ascii'),
        f'assets/only-{label.lower()}.txt': f'VOID A08D6 {label} EXCLUSIVE ASSET\n'.encode('ascii'),
        'i18n/es/public.json': f'{{"fixture":"VOID A08D6 {label}"}}\n'.encode('ascii'),
        'legal/manifest.json': f'{{"synthetic":true,"fixture":"{label}"}}\n'.encode('ascii'),
        'robots.txt': b'User-agent: *\nDisallow: /\n',
        'sitemap.xml': b'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"/>\n',
    }


def create_fixture(directory: Path, label: str) -> dict:
    """Create the canonical synthetic candidate using the existing package writer."""
    return create_package(directory, fixture_files(label), {
        'commit': SYNTHETIC_COMMIT,
        'dirty': False,
        'version': '0.0.0-synthetic',
        'lockSha256': '0' * 64,
    })


def verify_fixture_identity(directory: Path, label: str) -> None:
    """Reject unexpected fixture bytes before any network transfer."""
    actual = tuple(hashlib.sha256((directory / name).read_bytes()).hexdigest()
                   for name in (MANIFEST, ARCHIVE))
    if actual != EXPECTED_HASHES[label]:
        raise ValueError('Unexpected fixture SHA-256; review before transfer')


def main() -> int:
    """Generate a fresh temporary fixture; send only with explicit --send."""
    home = Path.home() / '.ssh/void-preview-deploy'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fixture', choices=('A', 'B'), required=True)
    parser.add_argument('--send', action='store_true')
    parser.add_argument('--key', type=Path, default=home / 'void-preview-deploy')
    parser.add_argument('--known-hosts', type=Path, default=home / 'known_hosts')
    args = parser.parse_args()
    try:
        print(f'SYNTHETIC A08D6 FIXTURE {args.fixture}: NOT A REAL GIT COMMIT')
        with tempfile.TemporaryDirectory(prefix='void-a08d6-fixture-') as name:
            directory = Path(name).resolve() / 'candidate'
            create_fixture(directory, args.fixture)
            verify_fixture_identity(directory, args.fixture)
            execute_candidate(directory, SYNTHETIC_COMMIT, args.key, args.known_hosts, args.send)
        return 0
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, RuntimeError) as error:
        print(f'FIXTURE FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
