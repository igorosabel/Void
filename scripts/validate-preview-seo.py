#!/usr/bin/env python3
"""Check the built Void landing SEO and optionally serve it on loopback for E2E."""

import argparse
import hashlib
import json
import mimetypes
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit
from email.parser import BytesHeaderParser
from socket import create_connection
from threading import Thread

ORIGIN = 'https://void.osumi.es'
IMAGE = 'assets/social/void-universe-1200x630.jpg'
NAMESPACE = 'http://www.sitemaps.org/schemas/sitemap/0.9'
BUILD = 'dist/void-preview/browser'
PUBLIC_ROUTES = {'/', '/terms', '/privacy'}
RESOURCE_PREFIXES = {'assets', 'i18n', 'legal'}
MIME_TYPES = {
    '.html': 'text/html; charset=utf-8', '.txt': 'text/plain; charset=utf-8',
    '.xml': 'application/xml; charset=utf-8', '.json': 'application/json; charset=utf-8',
    '.js': 'application/javascript', '.mjs': 'application/javascript',
    '.css': 'text/css; charset=utf-8', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
    '.webp': 'image/webp', '.png': 'image/png', '.ico': 'image/x-icon',
    '.woff2': 'font/woff2', '.svg': 'image/svg+xml',
}
CSP = (
    "default-src 'none'; "
    "script-src 'self'; "
    "script-src-attr 'none'; "
    "style-src 'self' 'unsafe-inline'; "
    "img-src 'self'; "
    "font-src 'self'; "
    "connect-src 'self'; "
    "worker-src 'none'; "
    "manifest-src 'none'; "
    "object-src 'none'; "
    "frame-src 'none'; "
    "frame-ancestors 'none'; "
    "base-uri 'self'; "
    "form-action 'none'; "
    "media-src 'none';"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def safe_file(root: Path, relative: str) -> Path:
    path = root / relative
    require(path.resolve().is_relative_to(root), f'Path outside root: {relative}')
    for component in (path, *path.parents):
        if component == root:
            break
        require(not component.is_symlink(), f'Symlink not allowed: {relative}')
    return path


class HeadParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.language: list[str | None] = []
        self.titles: list[str] = []
        self.meta: dict[tuple[str, str], list[str | None]] = {}
        self.canonicals: list[str | None] = []
        self.in_head = False
        self.in_title = False
        self.image_preloads: list[
            tuple[str, dict[str, str | None]]
        ] = []
        self.font_preloads: list[dict[str, str | None]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        require(
            not any(name.startswith('on') for name, _ in attrs),
            f'Unexpected inline event handler in {tag}',
        )

        if tag == 'script':
            require(
                bool(attributes.get('src')),
                'Unexpected inline script in preview HTML',
            )
        if tag == 'html':
            self.language.append(attributes.get('lang'))
        elif tag == 'head':
            self.in_head = True
        elif self.in_head and tag == 'title':
            self.titles.append('')
            self.in_title = True
        elif self.in_head and tag == 'meta':
            for key in ('name', 'property'):
                value = attributes.get(key)
                if value is not None:
                    self.meta.setdefault((key, value.lower()), []).append(attributes.get('content'))
        elif self.in_head and tag == 'link':
            relations = (attributes.get('rel') or '').lower().split()

            if 'canonical' in relations:
                self.canonicals.append(attributes.get('href'))

            if 'preload' in relations and attributes.get('as') == 'font':
                self.font_preloads.append(attributes)

            if 'preload' in relations and attributes.get('as') == 'image':
                self.image_preloads.append(
                    (self.get_starttag_text() or '', attributes)
                )

    def handle_endtag(self, tag: str) -> None:
        if tag == 'head':
            self.in_head = False
        elif tag == 'title':
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title and self.titles:
            self.titles[-1] += data


def validate(root: Path, build: Path) -> None:
    def read(relative: str) -> bytes:
        return safe_file(build, relative).read_bytes()

    def same_as_public(relative: str) -> bytes:
        data = read(relative)
        require(data == safe_file(root, 'public/' + relative).read_bytes(),
                f'Artifact differs from public/{relative}')
        return data

    translations = json.loads(same_as_public('i18n/es/public.json'))['public']['seo']
    home = translations['home']
    title, description = home['title'], home['description']
    alt = translations['social']['imageAlt']
    require(all(isinstance(value, str) and value.strip() for value in (title, description, alt)),
            'Missing Spanish SEO strings')
    require(title == 'Void Universe', 'Unexpected landing title')

    landing_html = read('index.html').decode('utf-8')
    shell_html = read('app-shell.html').decode('utf-8')

    parser = HeadParser()
    parser.feed(landing_html)
    parser.close()

    require(
        len(parser.image_preloads) == 1,
        'Expected exactly one landing image preload',
    )

    preload_tag, preload = parser.image_preloads[0]

    require(
        preload.get('imagesrcset') ==
        '/assets/landing/branding/logo-320.webp 320w, '
        '/assets/landing/branding/logo-640.webp 640w, '
        '/assets/landing/branding/logo-1280.webp 1280w',
        'Unexpected hero preload sources',
    )

    require(
        preload.get('imagesizes') ==
        '(max-width: 43rem) calc(100vw - 3rem), 40rem',
        'Unexpected hero preload sizes',
    )

    require(
        preload.get('type') == 'image/webp'
        and preload.get('fetchpriority') == 'high',
        'Unexpected hero preload configuration',
    )

    require(
        landing_html.replace('\n' + preload_tag, '', 1) == shell_html,
        'Landing HTML and shared shell differ beyond hero preload',
    )

    expected_fonts = {
        '/assets/fonts/inter/inter-latin-wght-normal.woff2',
        '/assets/fonts/orbitron/orbitron-latin-wght-normal.woff2',
    }

    shell_parser = HeadParser()
    shell_parser.feed(shell_html)
    shell_parser.close()

    for label, document in (
        ('landing', parser),
        ('shell', shell_parser),
    ):
        require(
            len(document.font_preloads) == len(expected_fonts)
            and {
                font.get('href')
                for font in document.font_preloads
            } == expected_fonts,
            f'Unexpected font preloads in {label}',
        )

        for font in document.font_preloads:
            require(
                font.get('type') == 'font/woff2'
                and font.get('crossorigin') == 'anonymous',
                f'Invalid font preload in {label}',
            )

    require(
        not shell_parser.image_preloads,
        'Unexpected image preload in shared shell',
    )

    print('OK: route-specific hero preload and shared font preloads')
    require(parser.language == ['es'], 'Expected a single html element with lang=es')
    require([value.strip() for value in parser.titles] == [title], 'Initial title mismatch')
    require(not parser.canonicals, 'Unexpected initial canonical')
    require(('name', 'robots') not in parser.meta, 'Unexpected initial robots directive')
    og = {
        'type': 'website', 'site_name': 'Void Universe', 'locale': 'es_ES',
        'title': title, 'description': description, 'url': ORIGIN + '/',
        'image': ORIGIN + '/' + IMAGE, 'image:type': 'image/jpeg',
        'image:width': '1200', 'image:height': '630', 'image:alt': alt,
    }
    twitter = {
        'card': 'summary_large_image', 'title': title, 'description': description,
        'image': ORIGIN + '/' + IMAGE, 'image:alt': alt,
    }
    expected = {('name', 'description'): description}
    expected.update({('property', 'og:' + key): value for key, value in og.items()})
    expected.update({('name', 'twitter:' + key): value for key, value in twitter.items()})
    for key, value in expected.items():
        require(parser.meta.get(key) == [value], f'Missing, duplicate or incorrect metadata: {key[1]}')
    print('OK: initial HTML, Spanish translations and 16 social tags')

    robots = same_as_public('robots.txt').decode('utf-8').replace('\r\n', '\n').strip()
    require(robots == f'User-agent: *\nAllow: /\n\nSitemap: {ORIGIN}/sitemap.xml', 'Unexpected robots policy')
    sitemap = ET.fromstring(same_as_public('sitemap.xml'))
    tag = lambda name: f'{{{NAMESPACE}}}{name}'
    require(sitemap.tag == tag('urlset') and len(sitemap) == 1, 'Expected one sitemap URL')
    url = sitemap[0]
    require(url.tag == tag('url') and len(url) == 1 and url[0].tag == tag('loc')
            and url[0].text == ORIGIN + '/', 'Unexpected sitemap entry')
    print('OK: robots.txt and sitemap.xml match public sources and policy')

    data = same_as_public(IMAGE)
    manifest = json.loads(safe_file(root, 'scripts/social-image-manifest.json').read_text(encoding='utf-8'))['output']
    digest = hashlib.sha256(data).hexdigest()
    require(data.startswith(b'\xff\xd8\xff') and data.endswith(b'\xff\xd9'), 'Invalid JPEG markers')
    require(0 < len(data) <= 500 * 1024, 'Social image exceeds size budget')
    require(manifest == {
        'path': 'public/' + IMAGE, 'format': 'JPEG', 'width': 1200, 'height': 630,
        'bytes': len(data), 'sha256': digest,
    }, 'Social image does not match its manifest')
    print(f'OK: social JPEG {len(data):,} B, SHA-256 {digest}')
    print('SEO artifact checks passed. No files written.')


def create_server(
    build: Path,
    port: int,
    quiet: bool = False,
) -> ThreadingHTTPServer:
    file_names = {
        path.relative_to(build).as_posix()
        for path in build.rglob('*')
        if path.is_file()
    }

    class Handler(BaseHTTPRequestHandler):
        def log_message(
            self,
            format: str,
            *args: object,
        ) -> None:
            if not quiet:
                super().log_message(format, *args)

        def do_GET(self) -> None:
            self.respond(True)

        def do_HEAD(self) -> None:
            self.respond(False)

        def respond(self, send_body: bool) -> None:
            status = 404
            mime = 'text/plain; charset=utf-8'
            body = b'Not found\n'

            try:
                path = unquote(
                    urlsplit(self.path).path,
                    errors='strict',
                )

                parts = path.strip('/').split('/')

                require(
                    path.startswith('/')
                    and '\\' not in path
                    and '\x00' not in path
                    and ':' not in path
                    and not any(
                        part in ('.', '..')
                        for part in parts
                    ),
                    'Invalid path',
                )

                relative = path.lstrip('/')
                target = safe_file(build, relative)

                if path in PUBLIC_ROUTES:
                    filename = (
                        'index.html'
                        if path == '/'
                        else 'app-shell.html'
                    )

                    target = safe_file(build, filename)
                    status = 200

                elif relative == 'app-shell.html':
                    target = None

                elif relative in file_names and not path.endswith('/'):
                    status = 200

                elif (
                    not Path(relative).suffix
                    and parts[0] not in RESOURCE_PREFIXES
                ):
                    target = safe_file(build, 'app-shell.html')
                    status = 404

                else:
                    target = None

                if target is not None:
                    body = target.read_bytes()

                    if target.name == 'LICENSE':
                        mime = 'text/plain; charset=utf-8'
                    else:
                        mime = MIME_TYPES.get(
                            target.suffix.lower(),
                            mimetypes.guess_type(target.name)[0]
                            or 'application/octet-stream',
                        )

            except (OSError, ValueError):
                status = 404
                mime = 'text/plain; charset=utf-8'
                body = b'Not found\n'

            self.send_response(status)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Robots-Tag', 'noindex, nofollow')
            self.send_header('Content-Security-Policy', CSP)
            self.end_headers()

            if send_body:
                try:
                    self.wfile.write(body)
                except (BrokenPipeError, ConnectionResetError):
                    pass

    return ThreadingHTTPServer(
        ('127.0.0.1', port),
        Handler,
    )


def serve(build: Path, port: int) -> None:
    with create_server(build, port) as server:
        print(
            f'Local artifact test server: http://127.0.0.1:{port}',
            flush=True,
        )
        server.serve_forever()

def check_http(build: Path) -> None:
    landing = (build / 'index.html').read_bytes()
    shell = (build / 'app-shell.html').read_bytes()

    not_found = b'Not found\n'
    html_type = 'text/html; charset=utf-8'
    text_type = 'text/plain; charset=utf-8'

    with create_server(build, 0, quiet=True) as server:
        port = server.server_address[1]

        thread = Thread(
            target=server.serve_forever,
            kwargs={'poll_interval': 0.05},
            daemon=True,
        )

        thread.start()

        def expect(
            path: str,
            status: int,
            mime: str,
            body: bytes,
        ) -> None:
            for method in ('GET', 'HEAD'):
                label = f'{method} {path}'

                with create_connection(
                    ('127.0.0.1', port),
                    timeout=5,
                ) as connection:
                    connection.sendall(
                        (
                            f'{method} {path} HTTP/1.1\r\n'
                            f'Host: 127.0.0.1:{port}\r\n'
                            'Connection: close\r\n\r\n'
                        ).encode('ascii')
                    )

                    with connection.makefile('rb') as stream:
                        raw = stream.read()

                head, separator, data = raw.partition(
                    b'\r\n\r\n'
                )

                require(
                    bool(separator),
                    f'{label}: malformed HTTP response',
                )

                status_line, _, header_data = head.partition(
                    b'\r\n'
                )

                status_parts = status_line.split(b' ', 2)

                require(
                    len(status_parts) >= 2
                    and status_parts[1] == str(status).encode('ascii'),
                    f'{label}: expected HTTP {status}, '
                    f'got {status_line!r}',
                )

                headers = BytesHeaderParser().parsebytes(
                    header_data + b'\r\n\r\n'
                )

                expected_headers = {
                    'Content-Type': mime,
                    'Content-Length': str(len(body)),
                    'Cache-Control': 'no-store',
                    'X-Robots-Tag': 'noindex, nofollow',
                    'Content-Security-Policy': CSP,
                }

                for header, value in expected_headers.items():
                    require(
                        headers.get_all(header) == [value],
                        f'{label}: incorrect {header}',
                    )

                require(
                    data == (
                        body if method == 'GET' else b''
                    ),
                    f'{label}: incorrect response body',
                )

        try:
            for path in (
                '/',
                '/?utm_source=test',
                '/index.html',
            ):
                expect(path, 200, html_type, landing)

            for path in (
                '/terms',
                '/privacy',
                '/terms?version=1.0',
                '/privacy?version=1.0',
            ):
                expect(path, 200, html_type, shell)

            for path in (
                '/unknown-route',
                '/unknown/deep',
            ):
                expect(path, 404, html_type, shell)

            for path in (
                '/app-shell.html',
                '/%61pp-shell.html',
                '/APP-SHELL.HTML',
                '/3rdpartylicenses.txt',
                '/stats.json',
                '/browser-stats.json',
                '/assets/missing.webp',
                '/assets/missing',
                '/i18n/es/missing.json',
                '/legal/missing.json',
                '/missing.js',
                '/missing.css',
                '/assets/%2e%2e/favicon.ico',
            ):
                expect(path, 404, text_type, not_found)

            print(
                'OK: HTTP routes, query parameters, '
                'shell and missing resources'
            )

            resources = [
                path
                for path in sorted(build.rglob('*'))
                if path.is_file()
                and path.relative_to(build).as_posix()
                not in ('index.html', 'app-shell.html')
            ]

            for path in resources:
                relative = path.relative_to(build).as_posix()

                mime = (
                    text_type
                    if path.name == 'LICENSE'
                    else MIME_TYPES.get(path.suffix.lower())
                )

                require(
                    mime is not None,
                    f'Unexpected resource type: {relative}',
                )

                expect(
                    '/' + relative,
                    200,
                    mime,
                    path.read_bytes(),
                )

            print(
                f'OK: {len(resources)} static resources, '
                'exact bytes and MIME types'
            )

            print(
                'OK: GET and HEAD, content length '
                'and preview response headers'
            )

            print(
                'HTTP artifact checks passed. No files written.'
            )

        finally:
            server.shutdown()
            thread.join()

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent.parent)
    mode = parser.add_mutually_exclusive_group()

    mode.add_argument(
        '--serve',
        action='store_true',
        help='Serve checked artifact locally; never build',
    )

    mode.add_argument(
        '--check-http',
        action='store_true',
        help='Verify local HTTP responses',
    )
    parser.add_argument('--port', type=int, default=4300)
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        build = safe_file(root, BUILD)
        require(build.is_dir(), 'Missing preview artifact. Run npm run build:preview first.')
        validate(root, build)
        if args.check_http:
            check_http(build)
        elif args.serve:
            require(1 <= args.port <= 65535, 'Invalid port')
            serve(build, args.port)
        return 0
    except KeyboardInterrupt:
        return 0
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
