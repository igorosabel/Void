#!/usr/bin/env python3
"""Frame an exact verified real candidate, optionally probe and submit it once."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

import preview_sender as sender

PROBE_ACK = b'VOID PREVIEW DEPLOY PROBE OK'
PROBE_TIMEOUT = 30


def probe(key: Path, known_hosts: Path) -> None:
    """Check the restricted SSH identity using the same pinned SSH policy as upload."""
    arguments = sender.ssh_args(key, known_hosts)
    arguments[-1] = 'probe'
    try:
        result = subprocess.run(arguments, input=b'', capture_output=True,
                                timeout=PROBE_TIMEOUT, check=False)
    except subprocess.TimeoutExpired:
        raise sender.SendError('SSH probe timed out; no upload attempted') from None
    if result.returncode != 0 or result.stdout.strip() != PROBE_ACK:
        raise sender.SendError('SSH probe rejected; no upload attempted')


def execute(directory: Path, commit: str, manifest_sha: str, archive_sha: str,
            key: Path, known_hosts: Path, send: bool, probe_only: bool = False) -> None:
    """Bind the exact framed bytes to independent expected hashes before any SSH."""
    if send and probe_only:
        raise sender.SendError('Probe-only and send are mutually exclusive')
    if not re.fullmatch(r'[0-9a-f]{40}', commit) or commit == sender.SYNTHETIC_COMMIT:
        raise sender.SendError('Expected a real candidate commit')
    if not all(re.fullmatch(r'[0-9a-f]{64}', value) for value in (manifest_sha, archive_sha)):
        raise sender.SendError('Invalid expected SHA-256')
    with tempfile.TemporaryFile(mode='w+b') as frame:
        header = sender.prepare_frame(directory, commit, frame)
        if header.manifest_sha256.hex() != manifest_sha:
            raise sender.SendError('Framed manifest SHA-256 mismatch')
        if header.archive_sha256.hex() != archive_sha:
            raise sender.SendError('Framed archive SHA-256 mismatch')
        frame.flush()
        print('EXACT FRAME VERIFIED: Manifest and archive match selection.', flush=True)
        if not send and not probe_only:
            print('CHECK OK: No network transfer requested.')
            return
        probe(key, known_hosts)
        print('SSH PROBE OK: Restricted identity authenticated.', flush=True)
        if probe_only:
            print('PROBE ONLY OK: No upload performed. Publication NOT authorized.')
            return
        sender.send_frame(frame, key, known_hosts)
        print('UPLOAD OK: Receipt confirmed; not validated or deployed.', flush=True)
        print('Publication NOT authorized.')


def main() -> int:
    """Require independent expected hashes and explicit authorization to transmit."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--expected-commit', required=True)
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--archive-sha256', required=True)
    parser.add_argument('--key', required=True, type=Path)
    parser.add_argument('--known-hosts', required=True, type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--send', action='store_true')
    mode.add_argument('--probe', action='store_true')
    args = parser.parse_args()
    try:
        execute(args.directory, args.expected_commit, args.manifest_sha256,
                args.archive_sha256, args.key, args.known_hosts, args.send, args.probe)
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, RuntimeError) as error:
        print(f'RUNNER TRANSFER FAILED: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
