#!/usr/bin/env python3
"""Test client verification and SSH invocation without making connections."""
from __future__ import annotations

import io
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from preview_package import ARCHIVE, MANIFEST, create_package
from preview_sender import (
    ACKNOWLEDGEMENT, HOST, SYNTHETIC_COMMIT, TARGET, SendError,
    bounded_snapshot, execute_candidate, prepare_frame, send_frame,
    ssh_args, synthetic_candidate,
)
from preview_transport import read_frame


class SenderTests(unittest.TestCase):
    """Exercise exact framing, local validation and receipt handling."""

    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.candidate = self.root / 'candidate'
        self.key = self.root / 'key'
        self.key.write_bytes(b'test placeholder, not a real key')
        self.known_hosts = self.root / 'known_hosts'
        self.known_hosts.write_text(f'{HOST} ssh-ed25519 AAAATEST\n', encoding='ascii')
        synthetic_candidate(self.candidate)

    def test_exact_verified_bytes(self) -> None:
        frame = io.BytesIO()
        expected = prepare_frame(self.candidate, SYNTHETIC_COMMIT, frame)
        frame.seek(0)
        manifest, archive = io.BytesIO(), io.BytesIO()
        actual = read_frame(frame, manifest, archive)
        self.assertEqual(expected, actual)
        self.assertEqual((self.candidate / MANIFEST).read_bytes(), manifest.getvalue())
        self.assertEqual((self.candidate / ARCHIVE).read_bytes(), archive.getvalue())

    def test_fixture_reproducible(self) -> None:
        second = self.root / 'second'
        synthetic_candidate(second)
        for name in (MANIFEST, ARCHIVE):
            self.assertEqual((self.candidate / name).read_bytes(), (second / name).read_bytes())

    def test_wrong_commit_rejected(self) -> None:
        with self.assertRaises(ValueError):
            prepare_frame(self.candidate, 'b' * 40, io.BytesIO())

    def test_dirty_source_rejected(self) -> None:
        directory = self.root / 'dirty'
        create_package(directory, {'index.html': b'fixture'}, {
            'commit': 'a' * 40, 'dirty': True, 'version': '0.1.0',
            'lockSha256': 'b' * 64,
        })
        with self.assertRaises(ValueError):
            prepare_frame(directory, 'a' * 40, io.BytesIO())

    def test_tampered_archive_rejected(self) -> None:
        path = self.candidate / ARCHIVE
        path.write_bytes(path.read_bytes() + b'x')
        with self.assertRaises(ValueError):
            prepare_frame(self.candidate, SYNTHETIC_COMMIT, io.BytesIO())

    def test_extra_file_rejected(self) -> None:
        (self.candidate / 'extra').touch()
        with self.assertRaises(SendError):
            prepare_frame(self.candidate, SYNTHETIC_COMMIT, io.BytesIO())

    def test_snapshot_bounds(self) -> None:
        path = self.root / 'large'
        path.write_bytes(b'1234')
        with self.assertRaises(SendError):
            bounded_snapshot(path, 3)

    def test_check_does_not_contact_ssh(self) -> None:
        with patch('preview_sender.subprocess.run') as run:
            execute_candidate(self.candidate, SYNTHETIC_COMMIT, self.key, self.known_hosts, False)
            run.assert_not_called()

    def test_strict_ssh_args(self) -> None:
        with patch('preview_sender.ssh_executable', return_value=Path('ssh')):
            args = ssh_args(self.key, self.known_hosts)
        self.assertEqual([TARGET, 'upload-v1'], args[-2:])
        self.assertIn('StrictHostKeyChecking=yes', args)
        self.assertIn('IdentitiesOnly=yes', args)
        self.assertIn('IdentityAgent=none', args)
        self.assertIn('GlobalKnownHostsFile=none', args)
        self.assertIn('ClearAllForwardings=yes', args)
        self.assertNotIn('-n', args)

    def test_wrong_known_hosts_rejected(self) -> None:
        self.known_hosts.write_text('other.example ssh-ed25519 AAAATEST\n')
        with self.assertRaises(SendError):
            ssh_args(self.key, self.known_hosts)

    def test_multiple_known_hosts_rejected(self) -> None:
        self.known_hosts.write_text(f'{HOST} ssh-ed25519 AAAATEST\n* ssh-rsa AAAATEST\n')
        with self.assertRaises(SendError):
            ssh_args(self.key, self.known_hosts)

    def test_missing_key_rejected(self) -> None:
        self.key.unlink()
        with self.assertRaises(SendError):
            ssh_args(self.key, self.known_hosts)

    def test_successful_receipt(self) -> None:
        with tempfile.TemporaryFile(mode='w+b') as frame:
            frame.write(b'binary\x00\xff\r\n')

            def mock_run(args, **kwargs):
                self.assertEqual(b'binary\x00\xff\r\n', kwargs['stdin'].read())
                self.assertFalse(kwargs['check'])
                self.assertEqual('upload-v1', args[-1])
                return subprocess.CompletedProcess(args, 0, ACKNOWLEDGEMENT + b'\n', b'')

            with patch('preview_sender.ssh_executable', return_value=Path('ssh')), \
                    patch('preview_sender.subprocess.run', side_effect=mock_run):
                send_frame(frame, self.key, self.known_hosts)

    def test_nonzero_exit_rejected_even_with_ack(self) -> None:
        with tempfile.TemporaryFile(mode='w+b') as frame, \
                patch('preview_sender.ssh_executable', return_value=Path('ssh')), \
                patch('preview_sender.subprocess.run', return_value=subprocess.CompletedProcess(
                    [], 1, ACKNOWLEDGEMENT, b'rejected')):
            with self.assertRaisesRegex(SendError, 'SSH exit 1'):
                send_frame(frame, self.key, self.known_hosts)

    def test_wrong_ack_rejected(self) -> None:
        with tempfile.TemporaryFile(mode='w+b') as frame, \
                patch('preview_sender.ssh_executable', return_value=Path('ssh')), \
                patch('preview_sender.subprocess.run', return_value=subprocess.CompletedProcess(
                    [], 0, b'unexpected', b'')):
            with self.assertRaisesRegex(SendError, 'Unexpected SSH acknowledgement'):
                send_frame(frame, self.key, self.known_hosts)

    def test_timeout_unconfirmed(self) -> None:
        with tempfile.TemporaryFile(mode='w+b') as frame, \
                patch('preview_sender.ssh_executable', return_value=Path('ssh')), \
                patch('preview_sender.subprocess.run', side_effect=subprocess.TimeoutExpired([], 150)):
            with self.assertRaisesRegex(SendError, 'receipt unconfirmed'):
                send_frame(frame, self.key, self.known_hosts)


if __name__ == '__main__':
    unittest.main(verbosity=2)
