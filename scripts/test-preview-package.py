#!/usr/bin/env python3
"""Exercise preview candidate integrity without Angular or network access."""
import json
import stat
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path

from preview_package import (
    ARCHIVE, MANIFEST, assert_unchanged, create_package, record, snapshot,
    validate_name, verify_package,
)

SOURCE = {
    'commit': 'a' * 40, 'dirty': False, 'version': '0.1.0',
    'lockSha256': 'b' * 64,
}
FILES = {'index.html': b'<html>preview</html>', 'assets/logo.webp': b'logo'}


class PreviewPackageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.output = self.root / 'candidate'

    def create(self) -> dict:
        return create_package(self.output, FILES, SOURCE)

    def alter_manifest(self, change) -> None:
        path = self.output / MANIFEST
        manifest = json.loads(path.read_bytes())
        change(manifest)
        path.write_text(json.dumps(manifest), encoding='utf-8')

    def replace_archive(self, names: list[tuple[str, bytes]], mode: int = stat.S_IFREG | 0o644) -> None:
        path = self.output / ARCHIVE
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', UserWarning)
            with zipfile.ZipFile(path, 'w') as archive:
                for name, data in names:
                    info = zipfile.ZipInfo(name)
                    info.create_system = 3
                    info.external_attr = mode << 16
                    archive.writestr(info, data)
        self.alter_manifest(lambda m: m.update(archive={'name': ARCHIVE, **record(path.read_bytes())}))

    def test_round_trip(self) -> None:
        expected = self.create()
        actual = verify_package(self.output, 'a' * 40, True)
        self.assertEqual(expected, actual)
        self.assertFalse(actual['publicationAuthorized'])
        self.assertEqual(actual['fileCount'], 2)

    def test_reproducible_archive(self) -> None:
        self.create()
        second = self.root / 'second'
        create_package(second, dict(reversed(list(FILES.items()))), SOURCE)
        self.assertEqual((self.output / ARCHIVE).read_bytes(), (second / ARCHIVE).read_bytes())
        self.assertEqual((self.output / MANIFEST).read_bytes(), (second / MANIFEST).read_bytes())

    def test_existing_output_preserved(self) -> None:
        self.create()
        with self.assertRaises(ValueError):
            self.create()
        verify_package(self.output)

    def test_unexpected_package_file(self) -> None:
        self.create()
        (self.output / 'extra.txt').write_text('unexpected')
        with self.assertRaises(ValueError):
            verify_package(self.output)

    def test_archive_tampered(self) -> None:
        self.create()
        path = self.output / ARCHIVE
        path.write_bytes(path.read_bytes() + b'x')
        with self.assertRaises(ValueError):
            verify_package(self.output)

    def test_manifest_hash_tampered(self) -> None:
        self.create()
        self.alter_manifest(lambda m: m['files'][0].update(sha256='0' * 64))
        with self.assertRaises(ValueError):
            verify_package(self.output)

    def test_manifest_duplicate_key(self) -> None:
        self.create()
        path = self.output / MANIFEST
        path.write_bytes(path.read_bytes().replace(b'{', b'{"schemaVersion":1,', 1))
        with self.assertRaises(ValueError):
            verify_package(self.output)

    def test_unauthorized_flag_rejected(self) -> None:
        self.create()
        self.alter_manifest(lambda m: m.update(publicationAuthorized=True))
        with self.assertRaises(ValueError):
            verify_package(self.output)

    def test_wrong_commit_and_dirty_source(self) -> None:
        self.create()
        with self.assertRaises(ValueError):
            verify_package(self.output, 'c' * 40)
        self.alter_manifest(lambda m: m['source'].update(dirty=True))
        verify_package(self.output)
        with self.assertRaises(ValueError):
            verify_package(self.output, require_clean=True)

    def test_unsafe_paths(self) -> None:
        for name in ('../outside', '/absolute', 'C:/file', 'a\\b', 'a//b',
                     'a/./b', 'a/../b', 'nul.txt', '.env', 'x.map',
                     'browser-stats.json', '3rdpartylicenses.txt'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                validate_name(name)

    def test_duplicate_and_colliding_manifest_paths(self) -> None:
        for bad in (
            {'index.html': b'1', 'INDEX.HTML': b'2'},
            {'a': b'1', 'a/b': b'2'},
        ):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                create_package(self.output, bad, SOURCE)
            self.assertFalse(self.output.exists())

    def test_archive_extra_unsafe_duplicate_and_missing_paths(self) -> None:
        self.create()
        valid = sorted(FILES.items())
        for entries in (
            valid + [('extra.html', b'x')],
            valid + [('../outside', b'x')],
            valid + [valid[0]],
            valid[:-1],
        ):
            with self.subTest(entries=entries):
                self.replace_archive(entries)
                with self.assertRaises(ValueError):
                    verify_package(self.output)

    def test_archive_symlink_rejected(self) -> None:
        self.create()
        self.replace_archive(sorted(FILES.items()), stat.S_IFLNK | 0o777)
        with self.assertRaises(ValueError):
            verify_package(self.output)

    def test_archive_member_tampering_with_updated_archive_hash(self) -> None:
        self.create()
        modified = dict(FILES)
        modified['assets/logo.webp'] = b'evil'
        self.replace_archive(sorted(modified.items()))
        with self.assertRaises(ValueError):
            verify_package(self.output)

    def test_snapshot_changed_bytes_added_and_removed(self) -> None:
        browser = self.root / 'browser'
        browser.mkdir()
        (browser / 'index.html').write_bytes(b'old')
        before = snapshot(browser)
        assert_unchanged(browser, before)
        (browser / 'index.html').write_bytes(b'new')
        with self.assertRaises(ValueError):
            assert_unchanged(browser, before)
        (browser / 'index.html').write_bytes(b'old')
        (browser / 'extra.html').write_bytes(b'extra')
        with self.assertRaises(ValueError):
            assert_unchanged(browser, before)
        (browser / 'extra.html').unlink()
        (browser / 'index.html').unlink()
        with self.assertRaises(ValueError):
            assert_unchanged(browser, before)

    def test_snapshot_rejects_symlink(self) -> None:
        browser = self.root / 'browser'
        browser.mkdir()
        outside = self.root / 'outside'
        outside.write_bytes(b'not public')
        try:
            (browser / 'index.html').symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest('Symlinks not available on this filesystem')
        with self.assertRaises(ValueError):
            snapshot(browser)


if __name__ == '__main__':
    unittest.main(verbosity=2)
