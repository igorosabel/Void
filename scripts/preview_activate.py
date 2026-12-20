#!/usr/bin/env python3
"""Mixed activation primitives; standalone CLI remains read-only."""
from __future__ import annotations

import argparse
import os
import stat
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_package import ARCHIVE, COMMIT, HEX, MANIFEST, MAX_MANIFEST, checked_records, verify_package
from preview_prepare import (
    BASE, MAX_RECEIPT, QUARANTINE, check_receipt, digest, directory,
    json_object, private_bytes, verify_tree,
)
from preview_quarantine import SYNTHETIC_COMMIT, write_receipt
from preview_receive import LOCK, spool_lock, sync_directory
from preview_transport import MAX_ARCHIVE

STATE = Path('/var/lib/void-preview-deploy/state')
BOOTSTRAP = STATE.parent / 'bootstrap'
REQUIRED = {'index.html', 'app-shell.html'}


class ActivationError(ValueError):
    """An activation precondition or state invariant was violated."""


def require(condition: bool, message: str) -> None:
    """Stop without guessing when a prerequisite is missing."""
    if not condition:
        raise ActivationError(message)


@dataclass(frozen=True)
class Layout:
    """Explicit paths and identities; tests use disposable layouts."""

    base: Path
    quarantine: Path
    state: Path
    bootstrap: Path
    lock: Path
    admin_uid: int
    admin_gid: int
    web_gid: int
    subscription_uid: int

    @property
    def releases(self) -> Path:
        return self.base / 'releases'

    @property
    def public(self) -> Path:
        return self.base / 'public'

    @property
    def transaction(self) -> Path:
        return self.state / 'transaction.json'

    @property
    def current(self) -> Path:
        return self.state / 'current.json'

    @property
    def original(self) -> Path:
        return self.bootstrap / 'public-before-first-activation'


def present(path: Path) -> bool:
    """Recognize even a dangling symbolic link."""
    return os.path.lexists(path)


def synthetic_id(manifest_sha: str) -> str:
    """Map one full digest to a synthetic release identity."""
    require(isinstance(manifest_sha, str) and bool(HEX.fullmatch(manifest_sha)),
            'Invalid manifest SHA-256')
    return 'synthetic-' + manifest_sha


def release_identity(manifest_sha: str, synthetic: bool) -> str:
    """Map a digest and explicit release type to a canonical local identity."""
    require(type(synthetic) is bool, 'Invalid release type')
    return synthetic_id(manifest_sha) if synthetic else 'real-' + synthetic_id(manifest_sha)[10:]


def validate_release_id(release_id: str, manifest_sha: str) -> bool:
    """Accept only the two canonical identities; return whether synthetic."""
    synthetic = release_id == release_identity(manifest_sha, True)
    require(synthetic or release_id == release_identity(manifest_sha, False), 'Invalid release identity')
    return synthetic


def validate_release_metadata(target: dict) -> None:
    """Validate either exact release schema without requiring the target tree to exist.
    Recovery must be able to revert a broken or missing target.
    """
    require(isinstance(target, dict), 'Invalid transaction target')
    synthetic = target.get('synthetic')
    require(type(synthetic) is bool, 'Invalid transaction target')
    fields = {'schemaVersion', 'kind', 'releaseId', 'sourceCommit', 'synthetic', 'manifestSha256',
              'archiveSha256', 'quarantineReceiptSha256', 'fileCount', 'totalBytes',
              'sourceProvenanceVerified', 'publicationAuthorized'}
    if not synthetic:
        fields |= {'provenanceReceiptSha256', 'privatePreparationSha256'}
    require(set(target) == fields and type(target['schemaVersion']) is int
            and target['schemaVersion'] == 1 and target['kind'] == 'preview-prepared-release'
            and target['publicationAuthorized'] is False
            and target['sourceProvenanceVerified'] is (not synthetic)
            and target['releaseId'] == release_identity(target['manifestSha256'], synthetic)
            and isinstance(target['sourceCommit'], str) and bool(COMMIT.fullmatch(target['sourceCommit']))
            and (target['sourceCommit'] == SYNTHETIC_COMMIT) == synthetic
            and all(isinstance(target[k], str) and bool(HEX.fullmatch(target[k]))
                    for k in ('archiveSha256', 'quarantineReceiptSha256') +
                             (() if synthetic else ('provenanceReceiptSha256', 'privatePreparationSha256')))
            and all(type(target[k]) is int and target[k] > 0 for k in ('fileCount', 'totalBytes')),
            'Invalid transaction target')


def verified_identity(layout: Layout, release_id: str, manifest_sha: str, archive_sha: str):
    """Dispatch only by canonical explicit ID; never infer type from an existing path."""
    synthetic = validate_release_id(release_id, manifest_sha)
    if synthetic:
        return verified_release(layout, manifest_sha, archive_sha)
    from preview_real_release import verified_real_release
    metadata, records = verified_real_release(layout, manifest_sha, archive_sha)
    validate_release_metadata(metadata)
    return metadata, sorted(REQUIRED - set(records))


def load_private(path: Path, layout: Layout) -> dict:
    """Read root-private JSON with bounded size and duplicate keys rejected."""
    return json_object(private_bytes(path, MAX_RECEIPT, layout.admin_uid, layout.admin_gid))


def check_layout(layout: Layout, *, recovering: bool = False) -> None:
    """Validate fixed trusted parents, ownership and absence of stale temporary links."""
    directory(layout.base, layout.subscription_uid, layout.web_gid, 0o750)
    directory(layout.releases, layout.admin_uid, layout.web_gid, 0o750)
    directory(layout.state, layout.admin_uid, layout.admin_gid, 0o700)
    directory(layout.quarantine, layout.admin_uid, layout.admin_gid, 0o700)
    directory(layout.bootstrap.parent, layout.admin_uid, layout.admin_gid, 0o700)
    require(layout.base.stat().st_dev == layout.state.stat().st_dev
            == layout.bootstrap.parent.stat().st_dev == layout.releases.stat().st_dev,
            'Activation requires one filesystem')
    require(recovering or not any(p.name.startswith('.public-next-') for p in layout.base.iterdir()),
            'Stale temporary public link; operator review required')
    require(not any(p.name.startswith(('.activation-', '.bundle-stage-', '.retirement-')) for p in layout.state.iterdir()),
            'Stale state entry; operator review required')
    require(not any(p.name.startswith('.prepare-') for p in layout.releases.iterdir()),
            'Stale preparation entry; operator review required')


def verified_release(layout: Layout, manifest_sha: str, archive_sha: str) -> tuple[dict, list[str]]:
    """Independently revalidate prepared bytes, private package and receipt."""
    release_id = synthetic_id(manifest_sha)
    require(isinstance(archive_sha, str) and bool(HEX.fullmatch(archive_sha)),
            'Invalid archive SHA-256')
    candidate = layout.quarantine / manifest_sha
    package = candidate / 'package'
    release = layout.releases / release_id
    for path in (candidate, package):
        directory(path, layout.admin_uid, layout.admin_gid, 0o700)
    require({p.name for p in candidate.iterdir()} == {'package', 'receipt.json', 'raw'}
            and stat.S_ISDIR((candidate / 'raw').lstat().st_mode),
            'Incomplete quarantine retirement')
    require({p.name for p in package.iterdir()} == {MANIFEST, ARCHIVE},
            'Invalid private package inventory')
    manifest_data = private_bytes(package / MANIFEST, MAX_MANIFEST, layout.admin_uid, layout.admin_gid)
    archive_data = private_bytes(package / ARCHIVE, MAX_ARCHIVE, layout.admin_uid, layout.admin_gid)
    receipt_data = private_bytes(candidate / 'receipt.json', MAX_RECEIPT,
                                 layout.admin_uid, layout.admin_gid)
    require(digest(manifest_data) == manifest_sha and digest(archive_data) == archive_sha,
            'Quarantine SHA-256 mismatch')
    manifest = verify_package(package, expected_commit=SYNTHETIC_COMMIT, require_clean=True)
    require(manifest == json_object(manifest_data)
            and manifest['source']['version'] == '0.0.0-synthetic'
            and manifest['source']['lockSha256'] == '0' * 64, 'Not a verified synthetic snapshot')
    check_receipt(json_object(receipt_data), manifest, manifest_sha, archive_sha)

    directory(release, layout.admin_uid, layout.web_gid, 0o750)
    require({p.name for p in release.iterdir()} == {'browser', 'release.json'},
            'Invalid prepared release inventory')
    metadata = load_private(release / 'release.json', layout)
    expected = {
        'schemaVersion': 1, 'kind': 'preview-prepared-release',
        'releaseId': release_id, 'sourceCommit': SYNTHETIC_COMMIT, 'synthetic': True,
        'manifestSha256': manifest_sha, 'archiveSha256': archive_sha,
        'quarantineReceiptSha256': digest(receipt_data),
        'fileCount': manifest['fileCount'], 'totalBytes': manifest['totalBytes'],
        'sourceProvenanceVerified': False, 'publicationAuthorized': False,
    }
    require(set(metadata) == set(expected), 'Invalid release metadata fields')
    for key, value in expected.items():
        require(type(metadata[key]) is type(value) and metadata[key] == value,
                f'Invalid release metadata: {key}')
    records = checked_records(manifest['files'])
    verify_tree(release / 'browser', records, layout.admin_uid, layout.web_gid)
    return metadata, sorted(REQUIRED - set(records))


def original_identity(layout: Layout, path: Path) -> dict:
    """Only allow preservation of the known empty subscription directory."""
    directory(path, layout.subscription_uid, layout.web_gid, 0o750)
    require(not any(path.iterdir()), 'Original public directory is not empty')
    info = path.stat()
    require(info.st_dev == layout.base.stat().st_dev, 'Original public must share filesystem')
    return {'device': info.st_dev, 'inode': info.st_ino,
            'uid': info.st_uid, 'gid': info.st_gid, 'mode': stat.S_IMODE(info.st_mode)}


def checked_pointer(layout: Layout, release_id: str) -> None:
    """Require the exact root-owned absolute public symlink."""
    info = layout.public.lstat()
    require(stat.S_ISLNK(info.st_mode) and info.st_uid == layout.admin_uid
            and os.readlink(layout.public) == str(layout.releases / release_id / 'browser'),
            'Public pointer differs from confirmed state')


def confirmed(layout: Layout) -> dict | None:
    """Read confirmed state, or validate the untouched bootstrap directory."""
    if not present(layout.current):
        require(not present(layout.original), 'Original public already preserved; review required')
        original_identity(layout, layout.public)
        return None

    value = load_private(layout.current, layout)
    validate_current(value)
    _, missing = verified_identity(layout, value['releaseId'], value['manifestSha256'], value['archiveSha256'])
    require(not missing, 'Confirmed release lacks required files')
    checked_pointer(layout, value['releaseId'])
    directory(layout.bootstrap, layout.admin_uid, layout.admin_gid, 0o700)
    original_identity(layout, layout.original)
    return value


def validate_current(value: dict) -> None:
    """Check the confirmed-state schema without assuming the public pointer."""
    require(set(value) == {'schemaVersion', 'kind', 'operationId', 'releaseId',
                           'manifestSha256', 'archiveSha256', 'publicationAuthorized'}
            and type(value['schemaVersion']) is int and value['schemaVersion'] == 1
            and value['kind'] == 'preview-current'
            and type(value['operationId']) is int and value['operationId'] >= 1
            and value['publicationAuthorized'] is False,
            'Invalid confirmed state')
    validate_release_id(value['releaseId'], value['manifestSha256'])
    require(isinstance(value['archiveSha256'], str) and bool(HEX.fullmatch(value['archiveSha256'])),
            'Invalid confirmed archive hash')


def next_operation_id(layout: Layout, previous: dict | None) -> int:
    """Never reuse a finalized operation ID, including rejected operations."""
    maximum = previous['operationId'] if previous else 0
    history = layout.state / 'operations'
    if present(history):
        directory(history, layout.admin_uid, layout.admin_gid, 0o700)
        for path in history.iterdir():
            require(len(path.name) == 17 and path.name.endswith('.json')
                    and path.name[:12].isascii() and path.name[:12].isdigit(),
                    'Unexpected operation history entry')
            number = int(path.name[:12])
            record = load_private(path, layout)
            require(number > 0 and type(record.get('operationId')) is int
                    and record['operationId'] == number
                    and record.get('kind') == 'preview-activation-transaction'
                    and record.get('phase') in ('confirmed', 'reverted'),
                    'Invalid operation history entry')
            maximum = max(maximum, number)
    require(maximum < 999999999999, 'Operation ID exhausted')
    return maximum + 1


def plan_locked(layout: Layout, manifest_sha: str, archive_sha: str, *, synthetic: bool = True) -> dict:
    """Plan a transition under the shared lock, without writing anything."""
    require(not present(layout.transaction), 'Pending activation transaction; operator review required')
    check_layout(layout)
    if present(layout.bootstrap):
        directory(layout.bootstrap, layout.admin_uid, layout.admin_gid, 0o700)
        require(not any(p.name != layout.original.name for p in layout.bootstrap.iterdir()),
                'Unexpected bootstrap entries')
    previous = confirmed(layout)
    target, missing = verified_identity(layout, release_identity(manifest_sha, synthetic),
                                        manifest_sha, archive_sha)
    # A real transition (including a later switch back from a real release) must
    # begin from the complete coherent mixed history and inventory.
    if not synthetic or (previous is not None and previous['releaseId'].startswith('real-')):
        from datetime import datetime, timezone
        from preview_retention import build_plan
        build_plan(layout, datetime.now(timezone.utc))
    require(previous is None or previous['releaseId'] != target['releaseId'],
            'Release already confirmed active')
    return {
        'schemaVersion': 1, 'kind': 'preview-activation-transaction',
        'operationId': next_operation_id(layout, previous),
        'phase': 'intent',
        'previous': previous,
        'originalPublic': original_identity(layout, layout.public) if previous is None else None,
        'target': target,
        'missingRequiredFiles': missing,
        'publicationAuthorized': False,
    }


def plan(layout: Layout, manifest_sha: str, archive_sha: str, *, synthetic: bool = True) -> dict:
    """Public read-only preflight, serialized with all existing tools."""
    with spool_lock(layout.lock, layout.admin_uid):
        transaction = plan_locked(layout, manifest_sha, archive_sha, synthetic=synthetic)
        if not synthetic and not transaction['missingRequiredFiles']:
            from preview_bundles import switch_plan
            switch_plan(layout, transaction)
        return transaction


def persist_transaction(layout: Layout, value: dict, *, replace: bool = False) -> None:
    """Durably write a private record before any pointer mutation."""
    require(present(layout.transaction) == replace, 'Unexpected transaction destination')
    with tempfile.TemporaryDirectory(prefix='.activation-', dir=layout.state) as name:
        staged = Path(name) / 'transaction.json'
        write_receipt(staged, value)
        os.replace(staged, layout.transaction)
        sync_directory(layout.state)
    sync_directory(layout.state)


def activate(layout: Layout, manifest_sha: str, archive_sha: str, *, synthetic: bool = True) -> dict:
    """Switch an explicitly selected release provisionally; never confirms or rolls it back.

    The standalone CLI remains read-only; the recovery CLI exposes this primitive.
    An exception after intent persistence must leave all evidence for recovery.
    """
    with spool_lock(layout.lock, layout.admin_uid):
        transaction = plan_locked(layout, manifest_sha, archive_sha, synthetic=synthetic)
        require(not transaction['missingRequiredFiles'], 'Release lacks required files')
        from preview_bundles import retain_for_switch
        retain_for_switch(layout, transaction)
        if not present(layout.bootstrap):
            layout.bootstrap.mkdir(mode=0o700)
            sync_directory(layout.bootstrap.parent)
        directory(layout.bootstrap, layout.admin_uid, layout.admin_gid, 0o700)
        temporary = layout.base / f'.public-next-{transaction["operationId"]}'
        require(not present(temporary), 'Temporary link already exists')
        persist_transaction(layout, transaction)
        os.symlink(str(layout.releases / transaction['target']['releaseId'] / 'browser'), temporary)
        sync_directory(layout.base)

        if transaction['previous'] is None:
            require(original_identity(layout, layout.public) == transaction['originalPublic']
                    and not present(layout.original), 'Original public changed before preservation')
            os.rename(layout.public, layout.original)
            sync_directory(layout.bootstrap)
            sync_directory(layout.base)
        else:
            checked_pointer(layout, transaction['previous']['releaseId'])

        os.replace(temporary, layout.public)
        sync_directory(layout.base)
        checked_pointer(layout, transaction['target']['releaseId'])
        transaction['phase'] = 'switched'
        persist_transaction(layout, transaction, replace=True)
        return transaction


def main() -> int:
    """Fixed root-only production paths and a read-only preflight."""
    import grp
    import json
    import pwd
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', required=True)
    kind = parser.add_mutually_exclusive_group(required=True)
    kind.add_argument('--synthetic', action='store_true')
    kind.add_argument('--real', action='store_true')
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--archive-sha256', required=True)
    args = parser.parse_args()
    try:
        require(os.getuid() == 0 and os.geteuid() == 0, 'Run as root')
        os.umask(0o077)
        layout = Layout(BASE, QUARANTINE, STATE, BOOTSTRAP, LOCK, 0, 0,
                        grp.getgrnam('psaserv').gr_gid, pwd.getpwnam('osumi').pw_uid)
        result = plan(layout, args.manifest_sha256, args.archive_sha256, synthetic=args.synthetic)
        print(json.dumps(result, indent=2, sort_keys=True))
        print('ACTIVATION INTEGRITY CHECK PASSED')
        if result['missingRequiredFiles']:
            print('NOT READY: Missing required files: ' + ', '.join(result['missingRequiredFiles']))
        else:
            print('MINIMUM FILE CHECK PASSED: HTTP checks still required.')
        print('READ-ONLY: No transaction persisted, no activation or publication authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError) as error:
        print(f'ACTIVATION CHECK FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
