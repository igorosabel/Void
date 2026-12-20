#!/usr/bin/env python3
"""Offline regression tests for exact CI artifact retrieval and verification."""
from contextlib import redirect_stdout
from dataclasses import replace
import hashlib
from http.client import HTTPMessage
import io
from pathlib import Path
import runpy
import stat
import tempfile
import time
import unittest
from unittest.mock import patch, Mock
from urllib.error import HTTPError
import warnings
import zipfile

import preview_ci_candidate as c
import preview_provenance as p
from preview_package import create_package

FIXTURES = runpy.run_path(str(Path(__file__).with_name('test-preview-provenance.py')))


class Response(io.BytesIO):
    """Minimal bounded HTTP response fixture."""

    def __init__(self, data, length=None):
        super().__init__(data)
        self.status = 200
        self.headers = {}
        if length is not None:
            self.headers['Content-Length'] = str(length)


class DownloadTests(unittest.TestCase):
    def setUp(self):
        self.selection = p.Selection('a'*40, 100, 1, 200, 'b'*64, 'c'*64, 'd'*64)

    def test_https_redirect(self):
        self.assertEqual(c.storage_url('https://storage.example/file?sig=abc'),
                         'https://storage.example/file?sig=abc')

    def test_unsafe_redirects(self):
        for url in (None, '', '/relative', 'http://example.test/a',
                    'https://user:pass@example.test', 'https://example.test:444/a',
                    'https://example.test/a#fragment', 'https://example.test/a\n',
                    'https://example.test\\@other.test'):
            with self.subTest(url=url), self.assertRaises(ValueError):
                c.storage_url(url)

    def test_token_not_forwarded(self):
        opener = Mock()
        headers = HTTPMessage()
        headers['Location'] = 'https://storage.example/zip?sig=secret'
        opener.open.side_effect = [
            HTTPError('https://api.github.com', 302, 'Found', headers, io.BytesIO()),
            Response(b'zip', 3)]
        with patch.object(c, 'build_opener', return_value=opener):
            self.assertEqual(c.download_artifact(self.selection, 'ghs_test'), b'zip')
        first, second = [call.args[0] for call in opener.open.call_args_list]
        self.assertEqual(first.full_url,
                         'https://api.github.com/repos/igorosabel/Void/actions/artifacts/200/zip')
        self.assertEqual(first.get_header('Authorization'), 'Bearer ghs_test')
        self.assertIsNone(second.get_header('Authorization'))
        self.assertIsNone(second.get_header('Referer'))
        self.assertIsNone(second.get_header('Cookie'))

    def test_bearer_token_formats(self):
        for token in ('ghs_legacy', 'ghs_12345_ey.fake.signature', 'github_pat_test'):
            with self.subTest(token=token):
                self.assertTrue(c.valid_bearer_token(token))
        for token in ('', 'bad token', 'bad\r\nHeader: value', 'bad:token', 'bad=token', 'é'):
            with self.subTest(token=token):
                self.assertFalse(c.valid_bearer_token(token))

    def test_jwt_token_accepted_and_not_forwarded(self):
        token = 'ghs_12345_ey.fake.signature'
        opener = Mock()
        headers = HTTPMessage()
        headers['Location'] = 'https://storage.example/zip?sig=fake'
        opener.open.side_effect = [
            HTTPError('https://api.github.com', 302, 'Found', headers, io.BytesIO()),
            Response(b'zip', 3)]
        with patch.object(c, 'build_opener', return_value=opener), redirect_stdout(io.StringIO()) as log:
            self.assertEqual(c.download_artifact(self.selection, token), b'zip')
        first, second = [call.args[0] for call in opener.open.call_args_list]
        self.assertEqual(first.get_header('Authorization'), f'Bearer {token}')
        self.assertIsNone(second.get_header('Authorization'))
        self.assertNotIn(token, log.getvalue())
        self.assertNotIn('sig=fake', log.getvalue())
        self.assertIn('Bounded download completed', log.getvalue())

    def test_storage_error_log_redacted(self):
        opener = Mock()
        headers = HTTPMessage()
        location = 'https://storage.example/zip?sig=secret'
        headers['Location'] = location
        opener.open.side_effect = [
            HTTPError('https://api.github.com', 302, 'Found', headers, io.BytesIO()),
            HTTPError(location, 403, 'private response', HTTPMessage(), io.BytesIO(b'body'))]
        with patch.object(c, 'build_opener', return_value=opener), redirect_stdout(io.StringIO()) as log:
            with self.assertRaisesRegex(ValueError, '^Artifact download failed$'):
                c.download_artifact(self.selection, 'ghs_test')
        self.assertIn('Artifact storage returned HTTP 403', log.getvalue())
        for secret in (location, 'private response', 'ghs_test', 'body'):
            self.assertNotIn(secret, log.getvalue())

    def test_bad_redirect_stops(self):
        opener = Mock()
        headers = HTTPMessage()
        headers['Location'] = 'http://storage.example/zip?sig=secret'
        opener.open.side_effect = HTTPError(
            'https://api.github.com', 302, 'Found', headers, io.BytesIO())
        with patch.object(c, 'build_opener', return_value=opener), self.assertRaisesRegex(
                ValueError, '^Artifact download failed$'):
            c.download_artifact(self.selection, 'ghs_test')
        self.assertEqual(opener.open.call_count, 1)

    def test_storage_redirect_not_followed(self):
        opener = Mock()
        headers = HTTPMessage()
        headers['Location'] = 'https://storage.example/zip?sig=secret'
        opener.open.side_effect = [
            HTTPError('https://api.github.com', 302, 'Found', headers, io.BytesIO()),
            HTTPError('https://storage.example/zip?sig=secret', 302, 'Found',
                      headers, io.BytesIO())]
        with patch.object(c, 'build_opener', return_value=opener), self.assertRaisesRegex(
                ValueError, '^Artifact download failed$'):
            c.download_artifact(self.selection, 'ghs_test')
        self.assertEqual(opener.open.call_count, 2)

    def test_invalid_token_before_network(self):
        with patch.object(c, 'build_opener') as opener, self.assertRaises(ValueError):
            c.download_artifact(self.selection, '')
        opener.assert_not_called()

    def test_response_limits(self):
        with patch.object(c, 'MAX_OUTER', 4):
            for data, length in ((b'', None), (b'abc', 4), (b'abcde', None),
                                 (b'abc', 6), (b'abc', 'bad')):
                with self.subTest(data=data, length=length), self.assertRaises(ValueError):
                    c.read_response(Response(data, length), time.monotonic() + 10)
            self.assertEqual(c.read_response(Response(b'abcd'), time.monotonic() + 10), b'abcd')

    def test_response_timeout(self):
        with self.assertRaises(ValueError):
            c.read_response(Response(b'abc'), time.monotonic() - 1)

    def test_response_encoding_and_status(self):
        response = Response(b'abc')
        response.headers['Content-Encoding'] = 'gzip'
        with self.assertRaises(ValueError):
            c.read_response(response, time.monotonic() + 10)
        response.status = 206
        with self.assertRaises(ValueError):
            c.read_response(response, time.monotonic() + 10)


class CandidateTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        pair = self.root / 'original'
        create_package(pair, {'index.html': b'preview'}, {
            'commit': 'a'*40, 'dirty': False, 'version': '0.1.0', 'lockSha256': 'b'*64})
        self.files = [(name, (pair / name).read_bytes()) for name in p.LIMITS]
        self.data = self.outer(self.files)
        self.selection = p.Selection('a'*40, 100, 1, 200,
                                     *(hashlib.sha256(data).hexdigest() for _, data in self.files),
                                     hashlib.sha256(self.data).hexdigest())
        self.path = self.root / 'artifact.zip'
        self.path.write_bytes(self.data)
        self.output = self.root / 'output'

    @staticmethod
    def outer(files):
        handle = io.BytesIO()
        with zipfile.ZipFile(handle, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
            for name, data in files:
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore', UserWarning)
                    archive.writestr(name, data)
        return handle.getvalue()

    def check_bad(self, data):
        selection = replace(self.selection, artifact_sha=hashlib.sha256(data).hexdigest())
        with self.assertRaises((ValueError, zipfile.BadZipFile)):
            c.checked_snapshot(data, selection, self.root)

    def test_local_valid_offline(self):
        with patch.object(p, 'api') as api, patch.object(p, 'attest') as attest, \
                patch.object(c, 'download_artifact') as download:
            result = c.check_local(self.path, self.selection)
        self.assertFalse(result['sourceProvenanceVerified'])
        self.assertFalse(result['publicationAuthorized'])
        api.assert_not_called()
        attest.assert_not_called()
        download.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_wrong_outer_digest(self):
        with self.assertRaisesRegex(ValueError, 'Outer artifact SHA-256'):
            c.check_local(self.path, replace(self.selection, artifact_sha='0'*64))

    def test_wrong_inner_digest(self):
        self.check_bad(self.outer([('manifest.json', b'bad'), self.files[1]]))

    def test_wrong_commit(self):
        with self.assertRaises(ValueError):
            c.check_local(self.path, replace(self.selection, commit='f'*40))

    def test_extra_member(self):
        self.check_bad(self.outer([*self.files, ('other', b'x')]))

    def test_duplicate_member(self):
        self.check_bad(self.outer([self.files[0], self.files[0]]))

    def test_traversal_member(self):
        self.check_bad(self.outer([('../manifest.json', self.files[0][1]), self.files[1]]))
        self.assertFalse((self.root / 'manifest.json').exists())

    def test_symlink_member(self):
        item = zipfile.ZipInfo('manifest.json')
        item.create_system = 3
        item.external_attr = (stat.S_IFLNK | 0o777) << 16
        self.check_bad(self.outer([(item, self.files[0][1]), self.files[1]]))

    def test_dos_directory_member(self):
        item = zipfile.ZipInfo('manifest.json')
        item.create_system = 0
        item.external_attr = 0x10
        self.check_bad(self.outer([(item, self.files[0][1]), self.files[1]]))

    def test_size_limits(self):
        with patch.object(c, 'MAX_OUTER', 1), self.assertRaises(ValueError):
            c.check_local(self.path, self.selection)
        with patch.dict(p.LIMITS, {'manifest.json': 1}), self.assertRaises(ValueError):
            c.check_local(self.path, self.selection)

    def test_invalid_zip(self):
        self.check_bad(b'not a zip')

    def api_results(self):
        return [FIXTURES['artifact_fixture'](self.selection),
                FIXTURES['run_fixture'](self.selection),
                FIXTURES['jobs_fixture'](self.selection),
                FIXTURES['artifact_fixture'](self.selection)]

    def test_online_verified_output(self):
        with patch.object(p, 'api', side_effect=self.api_results()) as api, \
                patch.object(p, 'attest', return_value=FIXTURES['attestation_fixture'](
                    self.selection)) as attest, \
                patch.object(c, 'download_artifact', return_value=self.data) as download:
            record = c.download_verified(self.selection, 'gh', 'ghs_test', self.output)
        self.assertTrue(record['sourceProvenanceVerified'])
        self.assertFalse(record['publicationAuthorized'])
        self.assertEqual(api.call_count, 4)
        self.assertEqual(attest.call_count, 2)
        download.assert_called_once_with(self.selection, 'ghs_test')
        self.assertEqual({path.name for path in self.output.iterdir()}, set(p.LIMITS))
        for filename, data in self.files:
            self.assertEqual((self.output / filename).read_bytes(), data)

    def test_wrong_metadata_precedes_download(self):
        with patch.object(p, 'api', return_value={}), \
                patch.object(c, 'download_artifact') as download, self.assertRaises(ValueError):
            c.download_verified(self.selection, 'gh', 'ghs_test', self.output)
        download.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_bad_download_precedes_attestation(self):
        with patch.object(p, 'api', return_value=self.api_results()[0]), \
                patch.object(c, 'download_artifact', return_value=b'wrong'), \
                patch.object(p, 'attest') as attest, self.assertRaises(ValueError):
            c.download_verified(self.selection, 'gh', 'ghs_test', self.output)
        attest.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_bad_attestation_no_output(self):
        with patch.object(p, 'api', side_effect=self.api_results()), \
                patch.object(c, 'download_artifact', return_value=self.data), \
                patch.object(p, 'attest', return_value=[]), self.assertRaises(ValueError):
            c.download_verified(self.selection, 'gh', 'ghs_test', self.output)
        self.assertFalse(self.output.exists())

    def test_existing_output_untouched(self):
        self.output.mkdir()
        (self.output / 'sentinel').write_bytes(b'keep')
        with patch.object(p, 'api') as api, self.assertRaises(ValueError):
            c.download_verified(self.selection, 'gh', 'ghs_test', self.output)
        api.assert_not_called()
        self.assertEqual((self.output / 'sentinel').read_bytes(), b'keep')


if __name__ == '__main__':
    unittest.main(verbosity=2)

