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

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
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

    print('OK: route-specific hero preload and shared HTML shell')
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


def serve(build: Path, port: int) -> None:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            self.respond(True)

        def do_HEAD(self) -> None:
            self.respond(False)

        def respond(self, send_body: bool) -> None:
            status, mime, body = 404, 'text/plain; charset=utf-8', b'Not found\n'
            try:
                path = unquote(urlsplit(self.path).path, errors='strict')
                parts = path.strip('/').split('/')
                require(path.startswith('/') and '\\' not in path and '\x00' not in path
                        and ':' not in path and not any(part in ('.', '..') for part in parts),
                        'Invalid path')
                relative = path.lstrip('/')
                target = safe_file(build, relative)
                if path in PUBLIC_ROUTES:
                    filename = 'index.html' if path == '/' else 'app-shell.html'
                    target = safe_file(build, filename)
                    status = 200
                elif path == '/app-shell.html':
                    target = None
                elif target.is_file() and not path.endswith('/'):
                    status = 200
                elif not Path(relative).suffix and parts[0] not in RESOURCE_PREFIXES:
                    target = safe_file(build, 'app-shell.html')
                    status = 404
                else:
                    target = None
                if target is not None:
                    body = target.read_bytes()
                    mime = MIME_TYPES.get(target.suffix.lower(), mimetypes.guess_type(target.name)[0]
                                          or 'application/octet-stream')
            except (OSError, ValueError):
                status, mime, body = 404, 'text/plain; charset=utf-8', b'Not found\n'
            self.send_response(status)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Robots-Tag', 'noindex, nofollow')
            self.end_headers()
            if send_body:
                try:
                    self.wfile.write(body)
                except (BrokenPipeError, ConnectionResetError):
                    pass

    with ThreadingHTTPServer(('127.0.0.1', port), Handler) as server:
        print(f'Local artifact test server: http://127.0.0.1:{port}', flush=True)
        server.serve_forever()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--serve', action='store_true', help='Serve checked artifact locally; never build')
    parser.add_argument('--port', type=int, default=4300)
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        build = safe_file(root, BUILD)
        require(build.is_dir(), 'Missing preview artifact. Run npm run build:preview first.')
        validate(root, build)
        if args.serve:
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
