#!/usr/bin/env python3
"""Exercise activation transitions and interruption evidence in temporary paths."""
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
    from preview_activate import ActivationError, Layout, activate, plan
    from preview_package import ARCHIVE, MANIFEST, create_package
    from preview_prepare import digest, prepare
    from preview_quarantine import SYNTHETIC_COMMIT, ingest, write_receipt
    from preview_receive import spool_lock


@unittest.skipUnless(os.name == 'posix', 'Activation requires Linux')
class ActivationTests(unittest.TestCase):
    """No production public directory, state or network is touched."""

    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        base = self.root / 'base'
        admin = self.root / 'admin'
        quarantine = admin / 'quarantine'
        state = admin / 'state'
        self.incoming = self.root / 'incoming'
        lock = self.root / 'receive.lock'
        for path, mode in ((base, 0o750), (base / 'public', 0o750),
                           (base / 'releases', 0o750), (admin, 0o700),
                           (quarantine, 0o700), (state, 0o700),
                           (self.incoming, 0o700)):
            path.mkdir(mode=mode)
            path.chmod(mode)
        lock.touch(mode=0o600)
        self.layout = Layout(base, quarantine, state, admin / 'bootstrap', lock,
                             os.getuid(), os.getgid(), os.getgid(), os.getuid())
        self.original_inode = self.layout.public.stat().st_ino

    def candidate(self, label: str, *, complete: bool = True) -> tuple[str, str]:
        files = {'index.html': label.encode(), 'chunk-TEST1234.js': b'fixture'}
        if complete:
            files['app-shell.html'] = label.encode()
        pending = self.incoming / 'pending'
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

    def inspect(self, hashes: tuple[str, str]) -> dict:
        return plan(self.layout, *hashes)

    def switch(self, hashes: tuple[str, str]) -> dict:
        return activate(self.layout, *hashes)

    def seed_confirmed_for_test(self, hashes: tuple[str, str]) -> None:
        """Simulate a prior confirmation only; production confirmation is not implemented."""
        transaction = self.switch(hashes)
        target = transaction['target']
        write_receipt(self.layout.current, {
            'schemaVersion': 1, 'kind': 'preview-current', 'operationId': 1,
            'releaseId': target['releaseId'], 'manifestSha256': hashes[0],
            'archiveSha256': hashes[1], 'publicationAuthorized': False,
        })
        self.layout.transaction.unlink()

    def test_read_only_plan(self) -> None:
        hashes = self.candidate('A')
        value = self.inspect(hashes)
        self.assertEqual([], value['missingRequiredFiles'])
        self.assertEqual('intent', value['phase'])
        self.assertFalse(self.layout.bootstrap.exists())
        self.assertFalse(self.layout.transaction.exists())
        self.assertEqual(self.original_inode, self.layout.public.stat().st_ino)

    def test_incomplete_fixture_reports_missing_and_refuses_activation(self) -> None:
        hashes = self.candidate('A', complete=False)
        self.assertEqual(['app-shell.html'], self.inspect(hashes)['missingRequiredFiles'])
        with self.assertRaisesRegex(ActivationError, 'required files'):
            self.switch(hashes)
        self.assertFalse(self.layout.transaction.exists())
        self.assertEqual(self.original_inode, self.layout.public.stat().st_ino)

    def test_first_switch_preserves_original_and_leaves_pending(self) -> None:
        hashes = self.candidate('A')
        value = self.switch(hashes)
        self.assertEqual('switched', value['phase'])
        self.assertTrue(self.layout.public.is_symlink())
        self.assertEqual(b'A', (self.layout.public / 'index.html').read_bytes())
        self.assertEqual(self.original_inode, self.layout.original.stat().st_ino)
        self.assertFalse(self.layout.current.exists())
        self.assertTrue(self.layout.transaction.is_file())
        self.assertFalse(value['publicationAuthorized'])

    def test_second_switch_uses_replace_and_preserves_old_release(self) -> None:
        a, b = self.candidate('A'), self.candidate('B')
        self.seed_confirmed_for_test(a)
        with patch('preview_activate.os.replace', wraps=os.replace) as replacement:
            value = self.switch(b)
        switches = [call for call in replacement.call_args_list
                    if call.args[1] == self.layout.public]
        self.assertEqual(1, len(switches))
        self.assertEqual(2, value['operationId'])
        self.assertEqual(b'B', (self.layout.public / 'index.html').read_bytes())
        self.assertEqual(b'A', (self.layout.releases / ('synthetic-' + a[0])
                                / 'browser/index.html').read_bytes())
        self.assertEqual(1, activation.load_private(self.layout.current, self.layout)['operationId'])

    def test_pending_blocks_next_operation(self) -> None:
        a, b = self.candidate('A'), self.candidate('B')
        self.switch(a)
        with self.assertRaisesRegex(ActivationError, 'Pending activation'):
            self.switch(b)
        self.assertEqual(b'A', (self.layout.public / 'index.html').read_bytes())

    def test_same_release_rejected(self) -> None:
        hashes = self.candidate('A')
        self.seed_confirmed_for_test(hashes)
        with self.assertRaisesRegex(ActivationError, 'already confirmed'):
            self.switch(hashes)

    def test_modified_prepared_file_rejected(self) -> None:
        hashes = self.candidate('A')
        path = self.layout.releases / ('synthetic-' + hashes[0]) / 'browser/index.html'
        path.write_bytes(b'X')
        with self.assertRaisesRegex(ValueError, 'hash mismatch'):
            self.switch(hashes)
        self.assertFalse(self.layout.transaction.exists())

    def test_modified_receipt_rejected(self) -> None:
        hashes = self.candidate('A')
        path = self.layout.quarantine / hashes[0] / 'receipt.json'
        path.write_bytes(path.read_bytes() + b' ')
        with self.assertRaisesRegex(ActivationError, 'quarantineReceiptSha256'):
            self.inspect(hashes)

    def test_metadata_authorization_rejected(self) -> None:
        import json
        hashes = self.candidate('A')
        path = self.layout.releases / ('synthetic-' + hashes[0]) / 'release.json'
        value = json.loads(path.read_bytes())
        value['publicationAuthorized'] = True
        path.write_text(json.dumps(value))
        with self.assertRaisesRegex(ActivationError, 'publicationAuthorized'):
            self.switch(hashes)

    def test_nonempty_public_rejected(self) -> None:
        hashes = self.candidate('A')
        (self.layout.public / 'file').touch()
        with self.assertRaisesRegex(ActivationError, 'not empty'):
            self.switch(hashes)

    def test_unexpected_public_symlink_rejected(self) -> None:
        hashes = self.candidate('A')
        self.layout.public.rmdir()
        self.layout.public.symlink_to(self.root)
        with self.assertRaises(ValueError):
            self.switch(hashes)

    def test_current_pointer_disagreement_rejected(self) -> None:
        a, b = self.candidate('A'), self.candidate('B')
        self.seed_confirmed_for_test(a)
        self.layout.public.unlink()
        self.layout.public.symlink_to(self.root)
        with self.assertRaisesRegex(ActivationError, 'pointer differs'):
            self.switch(b)

    def test_stale_temporary_link_rejected(self) -> None:
        hashes = self.candidate('A')
        (self.layout.base / '.public-next-1').symlink_to(self.root)
        with self.assertRaisesRegex(ActivationError, 'Stale temporary'):
            self.switch(hashes)

    def test_stale_state_rejected(self) -> None:
        hashes = self.candidate('A')
        (self.layout.state / '.activation-stale').mkdir()
        with self.assertRaisesRegex(ActivationError, 'Stale state'):
            self.inspect(hashes)

    def test_busy_lock_rejected(self) -> None:
        hashes = self.candidate('A')
        with spool_lock(self.layout.lock, os.getuid()):
            with self.assertRaisesRegex(ValueError, 'Spool is busy'):
                self.switch(hashes)

    def test_intent_failure_does_not_change_public(self) -> None:
        hashes = self.candidate('A')
        with patch('preview_activate.persist_transaction', side_effect=OSError('intent failed')):
            with self.assertRaisesRegex(OSError, 'intent failed'):
                self.switch(hashes)
        self.assertEqual(self.original_inode, self.layout.public.stat().st_ino)

    def test_interruption_before_first_pointer_switch_preserves_intent(self) -> None:
        hashes = self.candidate('A')
        original = os.replace
        def fail_pointer(src: Path, dst: Path) -> None:
            if dst == self.layout.public:
                raise OSError('pointer failed')
            original(src, dst)
        with patch('preview_activate.os.replace', side_effect=fail_pointer):
            with self.assertRaisesRegex(OSError, 'pointer failed'):
                self.switch(hashes)
        self.assertFalse(self.layout.public.exists())
        self.assertEqual(self.original_inode, self.layout.original.stat().st_ino)
        self.assertEqual('intent', activation.load_private(self.layout.transaction, self.layout)['phase'])
        self.assertTrue((self.layout.base / '.public-next-1').is_symlink())

    def test_interruption_after_pointer_switch_preserves_intent(self) -> None:
        hashes = self.candidate('A')
        original = activation.persist_transaction
        def fail_final(layout: Layout, value: dict, *, replace: bool = False) -> None:
            if replace:
                raise OSError('final journal failed')
            original(layout, value, replace=replace)
        with patch('preview_activate.persist_transaction', side_effect=fail_final):
            with self.assertRaisesRegex(OSError, 'final journal failed'):
                self.switch(hashes)
        self.assertEqual(b'A', (self.layout.public / 'index.html').read_bytes())
        self.assertEqual('intent', activation.load_private(self.layout.transaction, self.layout)['phase'])
        self.assertFalse(self.layout.current.exists())

    def test_second_switch_failure_preserves_existing_pointer(self) -> None:
        a, b = self.candidate('A'), self.candidate('B')
        self.seed_confirmed_for_test(a)
        original = os.replace
        def fail_pointer(src: Path, dst: Path) -> None:
            if dst == self.layout.public:
                raise OSError('pointer failed')
            original(src, dst)
        with patch('preview_activate.os.replace', side_effect=fail_pointer):
            with self.assertRaisesRegex(OSError, 'pointer failed'):
                self.switch(b)
        self.assertEqual(b'A', (self.layout.public / 'index.html').read_bytes())
        self.assertEqual('intent', activation.load_private(self.layout.transaction, self.layout)['phase'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
