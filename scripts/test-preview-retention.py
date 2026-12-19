#!/usr/bin/env python3
"""Test explicit retention with isolated synthetic deployments and a test clock."""
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

if os.name == 'posix':
    from preview_activate import Layout, activate
    from preview_bundles import ensure_pool, pool_path
    from preview_package import ARCHIVE, MANIFEST, create_package
    from preview_prepare import digest, prepare
    from preview_quarantine import SYNTHETIC_COMMIT, ingest
    from preview_recover import confirm, revert
    from preview_retention import execute, RetentionError


@unittest.skipUnless(os.name == 'posix', 'Retention requires Linux')
class RetentionTests(unittest.TestCase):
    """No production paths; future time is simulated only by tests."""
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        base = root / 'base'
        admin = root / 'admin'
        quarantine = admin / 'quarantine'
        state = admin / 'state'
        self.incoming = root / 'incoming'
        lock = root / 'receive.lock'
        for path, mode in ((base, 0o750), (base / 'public', 0o750),
                           (base / 'releases', 0o750), (admin, 0o700),
                           (quarantine, 0o700), (state, 0o700),
                           (self.incoming, 0o700)):
            path.mkdir(mode=mode)
            path.chmod(mode)
        lock.touch(mode=0o600)
        self.layout = Layout(base, quarantine, state, admin / 'bootstrap', lock,
                             os.getuid(), os.getgid(), os.getgid(), os.getuid())
        self.pool = pool_path(self.layout)
        self.public_inode = self.layout.public.stat().st_ino

    def candidate(self, label: str, additions: dict[str, bytes]) -> tuple[str, str]:
        pending = self.incoming / 'pending'
        files = {'index.html': label.encode(), 'app-shell.html': label.encode(), **additions}
        create_package(pending, files, {
            'commit': SYNTHETIC_COMMIT, 'dirty': False, 'version': '0.0.0-synthetic',
            'lockSha256': '0' * 64,
        })
        pending.chmod(0o700)
        for path in pending.iterdir():
            path.chmod(0o600)
        msha = digest((pending / MANIFEST).read_bytes())
        asha = digest((pending / ARCHIVE).read_bytes())
        ingest(self.incoming, self.layout.lock, self.layout.quarantine,
               commit=SYNTHETIC_COMMIT, manifest_sha=msha, archive_sha=asha,
               synthetic=True, uid=os.getuid(), gid=os.getgid(), admin_uid=os.getuid(),
               reserve_bytes=0, import_candidate=True)
        prepare(self.layout.quarantine, self.layout.releases, self.layout.lock,
                manifest_sha=msha, archive_sha=asha, admin_uid=os.getuid(),
                admin_gid=os.getgid(), web_gid=os.getgid(), reserve_bytes=0, retain=True)
        return msha, asha


    def deploy(self, number: int, *, reject: bool = False, shared: bool = False) -> tuple[str, str]:
        additions = {f'chunk-TEST{number:04d}.js': str(number).encode()}
        if shared:
            additions['chunk-SHARED12.js'] = b'shared'
        hashes = self.candidate(str(number), additions)
        t = activate(self.layout, *hashes)
        if reject:
            revert(self.layout, t['operationId'])
        else:
            confirm(self.layout, t['operationId'])
        return hashes

    def future(self) -> datetime:
        return datetime.now(timezone.utc) + timedelta(days=8)

    def plan(self, *, old: bool = False) -> dict:
        return execute(self.layout, now=self.future() if old else None)[0]

    def four(self, shared: bool = False) -> list:
        return [self.deploy(i, shared=shared) for i in range(1, 5)]

    def test_prepared_unactivated_protected(self) -> None:
        ensure_pool(self.layout)
        self.candidate('prepared', {'chunk-TEST0001.js': b'A'})
        value = self.plan(old=True)
        self.assertEqual(1, len(value['releases']))
        self.assertIn('never-finalized', value['releases'][0]['reasons'])
        self.assertFalse(value['releases'][0]['eligible'])

    def test_recent_release_retained(self) -> None:
        self.four()
        self.assertFalse(any(p['eligible'] for p in self.plan()['releases']))

    def test_active_two_previous_protected(self) -> None:
        values = self.four()
        plan = self.plan(old=True)
        self.assertEqual(['synthetic-' + values[0][0]],
                         [p['releaseId'] for p in plan['releases'] if p['eligible']])
        self.assertEqual(['chunk-TEST0001.js'], [p['name'] for p in plan['bundles'] if p['eligible']])

    def test_rejected_protected_indefinitely(self) -> None:
        rejected = self.deploy(1, reject=True)
        for i in range(2, 6):
            self.deploy(i)
        value = self.plan(old=True)
        item = next(p for p in value['releases'] if p['releaseId'] == 'synthetic-' + rejected[0])
        self.assertIn('rejected-operation', item['reasons'])
        self.assertFalse(item['eligible'])

    def test_shared_bundle_retained(self) -> None:
        self.four(shared=True)
        value = self.plan(old=True)
        item = next(p for p in value['bundles'] if p['name'] == 'chunk-SHARED12.js')
        self.assertIn('protected-release-reference', item['reasons'])
        self.assertFalse(item['eligible'])

    def test_no_history_pool_file_protected(self) -> None:
        ensure_pool(self.layout)
        path = self.pool / 'chunk-TEST0001.js'
        path.write_bytes(b'unknown')
        path.chmod(0o640)
        value = self.plan()
        self.assertEqual(['no-verified-reference'], value['bundles'][0]['reasons'])

    def test_pending_blocks_plan(self) -> None:
        hashes = self.candidate('pending', {'chunk-TEST0001.js': b'A'})
        activate(self.layout, *hashes)
        with self.assertRaisesRegex(RetentionError, 'Pending activation'):
            self.plan()

    def test_bad_clock_rejected(self) -> None:
        self.deploy(1)
        with self.assertRaisesRegex(RetentionError, 'timestamp'):
            execute(self.layout, now=datetime.now(timezone.utc)-timedelta(days=1))

    def test_history_gap_rejected(self) -> None:
        self.deploy(1)
        self.deploy(2)
        (self.layout.state / 'operations/000000000001.json').unlink()
        with self.assertRaisesRegex(RetentionError, 'contiguous'):
            self.plan()

    def test_bundle_corruption_rejected(self) -> None:
        self.deploy(1)
        (self.pool / 'chunk-TEST0001.js').write_bytes(b'wrong')
        with self.assertRaisesRegex(RetentionError, 'collision'):
            self.plan()

    def test_missing_protected_bundle_rejected(self) -> None:
        self.deploy(1)
        (self.pool / 'chunk-TEST0001.js').unlink()
        with self.assertRaisesRegex(RetentionError, 'Protected historical bundle missing'):
            self.plan()

    def test_wrong_digest_does_not_remove(self) -> None:
        values = self.four()
        with self.assertRaisesRegex(RetentionError, 'plan changed'):
            execute(self.layout, expected='a'*64, now=self.future())
        self.assertTrue((self.layout.releases / ('synthetic-' + values[0][0])).is_dir())

    def test_changed_plan_rejected(self) -> None:
        self.four()
        _, token, _ = execute(self.layout, now=self.future())
        self.candidate('unactivated', {})
        with self.assertRaisesRegex(RetentionError, 'plan changed'):
            execute(self.layout, expected=token, now=self.future())

    def test_explicit_cleanup_preserves_history_and_active(self) -> None:
        values = self.four(shared=True)
        _, token, _ = execute(self.layout, now=self.future())
        _, _, result = execute(self.layout, expected=token, now=self.future())
        self.assertEqual({'removedReleases': 1, 'removedBundles': 1}, result)
        self.assertFalse((self.layout.releases / ('synthetic-' + values[0][0])).exists())
        self.assertTrue((self.layout.quarantine / values[0][0]).exists())
        self.assertFalse((self.pool / 'chunk-TEST0001.js').exists())
        self.assertTrue((self.pool / 'chunk-SHARED12.js').exists())
        self.assertEqual(b'4', (self.layout.public / 'index.html').read_bytes())
        self.assertTrue((self.layout.state / 'retention-history' / (token + '.json')).exists())
        self.assertFalse(any(p['eligible'] for p in self.plan(old=True)['releases']))

    def test_interruption_blocks_further_operations(self) -> None:
        self.four()
        _, token, _ = execute(self.layout, now=self.future())
        with patch('preview_retention.shutil.rmtree', side_effect=OSError('cleanup interrupted')):
            with self.assertRaises(OSError):
                execute(self.layout, expected=token, now=self.future())
        self.assertTrue(any(p.name.startswith('.retirement-') for p in self.layout.state.iterdir()))
        self.assertEqual(b'4', (self.layout.public / 'index.html').read_bytes())
        with self.assertRaisesRegex(ValueError, 'Stale state'):
            self.plan(old=True)

    def test_noop_apply_writes_no_history(self) -> None:
        ensure_pool(self.layout)
        _, token, _ = execute(self.layout)
        _, _, result = execute(self.layout, expected=token)
        self.assertEqual({'removedReleases': 0, 'removedBundles': 0}, result)
        self.assertFalse((self.layout.state / 'retention-history').exists())


if __name__ == '__main__':
    unittest.main(verbosity=2)
