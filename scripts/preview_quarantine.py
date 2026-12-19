#!/usr/bin/env python3
"""Administrative preview import: verify private copies, never activate."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import stat
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

# Installed alongside the root-owned, reviewed receiver and package verifier.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_package import ARCHIVE, COMMIT, HEX, MANIFEST, MAX_MANIFEST, verify_package
from preview_receive import (
    INCOMING, LOCK, PENDING_NAME, MIN_FREE_BYTES, spool_lock, sync_directory,
)
from preview_transport import CHUNK_SIZE, MAX_ARCHIVE

QUARANTINE = Path('/var/lib/void-preview-deploy/quarantine')
SYNTHETIC_COMMIT = '0' * 40


class QuarantineError(ValueError):
    """An administrative import failed a closed validation gate."""


def require(condition: bool, message: str) -> None:
    """Reject an invalid administrative import condition."""
    if not condition:
        raise QuarantineError(message)


def fingerprint(info: os.stat_result) -> tuple:
    """Capture identity and metadata used to detect changes during copying."""
    return (
        info.st_dev, info.st_ino, info.st_mode, info.st_uid, info.st_gid,
        info.st_nlink, info.st_size, info.st_mtime_ns, info.st_ctime_ns,
    )


def ordinary_file(info: os.stat_result, uid: int, gid: int, limit: int) -> None:
    """Reject links, unusual ownership, modes and sizes before any reading."""
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
            'Invalid pending file type or link count')
    require(info.st_uid == uid and info.st_gid == gid
            and stat.S_IMODE(info.st_mode) == 0o600, 'Invalid pending file permissions')
    require(0 < info.st_size <= limit, 'Invalid pending file size')


def copy_verified(
    folder_fd: int, name: str, output: Path, limit: int, expected: str,
    uid: int, gid: int,
) -> tuple:
    """Copy bounded regular bytes through a no-follow descriptor, hash and sync."""
    before = os.stat(name, dir_fd=folder_fd, follow_symlinks=False)
    ordinary_file(before, uid, gid, limit)
    fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC,
                 dir_fd=folder_fd)
    try:
        opened = os.fstat(fd)
        ordinary_file(opened, uid, gid, limit)
        require(fingerprint(opened) == fingerprint(before), 'Pending file changed before copy')
        digest = hashlib.sha256()
        remaining = opened.st_size
        with output.open('xb') as destination:
            output.chmod(0o600)
            while remaining:
                data = os.read(fd, min(CHUNK_SIZE, remaining))
                require(bool(data), 'Pending file truncated during copy')
                destination.write(data)
                digest.update(data)
                remaining -= len(data)
            require(os.read(fd, 1) == b'', 'Pending file grew during copy')
            destination.flush()
            os.fsync(destination.fileno())
        require(fingerprint(os.fstat(fd)) == fingerprint(opened), 'Pending file changed during copy')
        require(digest.hexdigest() == expected, f'{name} differs from independently expected SHA-256')
        return fingerprint(opened)
    finally:
        os.close(fd)


def write_receipt(path: Path, receipt: dict) -> None:
    """Persist metadata in a root-private candidate, not an authorization."""
    with path.open('x', encoding='utf-8', newline='\n') as output:
        path.chmod(0o600)
        json.dump(receipt, output, indent=2, sort_keys=True)
        output.write('\n')
        output.flush()
        os.fsync(output.fileno())


def ingest(
    incoming: Path, lock: Path, quarantine: Path, *,
    commit: str, manifest_sha: str, archive_sha: str, synthetic: bool,
    uid: int, gid: int, admin_uid: int = 0, reserve_bytes: int = MIN_FREE_BYTES,
    import_candidate: bool = False,
) -> dict:
    """Check or import one candidate under the shared receiver lock.

    The expected identity and hashes must come from outside the pending
    package. This function attests only integrity, not CI provenance.
    The original upload is retired into an inaccessible raw subdirectory
    only after publishing the verified private snapshot.
    """
    require(bool(COMMIT.fullmatch(commit)) and (commit == SYNTHETIC_COMMIT) == synthetic,
            'Invalid commit or synthetic mode')
    require(bool(HEX.fullmatch(manifest_sha)) and bool(HEX.fullmatch(archive_sha)),
            'Expected hashes must be full lowercase SHA-256')
    require(quarantine.is_dir() and not quarantine.is_symlink()
            and quarantine.absolute() == quarantine.resolve(), 'Invalid quarantine')
    qinfo = quarantine.stat()
    require(qinfo.st_uid == admin_uid and stat.S_IMODE(qinfo.st_mode) == 0o700,
            'Quarantine must be administrator-owned and private')
    final = quarantine / manifest_sha

    with spool_lock(lock, admin_uid):
        require(not os.path.lexists(final), 'Quarantine identity already exists; operator review required')
        incoming_fd = os.open(incoming, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            root_info = os.fstat(incoming_fd)
            require(root_info.st_uid == uid and root_info.st_gid == gid
                    and stat.S_IMODE(root_info.st_mode) == 0o700, 'Invalid incoming permissions')
            require(root_info.st_dev == qinfo.st_dev, 'Incoming and quarantine must share a filesystem')
            require(set(os.listdir(incoming_fd)) == {PENDING_NAME}, 'Expected exactly one pending directory')
            pending_fd = os.open(PENDING_NAME, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                                 dir_fd=incoming_fd)
            try:
                pending_info = os.fstat(pending_fd)
                require(pending_info.st_uid == uid and pending_info.st_gid == gid
                        and stat.S_IMODE(pending_info.st_mode) == 0o700,
                        'Invalid pending directory permissions')
                require(set(os.listdir(pending_fd)) == {MANIFEST, ARCHIVE},
                        'Pending must contain exactly manifest.json and preview.zip')
                sizes = []
                limits = {MANIFEST: MAX_MANIFEST, ARCHIVE: MAX_ARCHIVE}
                for name, limit in limits.items():
                    info = os.stat(name, dir_fd=pending_fd, follow_symlinks=False)
                    ordinary_file(info, uid, gid, limit)
                    sizes.append(info.st_size)
                space = os.statvfs(quarantine)
                require(space.f_bavail * space.f_frsize >= sum(sizes) + reserve_bytes,
                        'Insufficient space for private copy')
                require(space.f_favail >= 8, 'Insufficient free inodes')

                with tempfile.TemporaryDirectory(prefix='.import-', dir=quarantine) as temporary:
                    staging = Path(temporary) / 'candidate'
                    staging.mkdir(mode=0o700)
                    package = staging / 'package'
                    package.mkdir(mode=0o700)
                    copied = {
                        name: copy_verified(pending_fd, name, package / name, limit,
                                            expected, uid, gid)
                        for name, limit, expected in (
                            (MANIFEST, MAX_MANIFEST, manifest_sha),
                            (ARCHIVE, MAX_ARCHIVE, archive_sha),
                        )
                    }
                    manifest = verify_package(package, expected_commit=commit, require_clean=True)
                    receipt = {
                        'schemaVersion': 1,
                        'kind': 'preview-quarantine-integrity',
                        'sourceCommit': commit,
                        'synthetic': synthetic,
                        'manifestSha256': manifest_sha,
                        'archiveSha256': archive_sha,
                        'fileCount': manifest['fileCount'],
                        'totalBytes': manifest['totalBytes'],
                        'sourceProvenanceVerified': False,
                        'publicationAuthorized': False,
                        'verifiedAt': datetime.now(timezone.utc).isoformat(),
                    }
                    if not import_candidate:
                        return receipt

                    # Detect ordinary changes before retirement. The raw entry
                    # remains untrusted even after moving behind the root boundary.
                    require(fingerprint(os.stat(PENDING_NAME, dir_fd=incoming_fd,
                                                follow_symlinks=False))
                            == fingerprint(pending_info), 'Pending directory changed')
                    require(set(os.listdir(pending_fd)) == {MANIFEST, ARCHIVE},
                            'Pending inventory changed')
                    for name, identity in copied.items():
                        require(fingerprint(os.stat(name, dir_fd=pending_fd, follow_symlinks=False))
                                == identity, 'Pending file changed before retirement')
                    write_receipt(staging / 'receipt.json', receipt)
                    sync_directory(package)
                    sync_directory(staging)
                    require(not os.path.lexists(final), 'Quarantine destination appeared')
                    os.rename(staging, final)
                    sync_directory(quarantine)

                    # Only now release incoming. A failure before/after this
                    # point preserves the valid copy and requires operator review.
                    final_fd = os.open(final, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
                    try:
                        os.rename(PENDING_NAME, 'raw', src_dir_fd=incoming_fd, dst_dir_fd=final_fd)
                        os.fsync(final_fd)
                        os.fsync(incoming_fd)
                    finally:
                        os.close(final_fd)
                    return receipt
            finally:
                os.close(pending_fd)
        finally:
            os.close(incoming_fd)


def main() -> int:
    """Administrative CLI using fixed production paths and explicit hashes."""
    import pwd
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--synthetic', action='store_true')
    source.add_argument('--expected-commit')
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--archive-sha256', required=True)
    parser.add_argument('--ingest', action='store_true', help='Import and retire pending; default is check only')
    args = parser.parse_args()
    try:
        require(os.getuid() == 0 and os.geteuid() == 0, 'Run as root')
        os.umask(0o077)
        account = pwd.getpwnam('void-deploy')
        commit = SYNTHETIC_COMMIT if args.synthetic else args.expected_commit
        receipt = ingest(
            INCOMING, LOCK, QUARANTINE, commit=commit, manifest_sha=args.manifest_sha256,
            archive_sha=args.archive_sha256, synthetic=args.synthetic,
            uid=account.pw_uid, gid=account.pw_gid, import_candidate=args.ingest,
        )
        print(json.dumps(receipt, indent=2, sort_keys=True))
        if args.ingest:
            print(f'QUARANTINE IMPORTED: {QUARANTINE / args.manifest_sha256}')
        else:
            print('QUARANTINE CHECK PASSED: No retained copy; pending unchanged.')
        print('INTEGRITY ONLY: CI provenance and publication NOT authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, RuntimeError) as error:
        print(f'QUARANTINE FAILED: {error}; inspect pending and quarantine before retry', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
