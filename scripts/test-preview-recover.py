#!/usr/bin/env python3
"""Exercise synthetic confirmation and rollback under interrupted operations."""
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

if os.name == 'posix':
    import preview_activate as activation
    import preview_recover as recovery
    from preview_activate import Layout, activate, plan
    from preview_package import ARCHIVE, MANIFEST, create_package
    from preview_prepare import digest, prepare
    from preview_quarantine import SYNTHETIC_COMMIT, ingest
    from preview_recover import confirm, revert, status


@unittest.skipUnless(os.name == 'posix', 'Recovery requires Linux')
class RecoveryTests(unittest.TestCase):
    """Use a fully disposable layout; no production activation or HTTP."""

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
        self.inode = self.layout.public.stat().st_ino

    def candidate(self, label: str) -> tuple[str, str]:
        pending = self.incoming / 'pending'
        create_package(pending, {'index.html': label.encode(), 'app-shell.html': label.encode()}, {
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

    def switch(self, label: str) -> tuple[str, str]:
        hashes = self.candidate(label)
        activate(self.layout, *hashes)
        return hashes

    def content(self) -> bytes:
        return (self.layout.public / 'index.html').read_bytes()

    def history(self, number: int) -> dict:
        return activation.load_private(
            self.layout.state / 'operations' / f'{number:012d}.json', self.layout)

    def assert_original(self) -> None:
        self.assertFalse(self.layout.public.is_symlink())
        self.assertEqual(self.inode, self.layout.public.stat().st_ino)
        self.assertEqual([], list(self.layout.public.iterdir()))
        self.assertFalse(self.layout.original.exists())
        self.assertFalse(self.layout.current.exists())
        self.assertFalse(self.layout.transaction.exists())

    def test_initial_status_read_only(self) -> None:
        self.assertEqual({'current': None, 'pending': None, 'public': 'original'}, status(self.layout))
        self.assertFalse(self.layout.bootstrap.exists())

    def test_confirm_initial(self) -> None:
        self.switch('A')
        value = confirm(self.layout, 1)
        self.assertEqual('confirmed', value['phase'])
        self.assertTrue(value['operatorHttpChecked'])
        self.assertEqual(value, self.history(1))
        self.assertFalse(self.layout.transaction.exists())
        self.assertEqual(b'A', self.content())
        self.assertEqual('confirmed', status(self.layout)['public'])

    def test_revert_initial(self) -> None:
        self.switch('A')
        value = revert(self.layout, 1)
        self.assertEqual('reverted', value['phase'])
        self.assertEqual(value, self.history(1))
        self.assert_original()

    def test_operation_id_not_reused_after_revert(self) -> None:
        hashes = self.switch('A')
        revert(self.layout, 1)
        self.assertEqual(2, plan(self.layout, *hashes)['operationId'])
        self.assertEqual(2, activate(self.layout, *hashes)['operationId'])
        confirm(self.layout, 2)
        self.assertEqual('reverted', self.history(1)['phase'])
        self.assertEqual('confirmed', self.history(2)['phase'])

    def test_revert_second_preserves_current(self) -> None:
        self.switch('A')
        confirm(self.layout, 1)
        self.switch('B')
        revert(self.layout, 2)
        self.assertEqual(b'A', self.content())
        self.assertEqual(1, status(self.layout)['current']['operationId'])
        self.assertFalse(self.layout.transaction.exists())

    def test_confirmed_rollback_as_new_activation(self) -> None:
        a = self.switch('A')
        confirm(self.layout, 1)
        self.switch('B')
        confirm(self.layout, 2)
        self.assertEqual(3, activate(self.layout, *a)['operationId'])
        confirm(self.layout, 3)
        self.assertEqual(b'A', self.content())
        self.assertEqual(3, status(self.layout)['current']['operationId'])
        self.assertEqual('confirmed', self.history(2)['phase'])

    def test_wrong_operation_id(self) -> None:
        self.switch('A')
        with self.assertRaises(ValueError):
            revert(self.layout, 2)
        self.assertEqual(b'A', self.content())

    def test_confirmation_rejects_modified_target(self) -> None:
        self.switch('A')
        (self.layout.public / 'index.html').write_bytes(b'X')
        with self.assertRaises(ValueError):
            confirm(self.layout, 1)
        # Reversion needs no trust in the rejected target.
        revert(self.layout, 1)
        self.assert_original()

    def test_revert_rejects_modified_previous(self) -> None:
        a = self.switch('A')
        confirm(self.layout, 1)
        self.switch('B')
        path = self.layout.releases / ('synthetic-' + a[0]) / 'browser/index.html'
        path.write_bytes(b'X')
        with self.assertRaises(ValueError):
            revert(self.layout, 2)
        self.assertEqual(b'B', self.content())

    def test_unrelated_pointer_rejected(self) -> None:
        self.switch('A')
        self.layout.public.unlink()
        self.layout.public.symlink_to(self.layout.base)
        with self.assertRaisesRegex(ValueError, 'unrelated'):
            revert(self.layout, 1)
        self.assertEqual(str(self.layout.base), os.readlink(self.layout.public))

    def test_recover_intent_before_link(self) -> None:
        hashes = self.candidate('A')
        with patch('preview_activate.os.symlink', side_effect=OSError('link failed')):
            with self.assertRaises(OSError):
                activate(self.layout, *hashes)
        self.assertEqual('original', status(self.layout)['public'])
        revert(self.layout, 1)
        self.assert_original()

    def test_recover_first_after_original_move(self) -> None:
        hashes = self.candidate('A')
        replace = os.replace
        def fail_pointer(src: Path, dst: Path) -> None:
            if dst == self.layout.public:
                raise OSError('switch failed')
            replace(src, dst)
        with patch('preview_activate.os.replace', side_effect=fail_pointer):
            with self.assertRaises(OSError):
                activate(self.layout, *hashes)
        self.assertEqual('missing', status(self.layout)['public'])
        revert(self.layout, 1)
        self.assert_original()

    def test_recover_after_switch_before_phase(self) -> None:
        hashes = self.candidate('A')
        original = activation.persist_transaction
        def fail_final(layout: Layout, value: dict, *, replace: bool = False) -> None:
            if replace:
                raise OSError('phase failed')
            original(layout, value, replace=replace)
        with patch('preview_activate.persist_transaction', side_effect=fail_final):
            with self.assertRaises(OSError):
                activate(self.layout, *hashes)
        self.assertEqual('target', status(self.layout)['public'])
        with self.assertRaisesRegex(ValueError, 'interrupted'):
            confirm(self.layout, 1)
        revert(self.layout, 1)
        self.assert_original()

    def test_resume_revert_after_public_unlink(self) -> None:
        self.switch('A')
        rename = os.rename
        def fail_restore(src: Path, dst: Path) -> None:
            if src == self.layout.original:
                raise OSError('restore failed')
            rename(src, dst)
        with patch('preview_recover.os.rename', side_effect=fail_restore):
            with self.assertRaises(OSError):
                revert(self.layout, 1)
        self.assertEqual('missing', status(self.layout)['public'])
        revert(self.layout, 1)
        self.assert_original()

    def test_resume_revert_after_previous_link_created(self) -> None:
        self.switch('A')
        confirm(self.layout, 1)
        self.switch('B')
        replace = os.replace
        def fail_pointer(src: Path, dst: Path) -> None:
            if dst == self.layout.public:
                raise OSError('restore link failed')
            replace(src, dst)
        with patch('preview_recover.os.replace', side_effect=fail_pointer):
            with self.assertRaises(OSError):
                revert(self.layout, 2)
        self.assertEqual(b'B', self.content())
        revert(self.layout, 2)
        self.assertEqual(b'A', self.content())

    def test_resume_confirmation_after_current_write(self) -> None:
        self.switch('A')
        original = recovery.phase
        def fail_final(layout: Layout, t: dict, value: str) -> None:
            if value == 'confirmed':
                raise OSError('final phase failed')
            original(layout, t, value)
        with patch('preview_recover.phase', side_effect=fail_final):
            with self.assertRaises(OSError):
                confirm(self.layout, 1)
        self.assertEqual('confirming', status(self.layout)['pending']['phase'])
        with self.assertRaisesRegex(ValueError, 'confirmation decision'):
            revert(self.layout, 1)
        confirm(self.layout, 1)
        self.assertFalse(self.layout.transaction.exists())

    def test_resume_confirmation_before_current_write(self) -> None:
        self.switch('A')
        original = recovery.atomic_record
        def fail_current(layout: Layout, path: Path, value: dict) -> None:
            if path == self.layout.current:
                raise OSError('current failed')
            original(layout, path, value)
        with patch('preview_recover.atomic_record', side_effect=fail_current):
            with self.assertRaises(OSError):
                confirm(self.layout, 1)
        self.assertFalse(self.layout.current.exists())
        confirm(self.layout, 1)
        self.assertEqual('confirmed', self.history(1)['phase'])

    def test_resume_final_archive_failure(self) -> None:
        self.switch('A')
        with patch('preview_recover.finish', side_effect=OSError('archive failed')):
            with self.assertRaises(OSError):
                revert(self.layout, 1)
        self.assertEqual('reverted', status(self.layout)['pending']['phase'])
        revert(self.layout, 1)
        self.assert_original()

    def test_resume_archive_already_written(self) -> None:
        self.switch('A')
        unlink = Path.unlink
        def fail_clear(path: Path, *args, **kwargs) -> None:
            if path == self.layout.transaction:
                raise OSError('clear failed')
            unlink(path, *args, **kwargs)
        with patch('pathlib.Path.unlink', new=fail_clear):
            with self.assertRaises(OSError):
                confirm(self.layout, 1)
        self.assertEqual('confirmed', self.history(1)['phase'])
        confirm(self.layout, 1)
        self.assertFalse(self.layout.transaction.exists())

    def test_unexpected_temp_link_refused(self) -> None:
        self.switch('A')
        path = self.layout.base / '.public-next-9'
        path.symlink_to(self.layout.base)
        with self.assertRaisesRegex(ValueError, 'Unexpected temporary'):
            revert(self.layout, 1)
        self.assertTrue(path.is_symlink())

    def test_stale_state_refused(self) -> None:
        self.switch('A')
        (self.layout.state / '.activation-unknown').mkdir()
        with self.assertRaisesRegex(ValueError, 'Stale state'):
            revert(self.layout, 1)
        self.assertEqual(b'A', self.content())

    def test_status_refuses_stale_link_without_transaction(self) -> None:
        (self.layout.base / '.public-next-1').symlink_to(self.layout.base)
        with self.assertRaisesRegex(ValueError, 'Stale temporary'):
            status(self.layout)


if __name__ == '__main__':
    unittest.main(verbosity=2)
