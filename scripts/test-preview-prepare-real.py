#!/usr/bin/env python3
"""Offline tests of the real preparation gate and private extraction."""
from __future__ import annotations

from dataclasses import replace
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
    import preview_prepare_real as p
    from preview_provenance import Selection, verification_record
    from preview_quarantine import ingest
    from preview_receive import spool_lock
    from preview_server_provenance import verify_quarantine


@unittest.skipUnless(os.name == 'posix', 'Private preparation requires Linux')
class RealPrepareTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.uid, self.gid = os.getuid(), os.getgid()
        self.quarantine = self.root / 'quarantine'
        self.incoming = self.root / 'incoming'
        self.state = self.root / 'state'
        self.evidence = self.state / 'provenance'
        self.prepared = self.root / 'prepared-real'
        self.public = self.root / 'public'
        self.releases = self.root / 'releases'
        for path in (self.quarantine, self.incoming, self.state, self.evidence,
                     self.prepared, self.public, self.releases):
            path.mkdir(mode=0o700)
        self.lock = self.root / 'lock'
        self.lock.touch(mode=0o600)
        self.files = {'index.html': b'index', 'app-shell.html': b'shell',
                      'assets/nested/test.txt': b'test'}
        self.fixture(self.files)
        (self.public / 'marker').write_bytes(b'old release')
        (self.releases / 'marker').write_bytes(b'old release')

    def fixture(self, files, version='0.1.0', lock_sha='b'*64):
        pending = self.incoming / 'pending'
        create_package(pending, files, {
            'commit': 'a'*40, 'dirty': False, 'version': version, 'lockSha256': lock_sha})
        pending.chmod(0o700)
        for path in pending.iterdir():
            path.chmod(0o600)
        hashes = [p.digest((pending / name).read_bytes()) for name in ('manifest.json', 'preview.zip')]
        self.selection = Selection('a'*40, 100, 1, 200, *hashes, 'd'*64)
        ingest(self.incoming, self.lock, self.quarantine, commit=self.selection.commit,
               manifest_sha=hashes[0], archive_sha=hashes[1], synthetic=False, uid=self.uid,
               gid=self.gid, admin_uid=self.uid, reserve_bytes=0, import_candidate=True)
        verify_quarantine(self.quarantine, self.evidence, self.lock, self.selection,
                          uid=self.uid, gid=self.gid, retain=True,
                          verify_remote=lambda _contents, selection: verification_record(selection))
        self.candidate = self.quarantine / hashes[0]
        self.receipt = self.candidate / 'receipt.json'
        self.proof = self.evidence / (hashes[0] + '.json')
        self.destination = self.prepared / ('real-' + hashes[0])

    def tearDown(self):
        self.assertEqual((self.public / 'marker').read_bytes(), b'old release')
        self.assertEqual((self.releases / 'marker').read_bytes(), b'old release')
        self.assertEqual(len(list(self.public.iterdir())), 1)
        self.assertEqual(len(list(self.releases.iterdir())), 1)

    def prepare(self, mode='check', **overrides):
        args = dict(uid=self.uid, gid=self.gid, reserve_bytes=0, mode=mode)
        args.update(overrides)
        selection = args.pop('selection', self.selection)
        return p.prepare_real(self.quarantine, self.evidence, self.prepared, self.lock,
                              selection, **args)

    def mutate(self, path, change):
        data = json.loads(path.read_bytes())
        change(data)
        path.write_text(json.dumps(data))

    def test_check_only(self):
        result = self.prepare()
        self.assertTrue(result['sourceProvenanceVerified'])
        self.assertIs(result['publicationAuthorized'], False)
        self.assertEqual(list(self.prepared.iterdir()), [])

    def test_materialize_and_reverify(self):
        old = self.receipt.read_bytes(), self.proof.read_bytes()
        result = self.prepare('prepare')
        self.assertEqual(result, self.prepare('verify-prepared'))
        self.assertEqual(old, (self.receipt.read_bytes(), self.proof.read_bytes()))
        self.assertEqual(result['provenanceReceiptSha256'], p.digest(old[1]))
        self.assertEqual(result['quarantineReceiptSha256'], p.digest(old[0]))
        self.assertEqual(stat.S_IMODE(self.destination.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE((self.destination / 'prepared.json').stat().st_mode), 0o600)
        for name, data in self.files.items():
            f = self.destination / 'browser' / name
            self.assertEqual(f.read_bytes(), data)
            self.assertEqual(stat.S_IMODE(f.stat().st_mode), 0o640)

    def test_no_overwrite(self):
        self.prepare('prepare')
        before = (self.destination / 'prepared.json').read_bytes()
        with self.assertRaisesRegex(ValueError, 'already exists'):
            self.prepare('prepare')
        self.assertEqual((self.destination / 'prepared.json').read_bytes(), before)

    def test_missing_proof(self):
        self.proof.unlink()
        with self.assertRaisesRegex(ValueError, 'evidence is missing'):
            self.prepare('prepare')
        self.assertFalse(self.destination.exists())

    def test_wrong_selection(self):
        for field, value in [('artifact_sha', 'e'*64), ('attempt', 2), ('run', 101),
                             ('artifact', 201), ('event', 'workflow_dispatch'), ('commit', 'f'*40)]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.prepare('prepare', selection=replace(self.selection, **{field:value}))
        self.assertFalse(self.destination.exists())

    def test_receipt_flags(self):
        for field, value in [('publicationAuthorized', True), ('sourceProvenanceVerified', False),
                             ('schemaVersion', True), ('quarantineReceiptSha256', 'e'*64)]:
            old = self.proof.read_bytes()
            self.mutate(self.proof, lambda d: d.update({field:value}))
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.prepare('prepare')
            self.proof.write_bytes(old)

    def test_nested_verification_flags(self):
        for field, value in [('publicationAuthorized', True), ('sourceProvenanceVerified', False),
                             ('repositoryId', 1), ('manifestSha256', 'f'*64),
                             ('archiveSha256', 'f'*64), ('workflowId', 1)]:
            old = self.proof.read_bytes()
            self.mutate(self.proof, lambda d: d['verification'].update({field:value}))
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.prepare()
            self.proof.write_bytes(old)

    def test_unexpected_evidence_key(self):
        self.mutate(self.proof, lambda d: d.update(other='unexpected'))
        with self.assertRaises(ValueError):
            self.prepare()

    def test_duplicate_evidence_key(self):
        self.proof.write_bytes(self.proof.read_bytes().replace(b'{', b'{"schemaVersion":1,', 1))
        with self.assertRaises(ValueError):
            self.prepare()

    def test_timestamp_predates_import(self):
        self.mutate(self.proof, lambda d: d.update(verifiedAt='2000-01-01T00:00:00+00:00'))
        with self.assertRaisesRegex(ValueError, 'predates'):
            self.prepare()

    def test_invalid_timestamps(self):
        for value in ('2999-01-01T00:00:00+00:00', '2026-01-01T00:00:00', 'not a date'):
            old = self.proof.read_bytes()
            self.mutate(self.proof, lambda d: d.update(verifiedAt=value))
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.prepare()
            self.proof.write_bytes(old)

    def test_symlink_evidence(self):
        path = self.root / 'moved'
        self.proof.rename(path)
        self.proof.symlink_to(path)
        with self.assertRaises((ValueError, OSError)):
            self.prepare()

    def test_hardlink_evidence(self):
        os.link(self.proof, self.root / 'linked')
        with self.assertRaises(ValueError):
            self.prepare()

    def test_public_evidence_mode(self):
        self.proof.chmod(0o644)
        with self.assertRaises(ValueError):
            self.prepare()

    def test_original_receipt_changed(self):
        self.receipt.write_bytes(self.receipt.read_bytes()+b'\n')
        with self.assertRaisesRegex(ValueError, 'quarantineReceiptSha256'):
            self.prepare()

    def test_archive_changed(self):
        archive = self.candidate / 'package' / 'preview.zip'
        archive.write_bytes(b'bad')
        with self.assertRaises(ValueError):
            self.prepare()

    def test_missing_shell(self):
        self.fixture({'index.html': b'index'})
        with self.assertRaisesRegex(ValueError, 'Missing required preview shell'):
            self.prepare()

    def test_synthetic_version_or_lock(self):
        for version, sha in [('0.0.0-synthetic', 'b'*64), ('0.1.0', '0'*64)]:
            self.fixture(self.files, version, sha)
            with self.assertRaisesRegex(ValueError, 'Not a real source'):
                self.prepare()

    def test_stale_staging(self):
        (self.prepared / '.prepare-existing').mkdir()
        with self.assertRaisesRegex(ValueError, 'Stale real preparation'):
            self.prepare()

    def test_lock_busy(self):
        with spool_lock(self.lock, self.uid):
            with self.assertRaisesRegex(ValueError, 'Spool is busy'):
                self.prepare()

    def test_insufficient_space(self):
        with self.assertRaisesRegex(ValueError, 'Insufficient free disk'):
            self.prepare(reserve_bytes=10**30)

    def test_extraction_failure_cleans(self):
        with patch.object(p, 'materialize', side_effect=ValueError('bad extraction')):
            with self.assertRaisesRegex(ValueError, 'bad extraction'):
                self.prepare('prepare')
        self.assertEqual(list(self.prepared.iterdir()), [])

    def test_changed_during_extraction(self):
        original = p.materialize
        def change(*args, **kwargs):
            original(*args, **kwargs)
            self.proof.write_bytes(self.proof.read_bytes()+b'\n')
        with patch.object(p, 'materialize', side_effect=change):
            with self.assertRaisesRegex(ValueError, 'changed during preparation'):
                self.prepare('prepare')
        self.assertEqual(list(self.prepared.iterdir()), [])

    def test_prepared_tree_tamper(self):
        self.prepare('prepare')
        (self.destination / 'browser' / 'index.html').write_bytes(b'changed')
        with self.assertRaises(ValueError):
            self.prepare('verify-prepared')

    def test_prepared_metadata_tamper(self):
        self.prepare('prepare')
        self.mutate(self.destination / 'prepared.json', lambda d: d.update(publicationAuthorized=True))
        with self.assertRaises(ValueError):
            self.prepare('verify-prepared')

    def test_proof_changed_after_prepare(self):
        self.prepare('prepare')
        self.proof.write_bytes(self.proof.read_bytes()+b'\n')
        with self.assertRaisesRegex(ValueError, 'provenanceReceiptSha256'):
            self.prepare('verify-prepared')

    def test_final_sync_failure_preserves(self):
        original = p.sync_directory
        def fail(path):
            if path == self.prepared:
                raise OSError('final sync failed')
            original(path)
        with patch.object(p, 'sync_directory', side_effect=fail):
            with self.assertRaisesRegex(OSError, 'final sync failed'):
                self.prepare('prepare')
        self.assertTrue(self.destination.is_dir())
        self.prepare('verify-prepared')


if __name__ == '__main__':
    unittest.main(verbosity=2)
