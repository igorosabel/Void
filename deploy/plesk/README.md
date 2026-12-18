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
