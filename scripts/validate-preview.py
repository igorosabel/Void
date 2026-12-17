#!/usr/bin/env python3
"""Build and validate the complete Void Universe public preview."""

import argparse
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from preview_package import (
    PACKAGE_DIR,
    assert_unchanged,
    check_output_available,
    create_package,
    snapshot,
    source_identity,
)


ROOT = Path(__file__).resolve().parent.parent


def run(
    title: str,
    command: list[str],
    environment: dict[str, str],
) -> None:
    print(f'\n========== {title} ==========', flush=True)
    print(subprocess.list2cmdline(command), flush=True)

    subprocess.run(
        command,
        cwd=ROOT,
        env=environment,
        check=True,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package', action='store_true', help='Create a validated preview candidate')
    parser.add_argument('--require-clean', action='store_true', help='Reject dirty source when packaging')
    args = parser.parse_args()
    if args.require_clean and not args.package:
        parser.error('--require-clean requires --package')

    if os.name == 'nt':
        npm_command = [
            os.environ.get('COMSPEC', 'cmd.exe'),
            '/d',
            '/c',
            'npm',
        ]
    else:
        npm = shutil.which('npm')

        if npm is None:
            print('ERROR: npm executable not found.', file=sys.stderr)
            return 1

        npm_command = [npm]

    environment = os.environ.copy()
    environment.pop('VOID_E2E_ARTIFACT', None)

    artifact_environment = environment.copy()
    artifact_environment['VOID_E2E_ARTIFACT'] = '1'

    browser = ROOT / 'dist/void-preview/browser'

    try:
        source = None
        original = None
        if args.package:
            check_output_available(PACKAGE_DIR)
            source = source_identity(ROOT, args.require_clean)

        run(
            'Build public preview',
            [*npm_command, 'run', 'build:preview'],
            environment,
        )

        if args.package:
            original = snapshot(browser)

        run(
            'Validate artifact inventory and resource integrity',
            [
                sys.executable,
                'scripts/validate-preview-artifact.py',
            ],
            environment,
        )

        run(
            'Validate preview bundle inputs',
            [
                sys.executable,
                'scripts/validate-preview-bundles.py',
            ],
            environment,
        )

        run(
            'Validate artifact and HTTP responses',
            [
                sys.executable,
                'scripts/validate-preview-seo.py',
                '--check-http',
            ],
            environment,
        )

        run(
            'Run E2E tests against compiled artifact',
            [*npm_command, 'run', 'test:e2e'],
            artifact_environment,
        )

        if args.package:
            assert source is not None and original is not None
            assert_unchanged(browser, original)
            if source_identity(ROOT, args.require_clean) != source:
                raise ValueError('Source identity changed during validation')
            create_package(PACKAGE_DIR, original, source)

    except subprocess.CalledProcessError as error:
        print(
            f'\nERROR: validation failed with exit code '
            f'{error.returncode}.',
            file=sys.stderr,
        )
        return 1

    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, RuntimeError) as error:
        print(f'\nERROR: {error}', file=sys.stderr)
        return 1

    except KeyboardInterrupt:
        print('\nValidation interrupted.', file=sys.stderr)
        return 130

    print('\n========== PREVIEW VALIDATION PASSED ==========')

    return 0


if __name__ == '__main__':
    sys.exit(main())
