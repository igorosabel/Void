#!/usr/bin/env python3
"""Check exact synthetic deployment content over authenticated and anonymous HTTPS."""
from __future__ import annotations

import argparse
from base64 import b64encode
from dataclasses import dataclass
from getpass import GetPassWarning, getpass
from http.client import HTTPSConnection, HTTPException
from ssl import create_default_context
import warnings

from preview_integration import fixture_files

HOST = 'void.osumi.es'
MAX_BODY = 65536
MISSING = b'Not found\n'
MARKER = b'VOID A08D6'
CSP = (
    "default-src 'none'; script-src 'self'; script-src-attr 'none'; "
    "style-src 'self' 'unsafe-inline'; img-src 'self'; font-src 'self'; "
    "connect-src 'self'; worker-src 'none'; manifest-src 'none'; "
    "object-src 'none'; frame-src 'none'; frame-ancestors 'none'; "
    "base-uri 'self'; form-action 'none'; media-src 'none';"
)
HEADERS = {
    'Strict-Transport-Security': 'max-age=15768000',
    'X-Content-Type-Options': 'nosniff',
    'X-Frame-Options': 'DENY',
    'Referrer-Policy': 'no-referrer',
    'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=(), usb=()',
    'Content-Security-Policy': CSP,
    'Cache-Control': 'no-store',
    'X-Robots-Tag': 'noindex, nofollow, noarchive',
}
MIME = {'.js': 'application/javascript', '.css': 'text/css',
        '.txt': 'text/plain', '.json': 'application/json', '.xml': 'application/xml'}


@dataclass(frozen=True)
class Case:
    """One exact HTTP expectation; challenge indicates an anonymous check."""
    path: str
    status: int
    mime: str
    body: bytes
    challenge: bool = False


def cases(active: str, retained: str | None) -> list[Case]:
    """Build checks from canonical fixture bytes, never from server responses."""
    if active not in ('A', 'B') or retained not in (None, 'A', 'B') or active == retained:
        raise ValueError('Invalid active/retained fixture selection')
    current = fixture_files(active)
    other = fixture_files('B' if active == 'A' else 'A')
    result = [
        *(Case(p, 200, 'text/html', current['index.html'], True)
          for p in ('/', '/?utm_source=test', '/index.html')),
        *(Case(p, 200, 'text/html', current['app-shell.html'], True)
          for p in ('/terms', '/privacy', '/terms?version=1.0', '/privacy?version=1.0')),
        *(Case(p, 404, 'text/html', current['app-shell.html'], True)
          for p in ('/unknown-route', '/unknown/deep')),
    ]
    for name, body in current.items():
        if name.endswith('.html'):
            continue
        result.append(Case('/' + name, 200, MIME['.' + name.rsplit('.', 1)[1]], body, True))
    for name, body in other.items():
        if name in current:
            continue
        if name.endswith(('.js', '.css')) and retained is not None:
            result.append(Case('/' + name, 200, MIME['.' + name.rsplit('.', 1)[1]], body, True))
        else:
            result.append(Case('/' + name, 404, 'text/plain', MISSING))
    result.extend(Case(p, 404, 'text/plain', MISSING) for p in (
        '/app-shell.html', '/%61pp-shell.html', '/APP-SHELL.HTML',
        '/3rdpartylicenses.txt', '/stats.json', '/browser-stats.json',
        '/assets/missing.webp', '/i18n/es/missing.json', '/legal/missing.json',
        '/main-ZZZZZZZZ.js', '/chunk-ZZZZZZZZ.js', '/styles-ZZZZZZZZ.css',
        '/missing.js', '/missing.css', '/assets/%2e%2e/favicon.ico',
        '/.env', '/.git/config', '/retained-bundles/chunk-A0D6SHRD.js',
    ))
    if len({c.path for c in result}) != len(result):
        raise ValueError('Duplicate route in test plan')
    return result


def require(condition: bool, message: str) -> None:
    """Reject an observation that differs from the expected contract."""
    if not condition:
        raise ValueError(message)


def request(path: str, method: str, token: str | None):
    """Make one verified TLS request to the fixed host, with no redirects."""
    headers = {'Accept-Encoding': 'identity'}
    if token is not None:
        headers['Authorization'] = f'Basic {token}'
    connection = HTTPSConnection(HOST, timeout=15, context=create_default_context())
    try:
        connection.request(method, path, headers=headers)
        response = connection.getresponse()
        body = response.read(MAX_BODY + 1)
        require(len(body) <= MAX_BODY, 'Response exceeded size limit')
        return response.status, response.headers, body
    finally:
        connection.close()


def validate(case: Case, method: str, anonymous: bool, response: tuple) -> None:
    """Require status, exact security headers, MIME and expected GET bytes."""
    status, headers, body = response
    expected_status = 401 if anonymous else case.status
    require(status == expected_status, f'HTTP {status}, expected {expected_status}')
    for name, value in HEADERS.items():
        require(headers.get_all(name) == [value], f'Invalid or repeated {name}')
    for name in ('Content-Security-Policy-Report-Only', 'Set-Cookie',
                 'Access-Control-Allow-Origin', 'Content-Encoding'):
        require(headers.get_all(name) is None, f'Unexpected {name}')
    if anonymous:
        require(headers.get_all('WWW-Authenticate') ==
                ['Basic realm="Void Universe - Private Preview"'], 'Invalid Basic challenge')
        require(MARKER not in body and b'VOID SYNTHETIC' not in body
                and case.body not in body, 'Fixture bytes exposed anonymously')
        if method == 'HEAD':
            require(not body, 'HEAD returned content')
    else:
        require(headers.get_all('WWW-Authenticate') is None, 'Unexpected challenge')
        require(len(headers.get_all('Content-Type', [])) == 1
                and headers.get_content_type() == case.mime, f'Unexpected MIME; expected {case.mime}')
        require(body == (case.body if method == 'GET' else b''), 'Unexpected body bytes')


def main() -> int:
    """Run all checks and report a nonzero exit code for any failure."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--active', choices=('A', 'B'), required=True)
    parser.add_argument('--retained', choices=('A', 'B'))
    args = parser.parse_args()
    try:
        plan = cases(args.active, args.retained)
        with warnings.catch_warnings():
            warnings.simplefilter('error', GetPassWarning)
            password = getpass('Preview password: ')
        require(bool(password), 'Empty password')
        token = b64encode(f'void-preview:{password}'.encode()).decode('ascii')
        del password
    except (ValueError, EOFError, GetPassWarning) as error:
        print(f'VALIDATION FAILED: {error}')
        return 1
    passed = failed = 0
    for anonymous in (False, True):
        print(f'\n========== {"ANONYMOUS" if anonymous else "AUTHENTICATED"} ==========')
        for case in plan:
            if anonymous and not case.challenge:
                continue
            for method in ('GET', 'HEAD'):
                name = f'{method} {case.path}'
                try:
                    validate(case, method, anonymous,
                             request(case.path, method, None if anonymous else token))
                    passed += 1
                    print(f'OK: {name}')
                except ValueError as error:
                    failed += 1
                    print(f'FAIL: {name}: {error}')
                except (OSError, HTTPException) as error:
                    failed += 1
                    # Avoid printing arbitrary peer response text or credentials.
                    print(f'FAIL: {name}: {type(error).__name__}')
    print(f'\n========== SYNTHETIC HTTP VALIDATION ==========\nPassed: {passed}\nFailed: {failed}')
    print('HTTP VALIDATION ' + ('FAILED' if failed else 'PASSED'))
    print('Synthetic only; public publication NOT authorized.')
    return int(bool(failed))


if __name__ == '__main__':
    raise SystemExit(main())
