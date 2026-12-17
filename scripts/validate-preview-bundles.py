#!/usr/bin/env python3
"""Verify the source inputs of the Void Universe public preview bundles."""

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / 'dist' / 'void-preview'
BROWSER = BUILD / 'browser'
STATS = BUILD / 'browser-stats.json'

ALLOWED_INPUTS = {
    'angular:styles/global:styles',
    'src/main.ts',
    'src/styles.scss',
    'src/app/app.config.ts',
    'src/app/app.routes.ts',
    'src/app/app.scss',
    'src/app/app.ts',
    'src/app/features/public/home/home.scss',
    'src/app/features/public/home/home.ts',
    'src/app/features/public/home/sections/civilizations/home-civilizations.scss',
    'src/app/features/public/home/sections/civilizations/home-civilizations.ts',
    'src/app/features/public/home/sections/ecosystem/home-ecosystem.scss',
    'src/app/features/public/home/sections/ecosystem/home-ecosystem.ts',
    'src/app/features/public/home/sections/hero/home-hero.scss',
    'src/app/features/public/home/sections/hero/home-hero.ts',
    'src/app/features/public/home/sections/history/home-history.scss',
    'src/app/features/public/home/sections/history/home-history.ts',
    'src/app/features/public/home/sections/nul-threat/home-nul-threat.scss',
    'src/app/features/public/home/sections/nul-threat/home-nul-threat.ts',
    'src/app/features/public/home/sections/pillars/home-pillars.scss',
    'src/app/features/public/home/sections/pillars/home-pillars.ts',
    'src/app/features/public/home/sections/status/home-status.scss',
    'src/app/features/public/home/sections/status/home-status.ts',
    'src/app/features/public/layout/footer/public-footer.scss',
    'src/app/features/public/layout/footer/public-footer.ts',
    'src/app/features/public/layout/header/public-header.scss',
    'src/app/features/public/layout/header/public-header.ts',
    'src/app/features/public/layout/public-layout.scss',
    'src/app/features/public/layout/public-layout.ts',
    'src/app/features/public/legal/legal-document.service.ts',
    'src/app/features/public/legal/legal-document.validation.ts',
    'src/app/features/public/legal/legal-page.scss',
    'src/app/features/public/legal/legal-page.ts',
    'src/app/features/public/not-found/not-found.scss',
    'src/app/features/public/not-found/not-found.ts',
    'src/app/features/public/seo/public-seo.strategy.ts',
}

ALLOWED_PACKAGES = {
    '@angular/common',
    '@angular/compiler',
    '@angular/core',
    '@angular/forms',
    '@angular/platform-browser',
    '@angular/router',
    '@fontsource-variable/inter',
    '@fontsource-variable/orbitron',
    '@ngx-translate/core',
    '@ngx-translate/http-loader',
    'rxjs',
    'tslib',
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def normalize_path(path: str) -> str:
    return path.replace('\\', '/').removeprefix('./')


def package_name(path: str) -> str:
    parts = path.split('node_modules/')[-1].split('/')

    if parts[0].startswith('@'):
        require(len(parts) >= 2, f'Invalid package path: {path}')
        return '/'.join(parts[:2])

    return parts[0]


def validate_inputs(inputs: dict) -> None:
    application_inputs = set()
    packages = set()

    for raw_path in inputs:
        path = normalize_path(raw_path)

        if path.startswith('node_modules/'):
            packages.add(package_name(path))
        else:
            application_inputs.add(path)

    unexpected_inputs = application_inputs - ALLOWED_INPUTS
    missing_inputs = ALLOWED_INPUTS - application_inputs
    unexpected_packages = packages - ALLOWED_PACKAGES

    require(
        not unexpected_inputs,
        'Unexpected application inputs:\n'
        + '\n'.join(sorted(unexpected_inputs)),
    )

    require(
        not missing_inputs,
        'Missing expected application inputs:\n'
        + '\n'.join(sorted(missing_inputs)),
    )

    require(
        not unexpected_packages,
        'Unexpected bundled packages:\n'
        + '\n'.join(sorted(unexpected_packages)),
    )

    require(bool(packages), 'No bundled dependencies found.')

    print(
        f'OK: {len(application_inputs)} authorized source inputs.'
    )

    print(f'OK: {len(packages)} authorized bundled packages:')

    for package in sorted(packages):
        print(f'  - {package}')


def validate_outputs(outputs: dict) -> None:
    normalized = {
        normalize_path(path): metadata
        for path, metadata in outputs.items()
    }

    actual_javascript = {
        path.relative_to(BROWSER).as_posix()
        for path in BROWSER.rglob('*.js')
        if path.is_file()
    }

    expected_javascript = {
        path
        for path in normalized
        if path.endswith('.js')
    }

    require(
        bool(actual_javascript),
        'No JavaScript bundles found.',
    )

    require(
        actual_javascript == expected_javascript,
        'JavaScript bundles differ from build statistics.\n'
        f'Missing: {sorted(expected_javascript - actual_javascript)}\n'
        f'Unexpected: {sorted(actual_javascript - expected_javascript)}',
    )

    actual_stylesheets = {
        path.relative_to(BROWSER).as_posix()
        for path in BROWSER.rglob('*.css')
        if path.is_file()
    }

    require(
        bool(actual_stylesheets),
        'No physical stylesheets found.',
    )

    for relative in sorted(actual_javascript | actual_stylesheets):
        require(
            relative in normalized,
            f'Missing output statistics: {relative}',
        )

        expected_bytes = normalized[relative].get('bytes')
        actual_bytes = (BROWSER / relative).stat().st_size

        require(
            expected_bytes == actual_bytes,
            f'Bundle size mismatch: {relative}: '
            f'{actual_bytes} != {expected_bytes}',
        )

        print(f'  OK: {relative} ({actual_bytes:,} bytes)')

    print(
        f'OK: {len(actual_javascript)} JavaScript bundles and '
        f'{len(actual_stylesheets)} physical stylesheets.'
    )


def main() -> int:
    try:
        require(
            STATS.is_file(),
            'Missing build statistics. Run npm run build:preview.',
        )

        require(
            BROWSER.is_dir(),
            'Missing public browser artifact.',
        )

        require(
            not list(BROWSER.rglob('*stats*.json')),
            'Build statistics must not be included in the public artifact.',
        )

        stats = json.loads(STATS.read_text(encoding='utf-8'))

        require(
            isinstance(stats.get('inputs'), dict)
            and bool(stats['inputs']),
            'Invalid build statistics inputs.',
        )

        require(
            isinstance(stats.get('outputs'), dict)
            and bool(stats['outputs']),
            'Invalid build statistics outputs.',
        )

        validate_inputs(stats['inputs'])
        validate_outputs(stats['outputs'])

        print('\nPreview bundle validation passed.')

        return 0

    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())