#!/usr/bin/env python3
"""Check an exact CI artifact locally or download and verify it without deployment."""
from __future__ import annotations

import argparse
import hashlib
from http.client import HTTPException
import io
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import (
    HTTPRedirectHandler, ProxyHandler, Request, build_opener,
)
import zipfile
import zlib

import preview_provenance as provenance

MAX_OUTER = 70 * 1024 * 1024
CHUNK = 64 * 1024
TIMEOUT = 120
REPO_API = f'repos/{provenance.REPO}/actions/artifacts'


def valid_bearer_token(token: str) -> bool:
    """Accept opaque HTTP bearer credentials, including JWT-based installation tokens."""
    return isinstance(token, str) and bool(re.fullmatch(r'[A-Za-z0-9._~+/-]+=*', token))


def progress(message: str) -> None:
    """Log fixed verification stages without credentials or network response contents."""
    print(f'CI candidate: {message}', flush=True)


class NoRedirect(HTTPRedirectHandler):
    """Require explicit handling of redirects; never forward authorization."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        """Refuse automatic redirects, including those from storage."""
        return None


def storage_url(value: str) -> str:
    """Require a credential-free HTTPS destination for the signed download."""
    provenance.require(isinstance(value, str) and not any(
        c.isspace() or ord(c) < 32 or ord(c) == 127 for c in value),
        'Invalid artifact redirect')
    try:
        parts = urlsplit(value)
        valid = (parts.scheme == 'https' and bool(parts.hostname)
                 and parts.port in (None, 443) and parts.username is None
                 and parts.password is None and not parts.fragment
                 and '\\' not in value)
    except ValueError:
        valid = False
    provenance.require(valid, 'Invalid artifact redirect')
    return value


def read_response(response, deadline: float) -> bytes:
    """Read a successful response with a hard byte limit and bounded duration."""
    provenance.require(response.status == 200, 'Artifact download did not return HTTP 200')
    length = response.headers.get('Content-Length')
    if length is not None:
        provenance.require(bool(re.fullmatch(r'[0-9]+', length)) and
                           0 < int(length) <= MAX_OUTER, 'Invalid artifact download size')
    encoding = response.headers.get('Content-Encoding', 'identity')
    provenance.require(encoding.lower() == 'identity', 'Unexpected artifact content encoding')
    result = bytearray()
    while True:
        provenance.require(time.monotonic() < deadline, 'Artifact download timed out')
        chunk = response.read1(min(CHUNK, MAX_OUTER + 1 - len(result)))
        if not chunk:
            break
        result.extend(chunk)
        provenance.require(len(result) <= MAX_OUTER, 'Artifact download exceeds limit')
    provenance.require(bool(result) and (length is None or len(result) == int(length)),
                       'Incomplete artifact download')
    return bytes(result)


def download_artifact(selection: provenance.Selection, token: str) -> bytes:
    """Download only the selected artifact ID; send the token only to GitHub API."""
    provenance.require(valid_bearer_token(token), 'Missing or invalid GH_TOKEN')
    opener = build_opener(ProxyHandler({}), NoRedirect())
    endpoint = f'https://api.github.com/{REPO_API}/{selection.artifact}/zip'
    request = Request(endpoint, headers={
        'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'void-preview-candidate',
        'Accept-Encoding': 'identity',
    })
    deadline = time.monotonic() + TIMEOUT
    try:
        try:
            progress('Requesting artifact download redirect from GitHub API')
            with opener.open(request, timeout=20) as response:
                progress(f'GitHub download endpoint returned HTTP {response.status}')
                raise ValueError('Expected GitHub artifact redirect')
        except HTTPError as error:
            with error:
                progress(f'GitHub download endpoint returned HTTP {error.code}')
                provenance.require(error.code == 302, 'GitHub artifact request failed')
                location = storage_url(error.headers.get('Location'))
        # A fresh request carries no Authorization, cookie, or referrer.
        request = Request(location, headers={
            'User-Agent': 'void-preview-candidate', 'Accept-Encoding': 'identity',
        })
        progress('Downloading from HTTPS storage without authorization header')
        with opener.open(request, timeout=20) as response:
            progress(f'Artifact storage returned HTTP {response.status}')
            data = read_response(response, deadline)
            progress('Bounded download completed')
            return data
    except HTTPError as error:
        with error:
            progress(f'Artifact storage returned HTTP {error.code}')
        raise ValueError('Artifact download failed') from None
    except (OSError, URLError, ValueError, RuntimeError, HTTPException):
        # Never include the request, signed URL, token or response body in logs.
        raise ValueError('Artifact download failed') from None


def read_archive(path: Path) -> bytes:
    """Read a bounded local ordinary file without extracting it in place."""
    info = path.lstat()
    provenance.require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
                       and 0 < info.st_size <= MAX_OUTER, 'Invalid outer artifact file')
    with path.open('rb') as handle:
        data = handle.read(MAX_OUTER + 1)
    provenance.require(len(data) == info.st_size, 'Outer artifact size changed')
    return data


def unpack(data: bytes, selection: provenance.Selection, target: Path) -> None:
    """Check the outer digest and exact two-member inventory before writing any file."""
    progress('Checking outer artifact size and SHA-256')
    provenance.require(0 < len(data) <= MAX_OUTER, 'Invalid outer artifact size')
    provenance.require(hashlib.sha256(data).hexdigest() == selection.artifact_sha,
                       'Outer artifact SHA-256 mismatch')
    progress('Checking outer ZIP inventory and member metadata')
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        members = archive.infolist()
        provenance.require(len(members) == len(provenance.LIMITS) and
                           {item.orig_filename for item in members} == set(provenance.LIMITS),
                           'Unexpected outer artifact inventory')
        for item in members:
            mode = (item.external_attr >> 16) & 0xFFFF
            provenance.require(item.filename == item.orig_filename and not item.is_dir()
                               and not item.external_attr & 0x10
                               and stat.S_IFMT(mode) in (0, stat.S_IFREG)
                               and not item.flag_bits & 1
                               and item.compress_type in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)
                               and 0 < item.file_size <= provenance.LIMITS[item.filename],
                               'Invalid outer artifact member')
        progress('Checking both extracted subject digests')
        target.mkdir(mode=0o700)
        for item in members:
            with archive.open(item) as handle:
                content = handle.read(provenance.LIMITS[item.filename] + 1)
            provenance.require(len(content) == item.file_size and
                               hashlib.sha256(content).hexdigest() ==
                               selection.subjects[item.filename],
                               f'Candidate SHA-256 mismatch: {item.filename}')
            (target / item.filename).write_bytes(content)


def checked_snapshot(data: bytes, selection: provenance.Selection, workspace: Path) -> Path:
    """Reuse the existing package and commit validation on a private snapshot."""
    extracted = workspace / 'extracted'
    target = workspace / 'candidate'
    unpack(data, selection, extracted)
    progress('Checking inner package, manifest and commit')
    provenance.snapshot(extracted, target, selection)
    progress('Candidate byte integrity verified')
    return target


def check_local(path: Path, selection: provenance.Selection) -> dict:
    """Validate local bytes only; never claim signed provenance or issue a network request."""
    with tempfile.TemporaryDirectory(prefix='void-ci-local-') as name:
        checked_snapshot(read_archive(path), selection, Path(name).resolve())
    return {
        'kind': 'preview-ci-local-integrity', 'artifactSha256': selection.artifact_sha,
        'manifestSha256': selection.manifest_sha, 'archiveSha256': selection.archive_sha,
        'commit': selection.commit, 'sourceProvenanceVerified': False,
        'publicationAuthorized': False,
    }


def download_verified(selection: provenance.Selection, gh: str, token: str,
                      output: Path) -> dict:
    """Download, validate, attest, then export only the verified candidate pair."""
    provenance.require(not output.exists() and not output.is_symlink(),
                       'Output directory already exists')
    provenance.require(output.parent.is_dir(), 'Output parent directory does not exist')
    with tempfile.TemporaryDirectory(prefix='void-ci-download-') as name:
        endpoint = f'{REPO_API}/{selection.artifact}'
        progress('Requesting selected artifact metadata')
        metadata = provenance.api(gh, endpoint)
        progress('Checking selected artifact metadata')
        provenance.verify_artifact(metadata, selection)
        progress('Selected artifact metadata verified')
        data = download_artifact(selection, token)
        target = checked_snapshot(data, selection, Path(name).resolve())

        def request_api(path: str):
            """Log the fixed CI evidence category before requesting it."""
            if path == endpoint:
                progress('Requesting artifact metadata again')
            elif path.endswith('/jobs?per_page=100'):
                progress('Requesting CI jobs and critical steps')
            else:
                progress('Requesting selected CI run attempt')
            result = provenance.api(gh, path)
            progress('Checking returned CI metadata')
            return result

        def request_attestation(file: Path):
            """Log the known subject before invoking cryptographic verification."""
            if file.name == 'manifest.json':
                progress('Verifying manifest.json signature')
            else:
                progress('Verifying preview.zip signature')
            result = provenance.attest(gh, file, selection)
            progress('Checking verified signature identity and subjects')
            return result

        record = provenance.verify_selected(target, selection, request_api, request_attestation)
        progress('CI identity and shared signed statement verified')
        # Create exclusively after verification; never replace existing output.
        progress('Exporting verified candidate pair')
        output.mkdir(mode=0o700)
        try:
            for filename in provenance.LIMITS:
                with (output / filename).open('xb') as handle:
                    handle.write((target / filename).read_bytes())
        except BaseException:
            shutil.rmtree(output)
            raise
        return record


def main() -> int:
    """Select a read-only local check or an explicitly requested online verification."""
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--archive', type=Path)
    source.add_argument('--download', action='store_true')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--expected-commit', required=True)
    parser.add_argument('--run-id', type=int, required=True)
    parser.add_argument('--attempt', type=int, required=True)
    parser.add_argument('--artifact-id', type=int, required=True)
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--archive-sha256', required=True)
    parser.add_argument('--artifact-sha256', required=True)
    parser.add_argument('--event', choices=('push', 'workflow_dispatch'), default='push')
    args = parser.parse_args()
    if args.download != (args.output is not None):
        parser.error('--output is required with --download and forbidden with --archive')
    try:
        selection = provenance.Selection(
            args.expected_commit, args.run_id, args.attempt, args.artifact_id,
            args.manifest_sha256, args.archive_sha256, args.artifact_sha256, args.event)
        if args.download:
            gh = shutil.which('gh')
            provenance.require(gh is not None, 'GitHub CLI not found')
            token = os.environ.get('GH_TOKEN', '')
            progress('Checking GitHub CLI and presence of a valid bearer credential')
            provenance.require(valid_bearer_token(token), 'Missing or invalid GH_TOKEN')
            result = download_verified(selection, gh, token, args.output)
        else:
            result = check_local(args.archive, selection)
        print(json.dumps(result, indent=2, sort_keys=True))
        print('CI CANDIDATE VALIDATION PASSED: Candidate only; publication NOT authorized.')
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError,
            zipfile.BadZipFile, EOFError, NotImplementedError, HTTPException, zlib.error):
        # Keep errors generic here: network responses and signed URLs must not reach logs.
        print('CI CANDIDATE VALIDATION FAILED: candidate rejected; no deployment performed.',
              file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())

