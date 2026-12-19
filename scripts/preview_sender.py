#!/usr/bin/env python3
"""Verify and send one restricted Void preview candidate over pinned SSH."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import BinaryIO

from preview_package import ARCHIVE, COMMIT, MANIFEST, create_package, verify_package
from preview_transport import FrameHeader, MAX_ARCHIVE, MAX_MANIFEST, write_frame

HOST = 'void.osumi.es'
TARGET = f'void-deploy@{HOST}'
ACKNOWLEDGEMENT = b'UPLOAD RECEIVED: pending administrative validation'
SYNTHETIC_COMMIT = '0' * 40
SSH_TIMEOUT = 150


class SendError(ValueError):
    """The candidate or the SSH receipt is not acceptable."""


def bounded_snapshot(path: Path, limit: int) -> bytes:
    """Read an ordinary file within its byte limit; reject redirected paths."""
    if not path.is_file() or path.is_symlink() or path.absolute() != path.resolve():
        raise SendError(f'Invalid candidate file: {path.name}')
    size = path.stat().st_size
    if not 0 < size <= limit:
        raise SendError(f'Invalid candidate size: {path.name}')
    with path.open('rb') as source:
        data = source.read(limit + 1)
    if len(data) != size:
        raise SendError(f'Candidate changed while reading: {path.name}')
    return data


def prepare_frame(directory: Path, expected_commit: str, destination: BinaryIO) -> FrameHeader:
    """Verify a private copy and frame the exact bytes that were verified."""
    if not COMMIT.fullmatch(expected_commit):
        raise SendError('Expected commit must be a full lowercase SHA')
    directory = directory.absolute()
    if not directory.is_dir() or directory.is_symlink() or directory.resolve() != directory:
        raise SendError('Invalid candidate directory')
    if {path.name for path in directory.iterdir()} != {MANIFEST, ARCHIVE}:
        raise SendError('Candidate must contain exactly manifest.json and preview.zip')

    manifest = bounded_snapshot(directory / MANIFEST, MAX_MANIFEST)
    archive = bounded_snapshot(directory / ARCHIVE, MAX_ARCHIVE)

    with tempfile.TemporaryDirectory(prefix='void-preview-verify-') as name:
        private = Path(name).resolve()
        (private / MANIFEST).write_bytes(manifest)
        (private / ARCHIVE).write_bytes(archive)
        verify_package(private, expected_commit=expected_commit, require_clean=True)

    return write_frame(destination, manifest, archive)


def synthetic_candidate(directory: Path) -> None:
    """Create a deterministic transport-only fixture, not a real Git commit."""
    create_package(directory, {
        'index.html': b'<!doctype html><html><body>VOID SYNTHETIC RECEIPT ONLY</body></html>\n',
        'assets/transport-test.txt': b'VOID A08D3 TRANSPORT TEST\n',
    }, {
        'commit': SYNTHETIC_COMMIT,
        'dirty': False,
        'version': '0.0.0-synthetic',
        'lockSha256': '0' * 64,
    })


def ssh_executable() -> Path:
    """Find the expected system OpenSSH client, not one from the repo."""
    if os.name == 'nt':
        system_root = os.environ.get('SystemRoot')
        if not system_root:
            raise SendError('Windows SystemRoot is unavailable')
        executable = Path(system_root) / 'System32/OpenSSH/ssh.exe'
    else:
        executable = Path('/usr/bin/ssh')
    if not executable.is_file():
        raise SendError('System OpenSSH client not found')
    return executable


def ssh_args(key: Path, known_hosts: Path) -> list[str]:
    """Build the fixed destination command with strict host and key checking."""
    key = key.absolute()
    known_hosts = known_hosts.absolute()
    for path in (key, known_hosts):
        if not path.is_file() or path.is_symlink() or path.resolve() != path:
            raise SendError(f'Invalid SSH credential path: {path.name}')

    # Accept only the explicit pinned hostname and ED25519 entry. SSH performs
    # the cryptographic host authentication, not a fresh keyscan.
    if not 0 < known_hosts.stat().st_size <= 4096:
        raise SendError('Invalid known_hosts size')
    lines = known_hosts.read_text(encoding='ascii').splitlines()
    if len(lines) != 1 or lines[0].split()[:2] != [HOST, 'ssh-ed25519'] or len(lines[0].split()) != 3:
        raise SendError('Expected one verified ED25519 known_hosts entry for void.osumi.es')
    if any(char in known_hosts.as_posix() for char in ('"', '\r', '\n')):
        raise SendError('Invalid known_hosts path')

    return [
        str(ssh_executable()), '-F', 'none', '-p', '22', '-i', str(key), '-T',
        '-o', 'BatchMode=yes',
        '-o', 'IdentitiesOnly=yes',
        '-o', 'IdentityAgent=none',
        '-o', 'StrictHostKeyChecking=yes',
        '-o', f'UserKnownHostsFile="{known_hosts.as_posix()}"',
        '-o', 'GlobalKnownHostsFile=none',
        '-o', 'HostKeyAlgorithms=ssh-ed25519',
        '-o', 'ClearAllForwardings=yes',
        '-o', 'PasswordAuthentication=no',
        '-o', 'KbdInteractiveAuthentication=no',
        '-o', 'PreferredAuthentications=publickey',
        '-o', 'ConnectTimeout=10',
        '-o', 'ServerAliveInterval=10',
        '-o', 'ServerAliveCountMax=2',
        TARGET, 'upload-v1',
    ]


def _safe_message(data: bytes) -> str:
    """Render a limited, printable diagnostic without terminal controls."""
    text = data[:1000].decode('utf-8', errors='replace')
    return ''.join(char if char.isprintable() or char in '\r\n' else '?' for char in text).strip()


def send_frame(frame: BinaryIO, key: Path, known_hosts: Path) -> None:
    """Send binary stdin once; require exit zero and the exact receipt."""
    args = ssh_args(key, known_hosts)
    frame.seek(0)
    try:
        result = subprocess.run(
            args, stdin=frame, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=SSH_TIMEOUT, check=False,
        )
    except subprocess.TimeoutExpired as error:
        raise SendError('SSH deadline exceeded; receipt unconfirmed, inspect server before retry') from error

    if result.returncode != 0:
        message = _safe_message(result.stderr)
        raise SendError(
            f'SSH exit {result.returncode}: {message or "no diagnostic"}; '
            'inspect server before retry'
        )
    if result.stdout.strip() != ACKNOWLEDGEMENT:
        raise SendError('Unexpected SSH acknowledgement; inspect server before retry')


def execute_candidate(
    directory: Path, commit: str, key: Path, known_hosts: Path, send: bool,
) -> None:
    """Prepare a bounded temporary frame and optionally send it."""
    with tempfile.TemporaryFile(mode='w+b') as frame:
        header = prepare_frame(directory, commit, frame)
        frame.flush()
        print(f'Commit: {commit}')
        print(f'Manifest SHA-256: {header.manifest_sha256.hex()}')
        print(f'Archive SHA-256:  {header.archive_sha256.hex()}')
        print(f'Manifest bytes: {header.manifest_size}')
        print(f'Archive bytes: {header.archive_size}')
        print(f'Frame bytes: {frame.tell()}')
        print('Candidate only; publication NOT authorized.', flush=True)
        if not send:
            print('CHECK OK: No network transfer requested.')
            return

        send_frame(frame, key, known_hosts)
        print(ACKNOWLEDGEMENT.decode('ascii'))
        print('UPLOAD OK: Receipt confirmed; not validated or deployed.')


def main() -> int:
    """Command-line interface. No transfer occurs without --send."""
    home = Path.home() / '.ssh/void-preview-deploy'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', nargs='?', type=Path)
    parser.add_argument('--expected-commit')
    parser.add_argument('--synthetic', action='store_true', help='Use a transport-only fixture')
    parser.add_argument('--send', action='store_true', help='Explicitly submit one candidate')
    parser.add_argument('--key', type=Path, default=home / 'void-preview-deploy')
    parser.add_argument('--known-hosts', type=Path, default=home / 'known_hosts')
    args = parser.parse_args()
    try:
        if args.synthetic:
            if args.directory is not None or args.expected_commit is not None:
                raise SendError('--synthetic does not accept a directory or commit')
            print('SYNTHETIC FIXTURE: NOT A REAL GIT COMMIT')
            with tempfile.TemporaryDirectory(prefix='void-preview-fixture-') as name:
                directory = Path(name).resolve() / 'candidate'
                synthetic_candidate(directory)
                execute_candidate(directory, SYNTHETIC_COMMIT, args.key, args.known_hosts, args.send)
        else:
            if args.directory is None or args.expected_commit is None:
                raise SendError('Provide a directory and --expected-commit, or use --synthetic')
            if args.expected_commit == SYNTHETIC_COMMIT:
                raise SendError('Synthetic commit reserved; use --synthetic')
            execute_candidate(args.directory, args.expected_commit, args.key, args.known_hosts, args.send)
        return 0
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, RuntimeError) as error:
        print(f'UPLOAD FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
