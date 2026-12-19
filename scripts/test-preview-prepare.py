#!/usr/bin/env python3
"""Exercise synthetic release preparation in disposable directories."""
from __future__ import annotations

import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

from preview_package import ARCHIVE, MANIFEST, create_package

if os.name == 'posix':
    from preview_prepare import PrepareError, digest, prepare, verify_tree
    from preview_quarantine import SYNTHETIC_COMMIT, ingest
    from preview_receive import spool_lock


@unittest.skipUnless(os.name == 'posix', 'Preparation requires Linux')
class PrepareTests(unittest.TestCase):
    """Check integrity, permissions, failure handling and no activation."""

    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.incoming = self.root / 'incoming'
        self.quarantine = self.root / 'quarantine'
        self.releases = self.root / 'releases'
        self.public = self.root / 'public'
        for path, mode in ((self.incoming, 0o700), (self.quarantine, 0o700),
                           (self.releases, 0o750), (self.public, 0o750)):
            path.mkdir(mode=mode)
            path.chmod(mode)
        self.lock = self.root / 'receive.lock'
        self.lock.touch(mode=0o600)
        self.files = {'index.html': b'fixture', 'assets/nested/example.txt': b'test'}
        pending = self.incoming / 'pending'
        self.manifest = create_package(pending, self.files, {
            'commit': SYNTHETIC_COMMIT, 'dirty': False, 'version': '0.0.0-synthetic',
            'lockSha256': '0' * 64,
        })
        pending.chmod(0o700)
        for path in pending.iterdir():
            path.chmod(0o600)
        self.msha = digest((pending / MANIFEST).read_bytes())
        self.asha = digest((pending / ARCHIVE).read_bytes())
        ingest(self.incoming, self.lock, self.quarantine, commit=SYNTHETIC_COMMIT,
               manifest_sha=self.msha, archive_sha=self.asha, synthetic=True,
               uid=os.getuid(), gid=os.getgid(), admin_uid=os.getuid(),
               reserve_bytes=0, import_candidate=True)
        self.candidate = self.quarantine / self.msha
        self.package = self.candidate / 'package'
        self.receipt = self.candidate / 'receipt.json'
        self.destination = self.releases / ('synthetic-' + self.msha)
        self.public_inode = self.public.stat().st_ino

    def process(self, retain: bool = True, **overrides) -> dict:
        options = dict(manifest_sha=self.msha, archive_sha=self.asha,
                       admin_uid=os.getuid(), admin_gid=os.getgid(), web_gid=os.getgid(),
                       reserve_bytes=0, retain=retain)
        options.update(overrides)
        return prepare(self.quarantine, self.releases, self.lock, **options)

    def tearDown(self) -> None:
        self.assertTrue(self.public.is_dir())
        self.assertFalse(self.public.is_symlink())
        self.assertEqual(self.public_inode, self.public.stat().st_ino)
        self.assertEqual([], list(self.public.iterdir()))
        self.assertEqual([], list(self.incoming.iterdir()))

    def change_receipt(self, **updates) -> None:
        data = json.loads(self.receipt.read_bytes())
        data.update(updates)
        self.receipt.write_text(json.dumps(data), encoding='utf-8')

    def test_check_only(self) -> None:
        result = self.process(False)
        self.assertFalse(result['publicationAuthorized'])
        self.assertEqual([], list(self.releases.iterdir()))

    def test_prepare_exact_inventory_and_modes(self) -> None:
        before = self.receipt.read_bytes()
        result = self.process()
        self.assertEqual(before, self.receipt.read_bytes())
        self.assertEqual(result, json.loads((self.destination / 'release.json').read_bytes()))
        self.assertEqual(0o600, stat.S_IMODE((self.destination / 'release.json').stat().st_mode))
        self.assertEqual(0o750, stat.S_IMODE(self.destination.stat().st_mode))
        browser = self.destination / 'browser'
        self.assertEqual(set(self.files), {p.relative_to(browser).as_posix()
                         for p in browser.rglob('*') if p.is_file()})
        for name, data in self.files.items():
            path = browser / name
            self.assertEqual(data, path.read_bytes())
            self.assertEqual(0o640, stat.S_IMODE(path.stat().st_mode))
        self.assertFalse(result['sourceProvenanceVerified'])
        self.assertFalse(result['publicationAuthorized'])

    def test_duplicate_preserves_release(self) -> None:
        self.process()
        ino = self.destination.stat().st_ino
        with self.assertRaisesRegex(PrepareError, 'already exists'):
            self.process()
        self.assertEqual(ino, self.destination.stat().st_ino)

    def test_invalid_archive_hash(self) -> None:
        with self.assertRaisesRegex(PrepareError, 'Archive SHA-256'):
            self.process(archive_sha='a' * 64)
        self.assertEqual([], list(self.releases.iterdir()))

    def test_tampered_manifest(self) -> None:
        path = self.package / MANIFEST
        path.write_bytes(path.read_bytes() + b' ')
        with self.assertRaisesRegex(PrepareError, 'Manifest SHA-256'):
            self.process()

    def test_tampered_archive(self) -> None:
        path = self.package / ARCHIVE
        path.write_bytes(path.read_bytes() + b'x')
        with self.assertRaisesRegex(PrepareError, 'Archive SHA-256'):
            self.process()

    def test_raw_not_trusted(self) -> None:
        (self.candidate / 'raw' / ARCHIVE).write_bytes(b'wrong')
        self.process()
        self.assertEqual(self.files['index.html'],
                         (self.destination / 'browser/index.html').read_bytes())

    def test_missing_raw_rejected(self) -> None:
        (self.candidate / 'raw').rename(self.root / 'raw')
        with self.assertRaisesRegex(PrepareError, 'Incomplete quarantine'):
            self.process()

    def test_receipt_publication_flag(self) -> None:
        self.change_receipt(publicationAuthorized=True)
        with self.assertRaisesRegex(PrepareError, 'publicationAuthorized'):
            self.process()

    def test_receipt_provenance_flag(self) -> None:
        self.change_receipt(sourceProvenanceVerified=True)
        with self.assertRaisesRegex(PrepareError, 'sourceProvenanceVerified'):
            self.process()

    def test_receipt_non_synthetic(self) -> None:
        self.change_receipt(synthetic=False)
        with self.assertRaisesRegex(PrepareError, 'synthetic'):
            self.process()

    def test_receipt_type_mismatch(self) -> None:
        self.change_receipt(schemaVersion=True)
        with self.assertRaisesRegex(PrepareError, 'schemaVersion'):
            self.process()

    def test_receipt_duplicate_key(self) -> None:
        self.receipt.write_text('{"schemaVersion":1,"schemaVersion":1}')
        with self.assertRaisesRegex(ValueError, 'Duplicate JSON key'):
            self.process()

    def test_bad_release_permissions(self) -> None:
        self.releases.chmod(0o777)
        with self.assertRaisesRegex(PrepareError, 'Invalid directory'):
            self.process()

    def test_symlink_private_file(self) -> None:
        path = self.package / ARCHIVE
        path.rename(self.root / 'archive')
        path.symlink_to(self.root / 'archive')
        with self.assertRaises(ValueError):
            self.process()

    def test_hardlink_private_file(self) -> None:
        os.link(self.package / ARCHIVE, self.root / 'hardlink')
        with self.assertRaises(ValueError):
            self.process()

    def test_fifo_private_file(self) -> None:
        path = self.package / ARCHIVE
        path.unlink()
        os.mkfifo(path, 0o600)
        with self.assertRaises(ValueError):
            self.process()

    def test_stale_staging_preserved(self) -> None:
        stale = self.releases / '.prepare-existing'
        stale.mkdir()
        with self.assertRaisesRegex(PrepareError, 'Stale preparation'):
            self.process()
        self.assertTrue(stale.is_dir())

    def test_lock_busy(self) -> None:
        with spool_lock(self.lock, os.getuid()):
            with self.assertRaisesRegex(ValueError, 'Spool is busy'):
                self.process()
        self.assertEqual([], list(self.releases.iterdir()))

    def test_insufficient_space(self) -> None:
        with self.assertRaisesRegex(PrepareError, 'Insufficient free disk'):
            self.process(reserve_bytes=10**30)
        self.assertEqual([], list(self.releases.iterdir()))

    def test_failure_during_extraction_cleans_staging(self) -> None:
        with patch('preview_prepare.verify_tree', side_effect=PrepareError('test failure')):
            with self.assertRaisesRegex(PrepareError, 'test failure'):
                self.process()
        self.assertEqual([], list(self.releases.iterdir()))

    def test_failed_final_sync_preserves_prepared_release(self) -> None:
        import preview_prepare
        original = preview_prepare.sync_directory
        def fail_final(path: Path) -> None:
            if path == self.releases:
                raise OSError('final sync failed')
            original(path)
        with patch('preview_prepare.sync_directory', side_effect=fail_final):
            with self.assertRaisesRegex(OSError, 'final sync failed'):
                self.process()
        self.assertTrue(self.destination.is_dir())

    def test_verify_tree_rejects_modified_file(self) -> None:
        self.process()
        browser = self.destination / 'browser'
        (browser / 'index.html').write_bytes(b'changed')
        from preview_package import checked_records
        with self.assertRaises(PrepareError):
            verify_tree(browser, checked_records(self.manifest['files']), os.getuid(), os.getgid())


if __name__ == '__main__':
    unittest.main(verbosity=2)
