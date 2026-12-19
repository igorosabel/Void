#!/usr/bin/env python3
"""Offline tests for synthetic integration HTTP expectations."""
from email.message import Message
import importlib.util
from pathlib import Path
import sys
import unittest

spec = importlib.util.spec_from_file_location('preview_http_checker',
    Path(__file__).with_name('check-preview-integration.py'))
checker = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = checker
spec.loader.exec_module(checker)


def response(case, method='GET', anonymous=False):
    headers = Message()
    for name, value in checker.HEADERS.items():
        headers[name] = value
    headers['Content-Type'] = case.mime if not anonymous else 'text/html'
    if anonymous:
        headers['WWW-Authenticate'] = 'Basic realm="Void Universe - Private Preview"'
    body = (b'Unauthorized' if anonymous else case.body) if method == 'GET' else b''
    return 401 if anonymous else case.status, headers, body


class HttpIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.initial = {c.path: c for c in checker.cases('A', None)}
        self.switch = {c.path: c for c in checker.cases('B', 'A')}
        self.root = self.initial['/']

    def test_initial_release(self):
        self.assertIn(b'A INDEX', self.root.body)
        self.assertEqual(self.initial['/main-B0D6BBB1.js'].status, 404)
        self.assertEqual(self.initial['/assets/only-b.txt'].status, 404)

    def test_switched_release(self):
        self.assertIn(b'B INDEX', self.switch['/'].body)
        self.assertEqual(self.switch['/main-A0D6AAA1.js'].status, 200)
        self.assertEqual(self.switch['/assets/only-a.txt'].status, 404)
        self.assertEqual(self.switch['/chunk-A0D6SHRD.js'].status, 200)

    def test_rollback_plan(self):
        rollback = {c.path: c for c in checker.cases('A', 'B')}
        self.assertEqual(rollback['/main-B0D6BBB1.js'].status, 200)
        self.assertEqual(rollback['/assets/only-b.txt'].status, 404)

    def test_invalid_selection(self):
        with self.assertRaises(ValueError):
            checker.cases('A', 'A')

    def test_all_expected_responses(self):
        for plan in (checker.cases('A', None), checker.cases('B', 'A'), checker.cases('A', 'B')):
            for case in plan:
                for method in ('GET', 'HEAD'):
                    checker.validate(case, method, False, response(case, method))
                    if case.challenge:
                        checker.validate(case, method, True, response(case, method, True))

    def test_wrong_content(self):
        status, headers, _ = response(self.root)
        with self.assertRaisesRegex(ValueError, 'body bytes'):
            checker.validate(self.root, 'GET', False, (status, headers, self.switch['/'].body))

    def test_wrong_status(self):
        _, headers, body = response(self.root)
        with self.assertRaisesRegex(ValueError, 'HTTP 302'):
            checker.validate(self.root, 'GET', False, (302, headers, body))

    def test_duplicate_security_header(self):
        status, headers, body = response(self.root)
        headers['Cache-Control'] = 'no-store'
        with self.assertRaisesRegex(ValueError, 'Cache-Control'):
            checker.validate(self.root, 'GET', False, (status, headers, body))

    def test_missing_security_header(self):
        status, headers, body = response(self.root)
        del headers['X-Robots-Tag']
        with self.assertRaisesRegex(ValueError, 'X-Robots-Tag'):
            checker.validate(self.root, 'GET', False, (status, headers, body))

    def test_wrong_mime(self):
        status, headers, body = response(self.root)
        headers.replace_header('Content-Type', 'text/plain')
        with self.assertRaisesRegex(ValueError, 'MIME'):
            checker.validate(self.root, 'GET', False, (status, headers, body))

    def test_anonymous_fixture_leak(self):
        status, headers, _ = response(self.root, anonymous=True)
        with self.assertRaisesRegex(ValueError, 'exposed'):
            checker.validate(self.root, 'GET', True, (status, headers, self.root.body))

    def test_missing_challenge(self):
        status, headers, body = response(self.root, anonymous=True)
        del headers['WWW-Authenticate']
        with self.assertRaisesRegex(ValueError, 'challenge'):
            checker.validate(self.root, 'GET', True, (status, headers, body))

    def test_head_with_body(self):
        status, headers, body = response(self.root)
        with self.assertRaisesRegex(ValueError, 'body bytes'):
            checker.validate(self.root, 'HEAD', False, (status, headers, body))


if __name__ == '__main__':
    unittest.main(verbosity=2)
