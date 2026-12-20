#!/usr/bin/env python3
"""Materialize a provenance-verified real candidate in root-private staging, never activate."""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import sys
import tempfile
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_package import MANIFEST, ARCHIVE, MAX_MANIFEST, checked_records
from preview_prepare import MAX_RECEIPT, directory, private_bytes, json_object, digest, materialize, verify_tree
from preview_provenance import Selection, verification_record, matches
from preview_quarantine import QUARANTINE, write_receipt
from preview_receive import LOCK, MIN_FREE_BYTES, spool_lock, sync_directory
from preview_server_provenance import ADMIN, EVIDENCE, quarantine_snapshot

PREPARED = ADMIN / 'prepared-real'
REQUIRED = {'index.html', 'app-shell.html'}


def require(condition: bool, message: str) -> None:
    """Reject missing or inconsistent preparation prerequisites."""
    if not condition:
        raise ValueError(message)


def timestamp(value: str) -> datetime:
    """Accept an explicit UTC timestamp, rejecting naive or future times."""
    require(isinstance(value, str), 'Invalid evidence timestamp')
    at = datetime.fromisoformat(value)
    require(at.tzinfo is not None and at.utcoffset() == timedelta(0)
            and at <= datetime.now(timezone.utc), 'Invalid evidence timestamp')
    return at


def verified_inputs(quarantine: Path, evidence: Path, selection: Selection, uid: int, gid: int):
    """Revalidate the imported bytes and independent, administrator-owned provenance receipt."""
    directory(evidence.parent, uid, gid, 0o700)
    directory(evidence, uid, gid, 0o700)
    require(not any(p.name.startswith('.provenance-') for p in evidence.iterdir()),
            'Stale provenance staging; operator review required')
    contents, original = quarantine_snapshot(quarantine, selection, uid, gid)
    manifest = json_object(contents[MANIFEST])
    require(manifest['source']['version'] != '0.0.0-synthetic'
            and manifest['source']['lockSha256'] != '0' * 64, 'Not a real source identity')
    evidence_path = evidence / (selection.manifest_sha + '.json')
    require(os.path.lexists(evidence_path), 'Server provenance evidence is missing')
    data = private_bytes(evidence_path, MAX_RECEIPT, uid, gid)
    receipt = json_object(data)
    expected = {
        'schemaVersion': 1, 'kind': 'preview-server-provenance',
        'quarantineReceiptSha256': digest(original),
        'sourceProvenanceVerified': True, 'publicationAuthorized': False,
    }
    require(set(receipt) == set(expected) | {'verifiedAt', 'verification'},
            'Invalid server provenance receipt structure')
    matches(receipt, expected, 'server provenance receipt')
    result = receipt['verification']
    expected_result = verification_record(selection)
    require(isinstance(result, dict) and set(result) == set(expected_result),
            'Invalid verification result structure')
    matches(result, expected_result, 'verification result')
    require(timestamp(receipt['verifiedAt']) >= timestamp(json_object(original)['verifiedAt']),
            'Provenance evidence predates quarantine import')
    records = checked_records(manifest['files'])
    require(REQUIRED <= set(records), 'Missing required preview shell files')
    metadata = {
        'schemaVersion': 1, 'kind': 'preview-prepared-real',
        'releaseId': 'real-' + selection.manifest_sha,
        'sourceCommit': selection.commit, 'synthetic': False,
        'manifestSha256': selection.manifest_sha, 'archiveSha256': selection.archive_sha,
        'quarantineReceiptSha256': digest(original),
        'provenanceReceiptSha256': digest(data),
        'fileCount': manifest['fileCount'], 'totalBytes': manifest['totalBytes'],
        'sourceProvenanceVerified': True, 'publicationAuthorized': False,
    }
    return contents, records, metadata


def verify_materialized(destination: Path, records: dict, expected: dict, uid: int, gid: int) -> None:
    """Require the prepared directory to match the verified bytes and receipt bindings."""
    directory(destination, uid, gid, 0o700)
    require({p.name for p in destination.iterdir()} == {'browser', 'prepared.json'},
            'Invalid real preparation inventory')
    actual = json_object(private_bytes(destination / 'prepared.json', MAX_RECEIPT, uid, gid))
    require(set(actual) == set(expected), 'Invalid real preparation metadata structure')
    matches(actual, expected, 'real preparation metadata')
    verify_tree(destination / 'browser', records, uid, gid)


def prepare_real(quarantine: Path, evidence: Path, prepared: Path, lock: Path, selection: Selection,
                 *, uid: int = 0, gid: int = 0, reserve_bytes: int = MIN_FREE_BYTES,
                 mode: str = 'check') -> dict:
    """Check, retain or reverify a root-private real preparation under the shared lock."""
    require(mode in ('check', 'prepare', 'verify-prepared'), 'Invalid preparation mode')
    with spool_lock(lock, uid):
        directory(prepared.parent, uid, gid, 0o700)
        directory(prepared, uid, gid, 0o700)
        require(not any(p.name.startswith('.prepare-') for p in prepared.iterdir()),
                'Stale real preparation staging; operator review required')
        destination = prepared / ('real-' + selection.manifest_sha)
        if mode != 'verify-prepared':
            require(not os.path.lexists(destination), 'Real preparation already exists; no overwrite')
        contents, records, metadata = verified_inputs(quarantine, evidence, selection, uid, gid)
        if mode == 'verify-prepared':
            verify_materialized(destination, records, metadata, uid, gid)
            return metadata
        parents = {p for name in records for p in Path(name).parents}
        space = os.statvfs(prepared)
        require(space.f_bavail * space.f_frsize >= reserve_bytes + metadata['totalBytes']
                + MAX_MANIFEST + MAX_RECEIPT + 4096 * (len(records)+len(parents)+4),
                'Insufficient free disk space')
        require(space.f_favail >= len(records)+len(parents)+8, 'Insufficient free inodes')
        with tempfile.TemporaryDirectory(prefix='.prepare-', dir=prepared) as temporary:
            staging = Path(temporary) / 'candidate'
            staging.mkdir(mode=0o700)
            materialize(staging / 'browser', contents[ARCHIVE], records, uid, gid)
            write_receipt(staging / 'prepared.json', metadata)
            verify_materialized(staging, records, metadata, uid, gid)
            after_contents, after_records, after_metadata = verified_inputs(
                quarantine, evidence, selection, uid, gid)
            require((after_contents, after_records, after_metadata) == (contents, records, metadata),
                    'Candidate or evidence changed during preparation')
            sync_directory(staging)
            if mode == 'prepare':
                require(not os.path.lexists(destination), 'Real preparation destination appeared')
                os.rename(staging, destination)
                sync_directory(prepared)
        return metadata


def main() -> int:
    """Root-only CLI using fixed private paths; no public pointer or release changes."""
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
    mode.add_argument('--check', action='store_const', const='check', dest='mode')
    mode.add_argument('--prepare', action='store_const', const='prepare', dest='mode')
    mode.add_argument('--verify-prepared', action='store_const', const='verify-prepared', dest='mode')
    parser.set_defaults(mode='check')
    args = parser.parse_args()
    try:
        require(os.getuid() == 0 and os.geteuid() == 0, 'Run as root')
        os.umask(0o077)
        directory(ADMIN, 0, 0, 0o700)
        selection = Selection(args.expected_commit, args.run_id, args.attempt, args.artifact_id,
                              args.manifest_sha256, args.archive_sha256, args.artifact_sha256, args.event)
        result = prepare_real(QUARANTINE, EVIDENCE, PREPARED, LOCK, selection, mode=args.mode)
        print(json.dumps(result, indent=2, sort_keys=True))
        print({'check': 'REAL PREPARATION CHECK PASSED: No retained preparation.',
               'prepare': 'REAL CANDIDATE PREPARED: ' + str(PREPARED / result['releaseId']),
               'verify-prepared': 'REAL PREPARED INVENTORY VERIFIED'}[args.mode])
        print('Private preparation only; activation and publication NOT authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError,
            zipfile.BadZipFile) as error:
        print(f'REAL PREPARATION FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
