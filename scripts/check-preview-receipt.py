#!/usr/bin/env python3
"""Check bounded malformed frames locally and, explicitly, against the SSH receiver."""
from __future__ import annotations

import argparse
import hashlib
import io
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

from preview_sender import SendError, SSH_TIMEOUT, ssh_args
from preview_transport import (
    HEADER, MAGIC, MAX_ARCHIVE, MAX_MANIFEST, TransportError, read_frame, write_frame,
)


@dataclass(frozen=True)
class Case:
    """One bounded invalid frame and the required rejection reason."""

    name: str
    frame: bytes
    reason: str


def cases() -> tuple[Case, ...]:
    """Build only intentionally invalid frames from small non-package test bytes."""
    manifest = b'VOID TEST MANIFEST ONLY\n'
    archive = b'VOID TEST ARCHIVE ONLY\n'
    frame = io.BytesIO()
    write_frame(frame, manifest, archive)
    valid = frame.getvalue()
    md = hashlib.sha256(manifest).digest()
    ad = hashlib.sha256(archive).digest()

    def header(magic: bytes, m: int, a: int) -> bytes:
        """Construct raw headers, bypassing sender validation for test purposes."""
        return HEADER.pack(magic, m, a, md, ad)

    def corrupt(offset: int) -> bytes:
        """Change exactly one payload byte without changing its declared hash."""
        modified = bytearray(valid)
        modified[offset] ^= 1
        return bytes(modified)

    return (
        Case('Empty input', b'', 'Unexpected end of frame'),
        Case('Truncated header', valid[:HEADER.size - 1], 'Unexpected end of frame'),
        Case('Unsupported magic', header(b'VOIDPRV0', len(manifest), len(archive)),
             'Unsupported frame magic or version'),
        Case('Zero manifest length', header(MAGIC, 0, len(archive)), 'Invalid manifest length'),
        Case('Oversized manifest declaration', header(MAGIC, MAX_MANIFEST + 1, len(archive)),
             'Invalid manifest length'),
        Case('Zero archive length', header(MAGIC, len(manifest), 0), 'Invalid archive length'),
        Case('Oversized archive declaration', header(MAGIC, len(manifest), MAX_ARCHIVE + 1),
             'Invalid archive length'),
        Case('Truncated manifest', valid[:HEADER.size + len(manifest) - 1],
             'Unexpected end of frame'),
        Case('Truncated archive', valid[:-1], 'Unexpected end of frame'),
        Case('Corrupted manifest', corrupt(HEADER.size), 'Manifest SHA-256 mismatch'),
        Case('Corrupted archive', corrupt(HEADER.size + len(manifest)), 'Archive SHA-256 mismatch'),
        Case('Trailing byte', valid + b'X', 'Unexpected trailing data'),
        Case('Concatenated frames', valid + valid, 'Unexpected trailing data'),
    )


def local_check(case: Case) -> None:
    """Validate the test vector itself before any possible network request."""
    if len(case.frame) > 1024:
        raise ValueError(f'{case.name}: test vector exceeds 1024 bytes')
    try:
        read_frame(io.BytesIO(case.frame), io.BytesIO(), io.BytesIO())
    except TransportError as error:
        if str(error) != case.reason:
            raise ValueError(f'{case.name}: unexpected local reason: {error}') from error
    else:
        raise ValueError(f'{case.name}: invalid vector was accepted locally')


def printable(data: bytes) -> str:
    """Limit remote diagnostics and avoid printing terminal control characters."""
    return ''.join(
        char if char.isprintable() or char in '\r\n' else '?'
        for char in data[:1000].decode('utf-8', errors='replace')
    ).strip()


def remote_check(case: Case, command: list[str]) -> None:
    """Require the receiver's exact non-success status and rejection diagnostic."""
    with tempfile.TemporaryFile(mode='w+b') as frame:
        frame.write(case.frame)
        frame.flush()
        frame.seek(0)
        result = subprocess.run(
            command, stdin=frame, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=SSH_TIMEOUT, check=False,
        )

    expected = f'UPLOAD REJECTED: {case.reason}'.encode('ascii')
    if (result.returncode != 1 or result.stdout.strip()
            or expected not in result.stderr.splitlines()):
        raise SendError(
            f'{case.name}: exit={result.returncode}; '
            f'stdout={printable(result.stdout)!r}; stderr={printable(result.stderr)!r}'
        )


def main() -> int:
    """Offline by default; explicitly request the real, fixed SSH target."""
    home = Path.home() / '.ssh/void-preview-deploy'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='Run negative SSH integration tests')
    parser.add_argument('--key', type=Path, default=home / 'void-preview-deploy')
    parser.add_argument('--known-hosts', type=Path, default=home / 'known_hosts')
    args = parser.parse_args()
    passed = 0
    try:
        vectors = cases()
        print('========== LOCAL NEGATIVE FRAME VALIDATION ==========')
        for case in vectors:
            local_check(case)
            print(f'OK: {case.name} -> {case.reason}')
        print(f'LOCAL PASSED: {len(vectors)}/{len(vectors)}')
        if not args.run:
            print('OFFLINE CHECK PASSED: No network transfer requested.')
            return 0

        command = ssh_args(args.key, args.known_hosts)
        print('\n========== SSH NEGATIVE RECEPTION ==========', flush=True)
        for case in vectors:
            remote_check(case, command)
            passed += 1
            print(f'OK: {case.name} -> {case.reason}', flush=True)
        print(f'PASSED: {passed}/{len(vectors)}')
        print('SSH NEGATIVE RECEPTION PASSED')
        print('Administrative spool and quarantine checks still required.')
        return 0
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(f'FAILED: {error}', file=sys.stderr)
        if args.run:
            print(f'Remote tests passed before stopping: {passed}', file=sys.stderr)
            print('STOP: Inspect incoming as root before retrying.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
