#!/usr/bin/env python3
"""Verify the explicitly selected first public Void Universe landing."""

from __future__ import annotations

import argparse
import gzip
from http.client import HTTPSConnection
from io import BytesIO
from pathlib import Path
import runpy
from ssl import create_default_context
import sys


UPDATE = runpy.run_path(
    str(Path(__file__).with_name('check-preview-real-update-http.py'))
)

PREVIOUS = UPDATE['PREVIOUS']

HOST = UPDATE['HOST']
Case = UPDATE['Case']
MISSING = UPDATE['MISSING']

require = UPDATE['require']
request = UPDATE['request']
is_bundle = UPDATE['is_bundle']

HEADERS = {
    name: value
    for name, value in PREVIOUS['HTTP']['HEADERS'].items()
    if name != 'X-Robots-Tag'
}

PUBLIC_ROUTES = {
    '/',
    '/?utm_source=test',
    '/index.html',
    '/terms',
    '/privacy',
    '/terms?version=1.0',
    '/privacy?version=1.0',
}


def build_cases(
    previous: dict[str, bytes],
    candidate: dict[str, bytes],
) -> list:
    """Expose only the active authorized candidate, not private retained files."""
    private = UPDATE['build_cases'](
        previous,
        candidate,
        'real',
    )

    public = {}

    for case in private:
        path = case.path

        if (
            case.status == 200
            and path not in PUBLIC_ROUTES
            and path.removeprefix('/') not in candidate
        ):
            public[path] = Case(
                path, 404, 'text/plain', MISSING,
            )
        else:
            public[path] = case

        if is_bundle(path.removeprefix('/')):
            retained_path = '/retained-bundles' + path

            public[retained_path] = Case(
                retained_path, 404, 'text/plain', MISSING,
            )

    for name, body in candidate.items():
        if name in ('index.html', 'app-shell.html'):
            continue

        case = public['/' + name]

        require(
            case.status == 200 and case.body == body,
            f'Invalid public resource expectation: {name}',
        )

    for name in previous:
        if name not in candidate:
            case = public['/' + name]

            require(
                case.status == 404,
                f'Previous private resource exposed: {name}',
            )

    require(
        public['/'].body == candidate['index.html'],
        'Invalid public landing expectation',
    )

    require(
        public['/terms'].body == candidate['app-shell.html']
        and public['/privacy'].body == candidate['app-shell.html'],
        'Invalid legal document shell expectation',
    )

    return list(public.values())


def validate(
    case,
    method: str,
    response: tuple,
    compressed: bool = False,
) -> None:
    """Validate a public response without weakening security requirements."""
    status, headers, body = response

    require(
        status == case.status,
        f'HTTP {status}, expected {case.status}',
    )

    for name, value in HEADERS.items():
        require(
            headers.get_all(name) == [value],
            f'Invalid or repeated {name}',
        )

    for name in (
        'WWW-Authenticate',
        'X-Robots-Tag',
        'Set-Cookie',
        'Access-Control-Allow-Origin',
        'Content-Security-Policy-Report-Only',
    ):
        require(
            headers.get_all(name) is None,
            f'Unexpected header: {name}',
        )

    require(
        len(headers.get_all('Content-Type', [])) == 1
        and headers.get_content_type() == case.mime,
        f'Unexpected MIME: expected {case.mime}',
    )

    if compressed:
        require(
            headers.get_all('Content-Encoding') == ['gzip'],
            'Expected gzip compression',
        )
    else:
        require(
            headers.get_all('Content-Encoding') is None,
            'Unexpected content encoding',
        )

        if case.status == 200:
            require(
                headers.get_all('Content-Length')
                == [str(len(case.body))],
                'Unexpected Content-Length',
            )

    expected = case.body if method == 'GET' else b''

    require(
        body == expected,
        'Unexpected response bytes',
    )


def check_gzip(case) -> None:
    """Compare public compressed resources with the original artifact bytes."""
    connection = HTTPSConnection(
        HOST,
        timeout=20,
        context=create_default_context(),
    )

    limit = max(65536, len(case.body) + 65536)

    try:
        connection.request(
            'GET',
            case.path,
            headers={'Accept-Encoding': 'gzip'},
        )

        response = connection.getresponse()
        encoded = response.read(limit + 1)

        require(
            len(encoded) <= limit,
            'Compressed response exceeded size limit',
        )

        vary = ','.join(response.headers.get_all('Vary', []))

        require(
            'accept-encoding' in {
                value.strip().lower()
                for value in vary.split(',')
            },
            'Missing Vary: Accept-Encoding',
        )

        with gzip.GzipFile(fileobj=BytesIO(encoded)) as compressed:
            body = compressed.read(len(case.body) + 1)

        validate(
            case,
            'GET',
            (response.status, response.headers, body),
            compressed=True,
        )

    finally:
        connection.close()


def main() -> int:
    """Build the public validation plan and optionally perform HTTPS checks."""
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument('--previous', type=Path, required=True)
    parser.add_argument('--candidate', type=Path, required=True)
    parser.add_argument('--run', action='store_true')

    args = parser.parse_args()

    try:
        previous = PREVIOUS['candidate_files'](args.previous)
        candidate = UPDATE['candidate_files'](args.candidate)

        UPDATE['verify_legal_documents'](candidate)

        cases = build_cases(previous, candidate)
        compressed = UPDATE['gzip_cases'](cases)

        expected = len(cases) * 2 + len(compressed)

        print('\n========== PUBLIC HTTP VALIDATION PLAN ==========')
        print(f'Routes/resources: {len(cases)}')
        print(f'GET/HEAD checks: {len(cases) * 2}')
        print(f'Gzip checks: {len(compressed)}')
        print(f'Total checks: {expected}')

        if not args.run:
            print('PLAN VERIFIED: No network requests performed.')
            return 0

        passed = 0

        print('\n========== PUBLIC GET AND HEAD ==========')

        for case in cases:
            for method in ('GET', 'HEAD'):
                print(f'CHECK: {method} {case.path}')

                validate(
                    case,
                    method,
                    request(case, method, None),
                )

                passed += 1

        print('\n========== PUBLIC GZIP ==========')

        for case in compressed:
            print(f'CHECK: GZIP GET {case.path}')
            check_gzip(case)
            passed += 1

        require(passed == expected, 'Unexpected validation count')

        print('\n========== PUBLIC HTTP VALIDATION ==========')
        print(f'Passed: {passed}')
        print('Failed: 0')
        print('PUBLIC HTTP VALIDATION PASSED')

        return 0

    except Exception as error:
        print(
            f'PUBLIC VALIDATION FAILED: {error}',
            file=sys.stderr,
        )
        return 1


if __name__ == '__main__':
    raise SystemExit(main())