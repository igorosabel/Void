#!/usr/bin/env python3
"""Offline tests for exact framed hashes and runner transfer ordering."""
from __future__ import annotations

import hashlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from preview_package import create_package
import preview_runner_transfer as runner
import preview_sender as sender
from preview_transport import read_frame


class RunnerTransferTests(unittest.TestCase):
    """Ensure independent hash checks stop every network operation on mismatch."""

    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.candidate = self.root / 'candidate'
        self.commit = 'a' * 40
        create_package(self.candidate, {'index.html': b'fixture'}, {
            'commit': self.commit, 'dirty': False, 'version': '0.1.0',
            'lockSha256': 'b' * 64})
        self.manifest = hashlib.sha256((self.candidate / 'manifest.json').read_bytes()).hexdigest()
        self.archive = hashlib.sha256((self.candidate / 'preview.zip').read_bytes()).hexdigest()
        self.key = self.root / 'key'
        self.hosts = self.root / 'known_hosts'

    def execute(self, send=True, commit=None, manifest=None, archive=None, probe_only=False):
        """Invoke the real frame builder with test selection overrides."""
        runner.execute(self.candidate, commit if commit is not None else self.commit,
                       manifest if manifest is not None else self.manifest,
                       archive if archive is not None else self.archive,
                       self.key, self.hosts, send, probe_only)

    def test_check_has_no_network(self):
        with patch.object(runner, 'probe') as probe, patch.object(sender, 'send_frame') as send:
            self.execute(send=False)
        probe.assert_not_called()
        send.assert_not_called()

    def test_probe_only_never_uploads(self):
        with patch.object(runner, 'probe') as probe, patch.object(sender, 'send_frame') as send:
            self.execute(send=False, probe_only=True)
        probe.assert_called_once_with(self.key, self.hosts)
        send.assert_not_called()

    def test_probe_and_send_conflict(self):
        with patch.object(runner, 'probe') as probe, patch.object(sender, 'send_frame') as send, \
                self.assertRaises(ValueError):
            self.execute(send=True, probe_only=True)
        probe.assert_not_called()
        send.assert_not_called()

    def test_invalid_selection(self):
        for arguments in ({'commit': '0' * 40}, {'commit': 'a'}, {'manifest': 'bad'},
                          {'archive': 'A' * 64}):
            with self.subTest(arguments=arguments), patch.object(runner, 'probe') as probe, \
                    patch.object(sender, 'send_frame') as send, self.assertRaises(ValueError):
                self.execute(**arguments)
            probe.assert_not_called()
            send.assert_not_called()

    def test_wrong_manifest_hash(self):
        with patch.object(runner, 'probe') as probe, patch.object(sender, 'send_frame') as send, \
                self.assertRaisesRegex(ValueError, 'Framed manifest'):
            self.execute(manifest='0' * 64)
        probe.assert_not_called()
        send.assert_not_called()

    def test_wrong_archive_hash(self):
        with patch.object(runner, 'probe') as probe, patch.object(sender, 'send_frame') as send, \
                self.assertRaisesRegex(ValueError, 'Framed archive'):
            self.execute(archive='0' * 64)
        probe.assert_not_called()
        send.assert_not_called()

    def test_wrong_commit(self):
        with patch.object(runner, 'probe') as probe, patch.object(sender, 'send_frame') as send, \
                self.assertRaises(ValueError):
            self.execute(commit='b' * 40)
        probe.assert_not_called()
        send.assert_not_called()

    def test_probe_failure_prevents_send(self):
        with patch.object(runner, 'probe', side_effect=sender.SendError('rejected')), \
                patch.object(sender, 'send_frame') as send, self.assertRaises(ValueError):
            self.execute()
        send.assert_not_called()

    def test_probe_then_exact_frame_once(self):
        order = []

        def probe(key, hosts):
            order.append('probe')
            self.assertEqual((key, hosts), (self.key, self.hosts))

        def send(frame, key, hosts):
            order.append('send')
            self.assertEqual((key, hosts), (self.key, self.hosts))
            frame.seek(0)
            manifest, archive = io.BytesIO(), io.BytesIO()
            header = read_frame(frame, manifest, archive)
            self.assertEqual(header.manifest_sha256.hex(), self.manifest)
            self.assertEqual(header.archive_sha256.hex(), self.archive)
            self.assertEqual(manifest.getvalue(), (self.candidate / 'manifest.json').read_bytes())
            self.assertEqual(archive.getvalue(), (self.candidate / 'preview.zip').read_bytes())

        with patch.object(runner, 'probe', side_effect=probe), \
                patch.object(sender, 'send_frame', side_effect=send):
            self.execute()
        self.assertEqual(order, ['probe', 'send'])

    def test_send_failure_is_not_retried(self):
        with patch.object(runner, 'probe') as probe, \
                patch.object(sender, 'send_frame', side_effect=sender.SendError('ambiguous')) as send, \
                self.assertRaises(ValueError):
            self.execute()
        probe.assert_called_once()
        send.assert_called_once()

    def test_probe_uses_pinned_policy(self):
        with patch.object(sender, 'ssh_args', return_value=['ssh', sender.TARGET, 'upload-v1']), \
                patch.object(runner.subprocess, 'run', return_value=subprocess.CompletedProcess(
                    [], 0, runner.PROBE_ACK + b'\n', b'')) as run:
            runner.probe(self.key, self.hosts)
        run.assert_called_once_with(['ssh', sender.TARGET, 'probe'], input=b'',
                                    capture_output=True, timeout=30, check=False)

    def test_probe_wrong_ack_or_exit(self):
        for result in (subprocess.CompletedProcess([], 0, b'wrong', b''),
                       subprocess.CompletedProcess([], 126, runner.PROBE_ACK, b'')):
            with self.subTest(result=result), patch.object(sender, 'ssh_args',
                    return_value=['ssh', sender.TARGET, 'upload-v1']), \
                    patch.object(runner.subprocess, 'run', return_value=result), \
                    self.assertRaises(ValueError):
                runner.probe(self.key, self.hosts)

    def test_probe_timeout(self):
        with patch.object(sender, 'ssh_args', return_value=['ssh', sender.TARGET, 'upload-v1']), \
                patch.object(runner.subprocess, 'run', side_effect=subprocess.TimeoutExpired([], 30)), \
                self.assertRaisesRegex(ValueError, 'no upload attempted'):
            runner.probe(self.key, self.hosts)


if __name__ == '__main__':
    unittest.main(verbosity=2)
