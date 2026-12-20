#!/usr/bin/env python3
"""Verify the selected real preview and mixed rollback over HTTPS."""

from __future__ import annotations

import argparse
from base64 import b64encode
from getpass import GetPassWarning, getpass
import hashlib
from http.client import HTTPSConnection, HTTPException
from io import BytesIO
import json
from pathlib import Path
import re
import runpy
from ssl import create_default_context
import sys
import warnings
import zipfile

from preview_integration import fixture_files
from preview_package import (
    ARCHIVE,
    MANIFEST,
    MAX_BYTES,
    verify_package,
)


COMMIT = 'cdf0ccc86436e5f42426c15cf9546f7f4da2e7a5'

MANIFEST_SHA = (
    '16a06938f382bac585dabe441a4a693770d808798d1f346ca21a37b0235d6fa9'
)

ARCHIVE_SHA = (
    'ba7c57e2606f8c933d2900f319f0110615c0aa5807a9577ab980e81e538a7fb3'
)

# Reuse the previously validated synthetic HTTP contract.
HTTP = runpy.run_path(
    str(Path(__file__).with_name('check-preview-integration.py'))
)

HOST = HTTP['HOST']
Case = HTTP['Case']
MISSING = HTTP['MISSING']
validate = HTTP['validate']

BUNDLE = re.compile(
    r'(?:(?:main|chunk|polyfills)-[A-Za-z0-9]{8}\.(?:js|mjs)'
    r'|(?:styles|chunk)-[A-Za-z0-9]{8}\.css)'
)

MIME = {
    '.js': 'application/javascript',
    '.mjs': 'application/javascript',
    '.css': 'text/css',
    '.json': 'application/json',
    '.xml': 'application/xml',
    '.txt': 'text/plain',
    '.webp': 'image/webp',
    '.png': 'image/png',
    '.jpg': 'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.svg': 'image/svg+xml',
    '.ico': 'image/x-icon',
    '.woff2': 'font/woff2',
    '.woff': 'font/woff',
}

PHASES = ('baseline', 'real', 'rollback')

BLOCKED_PATHS = (
    '/app-shell.html',
    '/%61pp-shell.html',
    '/APP-SHELL.HTML',
    '/3rdpartylicenses.txt',
    '/stats.json',
    '/browser-stats.json',
    '/manifest.json',
    '/preview.zip',
    '/ngsw.json',
    '/ngsw-worker.js',
    '/safety-worker.js',
    '/worker-basic.min.js',
    '/assets/missing.webp',
    '/assets/missing',
    '/i18n/es/missing.json',
    '/legal/missing.json',
    '/main-ZZZZZZZZ.js',
    '/chunk-ZZZZZZZZ.js',
    '/styles-ZZZZZZZZ.css',
    '/missing.js',
    '/missing.css',
    '/assets/%2e%2e/favicon.ico',
    '/.env',
    '/.git/config',
    '/retained-bundles/chunk-A0D6SHRD.js',
)


def require(condition: bool, message: str) -> None:
    """Reject an unexpected observation."""
    if not condition:
        raise ValueError(message)


def digest(data: bytes) -> str:
    """Return the SHA-256 digest of a binary snapshot."""
    return hashlib.sha256(data).hexdigest()


def candidate_files(directory: Path) -> dict[str, bytes]:
    """Verify the pinned local candidate and read its exact archive bytes."""
    manifest = verify_package(
        directory,
        expected_commit=COMMIT,
        require_clean=True,
    )

    manifest_data = (directory / MANIFEST).read_bytes()
    archive_data = (directory / ARCHIVE).read_bytes()

    require(
        digest(manifest_data) == MANIFEST_SHA,
        'Unexpected candidate manifest SHA-256',
    )
    require(
        digest(archive_data) == ARCHIVE_SHA,
        'Unexpected candidate archive SHA-256',
    )
    require(
        json.loads(manifest_data) == manifest,
        'Manifest changed during verification',
    )
    require(
        manifest['publicationAuthorized'] is False,
        'Candidate is not a private preview',
    )

    files = {}

    with zipfile.ZipFile(BytesIO(archive_data)) as archive:
        for record in manifest['files']:
            name = record['path']
            data = archive.read(name)

            require(
                len(data) == record['bytes']
                and digest(data) == record['sha256'],
                f'Unexpected candidate file: {name}',
            )
            files[name] = data

    require(
        len(files) == manifest['fileCount'],
        'Candidate inventory mismatch',
    )

    for name in ('index.html', 'app-shell.html'):
        require(name in files, f'Missing required file: {name}')

    return files


def mime_for(name: str) -> str:
    """Return an explicit expected MIME type for a public resource."""
    if name in (
        'assets/fonts/inter/LICENSE',
        'assets/fonts/orbitron/LICENSE',
    ):
        return 'text/plain'

    suffix = Path(name).suffix.lower()

    require(
        suffix in MIME,
        f'Unknown resource MIME type: {name}',
    )

    return MIME[suffix]


def is_bundle(name: str) -> bool:
    """Match the versioned root bundles allowed by Nginx."""
    return BUNDLE.fullmatch(name) is not None


def build_cases(
    real: dict[str, bytes],
    phase: str,
) -> list:
    """Build independent HTTP expectations for the selected state."""
    require(phase in PHASES, 'Invalid validation phase')

    synthetic_a = fixture_files('A')
    synthetic_b = fixture_files('B')

    active = real if phase == 'real' else synthetic_a

    retained = [synthetic_a, synthetic_b]

    if phase in ('real', 'rollback'):
        retained.append(real)

    pool = {}

    for source in retained:
        for name, body in source.items():
            if not is_bundle(name):
                continue

            require(
                name not in pool or pool[name] == body,
                f'Retained bundle collision: {name}',
            )
            pool[name] = body

    result = {}

    def add(
        path: str,
        status: int,
        mime: str,
        body: bytes,
        challenge: bool,
    ) -> None:
        """Register a route, rejecting conflicting expectations."""
        case = Case(path, status, mime, body, challenge)

        require(
            path not in result or result[path] == case,
            f'Conflicting HTTP expectation: {path}',
        )

        result[path] = case

    for path in ('/', '/?utm_source=test', '/index.html'):
        add(
            path, 200, 'text/html',
            active['index.html'], True,
        )

    for path in (
        '/terms',
        '/privacy',
        '/terms?version=1.0',
        '/privacy?version=1.0',
    ):
        add(
            path, 200, 'text/html',
            active['app-shell.html'], True,
        )

    for path in ('/unknown-route', '/unknown/deep'):
        add(
            path, 404, 'text/html',
            active['app-shell.html'], True,
        )

    # Check every active public file and every retained bundle.
    for source in (active, pool):
        for name, body in source.items():
            if name in ('index.html', 'app-shell.html'):
                continue

            add(
                '/' + name, 200,
                mime_for(name), body, True,
            )

    # Non-versioned resources must never fall back to another release.
    for source in (real, synthetic_a, synthetic_b):
        for name in source:
            if name in ('index.html', 'app-shell.html'):
                continue

            path = '/' + name

            if path not in result:
                add(
                    path, 404, 'text/plain',
                    MISSING, False,
                )

    for path in BLOCKED_PATHS:
        add(
            path, 404, 'text/plain',
            MISSING, False,
        )

    return list(result.values())


def request(
    case,
    method: str,
    token: str | None,
) -> tuple:
    """Request the fixed HTTPS origin without following redirects."""
    headers = {'Accept-Encoding': 'identity'}

    if token is not None:
        headers['Authorization'] = f'Basic {token}'

    limit = max(65536, len(case.body))

    require(
        limit <= MAX_BYTES,
        'Unexpected response size limit',
    )

    connection = HTTPSConnection(
        HOST,
        timeout=20,
        context=create_default_context(),
    )

    try:
        connection.request(method, case.path, headers=headers)

        response = connection.getresponse()
        body = response.read(limit + 1)

        require(
            len(body) <= limit,
            'Response exceeded size limit',
        )

        return response.status, response.headers, body

    finally:
        connection.close()


def validate_response(
    case,
    method: str,
    anonymous: bool,
    response: tuple,
) -> None:
    """Reuse the synthetic HTTP contract, including all security headers."""
    if anonymous and not case.challenge and response[0] == 404:
        # Some blocked locations return 404 before Basic authentication.
        # They must still return only the canonical missing-resource body.
        validate(case, method, False, response)
    else:
        validate(case, method, anonymous, response)


def run_checks(
    cases: list,
    anonymous: bool,
    token: str | None,
) -> tuple[int, int]:
    """Execute every GET/HEAD expectation and count failures."""
    passed = 0
    failed = 0

    label = 'ANONYMOUS' if anonymous else 'AUTHENTICATED'

    print(f'\n========== {label} ==========')

    for case in cases:
        for method in ('GET', 'HEAD'):
            try:
                response = request(case, method, token)

                validate_response(
                    case,
                    method,
                    anonymous,
                    response,
                )

                print(f'OK: {method} {case.path}')
                passed += 1

            except ValueError as error:
                print(f'FAIL: {method} {case.path}: {error}')
                failed += 1

            except (OSError, HTTPException) as error:
                print(
                    f'FAIL: {method} {case.path}: '
                    f'{type(error).__name__}'
                )
                failed += 1

    return passed, failed


def read_token() -> str:
    """Prompt securely for the existing private-preview password."""
    with warnings.catch_warnings():
        warnings.simplefilter('error', GetPassWarning)
        password = getpass('Preview password: ')

    require(bool(password), 'Empty preview password')

    token = b64encode(
        f'void-preview:{password}'.encode()
    ).decode('ascii')

    del password

    return token


def main() -> int:
    """Verify the candidate and optionally execute the HTTPS checks."""
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument('directory', type=Path)

    parser.add_argument(
        '--phase',
        required=True,
        choices=PHASES,
    )

    parser.add_argument(
        '--run',
        action='store_true',
        help='Explicitly execute HTTPS checks',
    )

    args = parser.parse_args()

    try:
        files = candidate_files(args.directory)
        cases = build_cases(files, args.phase)

        print('========== REAL PREVIEW VALIDATION PLAN ==========')
        print(f'Phase: {args.phase}')
        print(f'Commit: {COMMIT}')
        print(f'Manifest SHA-256: {MANIFEST_SHA}')
        print(f'Archive SHA-256: {ARCHIVE_SHA}')
        print(f'Candidate files: {len(files)}')
        print(f'HTTP routes/resources: {len(cases)}')
        print(f'Anonymous checks: {len(cases) * 2}')
        print(f'Authenticated checks: {len(cases) * 2}')
        print(f'Total planned checks: {len(cases) * 4}')
        print('Publication authorized: false')

        if not args.run:
            print('PLAN VERIFIED: No network requests performed.')
            return 0

        # Test anonymous access before requesting any credentials.
        anonymous_ok, anonymous_failed = run_checks(
            cases,
            anonymous=True,
            token=None,
        )

        if anonymous_failed:
            print('\nANONYMOUS VALIDATION FAILED')
            print(f'Passed: {anonymous_ok}')
            print(f'Failed: {anonymous_failed}')
            print('Authenticated checks NOT performed.')
            return 1

        token = read_token()

        try:
            authenticated_ok, authenticated_failed = run_checks(
                cases,
                anonymous=False,
                token=token,
            )
        finally:
            del token

        print('\n========== REAL PREVIEW HTTP VALIDATION ==========')
        print(f'Phase: {args.phase}')
        print(f'Passed: {anonymous_ok + authenticated_ok}')
        print(f'Failed: {anonymous_failed + authenticated_failed}')

        if authenticated_failed:
            print('HTTP VALIDATION FAILED')
            return 1

        print('HTTP VALIDATION PASSED')
        print('Private preview only; public publication NOT authorized.')

        return 0

    except (
        OSError,
        ValueError,
        TypeError,
        KeyError,
        EOFError,
        RuntimeError,
        GetPassWarning,
        zipfile.BadZipFile,
    ) as error:
        print(f'VALIDATION FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())