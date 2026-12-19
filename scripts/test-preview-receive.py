#!/usr/bin/env python3
"""Linux spool tests: no production paths, SSH or administrative actions."""
from __future__ import annotations

import io
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_transport import HEADER, MAGIC, MAX_ARCHIVE, TransportError, write_frame

if os.name == 'posix':
    from preview_receive import (
        ARCHIVE, MANIFEST, PENDING_NAME, STAGING_NAME,
        ReceiveError, deadline, receive, spool_lock,
    )

MANIFEST_BYTES = b'{"test":true}\n'
ARCHIVE_BYTES = b'PK\x00\xff\r\n'


def sample_frame() -> bytes:
    """Generate an intentionally synthetic transport payload."""
    output = io.BytesIO()
    write_frame(output, MANIFEST_BYTES, ARCHIVE_BYTES)
    return output.getvalue()


@unittest.skipUnless(os.name == 'posix', 'Receiver requires Linux; run on Debian')
class ReceiveTests(unittest.TestCase):
    """Exercise an isolated temporary spool only."""

    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.incoming = self.root / 'incoming'
        self.incoming.mkdir(mode=0o700)
        self.lock = self.root / 'receive.lock'
        self.lock.touch(mode=0o600)
        self.pending = self.incoming / PENDING_NAME
        self.staging = self.incoming / STAGING_NAME

    def send(self, data: bytes) -> None:
        """Receive into a temporary spool, with the test user's lock."""
        receive(io.BytesIO(data), self.incoming, self.lock,
                expected_lock_uid=os.getuid(), reserve_bytes=0)

    def test_valid_frame(self) -> None:
        self.send(sample_frame())
        self.assertEqual(MANIFEST_BYTES, (self.pending / MANIFEST).read_bytes())
        self.assertEqual(ARCHIVE_BYTES, (self.pending / ARCHIVE).read_bytes())
        self.assertEqual({MANIFEST, ARCHIVE}, {p.name for p in self.pending.iterdir()})
        self.assertFalse(self.staging.exists())

    def test_private_modes(self) -> None:
        self.send(sample_frame())
        self.assertEqual(0o700, stat.S_IMODE(self.pending.stat().st_mode))
        for path in self.pending.iterdir():
            self.assertEqual(0o600, stat.S_IMODE(path.stat().st_mode))

    def test_second_upload_preserves_pending(self) -> None:
        self.send(sample_frame())
        with self.assertRaisesRegex(ReceiveError, 'Incoming is not empty'):
            self.send(sample_frame())
        self.assertEqual(ARCHIVE_BYTES, (self.pending / ARCHIVE).read_bytes())

    def test_stale_staging_preserved(self) -> None:
        self.staging.mkdir()
        (self.staging / 'unexpected').write_bytes(b'preserve')
        with self.assertRaises(ReceiveError):
            self.send(sample_frame())
        self.assertEqual(b'preserve', (self.staging / 'unexpected').read_bytes())

    def test_unexpected_entry_preserved(self) -> None:
        path = self.incoming / 'unexpected'
        path.write_bytes(b'preserve')
        with self.assertRaises(ReceiveError):
            self.send(sample_frame())
        self.assertEqual(b'preserve', path.read_bytes())

    def test_concurrent_upload_rejected(self) -> None:
        with spool_lock(self.lock, os.getuid()):
            with self.assertRaisesRegex(ReceiveError, 'Spool is busy'):
                self.send(sample_frame())
        self.assertEqual([], list(self.incoming.iterdir()))

    def test_lock_released_after_error(self) -> None:
        with self.assertRaises(TransportError):
            self.send(b'')
        self.send(sample_frame())
        self.assertTrue(self.pending.is_dir())

    def test_lock_missing(self) -> None:
        self.lock.unlink()
        with self.assertRaises(OSError):
            self.send(sample_frame())

    def test_lock_symlink_rejected(self) -> None:
        self.lock.unlink()
        actual = self.root / 'actual-lock'
        actual.touch()
        self.lock.symlink_to(actual)
        with self.assertRaises(OSError):
            self.send(sample_frame())

    def test_lock_hardlink_rejected(self) -> None:
        os.link(self.lock, self.root / 'second-lock-link')
        with self.assertRaisesRegex(ReceiveError, 'Invalid spool lock'):
            self.send(sample_frame())

    def test_lock_wrong_owner(self) -> None:
        with self.assertRaisesRegex(ReceiveError, 'Invalid spool lock'):
            with spool_lock(self.lock, os.getuid() + 1):
                self.fail('unexpected lock acquisition')

    def test_incoming_symlink_rejected(self) -> None:
        self.incoming.rmdir()
        actual = self.root / 'actual-incoming'
        actual.mkdir()
        self.incoming.symlink_to(actual, target_is_directory=True)
        with self.assertRaisesRegex(ReceiveError, 'Invalid incoming directory'):
            self.send(sample_frame())
        self.assertEqual([], list(actual.iterdir()))

    def test_invalid_header(self) -> None:
        with self.assertRaises(TransportError):
            self.send(b'invalid')
        self.assertEqual([], list(self.incoming.iterdir()))

    def test_excessive_size(self) -> None:
        raw = HEADER.pack(MAGIC, 1, MAX_ARCHIVE + 1, bytes(32), bytes(32))
        with self.assertRaises(TransportError):
            self.send(raw)
        self.assertEqual([], list(self.incoming.iterdir()))

    def test_insufficient_disk(self) -> None:
        with patch('preview_receive.os.statvfs', return_value=type('FS', (), {'f_bavail': 1, 'f_frsize': 1, 'f_favail': 100})()):
            with self.assertRaisesRegex(ReceiveError, 'Insufficient free disk'):
                self.send(sample_frame())
        self.assertEqual([], list(self.incoming.iterdir()))

    def test_insufficient_inodes(self) -> None:
        with patch('preview_receive.os.statvfs', return_value=type('FS', (), {'f_bavail': 1024, 'f_frsize': 4096, 'f_favail': 1})()):
            with self.assertRaisesRegex(ReceiveError, 'Insufficient free inodes'):
                self.send(sample_frame())
        self.assertEqual([], list(self.incoming.iterdir()))

    def test_truncated_payload_cleanup(self) -> None:
        with self.assertRaises(TransportError):
            self.send(sample_frame()[:-1])
        self.assertEqual([], list(self.incoming.iterdir()))

    def test_corrupted_payload_cleanup(self) -> None:
        data = bytearray(sample_frame())
        data[-1] ^= 1
        with self.assertRaises(TransportError):
            self.send(bytes(data))
        self.assertEqual([], list(self.incoming.iterdir()))

    def test_trailing_data_cleanup(self) -> None:
        with self.assertRaises(TransportError):
            self.send(sample_frame() + b'x')
        self.assertEqual([], list(self.incoming.iterdir()))

    def test_blocked_eof_deadline_cleanup(self) -> None:
        read_fd, write_fd = os.pipe()
        try:
            os.write(write_fd, sample_frame())
            with os.fdopen(read_fd, 'rb') as source:
                with self.assertRaisesRegex(ReceiveError, 'deadline exceeded'):
                    with deadline(0.1):
                        receive(source, self.incoming, self.lock,
                                expected_lock_uid=os.getuid(), reserve_bytes=0)
        finally:
            os.close(write_fd)
        self.assertEqual([], list(self.incoming.iterdir()))

    def test_final_sync_failure_preserves_pending(self) -> None:
        with patch('preview_receive.sync_directory', side_effect=[None, OSError('test')]):
            with self.assertRaises(OSError):
                self.send(sample_frame())
        self.assertEqual(ARCHIVE_BYTES, (self.pending / ARCHIVE).read_bytes())
        self.assertFalse(self.staging.exists())


if __name__ == '__main__':
    unittest.main(verbosity=2)
