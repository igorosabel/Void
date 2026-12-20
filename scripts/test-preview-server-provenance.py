#!/usr/bin/env python3
"""Offline quarantine and privilege-boundary policy tests; no real token or network."""
from dataclasses import replace
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import preview_server_provenance as server
from preview_package import create_package
from preview_provenance import Selection, verification_record


class ServerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.uid, self.gid = os.getuid(), os.getgid()
        self.quarantine = self.root / 'quarantine'
        self.state = self.root / 'state'
        self.evidence = self.state / 'provenance'
        for path in (self.quarantine, self.state, self.evidence):
            path.mkdir(mode=0o700)
        self.lock = self.root / 'lock'
        self.lock.touch(mode=0o600)
        staging = self.root / 'staging'
        manifest = create_package(staging, {'index.html': b'preview'}, {
            'commit': 'a'*40, 'dirty': False, 'version': '0.1.0', 'lockSha256': 'b'*64})
        hashes = [hashlib.sha256((staging / name).read_bytes()).hexdigest()
                  for name in ('manifest.json', 'preview.zip')]
        self.selection = Selection('a'*40, 100, 1, 200, *hashes, 'd'*64)
        self.candidate = self.quarantine / hashes[0]
        self.candidate.mkdir(mode=0o700)
        self.package = self.candidate / 'package'
        staging.rename(self.package)
        self.package.chmod(0o700)
        for path in self.package.iterdir():
            path.chmod(0o600)
        (self.candidate / 'raw').mkdir(mode=0o700)
        self.receipt = self.candidate / 'receipt.json'
        self.receipt.write_text(json.dumps({
            'schemaVersion': 1, 'kind': 'preview-quarantine-integrity',
            'sourceCommit': self.selection.commit, 'synthetic': False,
            'manifestSha256': hashes[0], 'archiveSha256': hashes[1],
            'fileCount': manifest['fileCount'], 'totalBytes': manifest['totalBytes'],
            'sourceProvenanceVerified': False, 'publicationAuthorized': False,
            'verifiedAt': '2026-12-20T00:00:00+00:00',
        }))
        self.receipt.chmod(0o600)
        self.target = self.evidence / (hashes[0] + '.json')
        self.called = 0

    def remote(self, contents, selection):
        self.called += 1
        self.assertEqual(selection, self.selection)
        for name, data in contents.items():
            self.assertEqual(data, (self.package / name).read_bytes())
        return verification_record(selection)

    def verify(self, retain=False, remote=None, selection=None):
        return server.verify_quarantine(self.quarantine, self.evidence, self.lock,
               selection or self.selection, uid=self.uid, gid=self.gid, retain=retain,
               verify_remote=remote or self.remote)

    def mutate(self, **fields):
        receipt = json.loads(self.receipt.read_bytes())
        receipt.update(fields)
        self.receipt.write_text(json.dumps(receipt))

    def test_check_read_only(self):
        before = self.receipt.read_bytes()
        result = self.verify()
        self.assertEqual(self.called, 1)
        self.assertTrue(result['sourceProvenanceVerified'])
        self.assertIs(result['publicationAuthorized'], False)
        self.assertEqual(list(self.evidence.iterdir()), [])
        self.assertEqual(self.receipt.read_bytes(), before)

    def test_record_private_and_bound(self):
        result = self.verify(retain=True)
        self.assertEqual(json.loads(self.target.read_bytes()), result)
        self.assertEqual(self.target.stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.target.stat().st_nlink, 1)
        self.assertEqual(result['quarantineReceiptSha256'], server.digest(self.receipt.read_bytes()))
        self.assertEqual(set(self.candidate.iterdir()),
                         {self.package, self.receipt, self.candidate / 'raw'})

    def test_no_overwrite(self):
        self.verify(retain=True)
        before = self.target.read_bytes()
        with self.assertRaisesRegex(ValueError, 'already exists'):
            self.verify(retain=True)
        self.assertEqual(before, self.target.read_bytes())
        self.assertEqual(self.called, 1)

    def test_check_again_even_if_recorded(self):
        self.verify(retain=True)
        self.verify()
        self.assertEqual(self.called, 2)

    def test_raw_never_read(self):
        (self.candidate / 'raw' / 'untrusted').symlink_to('/nonexistent')
        self.verify()

    def test_raw_missing(self):
        (self.candidate / 'raw').rmdir()
        with self.assertRaises(ValueError):
            self.verify()
        self.assertEqual(self.called, 0)

    def test_bad_receipt(self):
        for key, value in [('synthetic', True), ('publicationAuthorized', True),
                           ('sourceProvenanceVerified', True), ('sourceCommit', '0'*40),
                           ('fileCount', 99), ('kind', 'other'), ('verifiedAt', 'invalid')]:
            before = self.receipt.read_bytes()
            self.mutate(**{key: value})
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.verify()
            self.receipt.write_bytes(before)
        self.assertEqual(self.called, 0)

    def test_duplicate_receipt_key(self):
        self.receipt.write_bytes(self.receipt.read_bytes().replace(b'{', b'{"schemaVersion":1,', 1))
        with self.assertRaises(ValueError):
            self.verify()

    def test_tampered_package(self):
        (self.package / 'preview.zip').write_bytes(b'bad')
        with self.assertRaises(ValueError):
            self.verify(retain=True)
        self.assertEqual(self.called, 0)
        self.assertFalse(self.target.exists())

    def test_symlink_package_file(self):
        p = self.package / 'manifest.json'
        p.rename(self.root / 'moved')
        p.symlink_to(self.root / 'moved')
        with self.assertRaises((ValueError, OSError)):
            self.verify()

    def test_hardlinked_package_file(self):
        os.link(self.package / 'preview.zip', self.root / 'linked')
        with self.assertRaises(ValueError):
            self.verify()

    def test_public_package_mode(self):
        (self.package / 'preview.zip').chmod(0o644)
        with self.assertRaises(ValueError):
            self.verify()

    def test_wrong_commit(self):
        with self.assertRaises(ValueError):
            self.verify(selection=replace(self.selection, commit='f'*40))

    def test_remote_failure_no_evidence(self):
        def fail(*args):
            raise ValueError('signature failure')
        with self.assertRaisesRegex(ValueError, 'signature failure'):
            self.verify(retain=True, remote=fail)
        self.assertEqual(list(self.evidence.iterdir()), [])

    def test_invalid_remote_result(self):
        for field, value in [('publicationAuthorized', True), ('sourceProvenanceVerified', False),
                             ('runAttempt', 2), ('commit', 'f'*40)]:
            def bad(contents, selection):
                return dict(verification_record(selection), **{field: value})
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.verify(retain=True, remote=bad)
        self.assertFalse(self.target.exists())

    def test_changed_during_verification(self):
        def change(contents, selection):
            self.mutate(verifiedAt='2026-12-20T01:00:00+00:00')
            return verification_record(selection)
        with self.assertRaisesRegex(ValueError, 'changed during verification'):
            self.verify(retain=True, remote=change)
        self.assertFalse(self.target.exists())

    def test_stale_staging(self):
        (self.evidence / '.provenance-stale').mkdir()
        with self.assertRaisesRegex(ValueError, 'Stale'):
            self.verify()
        self.assertEqual(self.called, 0)

    def test_symlink_record_destination(self):
        self.target.symlink_to(self.root / 'absent')
        with self.assertRaises(ValueError):
            self.verify(retain=True)
        self.assertTrue(self.target.is_symlink())

    def test_credential_private(self):
        creds = self.state / 'credentials'
        creds.mkdir(mode=0o700)
        token = creds / 'github-token'
        token.write_text('github_pat_SYNTHETIC_123\n')
        token.chmod(0o600)
        self.assertEqual(server.read_credential(token, self.uid, self.gid), 'github_pat_SYNTHETIC_123')
        token.chmod(0o644)
        with self.assertRaises(ValueError):
            server.read_credential(token, self.uid, self.gid)

    def test_invalid_credential(self):
        creds = self.state / 'credentials'
        creds.mkdir(mode=0o700)
        token = creds / 'github-token'
        token.write_text('not a token\n')
        token.chmod(0o600)
        with self.assertRaisesRegex(ValueError, 'Invalid credential format'):
            server.read_credential(token, self.uid, self.gid)


class ProcessTests(unittest.TestCase):
    def test_clean_environment_and_privileges(self):
        token = 'github_pat_SYNTHETIC_123'
        def process(argv, **kwargs):
            self.assertEqual(argv, ['/usr/bin/gh', 'api', 'user'])
            self.assertEqual(kwargs['user'], 985)
            self.assertEqual(kwargs['group'], 982)
            self.assertEqual(kwargs['extra_groups'], [])
            self.assertEqual(kwargs['umask'], 0o077)
            self.assertEqual(kwargs['env']['GH_TOKEN'], token)
            self.assertNotIn('INHERITED_SECRET', kwargs['env'])
            self.assertNotIn(token, argv)
            self.assertEqual(kwargs['stderr'], subprocess.DEVNULL)
            return subprocess.CompletedProcess(argv, 0, b'{"id":633864}', b'')
        with patch.dict(os.environ, {'INHERITED_SECRET': "don't inherit"}), patch.object(
                server.subprocess, 'run', side_effect=process):
            self.assertEqual(server.gh_request(['api', 'user'], Path('/tmp/home'), 985, 982, token),
                             {'id': 633864})

    def test_root_verifier_rejected(self):
        with patch.object(server.subprocess, 'run') as process, self.assertRaises(ValueError):
            server.gh_request([], Path('/tmp/home'), 0, 0, 'unused')
        process.assert_not_called()

    def test_remote_error_sanitized(self):
        with patch.object(server.subprocess, 'run', return_value=subprocess.CompletedProcess(
                [], 1, b'', b'secret')), self.assertRaisesRegex(ValueError, 'request or signature'):
            server.gh_request([], Path('/tmp/home'), 985, 982, 'unused')

    def test_bad_json_rejected(self):
        for data in (b'', b'not JSON', b'{"id":1,"id":2}'):
            with self.subTest(data=data), patch.object(server.subprocess, 'run', return_value=
                    subprocess.CompletedProcess([], 0, data, b'')), self.assertRaises(ValueError):
                server.gh_request([], Path('/tmp/home'), 985, 982, 'unused')

    def test_timeout(self):
        with patch.object(server.subprocess, 'run', side_effect=subprocess.TimeoutExpired([], 120)):
            with self.assertRaisesRegex(ValueError, 'timed out'):
                server.gh_request([], Path('/tmp/home'), 985, 982, 'unused')


if __name__ == '__main__':
    unittest.main(verbosity=2)
