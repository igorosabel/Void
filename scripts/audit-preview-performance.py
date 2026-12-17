#!/usr/bin/env python3
"""Audit the compiled Void preview with Lighthouse."""

import json
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent.parent
LIGHTHOUSE_VERSION = '13.8.0'
PORT = 4300
URL = f'http://127.0.0.1:{PORT}/'
RUNS = 3

METRICS = {
    'FCP': 'first-contentful-paint',
    'LCP': 'largest-contentful-paint',
    'TBT': 'total-blocking-time',
    'CLS': 'cumulative-layout-shift',
    'Speed Index': 'speed-index',
    'Total bytes': 'total-byte-weight',
}

PROFILES = {
    'mobile': [],
    'desktop': ['--preset=desktop'],
}

TARGETS = {
    'mobile': 90,
    'desktop': 95,
}


def lighthouse_command() -> list[str]:
    node = shutil.which('node')

    if node is None:
        raise RuntimeError('Node.js was not found.')

    package_dir = ROOT / 'node_modules/lighthouse'
    package = json.loads(
        (package_dir / 'package.json').read_text(encoding='utf-8')
    )

    if package['version'] != LIGHTHOUSE_VERSION:
        raise RuntimeError(
            f'Expected Lighthouse {LIGHTHOUSE_VERSION}, '
            f'installed {package["version"]}'
        )

    binary = package['bin']

    if isinstance(binary, dict):
        binary = binary['lighthouse']

    cli = package_dir / binary

    if not cli.is_file():
        raise RuntimeError('Lighthouse CLI was not found.')

    return [node, str(cli)]


def wait_for_server(
    server: subprocess.Popen,
    log_path: Path,
) -> None:
    deadline = time.monotonic() + 30
    marker = f'Local artifact test server: {URL.rstrip("/")}'

    while time.monotonic() < deadline:
        if server.poll() is not None:
            raise RuntimeError(
                f'Preview server exited. See {log_path}'
            )

        if marker.encode('utf-8') in log_path.read_bytes():
            return

        time.sleep(0.1)

    raise RuntimeError(f'Preview server timeout. See {log_path}')


def stop_server(server: subprocess.Popen) -> None:
    if server.poll() is not None:
        return

    server.terminate()

    try:
        server.wait(timeout=5)
    except subprocess.TimeoutExpired:
        server.kill()
        server.wait()


def read_result(path: Path, profile: str) -> dict:
    report = json.loads(path.read_text(encoding='utf-8'))

    if report.get('runtimeError'):
        raise RuntimeError(str(report['runtimeError']))

    if report['lighthouseVersion'] != LIGHTHOUSE_VERSION:
        raise RuntimeError('Unexpected Lighthouse report version.')

    if report['configSettings']['formFactor'] != profile:
        raise RuntimeError('Unexpected Lighthouse profile.')

    if report['configSettings']['throttlingMethod'] != 'simulate':
        raise RuntimeError('Unexpected throttling method.')

    result = {
        'Performance': report['categories']['performance']['score'] * 100,
    }

    for name, audit in METRICS.items():
        result[name] = report['audits'][audit]['numericValue']

    result['warnings'] = report.get('runWarnings', [])

    return result


def main() -> None:
    command = lighthouse_command()

    timestamp = datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    directory = ROOT / 'tmp/lighthouse' / f'audit-{timestamp}'
    directory.mkdir(parents=True, exist_ok=False)

    log_path = directory / 'server.log'

    summary = {
        'lighthouseVersion': LIGHTHOUSE_VERSION,
        'url': URL,
        'profiles': {},
    }

    with log_path.open('wb') as log:
        server = subprocess.Popen(
            [
                sys.executable,
                str(ROOT / 'scripts/validate-preview-seo.py'),
                '--serve',
                '--port',
                str(PORT),
            ],
            cwd=ROOT,
            stdout=log,
            stderr=subprocess.STDOUT,
        )

        try:
            wait_for_server(server, log_path)

            for profile, arguments in PROFILES.items():
                results = []

                for index in range(1, RUNS + 1):
                    print(
                        f'\nAuditing {profile}: {index}/{RUNS}',
                        flush=True,
                    )

                    path = directory / f'{profile}-{index}.json'

                    subprocess.run(
                        [
                            *command,
                            URL,
                            *arguments,
                            '--only-categories=performance',
                            '--throttling-method=simulate',
                            '--chrome-flags=--headless',
                            '--output=json',
                            f'--output-path={path}',
                        ],
                        cwd=ROOT,
                        check=True,
                    )

                    results.append(read_result(path, profile))

                keys = ['Performance', *METRICS]

                medians = {
                    key: median(result[key] for result in results)
                    for key in keys
                }

                summary['profiles'][profile] = {
                    'runs': results,
                    'medians': medians,
                }

                print(f'\n========== {profile.upper()} ==========')

                for key, value in medians.items():
                    print(f'{key}: {value:.3f}')

                checks = {
                    'Performance': medians['Performance'] >= TARGETS[profile],
                    'LCP': medians['LCP'] <= 2500,
                    'TBT': medians['TBT'] <= 200,
                    'CLS': medians['CLS'] <= 0.1,
                }

                print('\nTargets:')

                for key, passed in checks.items():
                    status = 'OK' if passed else 'REVIEW'
                    print(f'{key}: {status}')

        finally:
            stop_server(server)

    summary_path = directory / 'summary.json'

    summary_path.write_text(
        json.dumps(summary, indent=2) + '\n',
        encoding='utf-8',
    )

    print(f'\nReports: {directory}')
    print(f'Summary: {summary_path}')


if __name__ == '__main__':
    main()