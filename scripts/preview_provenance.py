#!/usr/bin/env python3
"""Verify a Void candidate against selected CI metadata and signed provenance.
Read-only verification; does not authorize publication or activation.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile

from preview_package import verify_package, unique_object

REPO = 'igorosabel/Void'
REPO_ID = 1035832934
OWNER_ID = 633864
WORKFLOW_ID = 458489037
WORKFLOW = '.github/workflows/ci.yml'
REPO_URI = f'https://github.com/{REPO}'
WORKFLOW_URI = f'{REPO_URI}/{WORKFLOW}@refs/heads/main'
PREDICATE = 'https://slsa.dev/provenance/v1'
LIMITS = {'manifest.json': 2 * 1024 * 1024, 'preview.zip': 66 * 1024 * 1024}
JOBS = {
    'Validate graphical assets': ('Validate landing assets', 'Validate social image'),
    'Validate Void Universe': ('Run preview deployment unit tests', 'Run development validation',
                              'Run compiled preview validation', 'Verify preview candidate package',
                              'Upload preview candidate package'),
    'Attest preview candidate': ('Validate candidate selection', 'Download exact validated candidate',
                                 'Verify downloaded candidate bytes', 'Generate preview build provenance'),
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


@dataclass(frozen=True)
class Selection:
    """Independent expected identities supplied by the operator."""
    commit: str
    run: int
    attempt: int
    artifact: int
    manifest_sha: str
    archive_sha: str
    artifact_sha: str
    event: str = 'push'

    def __post_init__(self):
        require(bool(re.fullmatch(r'[0-9a-f]{40}', self.commit)) and self.commit != '0' * 40,
                'Invalid real commit')
        require(all(type(x) is int and 0 < x < 2**63 for x in
                    (self.run, self.attempt, self.artifact)), 'Invalid CI identifier')
        require(all(bool(re.fullmatch(r'[0-9a-f]{64}', x)) for x in
                    (self.manifest_sha, self.archive_sha, self.artifact_sha)), 'Invalid SHA-256')
        require(self.event in ('push', 'workflow_dispatch'), 'Invalid CI trigger')

    @property
    def invocation(self):
        return f'{REPO_URI}/actions/runs/{self.run}/attempts/{self.attempt}'

    @property
    def subjects(self):
        return {'manifest.json': self.manifest_sha, 'preview.zip': self.archive_sha}

    @property
    def artifact_name(self):
        return f'void-preview-candidate-{self.commit}-{self.attempt}'


def matches(record: dict, expected: dict, context: str) -> None:
    """Compare typed field values; absent fields or wrong types fail closed."""
    require(isinstance(record, dict), f'Invalid {context}')
    for key, value in expected.items():
        require(key in record and type(record[key]) is type(value)
                and record[key] == value, f'Unexpected {context}.{key}')


def verify_run(run: dict, selection: Selection) -> None:
    """Check selected workflow attempt from the authenticated REST API."""
    matches(run, {'id': selection.run, 'run_attempt': selection.attempt,
                  'workflow_id': WORKFLOW_ID, 'name': 'CI', 'path': WORKFLOW,
                  'event': selection.event, 'head_branch': 'main', 'head_sha': selection.commit,
                  'status': 'completed', 'conclusion': 'success'}, 'run')
    for key in ('repository', 'head_repository'):
        matches(run.get(key), {'id': REPO_ID, 'full_name': REPO, 'private': False}, key)


def verify_jobs(payload: dict, selection: Selection) -> None:
    """Require the complete set of successful jobs and the critical steps."""
    matches(payload, {'total_count': len(JOBS)}, 'jobs response')
    jobs = payload.get('jobs')
    require(isinstance(jobs, list) and len(jobs) == len(JOBS), 'Incomplete job list')
    seen = set()
    for job in jobs:
        require(isinstance(job, dict) and isinstance(job.get('name'), str), 'Invalid job')
        name = job['name']
        require(name in JOBS and name not in seen, 'Unexpected or duplicate CI job')
        seen.add(name)
        matches(job, {'run_id': selection.run, 'status': 'completed', 'conclusion': 'success'},
                name)
        steps = job.get('steps')
        require(isinstance(steps, list), 'Missing CI job steps')
        for required in JOBS[name]:
            found = [step for step in steps if isinstance(step, dict) and step.get('name') == required]
            require(len(found) == 1, f'Missing or duplicate CI step: {required}')
            matches(found[0], {'status': 'completed', 'conclusion': 'success'}, required)


def verify_artifact(artifact: dict, selection: Selection) -> None:
    """Bind the selected artifact ID, outer ZIP digest and workflow run."""
    matches(artifact, {'id': selection.artifact, 'name': selection.artifact_name,
                       'expired': False, 'digest': f'sha256:{selection.artifact_sha}'}, 'artifact')
    matches(artifact.get('workflow_run'), {'id': selection.run, 'repository_id': REPO_ID,
            'head_repository_id': REPO_ID, 'head_branch': 'main',
            'head_sha': selection.commit}, 'artifact run')


def verified_statement(record: dict, selection: Selection) -> dict:
    """Validate verified X.509 identities, timestamps and the exact signed subject pair."""
    result = record['verificationResult']
    certificate = result['signature']['certificate']
    matches(certificate, {
        'subjectAlternativeName': WORKFLOW_URI,
        'issuer': 'https://token.actions.githubusercontent.com',
        'githubWorkflowTrigger': selection.event,
        'githubWorkflowSHA': selection.commit,
        'githubWorkflowName': 'CI',
        'githubWorkflowRepository': REPO,
        'githubWorkflowRef': 'refs/heads/main',
        'buildSignerURI': WORKFLOW_URI,
        'buildSignerDigest': selection.commit,
        'runnerEnvironment': 'github-hosted',
        'sourceRepositoryURI': REPO_URI,
        'sourceRepositoryDigest': selection.commit,
        'sourceRepositoryRef': 'refs/heads/main',
        'sourceRepositoryIdentifier': str(REPO_ID),
        'sourceRepositoryOwnerURI': 'https://github.com/igorosabel',
        'sourceRepositoryOwnerIdentifier': str(OWNER_ID),
        'buildConfigURI': WORKFLOW_URI,
        'buildConfigDigest': selection.commit,
        'buildTrigger': selection.event,
        'runInvocationURI': selection.invocation,
        'sourceRepositoryVisibilityAtSigning': 'public',
    }, 'verified certificate')
    timestamps = result['verifiedTimestamps']
    require(isinstance(timestamps, list) and bool(timestamps), 'Missing verified timestamps')
    statement = result['statement']
    matches(statement, {'predicateType': PREDICATE}, 'statement')
    subjects = statement.get('subject')
    require(isinstance(subjects, list) and len(subjects) == 2, 'Unexpected subject count')
    seen = set()
    for subject in subjects:
        require(isinstance(subject, dict) and isinstance(subject.get('name'), str),
                'Invalid subject')
        name = subject['name']
        require(name in selection.subjects and name not in seen, 'Unexpected or duplicate subject')
        seen.add(name)
        matches(subject, {'digest': {'sha256': selection.subjects[name]}}, 'subject')
    # Predicate is secondary evidence: invocation identity above comes from the certificate.
    details = statement['predicate']['runDetails']
    matches(details['builder'], {'id': WORKFLOW_URI}, 'builder')
    matches(details['metadata'], {'invocationId': selection.invocation}, 'invocation')
    return statement


def matching_statements(records: list, selection: Selection) -> set[str]:
    """Accept only results already verified by gh; ignore unrelated verified attestations."""
    require(isinstance(records, list) and 0 < len(records) <= 100, 'No verified attestations')
    result = set()
    for record in records:
        try:
            statement = verified_statement(record, selection)
            result.add(json.dumps(statement, sort_keys=True, separators=(',', ':'), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
    require(bool(result), 'No verified attestation matches exact CI identity and subject pair')
    return result


def gh_json(gh: str, arguments: list[str]):
    """Execute trusted gh directly. Never print tokens or untrusted process output."""
    env = os.environ.copy()
    env['GH_PROMPT_DISABLED'] = '1'
    try:
        process = subprocess.run([gh, *arguments], stdin=subprocess.DEVNULL,
                                 capture_output=True, timeout=120, env=env, check=False)
    except subprocess.TimeoutExpired as error:
        raise ValueError('GitHub CLI timed out') from error
    require(process.returncode == 0, 'GitHub CLI request or signature verification failed')
    require(0 < len(process.stdout) <= 16 * 1024 * 1024, 'Invalid GitHub CLI output size')
    return json.loads(process.stdout.decode('utf-8'), object_pairs_hook=unique_object)


def api_arguments(endpoint: str) -> list[str]:
    """Build the read-only authenticated REST request."""
    return ['api', '--hostname', 'github.com', '--method', 'GET', endpoint]


def attestation_arguments(file: Path, selection: Selection) -> list[str]:
    """Build the shared cryptographic policy for either platform."""
    return [
        'attestation', 'verify', str(file), '--hostname', 'github.com', '--repo', REPO,
        '--signer-workflow', f'{REPO}/{WORKFLOW}', '--signer-digest', selection.commit,
        '--source-ref', 'refs/heads/main', '--source-digest', selection.commit,
        '--predicate-type', PREDICATE, '--deny-self-hosted-runners',
        '--format', 'json',
    ]


def api(gh: str, endpoint: str):
    return gh_json(gh, api_arguments(endpoint))


def attest(gh: str, file: Path, selection: Selection):
    return gh_json(gh, attestation_arguments(file, selection))


def snapshot(candidate: Path, target: Path, selection: Selection) -> None:
    """Copy the exact selected package into a private temporary directory."""
    require(candidate.is_dir() and not candidate.is_symlink(), 'Invalid candidate directory')
    require({p.name for p in candidate.iterdir()} == set(LIMITS), 'Unexpected candidate inventory')
    target.mkdir(mode=0o700)
    for name, limit in LIMITS.items():
        path = candidate / name
        info = path.lstat()
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and 0 < info.st_size <= limit,
                f'Invalid candidate file: {name}')
        with path.open('rb') as handle:
            data = handle.read(limit + 1)
        require(len(data) == info.st_size and hashlib.sha256(data).hexdigest() == selection.subjects[name],
                f'Candidate SHA-256 mismatch: {name}')
        (target / name).write_bytes(data)
    verify_package(target, expected_commit=selection.commit, require_clean=True)


def verification_record(selection: Selection) -> dict:
    """Return the expected result shape, not independent proof of verification."""
    return {'schemaVersion': 1, 'kind': 'preview-provenance-verification',
            'repository': REPO, 'repositoryId': REPO_ID, 'workflowId': WORKFLOW_ID,
            'workflow': WORKFLOW, 'commit': selection.commit, 'event': selection.event,
            'runId': selection.run, 'runAttempt': selection.attempt, 'artifactId': selection.artifact,
            'artifactSha256': selection.artifact_sha, 'manifestSha256': selection.manifest_sha,
            'archiveSha256': selection.archive_sha, 'sourceProvenanceVerified': True,
            'publicationAuthorized': False}


def verify_selected(target: Path, selection: Selection, request_api, request_attestation) -> dict:
    """Apply the shared policy to an already integrity-verified private snapshot."""
    prefix = f'repos/{REPO}/actions'
    endpoint = f'{prefix}/runs/{selection.run}/attempts/{selection.attempt}'
    verify_run(request_api(endpoint), selection)
    verify_jobs(request_api(endpoint + '/jobs?per_page=100'), selection)
    verify_artifact(request_api(f'{prefix}/artifacts/{selection.artifact}'), selection)
    first = matching_statements(request_attestation(target / 'manifest.json'), selection)
    second = matching_statements(request_attestation(target / 'preview.zip'), selection)
    require(bool(first & second), 'Verified subjects do not share the same signed statement')
    return verification_record(selection)


def verify(candidate: Path, selection: Selection, gh: str) -> dict:
    """Verify snapshot, CI selection and both signed subjects without publishing anything."""
    with tempfile.TemporaryDirectory(prefix='void-provenance-') as name:
        target = Path(name) / 'candidate'
        snapshot(candidate, target, selection)
        return verify_selected(target, selection, lambda endpoint: api(gh, endpoint),
                               lambda file: attest(gh, file, selection))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--expected-commit', required=True)
    parser.add_argument('--run-id', type=int, required=True)
    parser.add_argument('--attempt', type=int, required=True)
    parser.add_argument('--artifact-id', type=int, required=True)
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--archive-sha256', required=True)
    parser.add_argument('--artifact-sha256', required=True)
    parser.add_argument('--event', choices=('push', 'workflow_dispatch'), default='push')
    args = parser.parse_args()
    try:
        selection = Selection(args.expected_commit, args.run_id, args.attempt, args.artifact_id,
                              args.manifest_sha256, args.archive_sha256, args.artifact_sha256, args.event)
        gh = shutil.which('gh')
        require(gh is not None, 'GitHub CLI not found')
        value = verify(args.directory, selection, gh)
        print(json.dumps(value, indent=2, sort_keys=True))
        print('PROVENANCE VALIDATION PASSED: Candidate only; publication NOT authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError,
            zipfile.BadZipFile) as error:
        print(f'PROVENANCE VALIDATION FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
