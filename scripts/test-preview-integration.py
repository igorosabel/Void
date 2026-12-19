#!/usr/bin/env python3
"""Cross-platform deterministic fixture tests; no network."""
from __future__ import annotations

import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preview_integration import SHARED_BUNDLE, create_fixture, fixture_files, verify_fixture_identity
from preview_package import ARCHIVE, MANIFEST, verify_package
from preview_sender import SYNTHETIC_COMMIT, prepare_frame
from preview_transport import read_frame


class IntegrationFixtureTests(unittest.TestCase):
    """Verify exact fixture bytes and compatibility with the deployed transport."""

    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def test_equal_source_identity(self) -> None:
        a = create_fixture(self.root / 'a', 'A')
        b = create_fixture(self.root / 'b', 'B')
        self.assertEqual(a['source'], b['source'])
        self.assertEqual(SYNTHETIC_COMMIT, a['source']['commit'])
        self.assertIs(a['publicationAuthorized'], False)
        self.assertIs(b['publicationAuthorized'], False)

    def test_deterministic_candidate(self) -> None:
        for label in ('A', 'B'):
            a, b = self.root / (label + '1'), self.root / (label + '2')
            create_fixture(a, label)
            create_fixture(b, label)
            for name in (ARCHIVE, MANIFEST):
                self.assertEqual((a / name).read_bytes(), (b / name).read_bytes())

    def test_distinct_fixture_documents(self) -> None:
        a, b = fixture_files('A'), fixture_files('B')
        for name in ('index.html', 'app-shell.html', 'assets/fixture.txt',
                     'i18n/es/public.json', 'legal/manifest.json'):
            self.assertNotEqual(a[name], b[name])
        self.assertIn(b'VOID SYNTHETIC A08D6 A INDEX', a['index.html'])
        self.assertIn(b'VOID SYNTHETIC A08D6 B SHELL', b['app-shell.html'])

    def test_shared_and_exclusive_bundles(self) -> None:
        a, b = fixture_files('A'), fixture_files('B')
        self.assertEqual(a[SHARED_BUNDLE], b[SHARED_BUNDLE])
        self.assertIn('chunk-A0D6AAA2.js', a)
        self.assertNotIn('chunk-A0D6AAA2.js', b)
        self.assertIn('chunk-B0D6BBB2.js', b)
        self.assertNotIn('chunk-B0D6BBB2.js', a)
        self.assertIn('assets/only-a.txt', a)
        self.assertNotIn('assets/only-a.txt', b)

    def test_verified_binary_frame(self) -> None:
        for label in ('A', 'B'):
            path = self.root / label
            create_fixture(path, label)
            manifest = verify_package(path, expected_commit=SYNTHETIC_COMMIT, require_clean=True)
            self.assertEqual(12, manifest['fileCount'])
            frame = io.BytesIO()
            header = prepare_frame(path, SYNTHETIC_COMMIT, frame)
            frame.seek(0)
            m, z = io.BytesIO(), io.BytesIO()
            self.assertEqual(header, read_frame(frame, m, z))
            self.assertEqual((path / MANIFEST).read_bytes(), m.getvalue())
            self.assertEqual((path / ARCHIVE).read_bytes(), z.getvalue())

    def test_pinned_fixture_identity(self) -> None:
        for label in ('A', 'B'):
            path = self.root / label
            create_fixture(path, label)
            verify_fixture_identity(path, label)
            (path / MANIFEST).write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError, 'Unexpected fixture SHA-256'):
                verify_fixture_identity(path, label)

    def test_invalid_fixture_refused(self) -> None:
        with self.assertRaises(ValueError):
            fixture_files('C')

    def test_default_command_never_sends(self) -> None:
        import preview_integration
        with patch.object(sys, 'argv', [str(Path(__file__)), '--fixture', 'A']):
            with patch('preview_sender.send_frame') as send:
                self.assertEqual(0, preview_integration.main())
                send.assert_not_called()


if __name__ == '__main__':
    unittest.main(verbosity=2)
