#!/usr/bin/env python3
"""Verify the second real preview and real-to-real rollback over HTTPS."""

from __future__ import annotations

import argparse
import gzip
from http.client import HTTPSConnection, HTTPException
from io import BytesIO
import json
from pathlib import Path
import runpy
from ssl import create_default_context
import sys
import zipfile

from preview_package import (
    ARCHIVE,
    MANIFEST,
    MAX_BYTES,
    verify_package,
)


COMMIT = 'fb76f80818fdbd8b09f4ae0a7a839afe9ab72db3'

MANIFEST_SHA = (
    '753c26191fbf85954948b22f842eb90e96840e3882f2b531a469cccab01312ba'
)

ARCHIVE_SHA = (
    '3c6ad022aa9f5d671bebd4d04f38f631b3b48c979fcc36d871f0c0780611558b'
)

PREVIOUS = runpy.run_path(
    str(Path(__file__).with_name('check-preview-real-http.py'))
)

HOST = PREVIOUS['HOST']
Case = PREVIOUS['Case']
MISSING = PREVIOUS['MISSING']

require = PREVIOUS['require']
digest = PREVIOUS['digest']
mime_for = PREVIOUS['mime_for']
is_bundle = PREVIOUS['is_bundle']
request = PREVIOUS['request']
validate_response = PREVIOUS['validate_response']
read_token = PREVIOUS['read_token']

PHASES = ('baseline', 'real', 'rollback')

LEGAL_DOCUMENTS = {
    'privacy': {
        'bytes': 4920,
        'sha256': (
            '053a5add03f2ffa4bf252d23ca3d923199de23350ed0966ee2c1a3904d8e845a'
        ),
    },
    'terms': {
        'bytes': 3622,
        'sha256': (
            '83523e0afbf6e0b60b4f9561916be042efe505f86a22358c9a6acf8d26880688'
        ),
    },
}


def candidate_files(directory: Path) -> dict[str, bytes]:
    """Read and verify the independently pinned second real candidate."""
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


def verify_legal_documents(files: dict[str, bytes]) -> None:
    """Verify the exact first legal editions selected for this update."""
    manifest = json.loads(files['legal/manifest.json'])

    require(
        manifest['schemaVersion'] == 1,
        'Unexpected legal manifest schema',
    )

    documents = manifest['documents']

    require(
        set(documents) == set(LEGAL_DOCUMENTS),
        'Unexpected legal document inventory',
    )

    for name, expected in LEGAL_DOCUMENTS.items():
        document = documents[name]

        require(
            document['currentVersion'] == '1.0',
            f'Unexpected current legal version: {name}',
        )

        versions = document['versions']

        require(
            len(versions) == 1
            and versions[0]['version'] == '1.0',
            f'Unexpected legal version history: {name}',
        )

        language = versions[0]['languages']['es']
        path = f'legal/{name}/1.0/es.json'

        require(
            language['url'] == '/' + path,
            f'Unexpected legal document URL: {name}',
        )
        require(
            language['publishedAt'] == '2026-12-20'
            and language['effectiveAt'] == '2026-12-20',
            f'Unexpected legal document dates: {name}',
        )
        require(
            language['bytes'] == expected['bytes']
            and language['sha256'] == expected['sha256'],
            f'Unexpected legal manifest integrity: {name}',
        )

        body = files[path]

        require(
            len(body) == expected['bytes']
            and digest(body) == expected['sha256'],
            f'Unexpected legal document bytes: {name}',
        )

        print(f'LEGAL DOCUMENT VERIFIED: {name} 1.0')


def build_cases(
    previous: dict[str, bytes],
    candidate: dict[str, bytes],
    phase: str,
) -> list:
    """Build exact HTTP expectations for the selected real release state."""
    require(phase in PHASES, 'Invalid validation phase')

    active = candidate if phase == 'real' else previous
    inactive = previous if phase == 'real' else candidate

    # Validate both inventories against the synthetic fixtures.
    PREVIOUS['build_cases'](previous, 'real')
    PREVIOUS['build_cases'](candidate, 'real')

    result = {
        case.path: case
        for case in PREVIOUS['build_cases'](active, 'real')
    }

    for name, body in inactive.items():
        if name in ('index.html', 'app-shell.html'):
            continue

        path = '/' + name
        existing = result.get(path)

        if is_bundle(name):
            if existing is not None and existing.status == 200:
                require(
                    existing.body == body,
                    f'Retained bundle collision: {name}',
                )
                continue

            if phase != 'baseline':
                result[path] = Case(
                    path, 200, mime_for(name), body, True,
                )
                continue

        if existing is None:
            result[path] = Case(
                path, 404, 'text/plain', MISSING, False,
            )

    return list(result.values())


def verify_plan(
    cases: list,
    active: dict[str, bytes],
    inactive: dict[str, bytes],
    phase: str,
) -> None:
    """Check that the offline plan covers both selected inventories."""
    routes = {case.path: case for case in cases}

    require(len(routes) == len(cases), 'Duplicate HTTP routes')
    require(routes['/'].body == active['index.html'], 'Invalid landing')
    require(
        routes['/terms'].body == active['app-shell.html']
        and routes['/privacy'].body == active['app-shell.html'],
        'Invalid legal document shell',
    )

    for name, body in active.items():
        if name in ('index.html', 'app-shell.html'):
            continue

        case = routes['/' + name]

        require(
            case.status == 200
            and case.body == body
            and case.mime == mime_for(name)
            and case.challenge,
            f'Invalid active resource expectation: {name}',
        )

    for name, body in inactive.items():
        if name in active:
            continue

        case = routes['/' + name]

        if is_bundle(name) and phase != 'baseline':
            require(
                case.status == 200
                and case.body == body
                and case.challenge,
                f'Invalid retained bundle expectation: {name}',
            )
        elif not is_bundle(name):
            require(
                case.status == 404 and case.body == MISSING,
                f'Unexpected inactive resource fallback: {name}',
            )

    for path in PREVIOUS['BLOCKED_PATHS']:
        require(
            routes[path].status == 404
            and routes[path].body == MISSING,
            f'Invalid blocked path expectation: {path}',
        )


def test_plan_builder() -> None:
    """Exercise phase transitions and bundle collision rejection offline."""
    previous = {
        'index.html': b'Old index',
        'app-shell.html': b'Old shell',
        'main-TEST0001.js': b'Old bundle',
        'assets/previous.txt': b'Old asset',
    }

    candidate = {
        'index.html': b'New index',
        'app-shell.html': b'New shell',
        'main-TEST0002.js': b'New bundle',
        'assets/candidate.txt': b'New asset',
    }

    baseline = {
        case.path: case
        for case in build_cases(previous, candidate, 'baseline')
    }

    require(
        baseline['/main-TEST0002.js'].status == 404,
        'Baseline exposed a new bundle',
    )
    require(
        baseline['/assets/candidate.txt'].status == 404,
        'Baseline exposed a new resource',
    )

    real = {
        case.path: case
        for case in build_cases(previous, candidate, 'real')
    }

    require(real['/'].body == b'New index', 'Wrong updated landing')
    require(
        real['/main-TEST0001.js'].body == b'Old bundle',
        'Missing old retained bundle',
    )
    require(
        real['/assets/previous.txt'].status == 404,
        'Unexpected old resource fallback',
    )

    rollback = {
        case.path: case
        for case in build_cases(previous, candidate, 'rollback')
    }

    require(rollback['/'].body == b'Old index', 'Wrong rollback landing')
    require(
        rollback['/main-TEST0002.js'].body == b'New bundle',
        'Missing new retained bundle after rollback',
    )
    require(
        rollback['/assets/candidate.txt'].status == 404,
        'Unexpected new resource fallback after rollback',
    )

    conflicting = dict(candidate)
    conflicting['main-TEST0001.js'] = b'Conflicting bundle'

    try:
        build_cases(previous, conflicting, 'real')
    except ValueError as error:
        require(
            'collision' in str(error).lower(),
            'Unexpected collision rejection',
        )
    else:
        raise ValueError('Bundle collision was not rejected')

    print('OFFLINE PLAN TESTS PASSED')


def check_identity(
    case,
    method: str,
    anonymous: bool,
    token: str | None,
) -> None:
    """Validate an uncompressed response and its declared resource length."""
    response = request(case, method, token)

    validate_response(case, method, anonymous, response)

    if not anonymous and case.status == 200:
        lengths = response[1].get_all('Content-Length')

        require(
            lengths == [str(len(case.body))],
            f'Unexpected Content-Length: {case.path}',
        )


def gzip_cases(cases: list) -> list:
    """Select compressible JS and CSS resources above the Nginx threshold."""
    return [
        case
        for case in cases
        if case.status == 200
        and case.mime in ('application/javascript', 'text/css')
        and len(case.body) >= 1024
    ]


def check_gzip(case, token: str) -> None:
    """Verify compressed bytes against the original uncompressed artifact."""
    connection = HTTPSConnection(
        HOST,
        timeout=20,
        context=create_default_context(),
    )

    limit = min(MAX_BYTES, max(65536, len(case.body) + 65536))

    try:
        connection.request(
            'GET',
            case.path,
            headers={
                'Authorization': f'Basic {token}',
                'Accept-Encoding': 'gzip',
            },
        )

        response = connection.getresponse()
        encoded = response.read(limit + 1)

        require(len(encoded) <= limit, 'Compressed response too large')

        require(
            response.headers.get_all('Content-Encoding') == ['gzip'],
            'Expected gzip compression',
        )

        vary = ','.join(response.headers.get_all('Vary', []))

        require(
            'accept-encoding' in {
                part.strip().lower()
                for part in vary.split(',')
            },
            'Missing Vary: Accept-Encoding',
        )

        with gzip.GzipFile(fileobj=BytesIO(encoded)) as compressed:
            body = compressed.read(len(case.body) + 1)

        require(
            len(body) == len(case.body),
            'Unexpected decompressed resource size',
        )

        # The existing validator expects an identity representation.
        del response.headers['Content-Encoding']

        validate_response(
            case,
            'GET',
            False,
            (response.status, response.headers, body),
        )

    finally:
        connection.close()


def run_checks(cases: list) -> int:
    """Run anonymous checks before requesting private credentials."""
    passed = 0

    print('\n========== ANONYMOUS ==========')

    for case in cases:
        for method in ('GET', 'HEAD'):
            try:
                check_identity(case, method, True, None)
            except (ValueError, OSError, HTTPException) as error:
                raise ValueError(
                    f'Anonymous {method} {case.path}: {error}'
                ) from error

            print(f'OK: {method} {case.path}')
            passed += 1

    token = read_token()

    try:
        print('\n========== AUTHENTICATED ==========')

        for case in cases:
            for method in ('GET', 'HEAD'):
                try:
                    check_identity(case, method, False, token)
                except (ValueError, OSError, HTTPException) as error:
                    raise ValueError(
                        f'Authenticated {method} {case.path}: {error}'
                    ) from error

                print(f'OK: {method} {case.path}')
                passed += 1

        print('\n========== GZIP ==========')

        for case in gzip_cases(cases):
            try:
                check_gzip(case, token)
            except (ValueError, OSError, EOFError, HTTPException) as error:
                raise ValueError(
                    f'Gzip GET {case.path}: {error}'
                ) from error

            print(f'OK: GZIP GET {case.path}')
            passed += 1

    finally:
        del token

    return passed


def main() -> int:
    """Build offline plans and optionally execute one private HTTPS phase."""
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument('--previous', type=Path, required=True)
    parser.add_argument('--candidate', type=Path, required=True)
    parser.add_argument('--phase', choices=PHASES, required=True)
    parser.add_argument('--run', action='store_true')

    args = parser.parse_args()

    try:
        test_plan_builder()

        previous = PREVIOUS['candidate_files'](args.previous)
        candidate = candidate_files(args.candidate)

        verify_legal_documents(candidate)

        print('\n========== OFFLINE HTTP VALIDATION PLANS ==========')

        plans = {}

        for phase in PHASES:
            cases = build_cases(previous, candidate, phase)

            active = candidate if phase == 'real' else previous
            inactive = previous if phase == 'real' else candidate

            verify_plan(cases, active, inactive, phase)

            plans[phase] = cases

            print(f'Phase: {phase}')
            print(f'  Routes/resources: {len(cases)}')
            print(f'  GET/HEAD checks: {len(cases) * 4}')
            print(f'  Gzip checks: {len(gzip_cases(cases))}')

        print('ALL OFFLINE PLANS VERIFIED')

        if not args.run:
            print('PLAN VERIFIED: No network requests performed.')
            return 0

        cases = plans[args.phase]
        expected = len(cases) * 4 + len(gzip_cases(cases))

        passed = run_checks(cases)

        require(passed == expected, 'Unexpected validation count')

        print('\n========== REAL UPDATE HTTP VALIDATION ==========')
        print(f'Phase: {args.phase}')
        print(f'Passed: {passed}')
        print('Failed: 0')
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
        zipfile.BadZipFile,
    ) as error:
        print(f'VALIDATION FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())