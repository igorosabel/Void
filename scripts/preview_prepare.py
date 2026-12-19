#!/usr/bin/env python3
"""Materialize only a verified synthetic preview; never change public or activate."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import stat
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_package import (
    ARCHIVE, HEX, MANIFEST, MAX_MANIFEST, checked_records, unique_object,
    verify_package,
)
from preview_quarantine import (
    QUARANTINE, SYNTHETIC_COMMIT, fingerprint, ordinary_file, write_receipt,
)
from preview_receive import LOCK, MIN_FREE_BYTES, spool_lock, sync_directory
from preview_transport import MAX_ARCHIVE

BASE = Path('/var/www/vhosts/osumi.es/void.osumi.es')
RELEASES = BASE / 'releases'
MAX_RECEIPT = 16 * 1024


class PrepareError(ValueError):
    """The candidate or materialized release is not acceptable."""


def require(condition: bool, message: str) -> None:
    """Fail closed on an invalid preparation condition."""
    if not condition:
        raise PrepareError(message)


def digest(data: bytes) -> str:
    """Return a full lowercase SHA-256 digest."""
    return hashlib.sha256(data).hexdigest()


def directory(path: Path, uid: int, gid: int, mode: int) -> None:
    """Require an ordinary directory with exact owner, group and mode."""
    info = path.lstat()
    require(stat.S_ISDIR(info.st_mode) and path.resolve() == path.absolute()
            and info.st_uid == uid and info.st_gid == gid
            and stat.S_IMODE(info.st_mode) == mode,
            f'Invalid directory: {path.name}')


def private_bytes(path: Path, limit: int, uid: int, gid: int) -> bytes:
    """Read immutable bounded bytes from an ordinary private file."""
    before = path.lstat()
    ordinary_file(before, uid, gid, limit)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
    with os.fdopen(fd, 'rb') as source:
        opened = os.fstat(source.fileno())
        ordinary_file(opened, uid, gid, limit)
        require(fingerprint(opened) == fingerprint(before), 'Private file changed before read')
        data = source.read(limit + 1)
        require(len(data) == opened.st_size
                and fingerprint(os.fstat(source.fileno())) == fingerprint(opened),
                'Private file changed during read')
    return data


def json_object(data: bytes) -> dict:
    """Decode JSON with duplicate keys rejected."""
    value = json.loads(data, object_pairs_hook=unique_object)
    require(isinstance(value, dict), 'Expected JSON object')
    return value


def check_receipt(receipt: dict, manifest: dict, manifest_sha: str, archive_sha: str) -> None:
    """Require the completed synthetic integrity receipt, never authorization."""
    expected = {
        'schemaVersion': 1,
        'kind': 'preview-quarantine-integrity',
        'sourceCommit': SYNTHETIC_COMMIT,
        'synthetic': True,
        'manifestSha256': manifest_sha,
        'archiveSha256': archive_sha,
        'fileCount': manifest['fileCount'],
        'totalBytes': manifest['totalBytes'],
        'sourceProvenanceVerified': False,
        'publicationAuthorized': False,
    }
    require(set(receipt) == set(expected) | {'verifiedAt'}, 'Invalid receipt structure')
    for key, value in expected.items():
        require(type(receipt[key]) is type(value) and receipt[key] == value,
                f'Invalid receipt field: {key}')
    require(isinstance(receipt['verifiedAt'], str) and bool(receipt['verifiedAt']),
            'Invalid receipt timestamp')


def set_web_mode(path: Path, gid: int, mode: int) -> None:
    """Set exact web group and access without applying archived permissions."""
    if path.stat().st_gid != gid:
        os.chown(path, -1, gid)
    path.chmod(mode)


def verify_tree(browser: Path, records: dict, uid: int, gid: int) -> None:
    """Recheck exact files, parent directories, modes, link counts and bytes."""
    directory(browser, uid, gid, 0o750)
    expected_dirs = {str(parent.as_posix()) for name in records
                     for parent in Path(name).parents if parent != Path('.')}
    actual_dirs = set()
    actual_files = set()
    for path in browser.rglob('*'):
        name = path.relative_to(browser).as_posix()
        info = path.lstat()
        require(path.resolve() == path, f'Redirected prepared entry: {name}')
        if stat.S_ISDIR(info.st_mode):
            directory(path, uid, gid, 0o750)
            actual_dirs.add(name)
        else:
            require(name in records, f'Unexpected prepared entry: {name}')
            record = records[name]
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
                    and info.st_uid == uid and info.st_gid == gid
                    and stat.S_IMODE(info.st_mode) == 0o640
                    and info.st_size == record['bytes'], f'Invalid prepared file: {name}')
            require(digest(path.read_bytes()) == record['sha256'], f'Prepared hash mismatch: {name}')
            actual_files.add(name)
    require(actual_files == set(records) and actual_dirs == expected_dirs,
            'Prepared tree inventory mismatch')


def materialize(browser: Path, archive: bytes, records: dict, uid: int, gid: int) -> None:
    """Write only verified members into a new private staging directory."""
    browser.mkdir(mode=0o700)
    set_web_mode(browser, gid, 0o750)
    with zipfile.ZipFile(io.BytesIO(archive)) as zipped:
        for entry in zipped.infolist():
            name = entry.filename
            record = records[name]
            path = browser / name
            require(path.is_relative_to(browser), 'Invalid extraction destination')
            for parent in reversed(path.parents):
                if parent == browser or not parent.is_relative_to(browser):
                    continue
                if not parent.exists():
                    parent.mkdir(mode=0o700)
                    set_web_mode(parent, gid, 0o750)
                directory(parent, uid, gid, 0o750)
            data = zipped.read(entry)
            require(len(data) == record['bytes'] and digest(data) == record['sha256'],
                    f'Archive member mismatch: {name}')
            with path.open('xb') as output:
                output.write(data)
                set_web_mode(path, gid, 0o640)
                output.flush()
                os.fsync(output.fileno())
    verify_tree(browser, records, uid, gid)
    for path in sorted((p for p in browser.rglob('*') if p.is_dir()),
                       key=lambda p: len(p.parts), reverse=True):
        sync_directory(path)
    sync_directory(browser)


def prepare(
    quarantine: Path, releases: Path, lock: Path, *,
    manifest_sha: str, archive_sha: str, admin_uid: int, admin_gid: int,
    web_gid: int, reserve_bytes: int = MIN_FREE_BYTES, retain: bool = False,
) -> dict:
    """Check or materialize a synthetic snapshot; no web pointer or state writes."""
    require(bool(HEX.fullmatch(manifest_sha)) and bool(HEX.fullmatch(archive_sha)),
            'Expected full lowercase SHA-256 hashes')
    release_id = 'synthetic-' + manifest_sha
    candidate = quarantine / manifest_sha
    package = candidate / 'package'
    destination = releases / release_id

    with spool_lock(lock, admin_uid):
        directory(quarantine, admin_uid, admin_gid, 0o700)
        directory(releases, admin_uid, web_gid, 0o750)
        directory(candidate, admin_uid, admin_gid, 0o700)
        directory(package, admin_uid, admin_gid, 0o700)
        require({p.name for p in candidate.iterdir()} == {'package', 'receipt.json', 'raw'}
                and stat.S_ISDIR((candidate / 'raw').lstat().st_mode),
                'Incomplete quarantine retirement')
        require({p.name for p in package.iterdir()} == {MANIFEST, ARCHIVE},
                'Invalid private package inventory')
        require(not os.path.lexists(destination), 'Release already exists; no overwrite')
        require(not any(p.name.startswith('.prepare-') for p in releases.iterdir()),
                'Stale preparation entry; operator review required')

        receipt_data = private_bytes(candidate / 'receipt.json', MAX_RECEIPT, admin_uid, admin_gid)
        manifest_data = private_bytes(package / MANIFEST, MAX_MANIFEST, admin_uid, admin_gid)
        archive = private_bytes(package / ARCHIVE, MAX_ARCHIVE, admin_uid, admin_gid)
        require(digest(manifest_data) == manifest_sha, 'Manifest SHA-256 mismatch')
        require(digest(archive) == archive_sha, 'Archive SHA-256 mismatch')

        manifest = verify_package(package, expected_commit=SYNTHETIC_COMMIT, require_clean=True)
        require(manifest == json_object(manifest_data), 'Manifest snapshot mismatch')
        require(manifest['source']['version'] == '0.0.0-synthetic'
                and manifest['source']['lockSha256'] == '0' * 64, 'Not a synthetic fixture')
        check_receipt(json_object(receipt_data), manifest, manifest_sha, archive_sha)
        records = checked_records(manifest['files'])
        parents = {p for name in records for p in Path(name).parents}
        space = os.statvfs(releases)
        require(space.f_bavail * space.f_frsize >= reserve_bytes + manifest['totalBytes']
                + MAX_MANIFEST + MAX_RECEIPT + 4096 * (len(records) + len(parents) + 4),
                'Insufficient free disk space')
        require(space.f_favail >= len(records) + len(parents) + 8,
                'Insufficient free inodes')

        metadata = {
            'schemaVersion': 1,
            'kind': 'preview-prepared-release',
            'releaseId': release_id,
            'sourceCommit': SYNTHETIC_COMMIT,
            'synthetic': True,
            'manifestSha256': manifest_sha,
            'archiveSha256': archive_sha,
            'quarantineReceiptSha256': digest(receipt_data),
            'fileCount': manifest['fileCount'],
            'totalBytes': manifest['totalBytes'],
            'sourceProvenanceVerified': False,
            'publicationAuthorized': False,
        }
        with tempfile.TemporaryDirectory(prefix='.prepare-', dir=releases) as temporary:
            staging = Path(temporary) / 'candidate'
            staging.mkdir(mode=0o700)
            materialize(staging / 'browser', archive, records, admin_uid, web_gid)
            write_receipt(staging / 'release.json', metadata)
            # Metadata stays root-private; the enclosing directory is web-traversable.
            set_web_mode(staging, web_gid, 0o750)
            sync_directory(staging)
            if retain:
                require(not os.path.lexists(destination), 'Release destination appeared')
                os.rename(staging, destination)
                sync_directory(releases)
        return metadata


def main() -> int:
    """Only root, fixed paths, synthetic input and explicit retention."""
    import grp
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--synthetic', action='store_true', required=True)
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--archive-sha256', required=True)
    parser.add_argument('--prepare', action='store_true', help='Retain prepared release')
    args = parser.parse_args()
    try:
        require(os.getuid() == 0 and os.geteuid() == 0, 'Run as root')
        os.umask(0o077)
        metadata = prepare(
            QUARANTINE, RELEASES, LOCK, manifest_sha=args.manifest_sha256,
            archive_sha=args.archive_sha256, admin_uid=0, admin_gid=0,
            web_gid=grp.getgrnam('psaserv').gr_gid, retain=args.prepare,
        )
        print(json.dumps(metadata, indent=2, sort_keys=True))
        if args.prepare:
            print(f'RELEASE PREPARED: {RELEASES / metadata["releaseId"]}')
        else:
            print('PREPARATION CHECK PASSED: No retained release.')
        print('SYNTHETIC ONLY: No activation or publication authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, RuntimeError) as error:
        print(f'PREPARATION FAILED: {error}; inspect releases before retry', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
