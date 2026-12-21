# Void Universe — Private preview operations runbook

A0.8.D.6.3 · 2026-12-20 · reviewed against frontend commit
`49e504ccb9d60fe044355972d4d21f1491b228ac`.

This is an operator procedure for the existing deployment infrastructure.
[Configuration, historical checkpoints and installation evidence](README.md)
remain separate. [A0 milestone](../../docs/implementation/milestones/a0.md)
defines the acceptance scope.

**Do not run this document from beginning to end as a script.** Each command
is a separate operator decision. Review the current state and the expected
result before proceeding. Examples contain intentional selection placeholders.
No command authorizes public publication.

## Public mode interlock — operator procedure

The landing has been public since 2026-12-21 (operation 8). This runbook applies only to restricted preview mode. Do not use private activation, rollback, confirmation or retention commands while public-nginx.conf is active. The guard is procedural, not an enforced code interlock. Restore preview-nginx.conf through Plesk, verify anonymous HTTP 401 and the private security headers, then inspect mixed deployment status before any private operation. Public updates need a separate candidate-specific authorization, public-only bundle policy and verification.

## 1. Non-negotiable boundaries

- Repository: `igorosabel/Void`; preview: `https://void.osumi.es`.
- In restricted preview mode, keep HTTP Basic, noindex/nofollow/noarchive, no-store, existing CSP/HSTS and HTTPS. `publicationAuthorized` must stay false in signed private candidates and private activation records. The public landing authorization is separate and does not apply to another candidate.
- No backend, database, WebSocket, registration, playable application or
  service worker is enabled by A0. No public caching or indexing.
- CI builds and attests a candidate. An approved runner may receive an
  upload acknowledgement. Neither event authorizes activation.
- Only root imports, records provenance, prepares, materializes, switches,
  confirms or recovers. Never execute candidate content as root.
- Never overwrite an existing candidate or evidence, edit the public pointer
  or journal manually, weaken SSH restrictions, or apply destructive
  retention during the mixed-history preview phase.
- Select an exact artifact explicitly. Never substitute the newest main
  commit, another run, a rebuilt ZIP, or a candidate whose archive happens
  to match.

## 2. Identities, paths and prerequisites

| Identity | Responsibility |
|---|---|
| GitHub Actions | Build, attest, verify and optionally transfer after approval |
| void-deploy | Restricted SSH `probe` and `upload-v1`; writes incoming only |
| void-verify | Isolated GitHub CLI process, staged read-only candidate and temporary home |
| root | All administrative operations and explicit activation decisions |
| nginx | Read active web files and retained versioned bundles; never write |
| osumi | Trusted Plesk subscription owner; not a deployment administrator |

| Location | Purpose |
|---|---|
| /var/www/vhosts/osumi.es/void.osumi.es/public | Active root-owned symlink |
| /var/www/vhosts/osumi.es/void.osumi.es/releases/real-<manifest SHA>/browser | Materialized immutable real browser tree |
| /var/www/vhosts/osumi.es/void.osumi.es/releases/synthetic-<manifest SHA>/browser | Synthetic fixture tree |
| /var/www/vhosts/osumi.es/void.osumi.es/retained-bundles | Retained content-versioned bundles |
| /var/spool/void-preview-deploy/incoming | Restricted receipt area (one pending candidate) |
| /var/spool/void-preview-deploy/receive.lock | Shared deployment lock |
| /var/lib/void-preview-deploy/quarantine/<manifest SHA> | Root-private package, raw receipt and integrity receipt |
| /var/lib/void-preview-deploy/state/provenance/<manifest SHA>.json | Independent provenance evidence |
| /var/lib/void-preview-deploy/prepared-real/real-<manifest SHA> | Root-private prepared browser and metadata |
| /var/lib/void-preview-deploy/state/operations | Finalized operation records |
| /var/lib/void-preview-deploy/bootstrap | Preserved original public directory |
| /var/lib/void-preview-deploy/logs | Administrative logs |
| /var/lib/void-preview-deploy/credentials/github-token | Root-private verifier credential; never display |
| /usr/local/lib/void-preview-deploy | Reviewed installed administrative Python scripts and SSH dispatcher |

Windows: use PowerShell in the frontend root, `python`, `curl.exe` and
`npm.cmd`; no GitHub CLI required for the manual download or workflow UI.
Paste PowerShell multi-line blocks as `& { ... }` and check exit codes.
Debian: root directly (no sudo); use `/usr/bin/python3 -IB`,
`/usr/sbin/runuser`, `/usr/sbin/sshd`. Bash examples use arrays.
After a lost SSH or PowerShell session, reconstruct selection variables
from independent CI evidence. Do not rely on an old shell's variables.

Before operating: reviewed code and installed script integrity, trusted
administrative access, current HTTPS certificate, expected private headers,
enough disk space/inodes, no unexplained staging, and no pending activation.

## 3. Capture current state before any operation

SSH as root:

```bash
/usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_recover.py --mixed --status
```

Record the full current release identity, operation ID, pending transaction
and pointer state. For a new operation expect `pending: null` and
`public: confirmed` (or the known initial original state on a new installation).
If pending is not null or status fails, go directly to section 10.
Do not start a parallel transfer, preparation, activation or retention.

Read-only checks, never use initialize or apply during this review:

```bash
/usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_bundles.py --synthetic --check
/usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_retention.py --synthetic --plan
```

The current legacy CLI requires `--synthetic` even though the underlying
inventory and plan inspect real and synthetic history. `--plan` does not
remove files. A nonzero eligible count is information, not permission.

Windows anonymous baseline (no credentials and no redirect following):

```powershell
curl.exe --head --silent --show-error --max-time 20 https://void.osumi.es/
```

Expect 401, Basic challenge, no-store, robots restrictions and security headers.
Do not bypass TLS verification or treat a redirect as a successful response.

## 4. Select and verify CI artifact (before transfer)

Open the successful CI run from the [Actions page](https://github.com/igorosabel/Void/actions).
Require successful validation and attestation of both manifest.json and
preview.zip. Capture the full commit, run ID, attempt, artifact ID, event,
and both SHA-256 subject values from the exact attestation job summary.

Capture the independent outer artifact SHA-256 from the exact artifact
metadata (GitHub REST Actions artifact digest, removing the `sha256:` prefix).
Do not compute the expected outer hash from the same untrusted download you
are checking. Use an already authorized administrative GitHub API session
if needed; do not reuse or expose the server verifier credential for this.
For an already authenticated GitHub CLI session on Debian, query the exact
artifact ID with `/usr/bin/gh api repos/igorosabel/Void/actions/artifacts/ARTIFACT_ID`
with `--jq '{id,digest,expired,workflow_run}'` to inspect only needed metadata. Replace ARTIFACT_ID
before running. No token should appear in commands or logs.

Required identity: igorosabel/Void, .github/workflows/ci.yml, refs/heads/main,
push or workflow_dispatch, GitHub-hosted runner, run and attempt exactly
as selected. Check artifact availability; CI candidate retention is 30 days.
If the artifact or required evidence is no longer available, stop. Do not
silently rebuild or substitute a new artifact; explicitly select a new
candidate and retain the prior evidence.

Record fields before proceeding:

| Field | Selection |
|---|---|
| Commit (40 lowercase hex) | |
| CI run ID | |
| CI attempt | |
| Artifact ID | |
| CI event (push or workflow_dispatch) | |
| Manifest SHA-256 (64 lowercase hex) | |
| Archive SHA-256 (64 lowercase hex) | |
| Outer artifact SHA-256 (64 lowercase hex) | |

## 5. Transfer (choose exactly one path)

### 5.1 Preferred: manually approved GitHub Actions runner

Open [Preview transfer workflow](https://github.com/igorosabel/Void/actions/workflows/preview-transfer.yml)
and select Run workflow on main. Enter the selected candidate, not the
workflow's own commit or run ID.

| Input | Value |
|---|---|
| mode | verify, probe or transfer |
| commit | selected CI commit |
| run_id | selected CI run ID |
| attempt | selected CI attempt |
| artifact_id | selected CI artifact ID |
| manifest_sha256 | expected manifest SHA-256 |
| archive_sha256 | expected preview.zip SHA-256 |
| artifact_sha256 | expected outer artifact SHA-256 |
| candidate_event | selected CI event |

Start with verify: it validates metadata, download, exact bytes and both
attestations, with no SSH and no protected environment. Probe is optional
for an unchanged verified transport; it requires approval and sends no
upload. Transfer requires fresh approval in preview-transfer and independently
revalidates the candidate and frame. Before approval, verify the run
parameters and current server state. No unattended activation, queue-based
activation or automatic retry.

The workflow's own attempt must be 1 for SSH (distinct from the selected CI
attempt). Never rerun SSH jobs; make a new deliberate dispatch only after
reviewing server receipt state. Expect `UPLOAD OK: Receipt confirmed; not
validated or deployed.` This is a receipt only. If acknowledgement is lost
or transfer fails, inspect incoming and the receiver state before retrying.

Keep an independent local copy of the exact selected CI artifact for HTTP
checks (section 8). Do not build the HTTP test expectations from server
responses or the server release itself.

### 5.2 Alternative: Windows manual transfer

Download the original candidate artifact ZIP from the exact CI run using
the browser. Set variables from section 4 and choose a new output directory
outside the repository. The placeholders below intentionally fail until
replaced. This block does not transfer anything.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    Set-Location 'C:\Users\anacp\Documents\Angular\Personal\Void'

    $Commit = 'REPLACE_COMMIT'
    $RunId = 'REPLACE_RUN_ID'
    $Attempt = 'REPLACE_ATTEMPT'
    $ArtifactId = 'REPLACE_ARTIFACT_ID'
    $Manifest = 'REPLACE_MANIFEST_SHA256'
    $Archive = 'REPLACE_ARCHIVE_SHA256'
    $Artifact = 'REPLACE_ARTIFACT_SHA256'
    $Event = 'push'

    if ($Commit -cnotmatch '^[0-9a-f]{40}$' -or
        $RunId -notmatch '^[1-9][0-9]*$' -or
        $Attempt -notmatch '^[1-9][0-9]*$' -or
        $ArtifactId -notmatch '^[1-9][0-9]*$' -or
        $Manifest -cnotmatch '^[0-9a-f]{64}$' -or
        $Archive -cnotmatch '^[0-9a-f]{64}$' -or
        $Artifact -cnotmatch '^[0-9a-f]{64}$' -or
        $Event -cnotin @('push', 'workflow_dispatch')) {
        throw 'Replace selection placeholders with independent CI evidence'
    }

    $Outer = Join-Path $env:USERPROFILE "Downloads\void-preview-candidate-$Commit-$Attempt.zip"
    $Candidate = Join-Path $env:USERPROFILE "Downloads\void-provenance-$RunId-$Attempt\candidate"

    if (Test-Path -LiteralPath $Candidate) {
        throw 'Candidate directory already exists; preserve and inspect it'
    }

    python -B scripts/preview_ci_candidate.py --archive $Outer `
        --expected-commit $Commit --run-id $RunId --attempt $Attempt `
        --artifact-id $ArtifactId --manifest-sha256 $Manifest `
        --archive-sha256 $Archive --artifact-sha256 $Artifact --event $Event
    if ($LASTEXITCODE -ne 0) { throw 'Local candidate integrity failed' }

    Expand-Archive -LiteralPath $Outer -DestinationPath $Candidate
    if ((Get-FileHash -LiteralPath (Join-Path $Candidate 'manifest.json') -Algorithm SHA256).Hash.ToLowerInvariant() -cne $Manifest -or
        (Get-FileHash -LiteralPath (Join-Path $Candidate 'preview.zip') -Algorithm SHA256).Hash.ToLowerInvariant() -cne $Archive) {
        throw 'Extracted candidate hashes differ'
    }

    python -B scripts/preview_sender.py $Candidate --expected-commit $Commit
    if ($LASTEXITCODE -ne 0) { throw 'Sender preflight failed' }
    Write-Host "Candidate retained at $Candidate"
}
```

The local archive check verifies bytes, not signed source provenance.
Use the runner verify mode before a manual transfer, and always record
independent server provenance after import. There is no need to have gh on
Windows. If browser download uses another filename, deliberately set Outer
to the exact downloaded artifact. Do not extract an unverified ZIP.

A separate, explicit send decision (Windows, repository root; replace
selection again, using the locally verified input and pinned manual SSH key):

```powershell
& {
    $ErrorActionPreference = 'Stop'
    Set-Location 'C:\Users\anacp\Documents\Angular\Personal\Void'
    $Commit = 'REPLACE_COMMIT'
    $Candidate = 'REPLACE_ABSOLUTE_CANDIDATE_DIRECTORY'
    $Manifest = 'REPLACE_MANIFEST_SHA256'
    $Archive = 'REPLACE_ARCHIVE_SHA256'
    if ($Commit -cnotmatch '^[0-9a-f]{40}$' -or
        $Manifest -cnotmatch '^[0-9a-f]{64}$' -or
        $Archive -cnotmatch '^[0-9a-f]{64}$' -or
        -not (Test-Path -LiteralPath $Candidate -PathType Container)) {
        throw 'Missing verified candidate selection'
    }
    if ((Get-FileHash -LiteralPath (Join-Path $Candidate 'manifest.json') -Algorithm SHA256).Hash.ToLowerInvariant() -cne $Manifest -or
        (Get-FileHash -LiteralPath (Join-Path $Candidate 'preview.zip') -Algorithm SHA256).Hash.ToLowerInvariant() -cne $Archive) {
        throw 'Local candidate changed; do not send'
    }
    python -B scripts/preview_sender.py $Candidate --expected-commit $Commit --send
    if ($LASTEXITCODE -ne 0) { throw 'Transfer failed; inspect server before retry' }
}
```

Default key and pinned known_hosts are outside the repository in
`%USERPROFILE%\.ssh\void-preview-deploy`. Never transmit the private key
to the server. Pass explicit `--key` and `--known-hosts` only for an
authorized, previously verified replacement. Do not use an unrestricted
SSH identity or copy candidate contents into public.

## 6. Administrative import and provenance

SSH as root; check section 3 first. Reinitialize this Bash selection block
on every new SSH session and whenever selecting a different candidate.
Do not paste any other operation until the identity has been confirmed.
Placeholders are rejected. This block changes only shell variables.

```bash
COMMIT='REPLACE_COMMIT'
RUN_ID='REPLACE_RUN_ID'
ATTEMPT='REPLACE_ATTEMPT'
ARTIFACT_ID='REPLACE_ARTIFACT_ID'
MANIFEST='REPLACE_MANIFEST_SHA256'
ARCHIVE='REPLACE_ARCHIVE_SHA256'
ARTIFACT='REPLACE_ARTIFACT_SHA256'
EVENT='push'

if [[ "$COMMIT" =~ ^[0-9a-f]{40}$ &&
      "$RUN_ID" =~ ^[1-9][0-9]*$ &&
      "$ATTEMPT" =~ ^[1-9][0-9]*$ &&
      "$ARTIFACT_ID" =~ ^[1-9][0-9]*$ &&
      "$MANIFEST" =~ ^[0-9a-f]{64}$ &&
      "$ARCHIVE" =~ ^[0-9a-f]{64}$ &&
      "$ARTIFACT" =~ ^[0-9a-f]{64}$ &&
      ( "$EVENT" == push || "$EVENT" == workflow_dispatch ) ]]; then
    SELECTION=(--expected-commit "$COMMIT" --run-id "$RUN_ID"
               --attempt "$ATTEMPT" --artifact-id "$ARTIFACT_ID"
               --manifest-sha256 "$MANIFEST" --archive-sha256 "$ARCHIVE"
               --artifact-sha256 "$ARTIFACT" --event "$EVENT")
    printf 'Selection initialized: %s / %s / %s\n' "$COMMIT" "$RUN_ID" "$MANIFEST"
else
    unset SELECTION
    echo 'ERROR: incomplete or invalid selection; do not proceed'
fi
```

Check pending upload with independently obtained hashes (no ingest yet):

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_quarantine.py \
    --expected-commit "$COMMIT" --manifest-sha256 "$MANIFEST" --archive-sha256 "$ARCHIVE"
)
```

Only after satisfactory check, explicitly ingest:

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_quarantine.py \
    --expected-commit "$COMMIT" --manifest-sha256 "$MANIFEST" --archive-sha256 "$ARCHIVE" --ingest
)
```

Expect `QUARANTINE IMPORTED`. Integrity receipt: sourceProvenanceVerified
false, publicationAuthorized false. Incoming should be empty; retain raw
and receipt. Never update the receipt to claim signed provenance.

If private provenance evidence does not yet exist, explicitly record
verification using isolated void-verify and the existing root credential:

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_server_provenance.py \
    "${SELECTION[@]}" --record
)
```

Expect `SERVER PROVENANCE RECORDED`, sourceProvenanceVerified true,
publicationAuthorized false in the separate evidence. It binds the
quarantine receipt hash and exact CI subjects. The optional `--check`
performs a fresh remote verification without recording. Do not record twice
or overwrite evidence. If evidence exists and selection is unchanged,
the preparation gate revalidates the recorded evidence rather than
requiring a new remote request. If evidence differs, stop.

## 7. Prepare and materialize (still inactive)

Recheck section 3 and the exact selection. All commands in this section
require root and the selection array from section 6.

Check preparation (temporary private staging is verified and removed;
no durable prepared candidate is retained):

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_prepare_real.py "${SELECTION[@]}" --check
)
```

If successful, explicitly prepare:

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_prepare_real.py "${SELECTION[@]}" --prepare
)
```

Then verify the prepared inventory, including when a candidate was already
prepared or an earlier command completed before SSH disconnected:

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_prepare_real.py "${SELECTION[@]}" --verify-prepared
)
```

Check materialization (including mixed history and bundle collision checks):

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_real_release.py "${SELECTION[@]}" --check
)
```

Only after success, promote the bytes to the inactive release directory:

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_real_release.py "${SELECTION[@]}" --promote
)
```

Verify materialized release (including if it already exists):

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_real_release.py "${SELECTION[@]}" --verify-release
)
```

Read mixed status again. The active pointer must not have changed.
Preparation and promotion are not activation. Do not promote again over
an existing destination. No cleanup after an ambiguous error.

## 8. Build and approve HTTP validation plan before switching

Use the verified original local manifest.json and preview.zip (not files
downloaded from the live URL). For each candidate, establish the exact
expected routes, inventory, SHA-256, byte sizes, versioned bundles and MIME.
Preserve expectations for the previous release as well.

The current `scripts/check-preview-real-http.py` is deliberately pinned
to the first real candidate and synthetic A/B rollback fixtures. It is
not a generic verifier. Before activating a different candidate, adapt
and review the checker and its offline tests for the actual candidate and
previous release, or prepare another independently reviewed manifest-based
validation procedure with the same coverage. Do not run the historical
checker unchanged for a new selection, weaken its pin, or use its success
as evidence for an untested candidate. Validate the plan before switching.

Historical candidate only (Windows, repo root, replace path with the
original verified candidate directory):

```powershell
python -B scripts/check-preview-real-http.py 'ABSOLUTE_VERIFIED_CANDIDATE_DIRECTORY' --phase baseline
python -B scripts/check-preview-real-http.py 'ABSOLUTE_VERIFIED_CANDIDATE_DIRECTORY' --phase baseline --run
```

The first invocation builds the offline plan. The second runs HTTPS and
prompts for the existing preview password only after anonymous checks pass.
The historical phase real checks that candidate; rollback checks the
historical synthetic rollback state. Do not assume these phases match an
arbitrary new deployment.

Required before confirmation:

- Anonymous GET and HEAD: correct Basic challenge/401, security/robots/cache
  headers, no private content or credentials in logs.
- Authenticated GET and HEAD: root, index, terms, privacy, required legal
  and app assets. Validate sizes, independent content hashes, MIME,
  GET/HEAD semantics, cache/security headers and TLS.
- Terms/privacy serve the intended shell; direct app-shell.html and its
  tested variants blocked. Unknown routes/assets return genuine 404,
  not Angular index. Check restricted paths, source maps/internal files,
  retained bundles, and Gzip JS/CSS decompression/hash where applicable.
- No unexpected external requests, cookies/storage, WS, backend, service
  worker or console errors. Browser desktop/mobile, language switch,
  navigation, legal pages, responsive layout and keyboard access.
- Rollback validation plan ready for actual previous release (real or
  synthetic) including old bundles and anonymous protections.
- Record actual results and failures; no assumed counts or confirmation
  based only on a successful curl, package verification or SSH receipt.

If privacy fails, stop and treat it as a security incident. Do not confirm;
restore the known private state through the supported recovery procedure
when possible. If the issue is server configuration, reverting content
alone may not restore privacy; review the private vhost and containment
before proceeding.

## 9. Provisional activation and explicit confirmation

SSH as root: after independent baseline checks, recheck status.
A pending operation, already active target, missing file, or failed
preflight is a stop condition.

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_activate.py \
    --real --check --manifest-sha256 "$MANIFEST" --archive-sha256 "$ARCHIVE"
)
```

Require `missingRequiredFiles: []`, publicationAuthorized false, matching
target and intended previous release. Exit 0 alone does not establish
readiness if required files are missing. No transaction persisted.

Separate decision to activate provisionally:

```bash
( set -eu; : "${SELECTION[0]:?Initialize verified selection first}"
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_recover.py \
    --real --activate --manifest-sha256 "$MANIFEST" --archive-sha256 "$ARCHIVE"
)
```

Expect PROVISIONALLY ACTIVATED; inspect actual journal via mixed status.
Public points to target and phase is switched. The confirmed record is
still previous until confirmation. Record the actual operation ID (do not
predict it). Run the real HTTPS plan and manual browser checks in section 8.
If any validation fails, use section 10 instead.

Only after all checks pass and operator approval, enter the actual observed
operation ID in the following command (placeholder fails if not replaced):

```bash
( set -eu
  OPERATION_ID='REPLACE_OPERATION_ID'
  [[ "$OPERATION_ID" =~ ^[1-9][0-9]*$ ]]
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_recover.py \
    --real --confirm --operation-id "$OPERATION_ID" --http-checked
)
```

Expect ACTIVATION CONFIRMED, then mixed status: current matches the selected
identity, pending null, public confirmed, publicationAuthorized false.
Repeat anonymous HTTPS protection check. Confirmation is private only.

## 10. Interrupted operation, rollback and recovery

After timeout, lost SSH, incomplete output, failed command, or unexpected
pointer, reconnect as root and inspect section 3 first. Never guess whether
a command ran, force a new switch, manually alter journal/public or remove
staging. A failed status or unknown state requires investigation before
acting; keep evidence intact.

Read the validated pending target type and operation ID. The mode refers
to the **transaction target**, not the previous release or the desired
rollback destination. One of real or synthetic is required for recovery.

| Observed pending phase | Supported safe decision |
|---|---|
| intent | Revert interrupted switch to previous confirmed/original state |
| switched | Verify HTTP and confirm if accepted; otherwise revert |
| reverting, reverted | Resume the persisted revert using the same operation ID |
| confirming, confirmed | Resume the persisted confirmation only; do not revert that transaction |
| pending null | No transaction to resume; inspect current and finalized history before a new operation |
| invalid/unknown status | Stop; no manual pointer or journal surgery |

For interrupted confirmation, the recorded operatorHttpChecked must be
true. Resume the exact already-persisted decision after checking identity
and HTTP evidence; if there is a new issue, investigate the private state
and, after finalizing the persisted decision, use a fresh activation of the
previous known-good release if appropriate. Never invent HTTP approval.

Provisional revert or resume revert (choose target type from the journal):

```bash
( set -eu
  OPERATION_ID='REPLACE_OPERATION_ID'
  KIND='REPLACE_TARGET_KIND'
  [[ "$OPERATION_ID" =~ ^[1-9][0-9]*$ ]]
  [[ "$KIND" == real || "$KIND" == synthetic ]]
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_recover.py \
    "--$KIND" --revert --operation-id "$OPERATION_ID"
)
```

Resume an already-persisted confirmation only, after validating its
recorded HTTP attestation and actual state (same ID and target type):

```bash
( set -eu
  OPERATION_ID='REPLACE_OPERATION_ID'
  KIND='REPLACE_TARGET_KIND'
  [[ "$OPERATION_ID" =~ ^[1-9][0-9]*$ ]]
  [[ "$KIND" == real || "$KIND" == synthetic ]]
  /usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_recover.py \
    "--$KIND" --confirm --operation-id "$OPERATION_ID" --http-checked
)
```

After revert: expect TRANSACTION REVERTED; recheck mixed status, previous
identity, rollback HTTP plan and browser, old bundles and private headers.
Do not treat reverting as proof of rollback HTTP success.

To return to a previous release after confirmation, select its exact
retained identities and execute a **new** preflight, provisional activation,
HTTP validation and explicit confirmation. For a synthetic previous target
use --synthetic in place of --real and the exact fixture manifest/archive,
with a fixture-specific validation plan. No destructive retention is needed.

## 11. Diagnostics and maintenance

| Symptom | First action |
|---|---|
| Artifact expired, digest mismatch, signatures fail | Stop, keep evidence, explicitly select a new candidate if necessary |
| Rejected GitHub approval | No transfer; inspect run status and do not bypass gate |
| Probe/transfer failed or receipt uncertain | Inspect incoming state and root status; no blind retry |
| Pending or staging already present | Investigate lock/state/owner and known artifacts; no automatic deletion |
| Provenance record or prepared/release destination exists | Verify exact identity and existing state; use verification mode where available |
| Free space, inodes or lock failure | Stop; review capacity or other operation; do not force or delete protected content |
| Missing required files, bundle collision or hash mismatch | Reject readiness; preserve artifacts and diagnose |
| Plesk/TLS/header change | Revalidate vhost and HTTPS privately; do not bypass authentication or TLS |
| Public route available anonymously | Security incident; stop, restore private controls, revalidate before confirming |

Keep legacy-before-a08c, synthetic-a08c-verified, bootstrap, quarantine,
provenance, state and history intact. A plan hash is not an approval to
delete. ZFS and provider backups do not justify skipping integrity checks.
Provider backup restoration and incident-specific recovery require separate
review; this document does not assert a tested disaster restore.

## 12. Credential lifecycle

- Manual and runner ED25519 keys are distinct. Keep manual key outside repo
  with restricted local ACL, runner key only in approved secret and protected
  local handling. Never copy a private key to the server or commit it.
- Protected environment preview-transfer: main only, explicit reviewer,
  no unattended transfer, sole operator may self-approve. This is not
  independent two-person authorization. Environment secret
  VOID_PREVIEW_SSH_PRIVATE_KEY and pinned public host identity variable
  VOID_PREVIEW_SSH_KNOWN_HOSTS; never log their contents.
- Before a planned key rotation, review authorized_keys and retain a
  root-private backup outside the web root, preserve manual access and
  administrative session, prepare new dedicated key and verify its
  fingerprint and restrictions. Test the replacement (probe and complete
  SSH regression) before retiring the old valid key. For suspected
  compromise, revoke the compromised authorization promptly rather than
  retaining it for a planned rotation; keep independent admin access.
- Do not silently accept a changed SSH host key. Verify it via trusted
  administrative access and update pinned host identities in both clients
  only after confirming the change.
- Fine-grained verifier credential: root-private 0600, restricted to Void
  and required read permissions; review expiry and rotate deliberately,
  verify server provenance with an explicit candidate, never display the
  token or store it in Git or logs. Credential changes are separate
  authorized maintenance operations; no automatic rotation is implemented.
- SSH checks from Windows repository root, using verified local key and
  known_hosts: `powershell.exe -NoProfile -File scripts/check-preview-ssh.ps1`
  (optional -Key and -KnownHosts for separately provisioned credentials).
  Expected 8/8. After an SSH configuration change, keep administrative
  access open, run sshd -t and compare effective configs before a reviewed
  reload; do not change unrelated global settings.

## 13. Operation evidence and closeout

Record operator/date, explicit candidate identities, CI and transfer run
links, receipt, provenance/preparation/materialization checks, preflight,
previous release, actual operation ID and final phase, HTTP results,
browser outcome, rollback (when exercised), and current private state.
Do not publish secrets, token hashes, credential contents, signed URLs or
unredacted sensitive logs. Note whether evidence is observed directly or
operator-confirmed. If exact counts/IDs are missing, record them as not
captured instead of estimating.

Current checkpoint (historical examples, not defaults):
- First real active candidate at D.5 close: cdf0ccc86436e5f42426c15cf9546f7f4da2e7a5,
  run 50558050524/1, artifact 17338056701,
  manifest 16a06938f382bac585dabe441a4a693770d808798d1f346ca21a37b0235d6fa9.
- Approved runner candidate: 09dea7c4d20f06f7f2e98af0519574bee3511c72,
  run 50654923398/1, artifact 17377856773,
  manifest e9453b6e4c3ecc6de0766c1d2b986bb470e553120ef53cf195d7760b4320a26e.
  Quarantined and provenance recorded, not intentionally prepared or
  activated. Query actual state before any operation.
- CI 41 verified 380 deployment unit tests in 19 suites; CI 42 passed
  after the D.5 documentation checkpoint. D.6.1 and D.6.2 operator
  confirmed integrity/security checks; exact unreported operation IDs and
  retained/eligible counts are not independently captured.

A0.8.E and A0.9 remain separate. This runbook is not publication
authorization or a legal acceptance baseline.
