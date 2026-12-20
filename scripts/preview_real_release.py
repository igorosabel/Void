#!/usr/bin/env python3
"""Promote a private real preparation into an inactive release; never switch public or copy bundles."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import tempfile
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_activate import (BASE, BOOTSTRAP, LOCK, QUARANTINE, STATE, Layout,
                              check_layout, present)
from preview_bundles import BUNDLE, inventory
from preview_package import ARCHIVE, HEX, MANIFEST, MAX_MANIFEST, checked_records
from preview_prepare import (MAX_RECEIPT, directory, private_bytes, json_object, digest,
                             materialize, verify_tree, set_web_mode)
from preview_prepare_real import verified_inputs, verify_materialized
from preview_provenance import Selection, matches
from preview_quarantine import write_receipt
from preview_receive import MIN_FREE_BYTES, spool_lock, sync_directory


def require(condition: bool, message: str) -> None:
    """Stop when an inactive release cannot be safely admitted."""
    if not condition:
        raise ValueError(message)


def real_id(manifest_sha: str) -> str:
    """Derive a safe and unambiguous real release name."""
    require(isinstance(manifest_sha, str) and bool(HEX.fullmatch(manifest_sha)), 'Invalid manifest SHA-256')
    return 'real-' + manifest_sha


def evidence_path(layout: Layout) -> Path:
    return layout.state / 'provenance'


def prepared_path(layout: Layout) -> Path:
    return layout.state.parent / 'prepared-real'


def recorded_selection(layout: Layout, manifest_sha: str, archive_sha: str) -> Selection:
    """Read identity from the root-owned evidence for inventory, then revalidate it below."""
    real_id(manifest_sha)
    directory(layout.state, layout.admin_uid, layout.admin_gid, 0o700)
    directory(evidence_path(layout), layout.admin_uid, layout.admin_gid, 0o700)
    data = private_bytes(evidence_path(layout) / (manifest_sha + '.json'), MAX_RECEIPT,
                         layout.admin_uid, layout.admin_gid)
    result = json_object(data)['verification']
    selection = Selection(result['commit'], result['runId'], result['runAttempt'],
                          result['artifactId'], result['manifestSha256'],
                          result['archiveSha256'], result['artifactSha256'], result['event'])
    require(selection.manifest_sha == manifest_sha and selection.archive_sha == archive_sha,
            'Recorded selection differs from release identity')
    return selection


def release_inputs(layout: Layout, selection: Selection):
    """Bind the complete private preparation to root-owned quarantine and provenance."""
    uid, gid = layout.admin_uid, layout.admin_gid
    root = prepared_path(layout)
    directory(root.parent, uid, gid, 0o700)
    directory(root, uid, gid, 0o700)
    require(not any(p.name.startswith('.prepare-') for p in root.iterdir()),
            'Stale real preparation staging; operator review required')
    source = root / real_id(selection.manifest_sha)
    contents, records, metadata = verified_inputs(layout.quarantine, evidence_path(layout),
                                                  selection, uid, gid)
    verify_materialized(source, records, metadata, uid, gid)
    prep_bytes = private_bytes(source / 'prepared.json', MAX_RECEIPT, uid, gid)
    release = dict(metadata, kind='preview-prepared-release', privatePreparationSha256=digest(prep_bytes))
    return contents, records, release


def verify_release_tree(layout: Layout, path: Path, records: dict, expected: dict) -> None:
    """Revalidate the inactive release metadata and web-readable ordinary tree."""
    directory(path, layout.admin_uid, layout.web_gid, 0o750)
    require({p.name for p in path.iterdir()} == {'browser', 'release.json'}, 'Invalid real release inventory')
    actual = json_object(private_bytes(path / 'release.json', MAX_RECEIPT, layout.admin_uid, layout.admin_gid))
    require(set(actual) == set(expected), 'Invalid real release metadata structure')
    matches(actual, expected, 'real release metadata')
    verify_tree(path / 'browser', records, layout.admin_uid, layout.web_gid)


def verified_real_release(layout: Layout, manifest_sha: str, archive_sha: str) -> tuple[dict, dict]:
    """Inventory a real release with full local revalidation, including private preparation."""
    selection = recorded_selection(layout, manifest_sha, archive_sha)
    _, records, expected = release_inputs(layout, selection)
    verify_release_tree(layout, layout.releases / real_id(manifest_sha), records, expected)
    return expected, records


def bundle_preflight(layout: Layout, records: dict, plan: dict) -> dict:
    """Compare prospective bundle bytes to retained pool and all existing verified releases."""
    wanted = {name: record for name, record in records.items() if BUNDLE.fullmatch(name)}
    existing = inventory(layout)
    for name, record in wanted.items():
        require(name not in existing or existing[name] == record,
                f'Bundle name collision with retained pool: {name}')
    from preview_retention import finalized_history
    manifests = {entry['manifestSha256'] for entry in plan['releases']}
    manifests.update(t['target']['manifestSha256']
                     for t in finalized_history(layout, datetime.now(timezone.utc)))
    for sha in sorted(manifests):
        # The complete retention plan just verified these entries under the same lock.
        data = private_bytes(layout.quarantine / sha / 'package' / MANIFEST, MAX_MANIFEST,
                             layout.admin_uid, layout.admin_gid)
        require(digest(data) == sha, 'Existing release manifest changed')
        other = checked_records(json_object(data)['files'])
        for name, record in wanted.items():
            require(name not in other or other[name] == record,
                    f'Bundle name collision with existing release: {name}')
    return {'reused': sorted(set(wanted) & set(existing)),
            'notYetRetained': sorted(set(wanted) - set(existing))}


def promote(layout: Layout, selection: Selection, *, mode: str = 'check',
            reserve_bytes: int = MIN_FREE_BYTES) -> dict:
    """Prepare a separate web-readable release without changing the active pointer or pool."""
    require(mode in ('check', 'promote', 'verify-release'), 'Invalid promotion mode')
    with spool_lock(layout.lock, layout.admin_uid):
        require(not present(layout.transaction), 'Pending activation transaction')
        check_layout(layout)
        # Import late: retention itself uses verified_real_release for mixed inventories.
        from preview_retention import build_plan
        plan = build_plan(layout, datetime.now(timezone.utc))
        target = layout.releases / real_id(selection.manifest_sha)
        if mode != 'verify-release':
            require(not present(target), 'Real release already exists; no overwrite')
        contents, records, metadata = release_inputs(layout, selection)
        bundles = bundle_preflight(layout, records, plan)
        result = {'release': metadata, 'bundles': bundles, 'publicationAuthorized': False}
        if mode == 'verify-release':
            verify_release_tree(layout, target, records, metadata)
            return result
        parents = {p for name in records for p in Path(name).parents}
        space = os.statvfs(layout.releases)
        require(space.f_bavail * space.f_frsize >= reserve_bytes + metadata['totalBytes']
                + MAX_MANIFEST + MAX_RECEIPT + 4096 * (len(records)+len(parents)+4),
                'Insufficient free disk space')
        require(space.f_favail >= len(records)+len(parents)+8, 'Insufficient free inodes')
        with tempfile.TemporaryDirectory(prefix='.prepare-real-', dir=layout.releases) as name:
            staging = Path(name) / 'candidate'
            staging.mkdir(mode=0o700)
            materialize(staging / 'browser', contents[ARCHIVE], records, layout.admin_uid, layout.web_gid)
            write_receipt(staging / 'release.json', metadata)
            set_web_mode(staging, layout.web_gid, 0o750)
            verify_release_tree(layout, staging, records, metadata)
            require(release_inputs(layout, selection) == (contents, records, metadata),
                    'Candidate or evidence changed during promotion')
            sync_directory(staging)
            if mode == 'promote':
                require(not present(target), 'Real release destination appeared')
                os.rename(staging, target)
                sync_directory(layout.releases)
        return result


def main() -> int:
    """Root-only CLI, explicit promotion, no activation or publication."""
    import grp
    import pwd
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expected-commit', required=True)
    parser.add_argument('--run-id', type=int, required=True)
    parser.add_argument('--attempt', type=int, required=True)
    parser.add_argument('--artifact-id', type=int, required=True)
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--archive-sha256', required=True)
    parser.add_argument('--artifact-sha256', required=True)
    parser.add_argument('--event', choices=('push', 'workflow_dispatch'), default='push')
    mode = parser.add_mutually_exclusive_group()
    for flag in ('check', 'promote', 'verify-release'):
        mode.add_argument('--'+flag, action='store_const', const=flag, dest='mode')
    parser.set_defaults(mode='check')
    args = parser.parse_args()
    try:
        require(os.getuid() == 0 and os.geteuid() == 0, 'Run as root')
        os.umask(0o077)
        selection = Selection(args.expected_commit, args.run_id, args.attempt, args.artifact_id,
                              args.manifest_sha256, args.archive_sha256, args.artifact_sha256, args.event)
        layout = Layout(BASE, QUARANTINE, STATE, BOOTSTRAP, LOCK, 0, 0,
                        grp.getgrnam('psaserv').gr_gid, pwd.getpwnam('osumi').pw_uid)
        result = promote(layout, selection, mode=args.mode)
        print(json.dumps(result, indent=2, sort_keys=True))
        print({'check':'REAL RELEASE CHECK PASSED: No retained release.',
               'promote':'REAL RELEASE PROMOTED: Inactive only.',
               'verify-release':'REAL RELEASE INVENTORY VERIFIED'}[args.mode])
        print('No bundle pool or public pointer changes; activation and publication NOT authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError, zipfile.BadZipFile) as error:
        print(f'REAL RELEASE FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
