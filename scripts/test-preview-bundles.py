#!/usr/bin/env python3
"""Verify immutable bundle retention and integration with the synthetic activator."""
from __future__ import annotations

import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

if os.name == 'posix':
    from preview_activate import Layout, activate, plan
    from preview_bundles import BUNDLE, BundleError, inventory, pool_path, retain_for_switch
    from preview_package import ARCHIVE, MANIFEST, create_package
    from preview_prepare import digest, prepare
    from preview_quarantine import SYNTHETIC_COMMIT, ingest
    from preview_receive import spool_lock
    from preview_recover import confirm, revert


@unittest.skipUnless(os.name == 'posix', 'Bundle retention requires Linux')
class BundleTests(unittest.TestCase):
    """Use disposable layouts with real package verification and pointer changes."""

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

    def retain(self, hashes: tuple[str, str], **options) -> dict:
        transaction = plan(self.layout, *hashes)
        with spool_lock(self.layout.lock, os.getuid()):
            return retain_for_switch(self.layout, transaction, **options)

    def test_allowed_names(self) -> None:
        for name in ('main-MRK3EWVM.js', 'chunk-K6gwvbw5.js', 'styles-UXCAXU2G.css',
                     'chunk-A1234567.css', 'polyfills-ABCDEF12.mjs'):
            self.assertTrue(BUNDLE.fullmatch(name), name)

    def test_denied_names(self) -> None:
        for name in ('index.html', 'app-shell.html', 'robots.txt', 'manifest.json',
                     'main-123.js', 'main-ABCDEFGHI.js', 'main-ABCDEF12.js.map',
                     'assets/chunk-K6gwvbw5.js', 'other-K6gwvbw5.js', 'styles-ABCDEF12.js'):
            self.assertFalse(BUNDLE.fullmatch(name), name)

    def test_only_versioned_root_bundles(self) -> None:
        hashes = self.candidate('A', {'chunk-K6gwvbw5.js': b'A', 'styles-UXCAXU2G.css': b'B',
                                      'assets/chunk-TEST1234.js': b'C', 'i18n/es/public.json': b'{}'})
        result = self.retain(hashes)
        self.assertEqual(['chunk-K6gwvbw5.js', 'styles-UXCAXU2G.css'], result['added'])
        self.assertEqual(set(result['added']), set(inventory(self.layout)))
        self.assertEqual(0o750, stat.S_IMODE(self.pool.stat().st_mode))
        self.assertEqual(0o640, stat.S_IMODE((self.pool / result['added'][0]).stat().st_mode))

    def test_identical_reuse_no_overwrite(self) -> None:
        hashes = self.candidate('A', {'chunk-TEST1234.js': b'A'})
        self.retain(hashes)
        path = self.pool / 'chunk-TEST1234.js'
        before = path.stat().st_ino
        self.assertEqual(['chunk-TEST1234.js'], self.retain(hashes)['reused'])
        self.assertEqual(before, path.stat().st_ino)

    def test_collision_blocks_activation(self) -> None:
        a = self.candidate('A', {'chunk-TEST1234.js': b'A'})
        b = self.candidate('B', {'chunk-TEST1234.js': b'B'})
        activate(self.layout, *a)
        confirm(self.layout, 1)
        with self.assertRaisesRegex(BundleError, 'collision'):
            activate(self.layout, *b)
        self.assertEqual(b'A', (self.layout.public / 'index.html').read_bytes())
        self.assertEqual(b'A', (self.pool / 'chunk-TEST1234.js').read_bytes())
        self.assertFalse(self.layout.transaction.exists())

    def test_pool_collision_without_previous(self) -> None:
        a = self.candidate('A', {'chunk-TEST1234.js': b'A'})
        b = self.candidate('B', {'chunk-TEST1234.js': b'B'})
        self.retain(a)
        with self.assertRaisesRegex(BundleError, 'collision'):
            activate(self.layout, *b)
        self.assertEqual(self.public_inode, self.layout.public.stat().st_ino)
        self.assertFalse(self.layout.transaction.exists())

    def test_switch_and_revert_keep_both_bundles(self) -> None:
        a = self.candidate('A', {'chunk-OLD12345.js': b'old'})
        b = self.candidate('B', {'chunk-NEW12345.js': b'new'})
        activate(self.layout, *a)
        confirm(self.layout, 1)
        activate(self.layout, *b)
        self.assertEqual(b'old', (self.pool / 'chunk-OLD12345.js').read_bytes())
        self.assertEqual(b'new', (self.pool / 'chunk-NEW12345.js').read_bytes())
        self.assertFalse((self.layout.public / 'chunk-OLD12345.js').exists())
        revert(self.layout, 2)
        self.assertEqual(b'A', (self.layout.public / 'index.html').read_bytes())
        self.assertEqual({'chunk-OLD12345.js', 'chunk-NEW12345.js'}, set(inventory(self.layout)))

    def test_pool_symlink_rejected(self) -> None:
        self.pool.symlink_to(self.layout.state)
        with self.assertRaises(ValueError):
            inventory(self.layout)

    def test_bundle_symlink_rejected(self) -> None:
        self.pool.mkdir(mode=0o750)
        self.pool.chmod(0o750)
        (self.pool / 'chunk-TEST1234.js').symlink_to(self.layout.state)
        with self.assertRaises(BundleError):
            inventory(self.layout)

    def test_bundle_hardlink_rejected(self) -> None:
        hashes = self.candidate('A', {'chunk-TEST1234.js': b'A'})
        self.retain(hashes)
        os.link(self.pool / 'chunk-TEST1234.js', self.layout.state / 'extra')
        with self.assertRaises(BundleError):
            inventory(self.layout)

    def test_unexpected_name_rejected(self) -> None:
        self.pool.mkdir(mode=0o750)
        self.pool.chmod(0o750)
        (self.pool / 'index.html').write_bytes(b'A')
        with self.assertRaisesRegex(BundleError, 'Unexpected bundle'):
            inventory(self.layout)

    def test_wrong_mode_rejected(self) -> None:
        hashes = self.candidate('A', {'chunk-TEST1234.js': b'A'})
        self.retain(hashes)
        (self.pool / 'chunk-TEST1234.js').chmod(0o666)
        with self.assertRaises(BundleError):
            inventory(self.layout)

    def test_modified_source_rejected(self) -> None:
        hashes = self.candidate('A', {'chunk-TEST1234.js': b'A'})
        path = self.layout.releases / ('synthetic-' + hashes[0]) / 'browser/chunk-TEST1234.js'
        path.write_bytes(b'B')
        with self.assertRaises(ValueError):
            activate(self.layout, *hashes)
        self.assertFalse(self.pool.exists())

    def test_stale_stage_rejected(self) -> None:
        hashes = self.candidate('A', {})
        (self.layout.state / '.bundle-stage-stale').mkdir()
        with self.assertRaisesRegex(ValueError, 'Stale'):
            activate(self.layout, *hashes)

    def test_insufficient_space_before_write(self) -> None:
        hashes = self.candidate('A', {'chunk-TEST1234.js': b'A'})
        with self.assertRaisesRegex(BundleError, 'Insufficient free disk'):
            self.retain(hashes, reserve_bytes=10**30)
        self.assertFalse(self.pool.exists())

    def test_partial_copy_keeps_only_verified_file(self) -> None:
        hashes = self.candidate('A', {'chunk-AAA12345.js': b'A', 'chunk-BBB12345.js': b'B'})
        original = os.rename
        def fail_second(src: Path, dst: Path) -> None:
            if dst == self.pool / 'chunk-BBB12345.js':
                raise OSError('copy failed')
            original(src, dst)
        with patch('preview_bundles.os.rename', side_effect=fail_second):
            with self.assertRaises(OSError):
                activate(self.layout, *hashes)
        self.assertEqual({'chunk-AAA12345.js'}, set(inventory(self.layout)))
        self.assertFalse(self.layout.transaction.exists())
        self.assertEqual(self.public_inode, self.layout.public.stat().st_ino)
        activate(self.layout, *hashes)
        self.assertEqual(2, len(inventory(self.layout)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
