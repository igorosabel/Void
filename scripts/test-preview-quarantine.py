#!/usr/bin/env python3
"""Linux quarantine tests using disposable paths, never the real spool."""
from __future__ import annotations

import hashlib
import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_package import ARCHIVE, MANIFEST, create_package, verify_package

if os.name == 'posix':
    from preview_quarantine import QuarantineError, SYNTHETIC_COMMIT, ingest
    from preview_receive import spool_lock


@unittest.skipUnless(os.name == 'posix', 'Quarantine requires Linux; run on Debian')
class QuarantineTests(unittest.TestCase):
    """Test the administrative boundary and safe retirement."""

    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.incoming = self.root / 'incoming'
        self.incoming.mkdir(mode=0o700)
        self.quarantine = self.root / 'quarantine'
        self.quarantine.mkdir(mode=0o700)
        self.lock = self.root / 'receive.lock'
        self.lock.touch(mode=0o600)
        self.pending = self.incoming / 'pending'
        create_package(self.pending, {'index.html': b'fixture'}, {
            'commit': SYNTHETIC_COMMIT, 'dirty': False, 'version': '0.0.0-synthetic',
            'lockSha256': '0' * 64,
        })
        self.pending.chmod(0o700)
        for path in self.pending.iterdir():
            path.chmod(0o600)
        self.manifest_sha = hashlib.sha256((self.pending / MANIFEST).read_bytes()).hexdigest()
        self.archive_sha = hashlib.sha256((self.pending / ARCHIVE).read_bytes()).hexdigest()
        self.final = self.quarantine / self.manifest_sha

    def process(self, accept: bool = False, **overrides) -> dict:
        options = dict(
            commit=SYNTHETIC_COMMIT, manifest_sha=self.manifest_sha,
            archive_sha=self.archive_sha, synthetic=True, uid=os.getuid(),
            gid=os.getgid(), admin_uid=os.getuid(), reserve_bytes=0,
            import_candidate=accept,
        )
        options.update(overrides)
        return ingest(self.incoming, self.lock, self.quarantine, **options)

    def test_check_only_preserves_pending(self) -> None:
        receipt = self.process()
        self.assertTrue(receipt['synthetic'])
        self.assertFalse(receipt['sourceProvenanceVerified'])
        self.assertFalse(receipt['publicationAuthorized'])
        self.assertTrue(self.pending.is_dir())
        self.assertEqual([], list(self.quarantine.iterdir()))

    def test_import_private_copy_and_retire(self) -> None:
        receipt = self.process(True)
        self.assertEqual([], list(self.incoming.iterdir()))
        self.assertEqual(receipt, json.loads((self.final / 'receipt.json').read_bytes()))
        self.assertEqual(0o700, stat.S_IMODE(self.final.stat().st_mode))
        for name in (MANIFEST, ARCHIVE):
            snapshot = self.final / 'package' / name
            raw = self.final / 'raw' / name
            self.assertEqual(snapshot.read_bytes(), raw.read_bytes())
            self.assertEqual(0o600, stat.S_IMODE(snapshot.stat().st_mode))
            self.assertNotEqual(snapshot.stat().st_ino, raw.stat().st_ino)
        verify_package(self.final / 'package', SYNTHETIC_COMMIT, True)
        (self.final / 'raw' / ARCHIVE).write_bytes(b'tampered raw')
        verify_package(self.final / 'package', SYNTHETIC_COMMIT, True)

    def test_hash_manifest_mismatch(self) -> None:
        with self.assertRaisesRegex(QuarantineError, 'manifest.json differs'):
            self.process(True, manifest_sha='a' * 64)
        self.assertTrue(self.pending.is_dir())
        self.assertEqual([], list(self.quarantine.iterdir()))

    def test_hash_archive_mismatch(self) -> None:
        with self.assertRaisesRegex(QuarantineError, 'preview.zip differs'):
            self.process(True, archive_sha='b' * 64)
        self.assertTrue(self.pending.is_dir())
        self.assertEqual([], list(self.quarantine.iterdir()))

    def test_matching_hash_of_corrupted_archive_still_rejected(self) -> None:
        path = self.pending / ARCHIVE
        path.write_bytes(path.read_bytes() + b'x')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        with self.assertRaises(ValueError):
            self.process(True, archive_sha=digest)
        self.assertTrue(self.pending.is_dir())
        self.assertEqual([], list(self.quarantine.iterdir()))

    def test_synthetic_requires_explicit_mode(self) -> None:
        with self.assertRaises(QuarantineError):
            self.process(True, synthetic=False)

    def test_wrong_commit_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.process(True, commit='a' * 40, synthetic=False)

    def test_dirty_manifest_rejected(self) -> None:
        path = self.pending / MANIFEST
        manifest = json.loads(path.read_bytes())
        manifest['source']['dirty'] = True
        path.write_text(json.dumps(manifest), encoding='utf-8')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        with self.assertRaises(ValueError):
            self.process(True, manifest_sha=digest)

    def test_symlink_pending_rejected(self) -> None:
        destination = self.root / 'actual'
        self.pending.rename(destination)
        self.pending.symlink_to(destination, target_is_directory=True)
        with self.assertRaises((OSError, QuarantineError)):
            self.process(True)

    def test_symlink_file_rejected(self) -> None:
        path = self.pending / ARCHIVE
        path.unlink()
        actual = self.root / 'actual'
        actual.write_bytes(b'x')
        path.symlink_to(actual)
        with self.assertRaises(QuarantineError):
            self.process(True)
        self.assertEqual(b'x', actual.read_bytes())

    def test_fifo_rejected_without_opening(self) -> None:
        path = self.pending / ARCHIVE
        path.unlink()
        os.mkfifo(path, 0o600)
        with self.assertRaises(QuarantineError):
            self.process(True)

    def test_hardlink_rejected(self) -> None:
        os.link(self.pending / ARCHIVE, self.root / 'hardlink')
        with self.assertRaises(QuarantineError):
            self.process(True)

    def test_extra_file_rejected(self) -> None:
        (self.pending / 'extra').touch()
        with self.assertRaises(QuarantineError):
            self.process(True)

    def test_incoming_extra_entry_rejected(self) -> None:
        (self.incoming / 'unexpected').touch()
        with self.assertRaises(QuarantineError):
            self.process(True)

    def test_wrong_mode_rejected(self) -> None:
        (self.pending / MANIFEST).chmod(0o644)
        with self.assertRaises(QuarantineError):
            self.process(True)

    def test_existing_destination_preserved(self) -> None:
        self.final.mkdir()
        (self.final / 'marker').write_bytes(b'preserve')
        with self.assertRaisesRegex(QuarantineError, 'identity already exists'):
            self.process(True)
        self.assertEqual(b'preserve', (self.final / 'marker').read_bytes())
        self.assertTrue(self.pending.is_dir())

    def test_shared_lock_busy(self) -> None:
        with spool_lock(self.lock, os.getuid()), self.assertRaises(ValueError):
            self.process(True)
        self.assertTrue(self.pending.is_dir())

    def test_insufficient_space(self) -> None:
        with patch('preview_quarantine.os.statvfs', return_value=type(
            'FS', (), {'f_bavail': 1, 'f_frsize': 1, 'f_favail': 100})()):
            with self.assertRaisesRegex(QuarantineError, 'Insufficient space'):
                self.process(True)

    def test_sync_failure_after_private_copy_preserves_pending(self) -> None:
        with patch('preview_quarantine.sync_directory', side_effect=[None, None, OSError('test')]):
            with self.assertRaises(OSError):
                self.process(True)
        self.assertTrue(self.pending.is_dir())
        verify_package(self.final / 'package', SYNTHETIC_COMMIT, True)
        self.assertFalse((self.final / 'raw').exists())


if __name__ == '__main__':
    unittest.main(verbosity=2)
