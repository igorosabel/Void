#!/usr/bin/env python3
"""Offline tests for the CI provenance policy; gh cryptography is not simulated as proof."""
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import preview_provenance as p
from preview_package import create_package


def run_fixture(s):
    repo = {'id': p.REPO_ID, 'full_name': p.REPO, 'private': False}
    return {'id': s.run, 'run_attempt': s.attempt, 'workflow_id': p.WORKFLOW_ID,
            'name': 'CI', 'path': p.WORKFLOW, 'event': s.event, 'head_branch': 'main',
            'head_sha': s.commit, 'status': 'completed', 'conclusion': 'success',
            'repository': dict(repo), 'head_repository': dict(repo)}


def jobs_fixture(s):
    return {'total_count': len(p.JOBS), 'jobs': [
        {'name': name, 'run_id': s.run, 'status': 'completed', 'conclusion': 'success',
         'steps': [{'name': step, 'status': 'completed', 'conclusion': 'success'}
                   for step in steps]} for name, steps in p.JOBS.items()]}


def artifact_fixture(s):
    return {'id': s.artifact, 'name': s.artifact_name, 'expired': False,
            'digest': f'sha256:{s.artifact_sha}', 'workflow_run': {
                'id': s.run, 'repository_id': p.REPO_ID, 'head_repository_id': p.REPO_ID,
                'head_branch': 'main', 'head_sha': s.commit}}


def attestation_fixture(s):
    cert = {
        'subjectAlternativeName': p.WORKFLOW_URI, 'issuer': 'https://token.actions.githubusercontent.com',
        'githubWorkflowTrigger': s.event, 'githubWorkflowSHA': s.commit, 'githubWorkflowName': 'CI',
        'githubWorkflowRepository': p.REPO, 'githubWorkflowRef': 'refs/heads/main',
        'buildSignerURI': p.WORKFLOW_URI, 'buildSignerDigest': s.commit,
        'runnerEnvironment': 'github-hosted', 'sourceRepositoryURI': p.REPO_URI,
        'sourceRepositoryDigest': s.commit, 'sourceRepositoryRef': 'refs/heads/main',
        'sourceRepositoryIdentifier': str(p.REPO_ID),
        'sourceRepositoryOwnerURI': 'https://github.com/igorosabel',
        'sourceRepositoryOwnerIdentifier': str(p.OWNER_ID), 'buildConfigURI': p.WORKFLOW_URI,
        'buildConfigDigest': s.commit, 'buildTrigger': s.event, 'runInvocationURI': s.invocation,
        'sourceRepositoryVisibilityAtSigning': 'public',
    }
    return [{'verificationResult': {'signature': {'certificate': cert},
            'verifiedTimestamps': [{'timestamp': '2026-12-20T00:00:00Z'}],
            'statement': {'_type': 'https://in-toto.io/Statement/v1',
                          'predicateType': p.PREDICATE,
                          'subject': [{'name': name, 'digest': {'sha256': sha}}
                                      for name, sha in s.subjects.items()],
                          'predicate': {'runDetails': {'builder': {'id': p.WORKFLOW_URI},
                                                       'metadata': {'invocationId': s.invocation}}}}}}]


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.s = p.Selection('a'*40, 100, 1, 200, 'b'*64, 'c'*64, 'd'*64)

    def test_selection_invalid(self):
        for field, value in [('commit', '0'*40), ('run', 0), ('attempt', True),
                             ('artifact', -1), ('manifest_sha', 'x'*64), ('event', 'pull_request')]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                replace(self.s, **{field: value})

    def test_run_valid(self):
        p.verify_run(run_fixture(self.s), self.s)

    def test_run_wrong_fields(self):
        for field, val in [('id', 101), ('run_attempt', 2), ('workflow_id', 1), ('name', 'Other'),
                           ('path', 'other'), ('event', 'pull_request'), ('head_branch', 'dev'),
                           ('head_sha', 'f'*40), ('status', 'in_progress'), ('conclusion', 'failure')]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                data = run_fixture(self.s)
                data[field] = val
                p.verify_run(data, self.s)

    def test_run_wrong_repository(self):
        for field in ('repository', 'head_repository'):
            with self.subTest(field=field), self.assertRaises(ValueError):
                data = run_fixture(self.s)
                data[field]['id'] = 1
                p.verify_run(data, self.s)

    def test_jobs_valid(self):
        p.verify_jobs(jobs_fixture(self.s), self.s)

    def test_jobs_missing(self):
        data = jobs_fixture(self.s)
        data['jobs'].pop()
        with self.assertRaises(ValueError):
            p.verify_jobs(data, self.s)

    def test_jobs_duplicate(self):
        data = jobs_fixture(self.s)
        data['jobs'][1] = data['jobs'][0]
        with self.assertRaises(ValueError):
            p.verify_jobs(data, self.s)

    def test_jobs_wrong_run(self):
        data = jobs_fixture(self.s)
        data['jobs'][0]['run_id'] = 99
        with self.assertRaises(ValueError):
            p.verify_jobs(data, self.s)

    def test_job_failure(self):
        data = jobs_fixture(self.s)
        data['jobs'][0]['conclusion'] = 'failure'
        with self.assertRaises(ValueError):
            p.verify_jobs(data, self.s)

    def test_step_failure_or_missing(self):
        for failure in (True, False):
            with self.subTest(failure=failure), self.assertRaises(ValueError):
                data = jobs_fixture(self.s)
                steps = data['jobs'][0]['steps']
                if failure:
                    steps[0]['conclusion'] = 'skipped'
                else:
                    steps.pop()
                p.verify_jobs(data, self.s)

    def test_artifact_valid(self):
        p.verify_artifact(artifact_fixture(self.s), self.s)

    def test_artifact_wrong_fields(self):
        for field, val in [('id', 201), ('name', 'other'), ('expired', True), ('digest', 'sha256:'+'1'*64)]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                data = artifact_fixture(self.s)
                data[field] = val
                p.verify_artifact(data, self.s)

    def test_artifact_wrong_run(self):
        for field, val in [('id', 99), ('repository_id', 1), ('head_repository_id', 1),
                           ('head_branch', 'other'), ('head_sha', 'f'*40)]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                data = artifact_fixture(self.s)
                data['workflow_run'][field] = val
                p.verify_artifact(data, self.s)

    def test_attestation_valid(self):
        self.assertEqual(len(p.matching_statements(attestation_fixture(self.s), self.s)), 1)

    def test_certificate_all_fields_required(self):
        keys = attestation_fixture(self.s)[0]['verificationResult']['signature']['certificate']
        for field in keys:
            with self.subTest(field=field), self.assertRaises(ValueError):
                data = attestation_fixture(self.s)
                data[0]['verificationResult']['signature']['certificate'][field] = 'wrong'
                p.matching_statements(data, self.s)

    def test_certificate_wrong_attempt_even_with_correct_predicate(self):
        data = attestation_fixture(self.s)
        data[0]['verificationResult']['signature']['certificate']['runInvocationURI'] += '0'
        with self.assertRaises(ValueError):
            p.matching_statements(data, self.s)

    def test_no_verified_timestamp(self):
        data = attestation_fixture(self.s)
        data[0]['verificationResult']['verifiedTimestamps'] = []
        with self.assertRaises(ValueError):
            p.matching_statements(data, self.s)

    def test_wrong_subject_pair(self):
        for mutation in ('missing', 'duplicate', 'extra', 'wrong_hash', 'wrong_name'):
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                data = attestation_fixture(self.s)
                subjects = data[0]['verificationResult']['statement']['subject']
                if mutation == 'missing':
                    subjects.pop()
                elif mutation == 'duplicate':
                    subjects[1] = subjects[0]
                elif mutation == 'extra':
                    subjects.append(subjects[0])
                elif mutation == 'wrong_hash':
                    subjects[0]['digest']['sha256'] = '0'*64
                else:
                    subjects[0]['name'] = 'other.json'
                p.matching_statements(data, self.s)

    def test_wrong_predicate(self):
        data = attestation_fixture(self.s)
        data[0]['verificationResult']['statement']['predicateType'] = 'other'
        with self.assertRaises(ValueError):
            p.matching_statements(data, self.s)

    def test_wrong_predicate_invocation(self):
        data = attestation_fixture(self.s)
        data[0]['verificationResult']['statement']['predicate']['runDetails']['metadata']['invocationId'] += '0'
        with self.assertRaises(ValueError):
            p.matching_statements(data, self.s)

    def test_malformed_or_unrelated_results(self):
        for data in ([], {}, [None], [{'verificationResult': {}}]):
            with self.subTest(data=data), self.assertRaises(ValueError):
                p.matching_statements(data, self.s)
        self.assertTrue(p.matching_statements([None, *attestation_fixture(self.s)], self.s))

    def test_gh_failure(self):
        with patch.object(p.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1, b'', b'secret')):
            with self.assertRaisesRegex(ValueError, 'GitHub CLI request or signature verification failed'):
                p.gh_json('gh', ['api'])

    def test_gh_invalid_json(self):
        for output in (b'not json', b'{"a":1,"a":2}', b''):
            with self.subTest(output=output), patch.object(p.subprocess, 'run',
                    return_value=subprocess.CompletedProcess([], 0, output, b'')), self.assertRaises(ValueError):
                p.gh_json('gh', ['api'])

    def test_gh_timeout(self):
        with patch.object(p.subprocess, 'run', side_effect=subprocess.TimeoutExpired([], 120)):
            with self.assertRaisesRegex(ValueError, 'timed out'):
                p.gh_json('gh', ['api'])


class CandidateTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.candidate = self.root / 'candidate'
        self.target = self.root / 'snapshot'
        create_package(self.candidate, {'index.html': b'preview'}, {
            'commit': 'a'*40, 'dirty': False, 'version': '0.1.0', 'lockSha256': 'b'*64})
        hashes = [hashlib.sha256((self.candidate / name).read_bytes()).hexdigest()
                  for name in ('manifest.json', 'preview.zip')]
        self.s = p.Selection('a'*40, 100, 1, 200, *hashes, 'd'*64)

    def test_snapshot(self):
        p.snapshot(self.candidate, self.target, self.s)
        for name in self.s.subjects:
            self.assertEqual((self.candidate / name).read_bytes(), (self.target / name).read_bytes())

    def test_tampered_snapshot(self):
        path = self.candidate / 'preview.zip'
        path.write_bytes(path.read_bytes() + b'x')
        with self.assertRaises(ValueError):
            p.snapshot(self.candidate, self.target, self.s)

    def test_unexpected_inventory(self):
        (self.candidate / 'other').touch()
        with self.assertRaises(ValueError):
            p.snapshot(self.candidate, self.target, self.s)

    def test_wrong_commit(self):
        with self.assertRaises(ValueError):
            p.snapshot(self.candidate, self.target, replace(self.s, commit='f'*40))

    def test_full_policy(self):
        with patch.object(p, 'api', side_effect=[run_fixture(self.s), jobs_fixture(self.s), artifact_fixture(self.s)]) as api, patch.object(p, 'attest', return_value=attestation_fixture(self.s)) as attest:
            result = p.verify(self.candidate, self.s, 'gh')
            self.assertTrue(result['sourceProvenanceVerified'])
            self.assertFalse(result['publicationAuthorized'])
            self.assertEqual(api.call_count, 3)
            self.assertEqual(attest.call_count, 2)
            self.assertEqual([call.args[1].name for call in attest.call_args_list], ['manifest.json', 'preview.zip'])

    def test_different_statements(self):
        first, second = attestation_fixture(self.s), attestation_fixture(self.s)
        second[0]['verificationResult']['statement']['predicate']['other'] = 'different'
        with patch.object(p, 'api', side_effect=[run_fixture(self.s), jobs_fixture(self.s), artifact_fixture(self.s)]), patch.object(p, 'attest', side_effect=[first, second]):
            with self.assertRaisesRegex(ValueError, 'same signed statement'):
                p.verify(self.candidate, self.s, 'gh')

    def test_integrity_failure_precedes_network(self):
        with patch.object(p, 'api') as api:
            with self.assertRaises(ValueError):
                p.verify(self.candidate, replace(self.s, archive_sha='0'*64), 'gh')
            api.assert_not_called()


if __name__ == '__main__':
    unittest.main(verbosity=2)
