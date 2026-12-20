#!/usr/bin/env python3
"""Explicit retention plan; retire only verified, expired synthetic resources."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import stat
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_activate import (
    BASE, BOOTSTRAP, LOCK, QUARANTINE, STATE, Layout, check_layout, confirmed,
    load_private, present, synthetic_id, verified_release, validate_release_metadata,
)
from preview_bundles import BUNDLE, inventory, pool_path
from preview_package import ARCHIVE, HEX, MANIFEST, MAX_MANIFEST, checked_records, verify_package
from preview_prepare import check_receipt, digest, directory, json_object, private_bytes, MAX_RECEIPT
from preview_quarantine import SYNTHETIC_COMMIT, write_receipt
from preview_receive import spool_lock, sync_directory
from preview_recover import current_record
from preview_transport import MAX_ARCHIVE

WINDOW = timedelta(days=7)
KEEP_CONFIRMED = 3


class RetentionError(ValueError):
    """The retention plan is incomplete or unsafe to apply."""


def require(condition: bool, message: str) -> None:
    """Reject ambiguous state instead of deleting evidence."""
    if not condition:
        raise RetentionError(message)


def canonical(value: dict) -> bytes:
    """Stable digest independent of execution time and display formatting."""
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode('ascii')


def finalized_history(layout: Layout, now: datetime) -> list[dict]:
    """Read contiguous finalized operations and reject clock/history ambiguity."""
    history = layout.state / 'operations'
    if not present(history):
        return []
    directory(history, layout.admin_uid, layout.admin_gid, 0o700)
    result = []
    previous = None
    last_time = None
    for number, path in enumerate(sorted(history.iterdir()), start=1):
        require(path.name == f'{number:012d}.json', 'Operation history is not contiguous')
        t = load_private(path, layout)
        phase = t.get('phase')
        fields = {'schemaVersion', 'kind', 'operationId', 'phase', 'previous', 'originalPublic',
                  'target', 'missingRequiredFiles', 'publicationAuthorized', 'finishedAt'}
        if phase == 'confirmed':
            fields.add('operatorHttpChecked')
            require(t.get('operatorHttpChecked') is True, 'Missing HTTP attestation')
        require(set(t) == fields and type(t['schemaVersion']) is int and t['schemaVersion'] == 1
                and t['kind'] == 'preview-activation-transaction'
                and type(t['operationId']) is int and t['operationId'] == number
                and phase in ('confirmed', 'reverted') and t['previous'] == previous
                and t['publicationAuthorized'] is False and t['missingRequiredFiles'] == [],
                'Inconsistent finalized operation')
        target = t['target']
        validate_release_metadata(target)
        require(previous is None or previous['releaseId'] != target['releaseId'],
                'Invalid historical release')
        at = datetime.fromisoformat(t['finishedAt'])
        require(at.tzinfo is not None and at.utcoffset() == timedelta(0)
                and at <= now and (last_time is None or at >= last_time),
                'Unexpected operation timestamp; review clock')
        last_time = at
        if phase == 'confirmed':
            previous = current_record(t)
        result.append(t)
    return result


def historical_records(layout: Layout, metadata: dict) -> dict:
    """Revalidate the root-private evidence even when its release was retired."""
    sha = metadata['manifestSha256']
    release_id = synthetic_id(sha)
    require(metadata['releaseId'] == release_id, 'Invalid release identifier')
    archive_sha = metadata['archiveSha256']
    require(isinstance(archive_sha, str) and bool(HEX.fullmatch(archive_sha)), 'Invalid archive hash')
    candidate = layout.quarantine / sha
    package = candidate / 'package'
    for path in (candidate, package):
        directory(path, layout.admin_uid, layout.admin_gid, 0o700)
    require({p.name for p in candidate.iterdir()} == {'package', 'receipt.json', 'raw'}
            and stat.S_ISDIR((candidate / 'raw').lstat().st_mode), 'Incomplete quarantine retirement')
    require({p.name for p in package.iterdir()} == {MANIFEST, ARCHIVE}, 'Invalid private package')
    manifest_data = private_bytes(package / MANIFEST, MAX_MANIFEST, layout.admin_uid, layout.admin_gid)
    archive = private_bytes(package / ARCHIVE, MAX_ARCHIVE, layout.admin_uid, layout.admin_gid)
    receipt_data = private_bytes(candidate / 'receipt.json', MAX_RECEIPT,
                                 layout.admin_uid, layout.admin_gid)
    require(digest(manifest_data) == sha and digest(archive) == archive_sha,
            'Historical package hash mismatch')
    manifest = verify_package(package, expected_commit=SYNTHETIC_COMMIT, require_clean=True)
    require(manifest == json_object(manifest_data)
            and manifest['source']['version'] == '0.0.0-synthetic'
            and manifest['source']['lockSha256'] == '0' * 64, 'Invalid historical package')
    check_receipt(json_object(receipt_data), manifest, sha, archive_sha)
    expected = {
        'schemaVersion': 1, 'kind': 'preview-prepared-release', 'releaseId': release_id,
        'sourceCommit': SYNTHETIC_COMMIT, 'synthetic': True, 'manifestSha256': sha,
        'archiveSha256': archive_sha, 'quarantineReceiptSha256': digest(receipt_data),
        'fileCount': manifest['fileCount'], 'totalBytes': manifest['totalBytes'],
        'sourceProvenanceVerified': False, 'publicationAuthorized': False,
    }
    require(canonical(metadata) == canonical(expected), 'Historical release metadata differs')
    return checked_records(manifest['files'])


def build_plan(layout: Layout, now: datetime) -> dict:
    """Called under the shared lock; no file changes."""
    require(now.tzinfo is not None, 'Timezone-aware clock required')
    require(not present(layout.transaction), 'Pending activation transaction')
    check_layout(layout)
    current = confirmed(layout)
    history = finalized_history(layout, now)
    last = next((current_record(t) for t in reversed(history) if t['phase'] == 'confirmed'), None)
    require(last == current, 'Confirmed state and operation history differ')
    metadata: dict[str, dict] = {}
    seen: dict[str, datetime] = {}
    accepted: list[str] = []
    rejected = set()
    for t in history:
        target = t['target']
        release_id = target['releaseId']
        require(release_id not in metadata or canonical(metadata[release_id]) == canonical(target),
                'Historical release identity collision')
        metadata[release_id] = target
        at = datetime.fromisoformat(t['finishedAt'])
        seen[release_id] = at
        if t['previous'] is not None:
            seen[t['previous']['releaseId']] = at
        if t['phase'] == 'confirmed':
            accepted.append(release_id)
        else:
            rejected.add(release_id)
    keep = list(dict.fromkeys(reversed(accepted)))[:KEEP_CONFIRMED]
    if current:
        require(bool(keep) and keep[0] == current['releaseId'], 'Active release missing from history')

    existing = set()
    real_records = {}
    for path in sorted(layout.releases.iterdir()):
        if path.name.startswith('real-'):
            from preview_real_release import real_id, verified_real_release
            sha = path.name[5:]
            require(path.name == real_id(sha), 'Invalid real release identity')
            directory(path, layout.admin_uid, layout.web_gid, 0o750)
            record = load_private(path / 'release.json', layout)
            verified, records = verified_real_release(layout, sha, record['archiveSha256'])
            require(verified['releaseId'] == path.name and (path.name not in metadata
                    or canonical(metadata[path.name]) == canonical(verified)),
                    'Real release identity differs from history')
            metadata[path.name] = verified
            real_records[path.name] = records
            existing.add(path.name)
            continue
        require(path.name.startswith('synthetic-') and path.name == synthetic_id(path.name[10:]),
                f'Unexpected release entry: {path.name}')
        directory(path, layout.admin_uid, layout.web_gid, 0o750)
        record = load_private(path / 'release.json', layout)
        verified, _ = verified_release(layout, record['manifestSha256'], record['archiveSha256'])
        require(verified['releaseId'] == path.name and (path.name not in metadata
                or canonical(metadata[path.name]) == canonical(verified)), 'Release identity differs')
        metadata[path.name] = verified
        existing.add(path.name)

    reasons: dict[str, list[str]] = {}
    references: dict[str, dict[str, dict]] = {}
    for release_id, record in sorted(metadata.items()):
        if record['synthetic'] is False:
            require(release_id in real_records, 'Protected historical real release is missing')
        records = real_records[release_id] if release_id in real_records else historical_records(layout, record)
        why = ['real-release-protected'] if release_id in real_records else []
        if release_id in keep:
            why.append('active-or-two-previous')
        if release_id in rejected:
            why.append('rejected-operation')
        if release_id not in seen:
            why.append('never-finalized')
        elif now - seen[release_id] < WINDOW:
            why.append('seven-day-window')
        if release_id not in accepted:
            why.append('not-confirmed')
        reasons[release_id] = why
        if why and release_id in seen:
            require(release_id in existing, 'Protected historical release is missing')
        for name, file in records.items():
            if BUNDLE.fullmatch(name):
                references.setdefault(name, {})[release_id] = file

    require(pool_path(layout).is_dir(), 'Bundle pool not initialized')
    pool = inventory(layout)
    # A missing referenced bundle is tolerated for never-activated fixtures only.
    for name, refs in references.items():
        if any(rid in real_records for rid in refs):
            first = next(iter(refs.values()))
            require(all(record == first for record in refs.values()), f'Bundle provenance collision: {name}')
        historical = {rid: rec for rid, rec in refs.items() if rid in seen}
        if name not in pool:
            require(not any(reasons[rid] for rid in historical),
                    f'Protected historical bundle missing: {name}')
    release_plan = []
    for rid in sorted(existing):
        release_plan.append({'releaseId': rid, 'manifestSha256': metadata[rid]['manifestSha256'],
                             'archiveSha256': metadata[rid]['archiveSha256'],
                             'totalBytes': metadata[rid]['totalBytes'],
                             'lastObserved': seen[rid].isoformat() if rid in seen else None,
                             'reasons': reasons[rid], 'eligible': not reasons[rid]})
    bundle_plan = []
    for name, record in sorted(pool.items()):
        refs = references.get(name, {})
        require(all(file == record for file in refs.values()), f'Bundle provenance collision: {name}')
        why = []
        if not refs:
            why.append('no-verified-reference')
        if any(reasons[rid] for rid in refs):
            why.append('protected-release-reference')
        bundle_plan.append({'name': name, **record, 'references': sorted(refs),
                            'reasons': why, 'eligible': not why})
    return {
        'schemaVersion': 1, 'kind': 'synthetic-retention-plan', 'retentionDays': 7,
        'current': current, 'historySha256': digest(canonical({'operations': history})),
        'releases': release_plan, 'bundles': bundle_plan, 'publicationAuthorized': False,
    }


def plan_digest(value: dict) -> str:
    """Return a review token for the exact proposed actions and evidence."""
    return hashlib.sha256(canonical(value)).hexdigest()


def apply_plan(layout: Layout, value: dict, expected: str) -> dict:
    """Recompute before calling under lock; explicitly remove only eligible content.

    Staging is private and journaled. Unexpected interruption blocks activation
    and further cleanup; operator review is required, never a blind retry.
    """
    require(isinstance(expected, str) and bool(HEX.fullmatch(expected))
            and plan_digest(value) == expected, 'Retention plan changed; review again')
    releases = [p for p in value['releases'] if p['eligible']]
    bundles = [p for p in value['bundles'] if p['eligible']]
    require(all(p['releaseId'] == synthetic_id(p['manifestSha256']) for p in releases),
            'Only synthetic releases can be retired in this phase')
    if not releases and not bundles:
        return {'removedReleases': 0, 'removedBundles': 0}
    history = layout.state / 'retention-history'
    if not present(history):
        history.mkdir(mode=0o700)
        sync_directory(layout.state)
    directory(history, layout.admin_uid, layout.admin_gid, 0o700)
    receipt = history / f'{expected}.json'
    require(not present(receipt), 'Retention plan already recorded')
    staging = Path(tempfile.mkdtemp(prefix='.retirement-', dir=layout.state))
    write_receipt(staging / 'plan.json', value)
    (staging / 'releases').mkdir(mode=0o700)
    (staging / 'bundles').mkdir(mode=0o700)
    for path in (staging / 'releases', staging / 'bundles', staging, layout.state):
        sync_directory(path)
    # Entire release directories are retired atomically from the web layout.
    for item in releases:
        rid = item['releaseId']
        require(rid == synthetic_id(item['manifestSha256']), 'Unsafe release identity')
        verified_release(layout, item['manifestSha256'], item['archiveSha256'])
        os.rename(layout.releases / rid, staging / 'releases' / rid)
        sync_directory(layout.releases)
        sync_directory(staging / 'releases')
    # Pool files are checked again; all references were proven unprotected.
    from preview_bundles import file_record
    for item in bundles:
        name = item['name']
        require(bool(BUNDLE.fullmatch(name)), 'Unsafe bundle name')
        path = pool_path(layout) / name
        require(file_record(path, layout) == {'bytes': item['bytes'], 'sha256': item['sha256']},
                'Bundle changed during cleanup')
        os.rename(path, staging / 'bundles' / name)
        sync_directory(pool_path(layout))
        sync_directory(staging / 'bundles')
    # No recursive deletion of any caller-selected or public path.
    shutil.rmtree(staging / 'releases')
    shutil.rmtree(staging / 'bundles')
    sync_directory(staging)
    result = {'removedReleases': len(releases), 'removedBundles': len(bundles)}
    write_receipt(receipt, {'planSha256': expected, **result,
                           'releases': releases, 'bundles': bundles,
                           'finishedAt': datetime.now(timezone.utc).isoformat()})
    sync_directory(history)
    (staging / 'plan.json').unlink()
    staging.rmdir()
    sync_directory(layout.state)
    return result


def execute(layout: Layout, *, expected: str | None = None, now: datetime | None = None) -> tuple[dict, str, dict | None]:
    """Recompute the complete plan on every invocation, under the shared lock."""
    with spool_lock(layout.lock, layout.admin_uid):
        value = build_plan(layout, now or datetime.now(timezone.utc))
        return value, plan_digest(value), None if expected is None else apply_plan(layout, value, expected)


def main() -> int:
    """Root-only synthetic retention; default is read-only."""
    import grp
    import pwd
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--plan', action='store_true')
    action.add_argument('--apply', action='store_true')
    parser.add_argument('--synthetic', action='store_true', required=True)
    parser.add_argument('--expected-plan-sha256')
    args = parser.parse_args()
    try:
        require(os.getuid() == 0 and os.geteuid() == 0, 'Run as root')
        require(args.apply == (args.expected_plan_sha256 is not None), 'Explicit reviewed plan SHA-256 required for apply')
        os.umask(0o077)
        layout = Layout(BASE, QUARANTINE, STATE, BOOTSTRAP, LOCK, 0, 0,
                        grp.getgrnam('psaserv').gr_gid, pwd.getpwnam('osumi').pw_uid)
        value, token, result = execute(layout, expected=args.expected_plan_sha256)
        print(json.dumps(value, indent=2, sort_keys=True))
        print(f'Plan SHA-256: {token}')
        print(f'Eligible releases: {sum(item["eligible"] for item in value["releases"])}')
        print(f'Eligible bundles: {sum(item["eligible"] for item in value["bundles"])}')
        if result is None:
            print('RETENTION PLAN PASSED: No files removed.')
        else:
            print(json.dumps(result, sort_keys=True))
            print('RETENTION APPLY PASSED')
        return 0
    except (OSError, ValueError, TypeError, KeyError, RuntimeError) as error:
        print(f'RETENTION FAILED: {error}; inspect state before retry', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
