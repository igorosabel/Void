#!/usr/bin/env python3
"""Root-only mixed activation, operator confirmation and recovery."""
from __future__ import annotations

import argparse
import json
import os
import stat
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_activate import (
    BASE, BOOTSTRAP, LOCK, QUARANTINE, STATE, Layout, activate, check_layout,
    checked_pointer, confirmed, load_private, original_identity, persist_transaction,
    present, require, validate_current, validate_release_metadata, verified_identity,
)
from preview_prepare import directory
from preview_quarantine import write_receipt
from preview_receive import spool_lock, sync_directory

PHASES = {'intent', 'switched', 'confirming', 'reverting', 'confirmed', 'reverted'}


def current_record(transaction: dict) -> dict:
    """Derive the exact confirmed state from a transaction."""
    target = transaction['target']
    return {
        'schemaVersion': 1, 'kind': 'preview-current',
        'operationId': transaction['operationId'], 'releaseId': target['releaseId'],
        'manifestSha256': target['manifestSha256'], 'archiveSha256': target['archiveSha256'],
        'publicationAuthorized': False,
    }


def observed_current(layout: Layout) -> dict | None:
    """Read protected state without presuming the pointer matches it."""
    if not present(layout.current):
        return None
    value = load_private(layout.current, layout)
    validate_current(value)
    return value


def valid_identity(value: object, layout: Layout) -> None:
    """Require the original directory identity recorded before the switch."""
    require(isinstance(value, dict) and set(value) == {'device', 'inode', 'uid', 'gid', 'mode'}
            and all(type(v) is int for v in value.values())
            and value['device'] == layout.base.stat().st_dev and value['inode'] > 0
            and value['uid'] == layout.subscription_uid and value['gid'] == layout.web_gid
            and value['mode'] == 0o750, 'Invalid original public identity')


def read_transaction(layout: Layout, operation_id: int) -> dict:
    """Validate all journal fields used to decide a recovery action."""
    require(type(operation_id) is int and 1 <= operation_id <= 999999999999,
            'Invalid operation ID')
    check_layout(layout, recovering=True)
    require(present(layout.transaction), 'No pending transaction')
    t = load_private(layout.transaction, layout)
    fields = {'schemaVersion', 'kind', 'operationId', 'phase', 'previous',
              'originalPublic', 'target', 'missingRequiredFiles', 'publicationAuthorized'}
    if t.get('phase') in ('confirmed', 'reverted'):
        fields.add('finishedAt')
    if t.get('phase') in ('confirming', 'confirmed'):
        fields.add('operatorHttpChecked')
        require(t.get('operatorHttpChecked') is True, 'Missing operator HTTP attestation')
    require(set(t) == fields and type(t['schemaVersion']) is int and t['schemaVersion'] == 1
            and t['kind'] == 'preview-activation-transaction'
            and type(t['operationId']) is int and t['operationId'] == operation_id
            and isinstance(t['phase'], str) and t['phase'] in PHASES
            and t['missingRequiredFiles'] == [] and t['publicationAuthorized'] is False,
            'Invalid or different activation transaction')
    if 'finishedAt' in t:
        require(isinstance(t['finishedAt'], str) and bool(t['finishedAt']), 'Invalid final timestamp')
    target = t['target']
    validate_release_metadata(target)
    previous = t['previous']
    if previous is None:
        valid_identity(t['originalPublic'], layout)
    else:
        require(isinstance(previous, dict), 'Invalid previous state')
        validate_current(previous)
        require(previous['operationId'] < operation_id
                and previous['releaseId'] != target['releaseId']
                and t['originalPublic'] is None, 'Invalid previous transition')
    directory(layout.bootstrap, layout.admin_uid, layout.admin_gid, 0o700)
    require(not any(p.name != layout.original.name for p in layout.bootstrap.iterdir()),
            'Unexpected bootstrap entries')
    return t


def root_link(layout: Layout, path: Path, release_id: str) -> None:
    """Require an exact administrative link, never accept a guessed destination."""
    info = path.lstat()
    require(stat.S_ISLNK(info.st_mode) and info.st_uid == layout.admin_uid
            and os.readlink(path) == str(layout.releases / release_id / 'browser'),
            f'Unexpected link: {path.name}')


def temporary_links(layout: Layout, t: dict) -> tuple[Path, Path]:
    """Accept only the two expected journal-owned temporary link names."""
    next_link = layout.base / f'.public-next-{t["operationId"]}'
    back_link = layout.base / f'.public-next-{t["operationId"]}-rollback'
    require(not any(p.name.startswith('.public-next-') and p not in (next_link, back_link)
                    for p in layout.base.iterdir()), 'Unexpected temporary activation link')
    if present(next_link):
        root_link(layout, next_link, t['target']['releaseId'])
    if present(back_link):
        require(t['previous'] is not None, 'Unexpected bootstrap rollback link')
        root_link(layout, back_link, t['previous']['releaseId'])
    return next_link, back_link


def pointer_state(layout: Layout, t: dict) -> str:
    """Classify only known pointer states and verify original directory identity."""
    path = layout.public
    previous = t['previous']
    if present(path):
        info = path.lstat()
        if stat.S_ISLNK(info.st_mode):
            require(info.st_uid == layout.admin_uid, 'Unexpected public link owner')
            target = os.readlink(path)
            if target == str(layout.releases / t['target']['releaseId'] / 'browser'):
                result = 'target'
            elif previous and target == str(layout.releases / previous['releaseId'] / 'browser'):
                result = 'previous'
            else:
                raise ValueError('Public points to an unrelated target')
        else:
            require(previous is None
                    and original_identity(layout, path) == t['originalPublic'],
                    'Unexpected original public directory')
            result = 'original'
    else:
        require(previous is None, 'Public missing during ordinary switch')
        result = 'missing'

    if previous is None:
        if result == 'original':
            require(not present(layout.original), 'Original public appears in two locations')
        else:
            require(present(layout.original)
                    and original_identity(layout, layout.original) == t['originalPublic'],
                    'Preserved original public identity differs')
    else:
        original_identity(layout, layout.original)
    return result


def atomic_record(layout: Layout, path: Path, value: dict) -> None:
    """Write a private JSON record durably without exposing partial bytes."""
    with tempfile.TemporaryDirectory(prefix='.activation-', dir=layout.state) as tmp:
        staged = Path(tmp) / 'record.json'
        write_receipt(staged, value)
        os.replace(staged, path)
        sync_directory(path.parent)
    sync_directory(layout.state)


def phase(layout: Layout, t: dict, value: str) -> None:
    """Persist a decision before applying its effects."""
    t['phase'] = value
    if value in ('confirmed', 'reverted'):
        t['finishedAt'] = datetime.now(timezone.utc).isoformat()
    persist_transaction(layout, t, replace=True)


def finish(layout: Layout, t: dict) -> None:
    """Archive the final decision before clearing the pending transaction."""
    require(t['phase'] in ('confirmed', 'reverted'), 'Cannot archive an unfinished operation')
    history = layout.state / 'operations'
    if not present(history):
        history.mkdir(mode=0o700)
        sync_directory(layout.state)
    directory(history, layout.admin_uid, layout.admin_gid, 0o700)
    archive = history / f'{t["operationId"]:012d}.json'
    if present(archive):
        require(load_private(archive, layout) == t, 'Operation history differs; review required')
    else:
        atomic_record(layout, archive, t)
    # Re-sync even when resuming an archive write whose durability was uncertain.
    sync_directory(history)
    layout.transaction.unlink()
    sync_directory(layout.state)


def confirm(layout: Layout, operation_id: int, *, expected_synthetic: bool | None = None) -> dict:
    """Confirm only after explicit operator HTTP checks; resume a persisted decision."""
    with spool_lock(layout.lock, layout.admin_uid):
        t = read_transaction(layout, operation_id)
        require(expected_synthetic is None or t['target']['synthetic'] is expected_synthetic,
                'Transaction target type differs from requested mode')
        require(t['phase'] in ('switched', 'confirming', 'confirmed'),
                'Transaction cannot be confirmed; use recovery for an interrupted switch')
        next_link, back_link = temporary_links(layout, t)
        require(not present(next_link) and not present(back_link), 'Temporary link remains')
        require(pointer_state(layout, t) == 'target', 'Target is not active')
        target = t['target']
        verified, missing = verified_identity(layout, target['releaseId'], target['manifestSha256'], target['archiveSha256'])
        require(verified == target and not missing, 'Target release verification changed')
        if not target['synthetic']:
            from preview_bundles import switch_plan
            _, _, missing_bundles = switch_plan(layout, t, reserve_bytes=0)
            require(not missing_bundles, 'Retained bundles missing before confirmation')
        actual = observed_current(layout)
        expected = current_record(t)
        if t['phase'] == 'switched':
            require(actual == t['previous'], 'Confirmed state changed before acceptance')
            t['operatorHttpChecked'] = True
            phase(layout, t, 'confirming')
        else:
            require(actual == t['previous'] or actual == expected, 'Unexpected confirmed state')
        if t['phase'] == 'confirmed':
            require(actual == expected, 'Final confirmation record missing')
        else:
            if actual != expected:
                atomic_record(layout, layout.current, expected)
            sync_directory(layout.state)
            phase(layout, t, 'confirmed')
        finish(layout, t)
        return t


def revert(layout: Layout, operation_id: int, *, expected_synthetic: bool | None = None) -> dict:
    """Return a provisional switch to the prior confirmed release or original directory."""
    with spool_lock(layout.lock, layout.admin_uid):
        t = read_transaction(layout, operation_id)
        require(expected_synthetic is None or t['target']['synthetic'] is expected_synthetic,
                'Transaction target type differs from requested mode')
        require(t['phase'] in ('intent', 'switched', 'reverting', 'reverted'),
                'A confirmation decision is already persisted; resume confirmation')
        require(observed_current(layout) == t['previous'], 'Confirmed state changed')
        next_link, back_link = temporary_links(layout, t)
        observed = pointer_state(layout, t)
        previous = t['previous']
        if previous is not None:
            _, missing = verified_identity(layout, previous['releaseId'], previous['manifestSha256'], previous['archiveSha256'])
            require(not missing, 'Previous release lacks required files')
        if t['phase'] == 'reverted':
            require(observed == ('previous' if previous else 'original')
                    and not present(next_link) and not present(back_link),
                    'Final recovery state differs')
        else:
            if t['phase'] != 'reverting':
                phase(layout, t, 'reverting')

            if previous is None:
                if observed == 'target':
                    root_link(layout, layout.public, t['target']['releaseId'])
                    layout.public.unlink()
                    sync_directory(layout.base)
                if observed != 'original':
                    require(not present(layout.public)
                            and original_identity(layout, layout.original) == t['originalPublic'],
                            'Cannot restore original public safely')
                    os.rename(layout.original, layout.public)
                    sync_directory(layout.bootstrap)
                    sync_directory(layout.base)
            elif observed == 'target':
                if not present(back_link):
                    os.symlink(str(layout.releases / previous['releaseId'] / 'browser'), back_link)
                    sync_directory(layout.base)
                root_link(layout, back_link, previous['releaseId'])
                root_link(layout, layout.public, t['target']['releaseId'])
                os.replace(back_link, layout.public)
                sync_directory(layout.base)

            require(pointer_state(layout, t) == ('previous' if previous else 'original'),
                    'Recovery did not restore expected pointer')
            # Remove only the two journal-owned links after checking their target.
            temporary_links(layout, t)
            for path in (next_link, back_link):
                if present(path):
                    path.unlink()
            sync_directory(layout.base)
            sync_directory(layout.bootstrap)
            phase(layout, t, 'reverted')
        finish(layout, t)
        return t


def status(layout: Layout) -> dict:
    """Observe the actual pointer and private journal without changing either."""
    with spool_lock(layout.lock, layout.admin_uid):
        check_layout(layout, recovering=True)
        if not present(layout.transaction):
            check_layout(layout)
            value = confirmed(layout)
            return {'current': value, 'pending': None,
                    'public': 'original' if value is None else 'confirmed'}
        raw = load_private(layout.transaction, layout)
        t = read_transaction(layout, raw['operationId'])
        temporary_links(layout, t)
        return {'current': observed_current(layout), 'pending': t,
                'public': pointer_state(layout, t)}


def main() -> int:
    """Fixed root-only mixed commands; confirmation explicitly attests operator checks."""
    import grp
    import pwd
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--status', action='store_true')
    action.add_argument('--activate', action='store_true',
                        help='Provisional activation of the explicitly selected release type')
    action.add_argument('--confirm', action='store_true')
    action.add_argument('--revert', action='store_true')
    kind = parser.add_mutually_exclusive_group(required=True)
    kind.add_argument('--synthetic', action='store_true')
    kind.add_argument('--real', action='store_true')
    kind.add_argument('--mixed', action='store_true', help='Read-only status across both release types')
    parser.add_argument('--manifest-sha256')
    parser.add_argument('--archive-sha256')
    parser.add_argument('--operation-id', type=int)
    parser.add_argument('--http-checked', action='store_true',
                        help='Operator confirms independent authenticated and anonymous HTTP checks')
    args = parser.parse_args()
    try:
        require(os.getuid() == 0 and os.geteuid() == 0, 'Run as root')
        os.umask(0o077)
        layout = Layout(BASE, QUARANTINE, STATE, BOOTSTRAP, LOCK, 0, 0,
                        grp.getgrnam('psaserv').gr_gid, pwd.getpwnam('osumi').pw_uid)
        require(not args.mixed or args.status, 'Mixed mode is status only')
        if args.activate:
            require(args.manifest_sha256 is not None and args.archive_sha256 is not None
                    and args.operation_id is None and not args.http_checked, 'Invalid activation arguments')
            result = activate(layout, args.manifest_sha256, args.archive_sha256, synthetic=args.synthetic)
            message = 'PROVISIONALLY ACTIVATED: HTTP checks and explicit confirmation required.'
        else:
            require(args.manifest_sha256 is None and args.archive_sha256 is None, 'Unexpected hashes')
            if args.status:
                require(args.operation_id is None and not args.http_checked, 'Invalid status arguments')
                result = status(layout)
                message = 'STATUS CHECK PASSED: No changes.'
            else:
                require(args.operation_id is not None, 'Explicit operation ID required')
                if args.confirm:
                    require(args.http_checked, 'Explicit operator HTTP confirmation required')
                    result = confirm(layout, args.operation_id, expected_synthetic=args.synthetic)
                    message = 'ACTIVATION CONFIRMED: Operator HTTP attestation recorded.'
                else:
                    require(not args.http_checked, 'Unexpected HTTP attestation')
                    result = revert(layout, args.operation_id, expected_synthetic=args.synthetic)
                    message = 'TRANSACTION REVERTED: Recheck HTTP independently.'
        print(json.dumps(result, indent=2, sort_keys=True))
        print(message)
        print('Private preview only: Public publication NOT authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError) as error:
        print(f'DEPLOYMENT FAILED: {error}; inspect state before retry', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
