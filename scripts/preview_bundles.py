#!/usr/bin/env python3
"""Retain verified immutable root-level bundles before mixed activation."""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import stat
import sys
import tempfile
from pathlib import Path
from typing import TYPE_CHECKING

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_package import MANIFEST, MAX_BYTES, MAX_MANIFEST, checked_records
from preview_prepare import directory, json_object, private_bytes, set_web_mode
from preview_receive import MIN_FREE_BYTES, spool_lock, sync_directory

if TYPE_CHECKING:
    from preview_activate import Layout

BUNDLE = re.compile(
    r'(?:(?:main|chunk|polyfills)-[A-Za-z0-9]{8}\.(?:js|mjs)|(?:styles|chunk)-[A-Za-z0-9]{8}\.css)'
)


class BundleError(ValueError):
    """The retained bundle pool or source conflicts with a verified release."""


def require(condition: bool, message: str) -> None:
    """Fail closed before changing the active pointer."""
    if not condition:
        raise BundleError(message)


def pool_path(layout: Layout) -> Path:
    """A fixed sibling of releases; not a public directory."""
    return layout.base / 'retained-bundles'


def file_record(path: Path, layout: Layout) -> dict:
    """Hash a bounded, ordinary, root-owned web file without following links."""
    before = path.lstat()
    def valid(info: os.stat_result) -> bool:
        return (stat.S_ISREG(info.st_mode) and info.st_nlink == 1
                and info.st_uid == layout.admin_uid and info.st_gid == layout.web_gid
                and stat.S_IMODE(info.st_mode) == 0o640 and 0 < info.st_size <= MAX_BYTES)
    require(valid(before), f'Invalid bundle file: {path.name}')
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
    with os.fdopen(fd, 'rb') as source:
        opened = os.fstat(source.fileno())
        require(valid(opened) and opened == before, f'Bundle changed before read: {path.name}')
        digest = hashlib.sha256()
        remaining = opened.st_size
        while remaining:
            data = source.read(min(64 * 1024, remaining))
            require(bool(data), f'Bundle truncated: {path.name}')
            digest.update(data)
            remaining -= len(data)
        after = os.fstat(source.fileno())
        require(source.read(1) == b'' and valid(after)
                and (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns, after.st_ctime_ns)
                == (opened.st_dev, opened.st_ino, opened.st_size, opened.st_mtime_ns, opened.st_ctime_ns),
                f'Bundle changed during read: {path.name}')
    return {'bytes': opened.st_size, 'sha256': digest.hexdigest()}


def inventory(layout: Layout) -> dict[str, dict]:
    """Only allow recognizable regular bundle files in an existing pool."""
    pool = pool_path(layout)
    if not os.path.lexists(pool):
        return {}
    directory(pool, layout.admin_uid, layout.web_gid, 0o750)
    require(pool.stat().st_dev == layout.state.stat().st_dev, 'Bundle pool filesystem differs')
    result = {}
    for entry in sorted(pool.iterdir()):
        require(bool(BUNDLE.fullmatch(entry.name)), f'Unexpected bundle entry: {entry.name}')
        result[entry.name] = file_record(entry, layout)
    return result


def ensure_pool(layout: Layout) -> None:
    """Provision a root-owned, read-only-to-Nginx directory if missing."""
    pool = pool_path(layout)
    if not os.path.lexists(pool):
        pool.mkdir(mode=0o700)
        set_web_mode(pool, layout.web_gid, 0o750)
        sync_directory(pool)
        sync_directory(layout.base)
    directory(pool, layout.admin_uid, layout.web_gid, 0o750)
    require(pool.stat().st_dev == layout.state.stat().st_dev, 'Bundle pool filesystem differs')


def sources_for(layout: Layout, metadata: dict) -> dict[str, tuple[Path, dict]]:
    """Select only exact root-level versioned names from a verified manifest."""
    from preview_activate import validate_release_id
    release_id = metadata['releaseId']
    validate_release_id(release_id, metadata['manifestSha256'])
    path = layout.quarantine / metadata['manifestSha256'] / 'package' / MANIFEST
    data = private_bytes(path, MAX_MANIFEST, layout.admin_uid, layout.admin_gid)
    require(hashlib.sha256(data).hexdigest() == metadata['manifestSha256'], 'Manifest changed')
    records = checked_records(json_object(data)['files'])
    result = {}
    for name, record in records.items():
        if BUNDLE.fullmatch(name):
            source = layout.releases / release_id / 'browser' / name
            require(file_record(source, layout) == record, f'Bundle source hash mismatch: {name}')
            result[name] = (source, record)
    return result


def switch_plan(layout: Layout, transaction: dict, *, reserve_bytes: int = MIN_FREE_BYTES):
    """Compute and validate the pool change without writing anything; shared lock required."""
    from preview_activate import verified_identity
    require(not any(p.name.startswith('.bundle-stage-') for p in layout.state.iterdir()),
            'Stale bundle staging; operator review required')
    existing = inventory(layout)
    wanted = {}
    for source in (transaction['previous'], transaction['target']):
        if source is None:
            continue
        metadata, missing = verified_identity(layout, source['releaseId'], source['manifestSha256'], source['archiveSha256'])
        require(not missing and metadata['releaseId'] == source['releaseId'],
                'Invalid bundle source release')
        for name, entry in sources_for(layout, metadata).items():
            require(name not in wanted or wanted[name][1] == entry[1],
                    f'Bundle name collision between releases: {name}')
            wanted[name] = entry
    for name, (_, record) in wanted.items():
        require(name not in existing or existing[name] == record,
                f'Bundle name collision with retained pool: {name}')
    missing = {name: entry for name, entry in wanted.items() if name not in existing}
    space = os.statvfs(layout.base)
    required = sum(record['bytes'] for _, record in missing.values())
    require(space.f_bavail * space.f_frsize >= reserve_bytes + required + 4096 * (len(missing) + 2),
            'Insufficient free disk space for retained bundles')
    require(space.f_favail >= len(missing) + 4, 'Insufficient free inodes for retained bundles')
    return existing, wanted, missing


def retain_for_switch(layout: Layout, transaction: dict, *, reserve_bytes: int = MIN_FREE_BYTES) -> dict:
    """Retain only immutable verified bytes before persisting activation intent."""
    existing, wanted, missing = switch_plan(layout, transaction, reserve_bytes=reserve_bytes)
    ensure_pool(layout)
    pool = pool_path(layout)
    if missing:
        with tempfile.TemporaryDirectory(prefix='.bundle-stage-', dir=layout.state) as temporary:
            for name, (source, expected) in sorted(missing.items()):
                require(file_record(source, layout) == expected, f'Bundle source changed: {name}')
                data = source.read_bytes()
                require(len(data) == expected['bytes']
                        and hashlib.sha256(data).hexdigest() == expected['sha256'],
                        f'Bundle snapshot changed: {name}')
                staged = Path(temporary) / name
                with staged.open('xb') as output:
                    output.write(data)
                    set_web_mode(staged, layout.web_gid, 0o640)
                    output.flush()
                    os.fsync(output.fileno())
                destination = pool / name
                require(not os.path.lexists(destination), f'Bundle destination appeared: {name}')
                os.rename(staged, destination)
                sync_directory(pool)
            sync_directory(Path(temporary))
        sync_directory(layout.state)
    return {'added': sorted(missing), 'reused': sorted(set(wanted) & set(existing))}


def main() -> int:
    """Initialize or inspect the synthetic pool; never remove files."""
    import grp
    import json
    import pwd
    from preview_activate import BASE, BOOTSTRAP, LOCK, QUARANTINE, STATE, Layout, check_layout, confirmed
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--check', action='store_true')
    action.add_argument('--initialize', action='store_true')
    parser.add_argument('--synthetic', action='store_true', required=True)
    args = parser.parse_args()
    try:
        require(os.getuid() == 0 and os.geteuid() == 0, 'Run as root')
        os.umask(0o077)
        layout = Layout(BASE, QUARANTINE, STATE, BOOTSTRAP, LOCK, 0, 0,
                        grp.getgrnam('psaserv').gr_gid, pwd.getpwnam('osumi').pw_uid)
        with spool_lock(layout.lock, layout.admin_uid):
            require(not os.path.lexists(layout.transaction), 'Pending activation transaction')
            check_layout(layout)
            confirmed(layout)
            records = inventory(layout)
            if args.initialize:
                ensure_pool(layout)
            print(json.dumps({'initialized': pool_path(layout).is_dir(),
                              'fileCount': len(records),
                              'totalBytes': sum(r['bytes'] for r in records.values())}, indent=2))
        print('BUNDLE POOL CHECK PASSED: No files removed.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, RuntimeError) as error:
        print(f'BUNDLE POOL FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
