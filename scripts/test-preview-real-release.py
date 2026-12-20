#!/usr/bin/env python3
"""Offline promotion and mixed-retention tests with an existing synthetic rollback state."""
from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_package import create_package

if os.name == 'posix':
    import preview_real_release as p
    from preview_activate import Layout, activate, plan
    from preview_bundles import ensure_pool, pool_path
    from preview_prepare import prepare, digest
    from preview_prepare_real import prepare_real
    from preview_provenance import Selection, verification_record
    from preview_quarantine import ingest, SYNTHETIC_COMMIT
    from preview_receive import spool_lock
    from preview_recover import confirm
    from preview_retention import execute


@unittest.skipUnless(os.name == 'posix', 'Release promotion requires Linux')
class RealReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.uid, self.gid = os.getuid(), os.getgid()
        base = root / 'base'
        admin = root / 'admin'
        quarantine = admin / 'quarantine'
        state = admin / 'state'
        self.evidence = state / 'provenance'
        self.private = admin / 'prepared-real'
        self.incoming = root / 'incoming'
        for path, mode in ((base, 0o750), (base/'public', 0o750), (base/'releases', 0o750),
                           (admin, 0o700), (quarantine, 0o700), (state, 0o700),
                           (self.evidence, 0o700), (self.private, 0o700), (self.incoming, 0o700)):
            path.mkdir(mode=mode)
            path.chmod(mode)
        lock = root/'lock'
        lock.touch(mode=0o600)
        self.layout = Layout(base, quarantine, state, admin/'bootstrap', lock,
                             self.uid, self.gid, self.gid, self.uid)
        ensure_pool(self.layout)
        self.pool = pool_path(self.layout)
        self.make_synthetic()
        self.pointer = os.readlink(self.layout.public)
        self.current = self.layout.current.read_bytes()
        self.pool_before = self.pool_snapshot()
        self.selection = self.make_real({'main-REAL1234.js': b'real bundle'})
        self.target = self.layout.releases / p.real_id(self.selection.manifest_sha)
        self.prepared = self.private / p.real_id(self.selection.manifest_sha)

    def pool_snapshot(self):
        return {f.name: f.read_bytes() for f in self.pool.iterdir()}

    def ingest_fixture(self, files, commit, version, lock_sha):
        pending = self.incoming/'pending'
        create_package(pending, files, {'commit':commit, 'dirty':False,
                                        'version':version, 'lockSha256':lock_sha})
        pending.chmod(0o700)
        for f in pending.iterdir():
            f.chmod(0o600)
        hashes = [digest((pending/name).read_bytes()) for name in ('manifest.json','preview.zip')]
        ingest(self.incoming, self.layout.lock, self.layout.quarantine, commit=commit,
               manifest_sha=hashes[0], archive_sha=hashes[1], synthetic=commit==SYNTHETIC_COMMIT,
               uid=self.uid, gid=self.gid, admin_uid=self.uid, reserve_bytes=0, import_candidate=True)
        return hashes

    def make_synthetic(self):
        hashes = self.ingest_fixture({'index.html': b'old', 'app-shell.html': b'old',
                                     'main-SYNT1234.js': b'synthetic'},
                                     SYNTHETIC_COMMIT, '0.0.0-synthetic', '0'*64)
        prepare(self.layout.quarantine, self.layout.releases, self.layout.lock,
                manifest_sha=hashes[0], archive_sha=hashes[1], admin_uid=self.uid,
                admin_gid=self.gid, web_gid=self.gid, reserve_bytes=0, retain=True)
        tx = activate(self.layout, *hashes)
        confirm(self.layout, tx['operationId'])

    def make_real(self, extra):
        from preview_server_provenance import verify_quarantine
        hashes = self.ingest_fixture({'index.html':b'real', 'app-shell.html':b'shell', **extra},
                                     'a'*40, '0.1.0', 'b'*64)
        selection = Selection('a'*40, 100, 1, 200, *hashes, 'd'*64)
        verify_quarantine(self.layout.quarantine, self.evidence, self.layout.lock, selection,
                           uid=self.uid, gid=self.gid, retain=True,
                           verify_remote=lambda _, sel: verification_record(sel))
        prepare_real(self.layout.quarantine, self.evidence, self.private, self.layout.lock,
                     selection, uid=self.uid, gid=self.gid, reserve_bytes=0, mode='prepare')
        return selection

    def promote(self, mode='check', selection=None, reserve=0):
        return p.promote(self.layout, selection or self.selection, mode=mode, reserve_bytes=reserve)

    def tearDown(self):
        self.assertEqual(os.readlink(self.layout.public), self.pointer)
        self.assertEqual(self.layout.current.read_bytes(), self.current)
        self.assertFalse(self.layout.transaction.exists())

    def test_check_only(self):
        result = self.promote()
        self.assertFalse(self.target.exists())
        self.assertEqual(result['bundles']['notYetRetained'], ['main-REAL1234.js'])
        self.assertEqual(self.pool_snapshot(), self.pool_before)

    def test_promote_and_verify(self):
        before = (self.prepared/'prepared.json').read_bytes()
        result = self.promote('promote')
        self.assertEqual(result, self.promote('verify-release'))
        meta = result['release']
        self.assertIs(meta['synthetic'], False)
        self.assertIs(meta['sourceProvenanceVerified'], True)
        self.assertIs(meta['publicationAuthorized'], False)
        self.assertEqual(meta['privatePreparationSha256'], digest(before))
        self.assertEqual(before, (self.prepared/'prepared.json').read_bytes())
        self.assertEqual(stat.S_IMODE(self.target.stat().st_mode), 0o750)
        self.assertEqual(stat.S_IMODE((self.target/'release.json').stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE((self.target/'browser/index.html').stat().st_mode), 0o640)
        self.assertEqual((self.target/'browser/main-REAL1234.js').read_bytes(), b'real bundle')
        self.assertEqual(self.pool_snapshot(), self.pool_before)

    def test_duplicate_rejected(self):
        self.promote('promote')
        with self.assertRaisesRegex(ValueError, 'already exists'):
            self.promote('promote')

    def test_wrong_expected_selection(self):
        with self.assertRaisesRegex(ValueError, 'artifactSha256'):
            self.promote(selection=replace(self.selection, artifact_sha='e'*64))
        self.assertFalse(self.target.exists())

    def test_missing_private_preparation(self):
        self.prepared.rename(self.private/'moved')
        with self.assertRaises(OSError):
            self.promote()

    def test_modified_private_preparation(self):
        (self.prepared/'browser/index.html').write_bytes(b'tampered')
        with self.assertRaises(ValueError):
            self.promote('promote')
        self.assertFalse(self.target.exists())

    def test_missing_evidence(self):
        (self.evidence/(self.selection.manifest_sha+'.json')).unlink()
        with self.assertRaisesRegex(ValueError, 'evidence is missing'):
            self.promote()

    def test_pool_collision(self):
        path = self.pool/'main-REAL1234.js'
        path.write_bytes(b'wrong')
        path.chmod(0o640)
        with self.assertRaisesRegex(ValueError, 'collision with retained pool'):
            self.promote()
        self.assertFalse(self.target.exists())

    def test_matching_pool_bundle_reused(self):
        path = self.pool/'main-REAL1234.js'
        path.write_bytes(b'real bundle')
        path.chmod(0o640)
        result = self.promote('promote')
        self.assertEqual(result['bundles']['reused'], ['main-REAL1234.js'])
        self.assertEqual(result['bundles']['notYetRetained'], [])

    def test_collision_with_other_inactive_real_release(self):
        self.promote('promote')
        other = self.make_real({'main-REAL1234.js': b'different'})
        with self.assertRaisesRegex(ValueError, 'collision with existing release'):
            self.promote(selection=other)

    def test_real_release_protected_by_retention(self):
        self.promote('promote')
        value, token, _ = execute(self.layout, now=datetime.now(timezone.utc)+timedelta(days=30))
        item = next(x for x in value['releases'] if x['releaseId']==self.target.name)
        self.assertFalse(item['eligible'])
        self.assertIn('real-release-protected', item['reasons'])
        _, _, result = execute(self.layout, expected=token, now=datetime.now(timezone.utc)+timedelta(days=30))
        self.assertEqual(result['removedReleases'], 0)
        self.assertTrue(self.target.exists())

    def test_real_bundle_reference_protected(self):
        self.promote('promote')
        path = self.pool/'main-REAL1234.js'
        path.write_bytes(b'real bundle')
        path.chmod(0o640)
        value, _, _ = execute(self.layout)
        item = next(x for x in value['bundles'] if x['name']==path.name)
        self.assertFalse(item['eligible'])
        self.assertIn(self.target.name, item['references'])

    def test_retention_rejects_tampered_real_release(self):
        self.promote('promote')
        (self.target/'browser/index.html').write_bytes(b'bad')
        with self.assertRaises(ValueError):
            execute(self.layout)

    def test_release_metadata_tampered(self):
        self.promote('promote')
        path = self.target/'release.json'
        data = json.loads(path.read_bytes())
        data['publicationAuthorized'] = True
        path.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            self.promote('verify-release')

    def test_synthetic_activation_cannot_select_real(self):
        self.promote('promote')
        with self.assertRaises((ValueError, OSError)):
            plan(self.layout, self.selection.manifest_sha, self.selection.archive_sha)

    def test_lock_busy(self):
        with spool_lock(self.layout.lock, self.uid):
            with self.assertRaisesRegex(ValueError, 'Spool is busy'):
                self.promote()

    def test_insufficient_space(self):
        with self.assertRaisesRegex(ValueError, 'Insufficient free disk'):
            self.promote(reserve=10**30)

    def test_stale_staging(self):
        (self.layout.releases/'.prepare-stale').mkdir()
        with self.assertRaisesRegex(ValueError, 'Stale preparation'):
            self.promote()

    def test_failure_during_extraction(self):
        with patch.object(p, 'materialize', side_effect=ValueError('bad extraction')):
            with self.assertRaisesRegex(ValueError, 'bad extraction'):
                self.promote('promote')
        self.assertFalse(self.target.exists())
        self.assertFalse(any(f.name.startswith('.prepare-') for f in self.layout.releases.iterdir()))

    def test_final_sync_failure_preserves(self):
        original = p.sync_directory
        def fail_final(path):
            if path == self.layout.releases:
                raise OSError('final sync failed')
            original(path)
        with patch.object(p, 'sync_directory', side_effect=fail_final):
            with self.assertRaisesRegex(OSError, 'final sync failed'):
                self.promote('promote')
        self.assertTrue(self.target.is_dir())
        self.promote('verify-release')


if __name__ == '__main__':
    unittest.main(verbosity=2)
