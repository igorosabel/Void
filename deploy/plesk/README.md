# Restricted Void Universe landing — Plesk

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
The dispatcher currently accepts exactly probe; no uploads or activation.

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
Windows. No GitHub runner connection test yet. D.3 bounded receipt and
validation is next; no public exposure or real artifact installed.

