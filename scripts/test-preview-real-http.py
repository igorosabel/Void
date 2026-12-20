#!/usr/bin/env python3
"""Offline regression tests for the pinned real preview HTTP checker."""
from email.message import Message
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from preview_package import ARCHIVE, MANIFEST, create_package

spec = importlib.util.spec_from_file_location(
    'preview_real_http_checker',
    Path(__file__).with_name('check-preview-real-http.py'),
)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

REAL = {
    'index.html': b'<html>Real candidate landing</html>',
    'app-shell.html': b'<html>Real candidate shell</html>',
    'main-R1234567.js': b'export const real = true;',
    'styles-R1234567.css': b'body { color: white; }',
    'assets/real.webp': b'real image bytes',
    'i18n/es/public.json': b'{"real":true}',
}


def response(case, method='GET', anonymous=False):
    """Build a local response using the existing HTTP contract."""
    headers = Message()

    for name, value in checker.HTTP['HEADERS'].items():
        headers[name] = value

    headers['Content-Type'] = 'text/html' if anonymous else case.mime

    if anonymous:
        headers['WWW-Authenticate'] = 'Basic realm="Void Universe - Private Preview"'

    body = (b'Unauthorized' if anonymous else case.body) if method == 'GET' else b''

    return 401 if anonymous else case.status, headers, body


class RealHttpTests(unittest.TestCase):
    """Test planning, candidate identity and fail-closed HTTP validation."""

    def setUp(self):
        self.plans = {
            phase: {case.path: case for case in checker.build_cases(REAL, phase)}
            for phase in checker.PHASES
        }

    def test_baseline(self):
        plan = self.plans['baseline']
        self.assertIn(b'A INDEX', plan['/'].body)
        self.assertEqual(plan['/main-R1234567.js'].status, 404)
        self.assertEqual(plan['/main-B0D6BBB1.js'].status, 200)
        self.assertEqual(plan['/assets/real.webp'].status, 404)

    def test_real(self):
        plan = self.plans['real']
        self.assertEqual(plan['/'].body, REAL['index.html'])
        self.assertEqual(plan['/terms'].body, REAL['app-shell.html'])
        self.assertEqual(plan['/privacy'].body, REAL['app-shell.html'])
        self.assertEqual(plan['/unknown-route'].status, 404)
        self.assertEqual(plan['/unknown-route'].body, REAL['app-shell.html'])
        self.assertEqual(plan['/main-A0D6AAA1.js'].status, 200)
        self.assertEqual(plan['/assets/only-a.txt'].status, 404)

    def test_rollback(self):
        plan = self.plans['rollback']
        self.assertIn(b'A INDEX', plan['/'].body)
        self.assertEqual(plan['/main-R1234567.js'].body, REAL['main-R1234567.js'])
        self.assertEqual(plan['/styles-R1234567.css'].status, 200)
        self.assertEqual(plan['/assets/real.webp'].status, 404)
        self.assertEqual(
            plan['/i18n/es/public.json'].body,
            checker.fixture_files('A')['i18n/es/public.json'],
        )

    def test_all_phases_have_unique_paths_and_blocked_routes(self):
        for phase in checker.PHASES:
            cases = checker.build_cases(REAL, phase)

            self.assertEqual(len(cases), len({case.path for case in cases}))

            for path in checker.BLOCKED_PATHS:
                self.assertEqual(self.plans[phase][path].status, 404)

    def test_invalid_phase(self):
        with self.assertRaisesRegex(ValueError, 'Invalid validation phase'):
            checker.build_cases(REAL, 'unknown')

    def test_bundle_collision(self):
        with self.assertRaisesRegex(ValueError, 'Retained bundle collision'):
            checker.build_cases(
                {**REAL, 'main-A0D6AAA1.js': b'changed'},
                'real',
            )

    def test_unknown_mime(self):
        with self.assertRaisesRegex(ValueError, 'Unknown resource MIME'):
            checker.build_cases(
                {**REAL, 'assets/unsupported.bin': b'x'},
                'real',
            )

    def test_service_worker_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Conflicting HTTP expectation'):
            checker.build_cases(
                {**REAL, 'ngsw-worker.js': b'worker'},
                'real',
            )

    def test_all_expected_responses(self):
        for plan in self.plans.values():
            for case in plan.values():
                for method in ('GET', 'HEAD'):
                    checker.validate_response(
                        case,
                        method,
                        False,
                        response(case, method),
                    )

                    checker.validate_response(
                        case,
                        method,
                        True,
                        response(case, method, True),
                    )

                    if not case.challenge:
                        checker.validate_response(
                            case,
                            method,
                            True,
                            response(case, method),
                        )

    def test_auth_required_even_for_retained_bundles(self):
        case = self.plans['rollback']['/main-R1234567.js']

        with self.assertRaisesRegex(ValueError, 'HTTP 200'):
            checker.validate_response(case, 'GET', True, response(case))

    def test_wrong_active_content(self):
        case = self.plans['real']['/']
        status, headers, _ = response(case)

        with self.assertRaisesRegex(ValueError, 'body bytes'):
            checker.validate_response(
                case,
                'GET',
                False,
                (status, headers, self.plans['baseline']['/'].body),
            )

    def test_wrong_blocked_body(self):
        case = self.plans['real']['/app-shell.html']
        status, headers, _ = response(case)

        with self.assertRaisesRegex(ValueError, 'body bytes'):
            checker.validate_response(
                case,
                'GET',
                True,
                (status, headers, REAL['app-shell.html']),
            )

    def test_security_and_mime(self):
        case = self.plans['real']['/assets/real.webp']

        for name, value in (
            ('Cache-Control', 'public'),
            ('Content-Type', 'text/html'),
            ('Content-Encoding', 'gzip'),
            ('Set-Cookie', 'unexpected=1'),
        ):
            with self.subTest(header=name):
                status, headers, body = response(case)

                if name in headers:
                    headers.replace_header(name, value)
                else:
                    headers[name] = value

                with self.assertRaises(ValueError):
                    checker.validate_response(
                        case,
                        'GET',
                        False,
                        (status, headers, body),
                    )

    def test_redirect_rejected(self):
        case = self.plans['real']['/']
        _, headers, body = response(case)

        with self.assertRaisesRegex(ValueError, 'HTTP 302'):
            checker.validate_response(
                case,
                'GET',
                False,
                (302, headers, body),
            )

    def test_request_limits_and_closes_connection(self):
        case = self.plans['real']['/']

        with patch.object(checker, 'HTTPSConnection') as factory:
            connection = factory.return_value
            server_response = connection.getresponse.return_value
            server_response.read.return_value = b'x' * 65537

            with self.assertRaisesRegex(ValueError, 'Response exceeded size limit'):
                checker.request(case, 'GET', None)

            server_response.read.assert_called_once_with(65537)
            connection.close.assert_called_once()

    def test_request_uses_fixed_host_and_optional_auth(self):
        case = self.plans['real']['/']

        with patch.object(checker, 'HTTPSConnection') as factory:
            connection = factory.return_value
            server_response = connection.getresponse.return_value
            server_response.read.return_value = case.body

            for token in (None, 'fixture-token'):
                checker.request(case, 'GET', token)
                expected = {'Accept-Encoding': 'identity'}

                if token:
                    expected['Authorization'] = 'Basic ' + token

                connection.request.assert_called_with(
                    'GET',
                    '/',
                    headers=expected,
                )

                self.assertEqual(factory.call_args.args, (checker.HOST,))
                self.assertIsNotNone(factory.call_args.kwargs['context'])

            self.assertEqual(connection.close.call_count, 2)

    def test_candidate_exact_identity_and_wrong_pins(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp).resolve() / 'candidate'

            create_package(directory, REAL, {
                'commit': checker.COMMIT,
                'dirty': False,
                'version': '0.1.0',
                'lockSha256': '0' * 64,
            })

            manifest_sha = checker.digest((directory / MANIFEST).read_bytes())
            archive_sha = checker.digest((directory / ARCHIVE).read_bytes())

            with patch.multiple(
                checker,
                MANIFEST_SHA=manifest_sha,
                ARCHIVE_SHA=archive_sha,
            ):
                self.assertEqual(checker.candidate_files(directory), REAL)

                with patch.object(checker, 'MANIFEST_SHA', '0' * 64):
                    with self.assertRaisesRegex(
                        ValueError,
                        'Unexpected candidate manifest',
                    ):
                        checker.candidate_files(directory)

                with patch.object(checker, 'ARCHIVE_SHA', '0' * 64):
                    with self.assertRaisesRegex(
                        ValueError,
                        'Unexpected candidate archive',
                    ):
                        checker.candidate_files(directory)

    def test_plan_never_connects_or_prompts(self):
        with patch('sys.argv', ['checker', '.', '--phase', 'real']), \
             patch.object(checker, 'candidate_files', return_value=REAL), \
             patch.object(checker, 'HTTPSConnection') as connection, \
             patch.object(checker, 'read_token') as token:

            self.assertEqual(checker.main(), 0)
            connection.assert_not_called()
            token.assert_not_called()

    def test_anonymous_failure_prevents_password_prompt(self):
        with patch('sys.argv', ['checker', '.', '--phase', 'real', '--run']), \
             patch.object(checker, 'candidate_files', return_value=REAL), \
             patch.object(checker, 'run_checks', return_value=(0, 1)) as checks, \
             patch.object(checker, 'read_token') as token:

            self.assertEqual(checker.main(), 1)
            token.assert_not_called()
            checks.assert_called_once()

    def test_authenticated_failure_is_nonzero(self):
        with patch('sys.argv', ['checker', '.', '--phase', 'real', '--run']), \
             patch.object(checker, 'candidate_files', return_value=REAL), \
             patch.object(checker, 'run_checks', side_effect=[(1, 0), (0, 1)]), \
             patch.object(checker, 'read_token', return_value='fixture-token'):

            self.assertEqual(checker.main(), 1)


if __name__ == '__main__':
    unittest.main(verbosity=2)