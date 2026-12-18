#!/usr/bin/env python3
"""Check the restricted Plesk synthetic fixture (not a release or publication check)."""
from base64 import b64encode
from getpass import getpass
from gzip import decompress
from http.client import HTTPSConnection

HOST = 'void.osumi.es'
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
LANDING = b'<!doctype html><html><body>VOID_TEST_LANDING</body></html>\n'
SHELL = b'<!doctype html><html><body>VOID_TEST_SHELL</body></html>\n'
MISSING = b'Not found\n'
FILES = {
    'index.html': LANDING,
    'app-shell.html': SHELL,
    'main-TEST1234.js': b'console.log("VOID_TEST_JS");\n',
    'styles-TEST1234.css': b'body { color: white; }\n',
    'assets/test.webp': b'VOID_TEST_WEBP\n',
    'assets/fonts/inter/test.woff2': b'VOID_TEST_FONT\n',
    'assets/fonts/inter/LICENSE': b'VOID_TEST_LICENSE\n',
    'i18n/es/public.json': b'{"test": true}\n',
    'legal/manifest.json': b'{"test": true}\n',
    'robots.txt': b'User-agent: *\nDisallow: /\n',
    'sitemap.xml': b'<?xml version="1.0"?><urlset/>\n',
    'favicon.ico': b'VOID_TEST_ICO\n',
    'gzip-probe.js': b'console.log("Void compression test");\n' * 256,
    'gzip-probe.css': b'.compression-test { color: white; }\n' * 256,
    'i18n/es/gzip-probe.json': b'{"payload":"' + b'a' * 8192 + b'"}\n',
    'assets/gzip-probe.webp': b'a' * 8192,
    'assets/fonts/inter/gzip-probe.woff2': b'a' * 8192,
}
STATIC = {
    'main-TEST1234.js': 'application/javascript',
    'styles-TEST1234.css': 'text/css',
    'assets/test.webp': 'image/webp',
    'assets/fonts/inter/test.woff2': 'font/woff2',
    'assets/fonts/inter/LICENSE': 'text/plain',
    'i18n/es/public.json': 'application/json',
    'legal/manifest.json': 'application/json',
    'robots.txt': 'text/plain',
    'sitemap.xml': 'application/xml',
    'favicon.ico': 'image/x-icon',
}
CASES = [
    *((path, 200, 'text/html', LANDING) for path in ('/', '/?utm_source=test', '/index.html')),
    *((path, 200, 'text/html', SHELL) for path in ('/terms', '/privacy', '/terms?version=1.0', '/privacy?version=1.0')),
    *((path, 404, 'text/html', SHELL) for path in ('/unknown-route', '/unknown/deep')),
    *((path, 404, 'text/plain', MISSING) for path in (
        '/app-shell.html', '/%61pp-shell.html', '/APP-SHELL.HTML',
        '/3rdpartylicenses.txt', '/stats.json', '/browser-stats.json',
        '/assets/missing.webp', '/assets/missing', '/i18n/es/missing.json',
        '/legal/missing.json', '/missing.js', '/missing.css',
        '/assets/%2e%2e/favicon.ico', '/.env', '/.git/config',
    )),
    *(('/' + path, 200, mime, FILES[path]) for path, mime in STATIC.items()),
]
COMPRESS = {
    'gzip-probe.js': True,
    'gzip-probe.css': True,
    'i18n/es/gzip-probe.json': True,
    'assets/gzip-probe.webp': False,
    'assets/fonts/inter/gzip-probe.woff2': False,
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def request(path, method, encoding, token=None):
    headers = {'Accept-Encoding': encoding}
    if token is not None:
        headers['Authorization'] = f'Basic {token}'
    connection = HTTPSConnection(HOST, timeout=15)
    try:
        # http.client never follows redirects; credentials stay on this TLS origin.
        connection.request(method, path, headers=headers)
        response = connection.getresponse()
        return response.status, response.headers, response.read()
    finally:
        connection.close()


def security(headers):
    for name, value in HEADERS.items():
        require(headers.get_all(name) == [value], f'Invalid {name}: {headers.get_all(name)}')
    for name in ('Content-Security-Policy-Report-Only', 'Set-Cookie', 'Access-Control-Allow-Origin'):
        require(headers.get_all(name) is None, f'Unexpected {name}')


def denied(path, method, encoding):
    status, headers, body = request(path, method, encoding)
    require(status == 401, f'Unauthenticated HTTP {status}')
    security(headers)
    require('Basic' in headers.get('WWW-Authenticate', ''), 'Missing authentication challenge')
    require(b'VOID_TEST_' not in body, 'Fixture exposed without authentication')
    if method == 'HEAD':
        require(not body, 'HEAD returned content')


def route_test(path, status_expected, mime, expected, method, token):
    status, headers, body = request(path, method, 'identity', token)
    require(status == status_expected, f'HTTP {status}, expected {status_expected}')
    require(headers.get_content_type() == mime, f'Unexpected MIME {headers.get_content_type()}')
    security(headers)
    require(headers.get('Content-Encoding') is None, 'Unexpected encoding')
    require(body == (expected if method == 'GET' else b''), 'Unexpected body bytes')


def compression_test(path, compress, token):
    expected = FILES[path]
    for encoding in ('identity', 'gzip'):
        status, headers, data = request('/' + path, 'GET', encoding, token)
        require(status == 200, f'HTTP {status}')
        security(headers)
        if compress and encoding == 'gzip':
            require(headers.get('Content-Encoding') == 'gzip', 'Missing gzip')
            require('accept-encoding' in ','.join(headers.get_all('Vary', [])).lower(), 'Missing Vary')
            require(decompress(data) == expected, 'Compressed bytes differ')
            require(len(data) < len(expected), 'No compression saving')
            print(f'  {len(expected):,} -> {len(data):,} B')
        else:
            require(headers.get('Content-Encoding') is None, 'Unexpected compression')
            require(data == expected, 'Uncompressed bytes differ')
    denied('/' + path, 'GET', 'gzip')


def main():
    password = getpass('Preview password: ')
    token = b64encode(f'void-preview:{password}'.encode()).decode()
    del password
    passed = failed = 0

    def run(label, action, *args):
        nonlocal passed, failed
        try:
            action(*args)
            passed += 1
            print(f'OK: {label}')
        except Exception as error:
            failed += 1
            print(f'FAIL: {label}: {error}')

    for path, status, mime, expected in CASES:
        for method in ('GET', 'HEAD'):
            run(f'{method} {path}', route_test, path, status, mime, expected, method, token)

    for path, status, _, expected in CASES:
        if status != 200 and expected != SHELL:
            continue
        for method in ('GET', 'HEAD'):
            run(f'unauthenticated {method} {path}', denied, path, method, 'identity')

    for path, compress in COMPRESS.items():
        run(f'compression {path}', compression_test, path, compress, token)

    print(f'\nPassed: {passed}\nFailed: {failed}')
    print('Synthetic fixture only; publication NOT authorized.')
    return int(bool(failed))


if __name__ == '__main__':
    raise SystemExit(main())
