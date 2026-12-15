#!/usr/bin/env python3
"""Generate and verify Void Universe's public landing assets (Python 3.10+)."""

import argparse
import hashlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path

try:
    import PIL
    from PIL import Image, ImageCms, ImageOps, features
except ImportError:
    sys.exit('Install Pillow with: python -m pip install -r scripts/requirements-assets.txt')

PILLOW_VERSION = '12.3.0'
RACES = ('humans', 'nexari', 'varkhan', 'aqualis', 'elyth', 'kryon', '_nul')
ASSETS = 'public/assets/landing'
MANIFEST = 'scripts/landing-assets-manifest.json'
ICO_SIZES = (16, 32, 48)
PHOTO_QUALITY = 85


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_path(root: Path, relative: str) -> Path:
    path = root / relative
    # Do not follow symlinks, including symlinked parent directories.
    for component in (path, *path.parents):
        if component == root:
            break
        if component.is_symlink():
            raise ValueError(f'Symlink not allowed: {component}')
    if not path.resolve().is_relative_to(root):
        raise ValueError(f'Path outside repository: {path}')
    return path


def read_image(root: Path, relative: str) -> tuple[Image.Image, dict]:
    data = safe_path(root, relative).read_bytes()
    with Image.open(io.BytesIO(data)) as original:
        expected = 'PNG' if relative.endswith('.png') else 'WEBP'
        if original.format != expected or getattr(original, 'n_frames', 1) != 1:
            raise ValueError(f'Unexpected image format or animation: {relative}')
        original.load()
        corrected = ImageOps.exif_transpose(original)
        has_alpha = 'A' in corrected.getbands() or 'transparency' in corrected.info
        image = corrected.convert('RGBA' if has_alpha else 'RGB')
        profile = corrected.info.get('icc_profile')
        if profile:
            alpha = image.getchannel('A') if has_alpha else None
            rgb = ImageCms.profileToProfile(
                image.convert('RGB'), io.BytesIO(profile),
                ImageCms.createProfile('sRGB'), outputMode='RGB',
            )
            if alpha is not None:
                rgb.putalpha(alpha)
            image = rgb
        image.info.clear()  # Strip nonessential metadata; pixels are sRGB.
        info = {
            'path': relative, 'sha256': sha256(data), 'bytes': len(data),
            'width': original.width, 'height': original.height,
            'oriented_width': image.width, 'oriented_height': image.height,
            'alpha': has_alpha,
        }
        return image, info


def resized(image: Image.Image, limit: int, by_width: bool) -> Image.Image:
    scale = min(1.0, limit / (image.width if by_width else max(image.size)))
    size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
    return image.resize(size, Image.Resampling.LANCZOS) if size != image.size else image.copy()


def webp(image: Image.Image, lossless: bool) -> bytes:
    stream = io.BytesIO()
    image.save(stream, format='WEBP', lossless=lossless,
               quality=100 if lossless else PHOTO_QUALITY,
               method=6, exact=True, alpha_quality=100)
    data = stream.getvalue()
    with Image.open(io.BytesIO(data)) as decoded:
        decoded.load()
        if decoded.format != 'WEBP' or decoded.size != image.size:
            raise ValueError('WebP format or dimensions changed unexpectedly')
        if lossless and decoded.convert(image.mode).tobytes() != image.tobytes():
            raise ValueError('Lossless WebP pixel verification failed')
        if 'A' in image.getbands() and decoded.convert('RGBA').getchannel('A').tobytes() != image.getchannel('A').tobytes():
            raise ValueError('WebP alpha channel verification failed')
    return data


def favicon(image: Image.Image) -> bytes:
    # Fit the complete design inside each square; never stretch or crop it.
    frames = []
    for size in ICO_SIZES:
        small = resized(image.convert('RGBA'), size, False)
        canvas = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        canvas.paste(small, ((size - small.width) // 2, (size - small.height) // 2))
        frames.append(canvas)
    stream = io.BytesIO()
    frames[-1].save(stream, format='ICO', sizes=[(s, s) for s in ICO_SIZES], append_images=frames[:-1])
    data = stream.getvalue()
    with Image.open(io.BytesIO(data)) as decoded:
        if decoded.format != 'ICO' or decoded.ico.sizes() != {(s, s) for s in ICO_SIZES}:
            raise ValueError('ICO frame sizes do not match specification')
        for frame in frames:
            actual = decoded.ico.getimage(frame.size).convert('RGBA')
            if actual.tobytes() != frame.tobytes():
                raise ValueError(f'ICO frame verification failed: {frame.size}')
    return data


def generate(root: Path) -> tuple[dict[str, bytes], dict]:
    files: dict[str, bytes] = {}
    entries: list[dict] = []
    specs = [
        ('docs/branding/logo.png', 'branding/logo', (320, 640, 1280), True, True),
        ('docs/branding/symbol.png', 'branding/symbol', (128, 256), False, True),
    ]
    for race in RACES:
        public_race = 'nul' if race == '_nul' else race
        source = f'docs/races/{race}/images'
        target = f'civilizations/{public_race}'
        specs.extend([
            (f'{source}/civilization.webp', f'{target}/civilization', (480, 960, 1440), True, False),
            (f'{source}/emblem.webp', f'{target}/emblem', (96, 192), False, True),
        ])
    for source, target, limits, by_width, lossless in specs:
        image, info = read_image(root, source)
        outputs = []
        for limit in limits:
            variant = resized(image, limit, by_width)
            dimension = variant.width if by_width else max(variant.size)
            path = f'{ASSETS}/{target}-{dimension}.webp'
            if path in files:
                continue  # Smaller originals may collapse multiple requested sizes.
            data = webp(variant, lossless)
            files[path] = data
            outputs.append({'path': path, 'width': variant.width, 'height': variant.height,
                            'bytes': len(data), 'sha256': sha256(data), 'lossless': lossless})
        entries.append({'source': info, 'requested_sizes': list(limits),
                        'size_basis': 'width' if by_width else 'longest-edge', 'outputs': outputs})
        print(f'{source}: {info["width"]}x{info["height"]}, {info["bytes"]:,} B -> '
              f'{len(outputs)} WebP, {sum(x["bytes"] for x in outputs):,} B')
    image, info = read_image(root, 'docs/branding/favicon.png')
    data = favicon(image)
    files['public/favicon.ico'] = data
    entries.append({'source': info, 'requested_sizes': list(ICO_SIZES), 'size_basis': 'square',
                    'outputs': [{'path': 'public/favicon.ico', 'frames': list(ICO_SIZES),
                                 'bytes': len(data), 'sha256': sha256(data)}]})
    print(f'{info["path"]}: {info["width"]}x{info["height"]}, {info["bytes"]:,} B -> ICO, {len(data):,} B')
    manifest = {
        'schema_version': 1,
        'toolchain': {'pillow': PIL.__version__, 'libwebp': features.version('webp'),
                      'zlib': features.version('zlib'), 'littlecms2': features.version('littlecms2')},
        'settings': {'resampling': 'LANCZOS', 'upscale': False, 'crop': False,
                     'photo_quality': PHOTO_QUALITY, 'webp_method': 6,
                     'color_space': 'sRGB', 'metadata': 'stripped'},
        'sources': entries,
        'totals': {'source_count': len(entries), 'output_count': len(files),
                   'source_bytes': sum(x['source']['bytes'] for x in entries),
                   'output_bytes': sum(len(x) for x in files.values())},
    }
    return files, manifest


def atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(data)
        os.chmod(temporary, 0o644)
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent.parent,
                        help='Void repository root (default: parent of scripts/)')
    parser.add_argument('--check', action='store_true', help='Regenerate in memory and compare; never write')
    args = parser.parse_args()
    root = args.root.resolve()
    if PIL.__version__ != PILLOW_VERSION:
        parser.error(f'Expected Pillow {PILLOW_VERSION}, installed {PIL.__version__}')
    if not all(features.check(x) for x in ('webp', 'littlecms2', 'zlib')):
        parser.error('Pillow must support WebP, LittleCMS and zlib')
    if not (root / 'angular.json').is_file() or not (root / 'docs/catalogs/visual-design.json').is_file():
        parser.error(f'Not a Void repository: {root}')
    try:
        files, manifest = generate(root)
        files[MANIFEST] = (json.dumps(manifest, indent=2, ensure_ascii=False) + '\n').encode('utf-8')
        # Validate all destinations before writing. Never delete unrelated files.
        destinations = {relative: safe_path(root, relative) for relative in files}
        asset_dir = safe_path(root, ASSETS)
        if asset_dir.exists():
            extras = [p.relative_to(root).as_posix() for p in asset_dir.rglob('*')
                      if (p.is_file() or p.is_symlink()) and p.relative_to(root).as_posix() not in files]
            if extras:
                raise ValueError('Unexpected files in generated asset directory; review manually: ' + ', '.join(extras))
        changed = []
        for relative, path in destinations.items():
            if path.exists() and not path.is_file():
                raise ValueError(f'Destination is not a regular file: {relative}')
            existing = path.read_bytes() if path.exists() else None
            # Git may normalize the manifest's line endings on Windows.
            if relative == MANIFEST and existing is not None:
                existing = existing.replace(b'\r\n', b'\n')
            if existing != files[relative]:
                changed.append(relative)
        totals = manifest['totals']
        print(f'\n{totals["source_count"]} originals: {totals["source_bytes"]:,} B; '
              f'{totals["output_count"]} derivatives: {totals["output_bytes"]:,} B')
        print(f'Toolchain: {manifest["toolchain"]}')
        if args.check:
            if changed:
                print('CHECK FAILED: missing or different files:\n  ' + '\n  '.join(changed), file=sys.stderr)
                return 1
            print('CHECK OK: all derivatives and manifest match. No files written.')
            return 0
        for relative in changed:
            atomic_write(destinations[relative], files[relative])
        print(f'Updated {len(changed)} files (including manifest); originals untouched.')
        return 0
    except (OSError, ValueError, Image.DecompressionBombError, ImageCms.PyCMSError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
