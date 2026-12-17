#!/usr/bin/env python3
"""Build and validate the complete Void Universe public preview."""

import os
import shutil
import subprocess
import sys
from pathlib import Path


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

    try:
        run(
            'Build public preview',
            [*npm_command, 'run', 'build:preview'],
            environment,
        )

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

    except subprocess.CalledProcessError as error:
        print(
            f'\nERROR: validation failed with exit code '
            f'{error.returncode}.',
            file=sys.stderr,
        )
        return 1

    except OSError as error:
        print(f'\nERROR: {error}', file=sys.stderr)
        return 1

    except KeyboardInterrupt:
        print('\nValidation interrupted.', file=sys.stderr)
        return 130

    print('\n========== PREVIEW VALIDATION PASSED ==========')

    return 0


if __name__ == '__main__':
    sys.exit(main())