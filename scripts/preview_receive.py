#!/usr/bin/env python3
"""Receive a single bounded preview frame into the restricted Linux spool."""
from __future__ import annotations

import fcntl
import os
import pwd
import signal
import stat
import sys
from contextlib import contextmanager
from pathlib import Path
from typing import BinaryIO, Iterator

# The installed copy is in a root-owned directory. Python -I excludes its
# directory from module lookup; add only this explicit, trusted location.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_transport import TransportError, read_header, read_payload

DEPLOY_USER = 'void-deploy'
SPOOL = Path('/var/spool/void-preview-deploy')
INCOMING = SPOOL / 'incoming'
LOCK = SPOOL / 'receive.lock'
STAGING_NAME = '.receiving'
PENDING_NAME = 'pending'
MANIFEST = 'manifest.json'
ARCHIVE = 'preview.zip'
DEADLINE_SECONDS = 120
MIN_FREE_BYTES = 2 * 1024 * 1024 * 1024
MIN_FREE_INODES = 8


class ReceiveError(ValueError):
    """The spool or the received frame cannot be accepted."""


@contextmanager
def deadline(seconds: float) -> Iterator[None]:
    """Bound elapsed time, including blocked reads and the final EOF."""
    def expired(signum, frame) -> None:
        raise ReceiveError('Upload deadline exceeded')

    previous_handler = signal.signal(signal.SIGALRM, expired)
    try:
        signal.setitimer(signal.ITIMER_REAL, seconds)
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous_handler)


@contextmanager
def spool_lock(path: Path, expected_uid: int = 0) -> Iterator[None]:
    """Acquire the pre-provisioned lock without following links or waiting."""
    fd = os.open(path, os.O_RDWR | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_uid != expected_uid or info.st_nlink != 1:
            raise ReceiveError('Invalid spool lock')
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise ReceiveError('Spool is busy') from error
        yield
    finally:
        os.close(fd)


def sync_directory(path: Path) -> None:
    """Flush directory metadata without following the last path component."""
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def new_file(path: Path) -> BinaryIO:
    """Open a new private regular file, never replacing an existing entry."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    return os.fdopen(fd, 'wb')


def clear_staging(staging: Path) -> None:
    """Remove only files created by the current failed reception."""
    for name in (MANIFEST, ARCHIVE):
        (staging / name).unlink(missing_ok=True)
    staging.rmdir()


def receive(
    source: BinaryIO, incoming: Path, lock: Path, *,
    expected_lock_uid: int = 0, reserve_bytes: int = MIN_FREE_BYTES,
) -> None:
    """Receive exactly one frame and atomically mark a single pending package.

    No archive extraction, manifest parsing, publication or privileged
    execution occurs here. The caller must enforce an overall deadline.
    """
    with spool_lock(lock, expected_lock_uid):
        if not incoming.is_dir() or incoming.is_symlink():
            raise ReceiveError('Invalid incoming directory')
        if any(incoming.iterdir()):
            raise ReceiveError('Incoming is not empty; operator review required')

        header = read_header(source)
        needed = header.manifest_size + header.archive_size
        space = os.statvfs(incoming)
        if space.f_bavail * space.f_frsize < needed + reserve_bytes:
            raise ReceiveError('Insufficient free disk space')
        if space.f_favail < MIN_FREE_INODES:
            raise ReceiveError('Insufficient free inodes')

        staging = incoming / STAGING_NAME
        pending = incoming / PENDING_NAME
        staging.mkdir(mode=0o700)
        try:
            with new_file(staging / MANIFEST) as manifest, new_file(staging / ARCHIVE) as archive:
                read_payload(source, header, manifest, archive)
                for output in (manifest, archive):
                    output.flush()
                    os.fsync(output.fileno())

            sync_directory(staging)
            if os.path.lexists(pending):
                raise ReceiveError('Pending entry already exists')
            os.rename(staging, pending)
            sync_directory(incoming)
        finally:
            # If rename succeeded, pending is preserved even if the final
            # fsync or acknowledgement fails. Never remove a pending package.
            if staging.exists():
                clear_staging(staging)


def check_production_layout() -> None:
    """Enforce the dedicated OS identity and expected root-managed layout."""
    account = pwd.getpwnam(DEPLOY_USER)
    if os.getuid() != account.pw_uid or os.geteuid() != account.pw_uid:
        raise ReceiveError('Incorrect receiver identity')
    if os.getegid() != account.pw_gid or set(os.getgroups()) - {account.pw_gid}:
        raise ReceiveError('Unexpected receiver groups')

    for path, uid, mode in (
        (SPOOL, 0, 0o710),
        (INCOMING, account.pw_uid, 0o700),
    ):
        info = path.lstat()
        if (not stat.S_ISDIR(info.st_mode) or info.st_uid != uid
                or info.st_gid != account.pw_gid or stat.S_IMODE(info.st_mode) != mode):
            raise ReceiveError('Unexpected spool directory permissions')

    info = LOCK.lstat()
    if (not stat.S_ISREG(info.st_mode) or info.st_uid != 0
            or info.st_gid != account.pw_gid or stat.S_IMODE(info.st_mode) != 0o660
            or info.st_nlink != 1):
        raise ReceiveError('Unexpected spool lock permissions')


def main() -> int:
    """Run the production receiver as void-deploy with binary stdin."""
    if len(sys.argv) != 1:
        print('UPLOAD REJECTED: Arguments are not permitted', file=sys.stderr)
        return 1
    os.umask(0o077)
    try:
        with deadline(DEADLINE_SECONDS):
            check_production_layout()
            receive(sys.stdin.buffer, INCOMING, LOCK)
    except (ReceiveError, TransportError) as error:
        print(f'UPLOAD REJECTED: {error}', file=sys.stderr)
        return 1
    except (OSError, KeyError):
        print('UPLOAD REJECTED: Storage or identity check failed', file=sys.stderr)
        return 1
    print('UPLOAD RECEIVED: pending administrative validation')
    return 0


if __name__ == '__main__':
    sys.exit(main())
