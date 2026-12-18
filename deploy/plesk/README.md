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
No deploy user/key, real artifact, active symlink, trusted release baseline,
automated activation or publication authorization yet. D.2 is next.
Plesk configuration regeneration and old-client chunk retention remain to
be tested; a synthetic pointer switch is not proof of real artifact rollout.

