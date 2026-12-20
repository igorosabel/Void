#!/usr/bin/env python3
"""Root-only provenance check of an imported real candidate; never prepares or activates."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_package import ARCHIVE, MANIFEST, MAX_MANIFEST, verify_package, unique_object
from preview_prepare import MAX_RECEIPT, directory, private_bytes, json_object
from preview_quarantine import QUARANTINE, write_receipt
from preview_receive import LOCK, spool_lock, sync_directory, MIN_FREE_BYTES
from preview_transport import MAX_ARCHIVE
from preview_provenance import (Selection, api_arguments, attestation_arguments,
                                verify_selected, verification_record, matches, OWNER_ID)

ADMIN = Path('/var/lib/void-preview-deploy')
EVIDENCE = ADMIN / 'state' / 'provenance'
TOKEN = ADMIN / 'credentials' / 'github-token'
VERIFIER_HOME = Path('/var/lib/void-preview-verifier')
GH = Path('/usr/bin/gh')


def require(condition: bool, message: str) -> None:
    """Fail closed on an invalid provenance gate."""
    if not condition:
        raise ValueError(message)


def digest(data: bytes) -> str:
    """Compute a lowercase SHA-256."""
    return hashlib.sha256(data).hexdigest()


def read_credential(path: Path, uid: int, gid: int) -> str:
    """Read the bounded root-private credential, never display it."""
    directory(path.parent.parent, uid, gid, 0o700)
    directory(path.parent, uid, gid, 0o700)
    data = private_bytes(path, 1024, uid, gid)
    token = data.decode('ascii').removesuffix('\n')
    require(bool(re.fullmatch(r'github_pat_[A-Za-z0-9_]+', token)), 'Invalid credential format')
    return token


def quarantine_snapshot(quarantine: Path, selection: Selection, uid: int, gid: int):
    """Validate existing import, retirement and root-only file identities; never read raw."""
    candidate = quarantine / selection.manifest_sha
    package = candidate / 'package'
    for path in (quarantine, candidate, package):
        directory(path, uid, gid, 0o700)
    require({p.name for p in candidate.iterdir()} == {'package', 'receipt.json', 'raw'}
            and stat.S_ISDIR((candidate / 'raw').lstat().st_mode),
            'Incomplete quarantine retirement')
    require({p.name for p in package.iterdir()} == {MANIFEST, ARCHIVE}, 'Invalid private package')
    receipt_bytes = private_bytes(candidate / 'receipt.json', MAX_RECEIPT, uid, gid)
    contents = {
        MANIFEST: private_bytes(package / MANIFEST, MAX_MANIFEST, uid, gid),
        ARCHIVE: private_bytes(package / ARCHIVE, MAX_ARCHIVE, uid, gid),
    }
    for name, data in contents.items():
        require(digest(data) == selection.subjects[name], f'Quarantine hash mismatch: {name}')
    manifest = verify_package(package, expected_commit=selection.commit, require_clean=True)
    require(manifest == json_object(contents[MANIFEST]), 'Manifest snapshot mismatch')
    receipt = json_object(receipt_bytes)
    expected = {'schemaVersion': 1, 'kind': 'preview-quarantine-integrity',
                'sourceCommit': selection.commit, 'synthetic': False,
                'manifestSha256': selection.manifest_sha, 'archiveSha256': selection.archive_sha,
                'fileCount': manifest['fileCount'], 'totalBytes': manifest['totalBytes'],
                'sourceProvenanceVerified': False, 'publicationAuthorized': False}
    require(set(receipt) == set(expected) | {'verifiedAt'}, 'Invalid quarantine receipt structure')
    matches(receipt, expected, 'quarantine receipt')
    at = datetime.fromisoformat(receipt['verifiedAt'])
    require(at.tzinfo is not None, 'Invalid quarantine receipt timestamp')
    return contents, receipt_bytes


def gh_request(arguments: list[str], home: Path, uid: int, gid: int, token: str):
    """Run only the installed gh binary with no inherited privileges or environment."""
    require(uid > 0 and gid > 0, 'Invalid verifier identity')
    environment = {
        'PATH': '/usr/bin:/bin', 'HOME': str(home), 'GH_CONFIG_DIR': str(home / 'gh'),
        'XDG_CACHE_HOME': str(home / 'cache'), 'TMPDIR': str(home),
        'GH_TOKEN': token, 'GH_PROMPT_DISABLED': '1', 'GH_NO_UPDATE_NOTIFIER': '1',
        'GH_NO_EXTENSION_UPDATE_NOTIFIER': '1', 'DO_NOT_TRACK': '1', 'GH_TELEMETRY': '0',
    }
    try:
        try:
            result = subprocess.run(
                [str(GH), *arguments], user=uid, group=gid, extra_groups=[],
                umask=0o077, cwd=home, env=environment, stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=120, check=False,
            )
        except subprocess.TimeoutExpired as error:
            raise ValueError('GitHub CLI timed out') from error
        require(result.returncode == 0, 'GitHub CLI request or signature verification failed')
        require(0 < len(result.stdout) <= 16 * 1024 * 1024, 'Invalid GitHub CLI output size')
        try:
            return json.loads(result.stdout.decode('utf-8'), object_pairs_hook=unique_object)
        except (ValueError, UnicodeError) as error:
            raise ValueError('Invalid GitHub CLI JSON') from error
    finally:
        environment.clear()


def remote_verify(contents: dict, selection: Selection) -> dict:
    """Use read-only staged bytes and an isolated writable home for the network client."""
    import pwd
    import grp
    directory(VERIFIER_HOME, 0, 0, 0o755)
    info = GH.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_uid == 0 and info.st_gid == 0
            and not info.st_mode & 0o022 and bool(info.st_mode & stat.S_IXOTH),
            'Invalid GitHub CLI installation')
    account = pwd.getpwnam('void-verify')
    uid, gid = account.pw_uid, account.pw_gid
    require(uid > 0 and gid > 0 and account.pw_shell == '/usr/sbin/nologin'
            and account.pw_dir == str(VERIFIER_HOME)
            and grp.getgrnam('void-verify').gr_gid == gid
            and set(os.getgrouplist('void-verify', gid)) == {gid},
            'Invalid verifier account')
    token = read_credential(TOKEN, 0, 0)
    space = os.statvfs(VERIFIER_HOME)
    require(space.f_bavail * space.f_frsize >= MIN_FREE_BYTES + sum(map(len, contents.values()))
            and space.f_favail >= 12, 'Insufficient space for verification')
    with tempfile.TemporaryDirectory(prefix='.verify-', dir=VERIFIER_HOME) as name:
        parent = Path(name)
        os.chown(parent, 0, gid)
        parent.chmod(0o710)
        home = parent / 'home'
        home.mkdir(mode=0o700)
        os.chown(home, uid, gid)
        target = parent / 'candidate'
        target.mkdir(mode=0o700)
        os.chown(target, 0, gid)
        target.chmod(0o750)
        for file in (MANIFEST, ARCHIVE):
            path = target / file
            with path.open('xb') as output:
                output.write(contents[file])
            os.chown(path, 0, gid)
            path.chmod(0o440)
        verify_package(target, expected_commit=selection.commit, require_clean=True)
        def request(arguments):
            return gh_request(arguments, home, uid, gid, token)
        def api(endpoint):
            return request(api_arguments(endpoint))
        matches(api('user'), {'login': 'igorosabel', 'id': OWNER_ID}, 'authenticated identity')
        return verify_selected(target, selection, api,
                               lambda file: request(attestation_arguments(file, selection)))


def store_evidence(evidence: Path, target: Path, record: dict) -> None:
    """Publish a complete receipt without replacement using an atomic same-directory link."""
    with tempfile.TemporaryDirectory(prefix='.provenance-', dir=evidence) as name:
        staged = Path(name) / 'receipt.json'
        write_receipt(staged, record)
        os.link(staged, target, follow_symlinks=False)
        # Remove staging link before returning; a crash with a second link is rejected on review.
        staged.unlink()
        sync_directory(evidence)


def verify_quarantine(quarantine: Path, evidence: Path, lock: Path, selection: Selection,
                      *, uid: int = 0, gid: int = 0, retain: bool = False,
                      verify_remote=remote_verify) -> dict:
    """Revalidate quarantine under the shared lock; optionally retain independent evidence."""
    with spool_lock(lock, uid):
        directory(evidence.parent, uid, gid, 0o700)
        directory(evidence, uid, gid, 0o700)
        require(not any(p.name.startswith('.provenance-') for p in evidence.iterdir()),
                'Stale provenance staging; operator review required')
        target = evidence / (selection.manifest_sha + '.json')
        if retain:
            require(not os.path.lexists(target), 'Provenance evidence already exists; no overwrite')
        contents, receipt = quarantine_snapshot(quarantine, selection, uid, gid)
        result = verify_remote(contents, selection)
        expected = verification_record(selection)
        require(isinstance(result, dict) and set(result) == set(expected), 'Invalid verification result')
        matches(result, expected, 'verification result')
        # A second private recheck binds evidence to the exact quarantined bytes and receipt.
        after, after_receipt = quarantine_snapshot(quarantine, selection, uid, gid)
        require(after == contents and after_receipt == receipt, 'Quarantine changed during verification')
        record = {
            'schemaVersion': 1, 'kind': 'preview-server-provenance',
            'quarantineReceiptSha256': digest(receipt),
            'verifiedAt': datetime.now(timezone.utc).isoformat(),
            'sourceProvenanceVerified': True, 'publicationAuthorized': False,
            'verification': result,
        }
        if retain:
            store_evidence(evidence, target, record)
        return record


def main() -> int:
    """Administrative CLI. Only explicit recording writes evidence; no release operations."""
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
    mode.add_argument('--check', action='store_true', help='Verify without retaining evidence (default)')
    mode.add_argument('--record', action='store_true', help='Retain new provenance evidence only')
    args = parser.parse_args()
    try:
        require(os.getuid() == 0 and os.geteuid() == 0, 'Run as root')
        os.umask(0o077)
        directory(ADMIN, 0, 0, 0o700)
        selection = Selection(args.expected_commit, args.run_id, args.attempt, args.artifact_id,
                              args.manifest_sha256, args.archive_sha256, args.artifact_sha256, args.event)
        result = verify_quarantine(QUARANTINE, EVIDENCE, LOCK, selection, retain=args.record)
        print(json.dumps(result, indent=2, sort_keys=True))
        print('SERVER PROVENANCE RECORDED' if args.record else 'SERVER PROVENANCE CHECK PASSED')
        print('Candidate only; publication NOT authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError,
            zipfile.BadZipFile) as error:
        print(f'SERVER PROVENANCE FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
