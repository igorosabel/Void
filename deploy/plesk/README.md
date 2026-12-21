# Void Universe landing — Plesk

## Current public landing · 2026-12-21

The operator confirmed the first public landing, operation 8, with the selected candidate and legal editions 1.0.
The authorized configuration is public-nginx.conf, normalized SHA-256 da76475de3d4437cc5e137aef416d1d7c4a93b44205ab8bf77620276a5490b98.
The private candidate and activation record remain unchanged.
Use check-preview-public-http.py with both original local candidates.
The private snapshot and authorization are stored by the operator under /var/lib/void-preview-deploy/logs/a0-publication-operation-8/.
Do not switch or roll back a private release while the public vhost is active. Restore preview-nginx.conf in Plesk and verify anonymous 401 first.
No-store remains active; public caching optimization and public-only bundle retention are future tasks. No automatic public activation.

## Historical restricted preview configuration

A0.8.C configuration snapshot, not an authorized release or a complete Plesk vhost.
Apply preview-nginx.conf only in the Additional nginx directives field for void.osumi.es.
Do not edit generated last_nginx.conf or change shared/global settings.

Plesk: website hosting, document root void.osumi.es/public, PHP disabled, HTTPS
redirect enabled, proxy mode / smart static processing / serve static directly
/ nginx cache disabled. Nginx serves all content without Apache. HSTS generated
by Plesk: 15768000 seconds, no includeSubDomains or preload for this vhost;
wildcard certificate renewal remains an operational prerequisite.
The auth file /etc/nginx/void-preview-auth/htpasswd is provisioned separately;
do not commit credentials or password hashes. Keep auth, noindex and no-store
in place until explicit publication authorization (A0.5.C and A0.8.E/A0.9).
ACME/PKI exceptions are managed by Plesk and are not changed here.

From Windows at repository root:
  python scripts/check-preview-server.py

This prompts for the preview password, checks the exact synthetic fixture over
validated TLS (no redirects), 68 authenticated GET/HEAD cases, 38 anonymous
GET/HEAD cases (including unknown navigation routes), and 5 compression
groups = 111 results. It is not a test of a deployed Angular artifact.

As the subscription user osumi on Debian, with the shell file transferred
outside public/, use:
  sh preview-fixtures.sh verify
  sh preview-fixtures.sh retire

The latter checks all 17 exact regular-file hashes and the closed directory
inventory before moving the fixture outside public to synthetic-a08c-verified.
It refuses unexpected files or an existing destination; no deletion. If
needed later, create regenerates the same fixture only in an empty public
directory. Do not execute it against an installed candidate or release.
Do not remove legacy-before-a08c as part of this procedure.

Future public caching (not active): revalidate HTML, legal manifest and
translation files; immutable one-year only for content-versioned bundles;
unversioned resources revalidate or use limited TTL. Keep errors no-store.
No public/shared caching or deployment authorization is introduced here.

## A0.8.D.1 — Deployment layout (validated 2026-12-19)

Document root remains a real empty `public/` (osumi:psaserv, 0750) until
a restricted candidate is explicitly installed. Nginx-only hosting and all
A0.8.C protections remain unchanged.

| Path | Owner:group | Mode |
|---|---|---|
| /var/www/vhosts/osumi.es/void.osumi.es/releases | root:psaserv | 0750 |
| /var/spool/void-preview-deploy | root:root | 0700 |
| /var/spool/void-preview-deploy/incoming | root:root | 0700 |
| /var/lib/void-preview-deploy | root:root | 0700 |
| /var/lib/void-preview-deploy/quarantine | root:root | 0700 |
| /var/lib/void-preview-deploy/state | root:root | 0700 |
| /var/lib/void-preview-deploy/logs | root:root | 0700 |

All these directories were confirmed on device 78 (ZFS). Future release
directories and browser trees use root:psaserv (directories 0750, web files
0640); private ZIP/manifest root:root 0600, outside browser. A root-owned
public symlink to a root-owned browser was validated under Plesk's existing
disable_symlinks if_not_owner rule using two temporary synthetic releases.
Atomic A→B→A: 32/32 GET checks; original public restored. Effective directory
permissions: 24/24 checks; nginx can read/traverse releases, not write;
nginx and osumi cannot access incoming or administrative state. osumi remains
trusted as owner of the enclosing subscription directory and can rename entries.
External anonymous HEAD / returned 401 with Basic Auth, no-store, noindex
and security headers after permanent directory creation.

Python 3.13.5, zip/unzip, sha256sum, flock, /usr/sbin/runuser and
/usr/sbin/sshd are available. For privileged commands use
`PATH=/usr/sbin:/usr/bin:/sbin:/bin` or absolute executable paths.
Keep legacy-before-a08c and synthetic-a08c-verified unchanged.
At the D.1 checkpoint there was no deploy user/key, real artifact, active
symlink, trusted release baseline, automated activation or authorization.
Plesk configuration regeneration and old-client chunk retention remain to
be tested; a synthetic pointer switch is not proof of real artifact rollout.

## A0.8.D.2 — Restricted SSH identity (validated 2026-12-19)

The D.1 spool permissions above were the initial state; D.2 supersedes them:

| Path | Owner:group | Mode |
|---|---|---|
| /var/spool/void-preview-deploy | root:void-deploy | 0710 |
| /var/spool/void-preview-deploy/incoming | void-deploy:void-deploy | 0700 |
| /var/lib/void-preview-ssh | root:root | 0755 |
| /var/lib/void-preview-ssh/authorized_keys | root:root | 0644 |
| /usr/local/lib/void-preview-deploy | root:root | 0755 |
| /usr/local/lib/void-preview-deploy/ssh-entrypoint | root:root | 0755 |
| /etc/ssh/sshd_config.d/90-void-preview-deploy.conf | root:root | 0644 |

Debian OpenSSH 10.0p2, ssh.service port 22, PAM enabled; scoped Match User
only. User void-deploy (UID 986/GID 983) has a locked password, /bin/sh for
ForceCommand, only its own group and no administrative privileges. No chroot.
30/30 directory access checks and 3/3 local dispatcher checks passed;
sshd -t and effective configuration comparisons passed for global/root/osumi
in the tested context, 14/14 restrictions, reload active. Global settings
are deliberately unchanged.

Reference files: 90-void-preview-deploy.conf and ssh-entrypoint in this
directory. Install only via root after review; use LF for shell files.
Before any SSH configuration change, save prior effective settings,
keep administrative session open, run sshd -t, compare sshd -T -C for root
and osumi, reload (not restart), then verify continued administrative access.
At the D.2 checkpoint the dispatcher accepted exactly probe; D.3 supersedes this (below).

Dedicated ED25519 public key installed as one authorized_keys line with
restrict,command="/usr/local/lib/void-preview-deploy/ssh-entrypoint".
Never commit actual keys, passwords, private key or known_hosts contents.
The unattended private key remains locally outside the repository, with
restricted Windows file ACLs, not yet in GitHub. Verify the server ED25519
fingerprint out of band from trusted administrative access and build the
local known_hosts from that key; never disable strict host checking.
If rotating a key, verify the replacement before changing authorization.

From Windows (PowerShell), using the existing local key and verified host file:
  powershell.exe -NoProfile -File scripts/check-preview-ssh.ps1

8/8 connection tests confirmed: probe 0, arbitrary command/other subscription
path/chaining/shell/SFTP 126 (SFTP stderr may be empty), remote forwarding and
no-public-key authentication 255. Host void.osumi.es port 22 reachable from
Windows. No GitHub runner connection test yet; no public exposure or real artifact installed.

## A0.8.D.3 — Bounded receipt and administrative quarantine (validated 2026-12-19)

Dispatcher now accepts exactly probe and upload-v1. No shell, SFTP,
activation or admin commands. Root installs reviewed modules under
/usr/local/lib/void-preview-deploy (root:root 0755, Python files 0644).
receive.lock in /var/spool/void-preview-deploy is root:void-deploy 0660.
Incoming remains void-deploy:void-deploy 0700; only one pending candidate.
Receiver uses 120 s deadline, nonblocking exclusive lock, 2 GiB free-space
reserve, 8 free inodes and exact EOF. Binary header VOIDPRV1 is 80 bytes;
manifest <= 2 MiB, ZIP <= 66 MiB; both SHA-256 checked. No ZIP extraction.
Stale staging, unexpected entries or missing ACK require operator review.
Never remove pending automatically.

Client: scripts/preview_sender.py (offline unless --send, pinned host,
private snapshot validated, exact receipt, 150 s client timeout).
Root-only scripts/preview_quarantine.py uses independently supplied hashes
and expected commit (or --synthetic), check-only unless --ingest. Shared
receiver lock, bounded no-follow copy and package validation. Private
root:root quarantine/<manifest SHA>/package (0700, files 0600), receipt.json
0600, raw original inaccessible behind private parent and untrusted.
Retain pending/verified evidence on ambiguous failures. Integrity receipt
does not attest CI provenance or authorize publication.

Tests confirmed by operator: transport 23, receiver 21, sender 16,
quarantine 19; positive synthetic upload, duplicate rejection, check and
ingest. Windows scripts/check-preview-receipt.py offline and --run:
13/13 malformed cases each, exact rejection reason/status, no ACK.
SSH regression 8/8; incoming/public/releases empty and quarantine package
and receipt unchanged before/after; anonymous HTTPS 401 with security headers.
No complete last-round logs or CI provenance claimed. No GitHub secrets.

Synthetic manifest SHA-256:
fca3c553ea7abc12c5b7d7865060d7d75d4374cda0fcba4870c8f0d3e680005d
Synthetic ZIP SHA-256:
1a18366133dfa64be011910d2f222948bbc3d6b880db415d044b7a5834ec8e77
Two files, 95 uncompressed bytes, zero commit, not a real release.
At D.3 close, private evidence and legacy were preserved and public was empty.
D.4 supersedes this state below. A0.5.C still blocks public access; keep
Basic Auth/noindex/no-store.

## A0.8.D.4 — Synthetic release management (validated 2026-12-20)

D.3's empty-public state is historical. The current public pointer serves
synthetic A privately, not the Angular application. Bootstrap preserves the
original empty public directory. A, B and the initial two-file transport
fixture remain prepared; the latter is not activation-ready.

Root-only reviewed tools under /usr/local/lib/void-preview-deploy:
preview_prepare.py (verified quarantine -> releases/synthetic-<manifest SHA>/browser),
preview_activate.py (read-only preflight), preview_recover.py (status, activate,
confirm, revert), preview_bundles.py (inventory) and preview_retention.py
(plan/apply). All require synthetic mode for these procedures. Root-owned web
directories 0750, files 0640; administrative records private. Shared receive.lock
serializes changes. Never execute package contents or grant SSH receiver admin access.

Example read-only status after reconnect (root):
```sh
TARGET=/usr/local/lib/void-preview-deploy
/usr/bin/python3 -IB "$TARGET/preview_recover.py" --synthetic --status
/usr/bin/python3 -IB "$TARGET/preview_bundles.py" --synthetic --check
/usr/bin/python3 -IB "$TARGET/preview_retention.py" --synthetic --plan
```

Activation requires independent manifest/archive identities and creates a
provisional transaction. Confirm only after independent authenticated and
anonymous HTTP checks and explicit operation ID/--http-checked. Revert only
an unconfirmed transaction; rollback of confirmed content uses a fresh activation.
If interrupted, inspect status and transaction phase before any action. Do not edit
journal or public link manually, delete pending evidence, or blindly retry.
State lives under /var/lib/void-preview-deploy/state; finalized operations are
archived before clearing the transaction. Initial bootstrap moves the original
directory; subsequent switches use atomic link replacement.

Nginx retains only root-level strictly versioned JS/CSS through an internal
fallback; retained-bundles is not exposed as a URL directory. Active plus two
previous distinct confirmed releases and seven-day window; rejected/never
confirmed releases and protected bundle references retained. Plan is read-only;
apply is gated on exact reviewed plan digest, not exercised on server.
Do not apply or clean up at this checkpoint.

Operator-confirmed results: 117 unit tests across seven suites; 750 HTTP
checks (120 + 126 + four rounds of 126) using Windows
scripts/check-preview-integration.py --active A|B [--retained B|A], password
prompted, no redirects and verified TLS; SSH regression 8/8; anonymous HTTP 401.
Windows PowerShell use curl.exe, not curl alias.
Operation history: 1 A confirmed, 2 B confirmed, 3 A reverted to B,
4 A confirmed. Current A/operation 4, no pending, seven retained bundles,
0 eligible releases/bundles; original public preserved. No server deletion.
Evidence is operator confirmation, not independently captured final logs.
No real Angular artifact, no CI provenance, no GitHub secrets or runner
deployment, no authorization. Keep Basic Auth/no-store/noindex and A0.5.C.
Next D.5 GitHub Actions integration at D.4 close; see the following checkpoint.

## A0.8.D.5 — First private Angular release (checkpoint D.5.4.9, 2026-12-20)

The selected historical candidate is now confirmed in private preview by the
operator. Do not select HEAD automatically.

- Repository igorosabel/Void, commit cdf0ccc86436e5f42426c15cf9546f7f4da2e7a5,
  .github/workflows/ci.yml, refs/heads/main, push, github-hosted runner.
- Run 50558050524, attempt 1, artifact 17338056701.
- Manifest SHA-256: 16a06938f382bac585dabe441a4a693770d808798d1f346ca21a37b0235d6fa9
- Archive SHA-256: ba7c57e2606f8c933d2900f319f0110615c0aa5807a9577ab980e81e538a7fb3
- Artifact SHA-256: 18afdd18204bee174864ed10bc8b3ca42563805a1e363fbb728032e149157fa1
- Release browser: /var/www/vhosts/osumi.es/void.osumi.es/releases/real-16a06938f382bac585dabe441a4a693770d808798d1f346ca21a37b0235d6fa9/browser

CI validates and attests manifest.json and preview.zip. Local verification,
restricted manual transfer, root quarantine, isolated void-verify evidence,
private prepared-real and inactive materialization precede activation.
Evidence is retained at /var/lib/void-preview-deploy/state/provenance.
At D.5.4.9 no deployment secrets or runner transfer had been configured. No automatic activation.

Root status (read-only):

```bash
/usr/bin/python3 -IB /usr/local/lib/void-preview-deploy/preview_recover.py --mixed --status
```

For a future selected real release, use preview_activate.py --real --check
with independent manifest/archive hashes; require missingRequiredFiles: [].
Use preview_recover.py --real --activate with the same hashes for a provisional
switch; inspect the actual operation ID and phase. Confirm only after independent
operator HTTP checks: --real --confirm --operation-id ID --http-checked.
Revert an unconfirmed switched operation with --real --revert --operation-id ID.
Never assume IDs, edit public/journal or blindly retry after lost SSH.
Returning to a previously confirmed release requires a fresh activation.
Do not perform destructive retention against the mixed history.

Windows verifier: python -B scripts/check-preview-real-http.py CANDIDATE
--phase baseline|real|rollback; --run explicitly performs HTTPS and prompts
for the existing preview password only after anonymous checks pass. The checker
is pinned to the historical candidate and A/B fixtures; adapt deliberately to
a future selection. test-preview-real-http.py is offline. Linux server suites
may require fcntl, and run in Ubuntu CI, not as root against the live service.

Operator confirms initial real provisional activation, HTTPS and browser,
rollback to A with real bundles retained, second real activation and private
confirmation, Gzip JS/CSS and storage/network checks. Active real, pending null,
publicationAuthorized false; exact final operation ID not independently captured.
Look up current state before work. CI 34 success; CI 35 success, 339 deployment unit tests across 17 suites verified in logs.
No detailed real HTTP totals or Lighthouse deployed metrics recorded.
Keep Basic Auth, noindex/no-store and A0.5.C. No backend, DB, WebSocket or SW.
## A0.8.D.5.5 — Approved runner transfer (completed 2026-12-20)

Manual dispatch of .github/workflows/preview-transfer.yml; select exact CI
commit/run/attempt/artifact and independent manifest/archive/artifact SHA-256.
Verify is the default and does not access SSH or the protected environment.
Probe and transfer require approval in preview-transfer (main only, sole
operator self-approval permitted; not independent two-person review). Use
attempt 1; create a new dispatch rather than rerunning SSH steps. Each job
revalidates the candidate/frame; probe does not upload, transfer sends one
upload-v1. No automatic retries or privileged operations. SSH acknowledgement
means receipt only, not validation, activation or publication.

Dedicated ED25519 key for void-deploy, separate from the retained manual key;
same forced command restrictions. Secret VOID_PREVIEW_SSH_PRIVATE_KEY and
variable VOID_PREVIEW_SSH_KNOWN_HOSTS (pinned host identity). Never log or
commit secret values. Operator confirms 8/8 SSH regression checks per key and
backup of previous authorized_keys. The runner checks key fingerprint and
host key; ephemeral credentials are cleaned up.

CI 41: https://github.com/igorosabel/Void/actions/runs/50654923398
(380 deployment tests in 19 suites). Workflow evidence: verify 50655554471
(success, protected job skipped); rejected approval 50655722036; approved
probe 50655932781 (no upload); approved transfer 50656661917 (received).

Runner candidate (not active):
- Commit 09dea7c4d20f06f7f2e98af0519574bee3511c72, CI run 50654923398,
  attempt 1, artifact 17377856773, main push, github-hosted.
- Manifest SHA-256: e9453b6e4c3ecc6de0766c1d2b986bb470e553120ef53cf195d7760b4320a26e
- Archive SHA-256: ba7c57e2606f8c933d2900f319f0110615c0aa5807a9577ab980e81e538a7fb3
- Artifact SHA-256: 8e8fd6d10de49ae65eceffaaf14888abe224709d9b286e2d39e64d1df166eeea
- 71 files, 6155689 content bytes; outer ZIP 5898639 bytes.

Root imports and verifies receipt and provenance separately, recording
isolated verification in /var/lib/void-preview-deploy/state/provenance.
The operator confirms the new candidate is in root-private quarantine,
recorded provenance bound to receipt hash, incoming empty, no preparation
or materialization, and publicationAuthorized false. Do not edit the receipt
to claim provenance. Same archive as active candidate does not mean same
manifest or release identity. The active historical release above remains
confirmed; no pending operation and anonymous HTTPS 401, per operator.
No detailed server logs independently captured for this checkpoint.

## A0.8.D.6 — Regression, runbook and closure (2026-12-20)

Deployment infrastructure D.1–6 complete for private preview. See the
[private preview operations runbook](preview-operations.md), commit
7a73ff15f34f16606d31c7059334b3ea8ac1f830.

CI 42 (https://github.com/igorosabel/Void/actions/runs/50658446147) passed:
380 deployment tests in 19 suites, 18 legal, 14 publication gate, 16 package,
18 Vitest; development E2E 107 passed/3 CSP skipped, compiled E2E 110 passed
(including all three CSP tests), npm audit zero vulnerabilities.

Operator confirms 15 installed file digests, mixed status and non-destructive
retention plan, 43 access/metadata checks, 14 SSH restrictions, dedicated
locked identities, two restricted keys, preserved backup, protected environment,
and verifier credential settings. Corrected check of
prepared-real/real-<manifest SHA> confirms the runner candidate remains
unprepared. Active historical real release unchanged; pending null, anonymous
401. Exact real operation IDs, eligible counts and detailed server logs were
not independently captured. Do not invent them.

The HTTP checker remains pinned to the historical candidate: adapt and test
for a future release before activation. Real-to-real switching is covered
by unit tests, not claimed as exercised on this server. No destructive
retention, disaster restore, actual credential rotation or regeneration of
Plesk performed for D.6. The subscription owner remains trusted and sole
operator self-approval is not two-person review.

## A0.8.E — Private environment validation (2026-12-20)

E.1–5 technically complete; public authorization remains blocked by A0.5.C.
Operator output: operation ID 6 confirmed, pending null, historical release
unchanged; nginx -t successful, active, HTTP 301 redirect and HTTPS 401
with Basic challenge, noindex/nofollow/noarchive, no-store, CSP and HSTS.
452/452 real HTTP checks before Plesk regeneration (0 failures).

The comparison found only a reorder of autoindex, error_page and traversal
block relative to gzip. Repository configuration aligned without changing
the server: commit 755f3ed36c0cd3ce6841bcd3e0f5f1ef2e1a99d9,
CI 45 (https://github.com/igorosabel/Void/actions/runs/50678194784) success.
Normalized SHA-256 (trim each line, ignore blank/comment lines):
205dfe0ecdcb1dd980402129909b03a09131718eef5e7769cb004b677e6bebb1.

Operator confirms root-private before/after snapshot
/var/lib/void-preview-deploy/logs/a08e2-plesk-reconfigure and domain-scoped
httpdmng --reconfigure-domain void.osumi.es, nginx syntax/active,
custom directives and journal preserved, HTTP regression repeated
successfully (452 planned checks). Generated post-config hashes not supplied;
do not claim byte-identical generated config or zero shared-service impact.
Do not use --reconfigure-all or edit generated config directly.

Certificate/hostname/chain, TLS 1.2/1.3 success and TLS 1.0/1.1 rejection,
renewal configuration and DNS review confirmed by operator. Exact new
certificate dates/fingerprint and authoritative NS not reported. The
previous certificate validity was 2026-11-30 to 2027-02-28; verify actual
renewal and DNS mechanism at the next renewal. No forced reissue of shared
wildcard or effective renewal observed.

Legal history check passed; --require-published correctly rejected
(terms: no current published edition). Operator confirms original candidate
hashes, no editions in terms/privacy, publicationAuthorized false and
6/6 anonymous HEAD checks (root, terms, privacy, robots.txt, sitemap.xml,
legal/manifest.json) returned 401. Keep Basic Auth, noindex/nofollow/noarchive,
no-store, CSP/HSTS. Robots in artifact are for future authorized publication.

Next A0.9: private acceptance, deployed Lighthouse and applicable validation.
A0.5.C, future positive publication gate, public cache/indexing and first
public release remain pending. A0.8 technically 5/5, fully 4/5; no public
authorization, backend, DB, WebSocket, SW, automated activation or destructive
retention.

