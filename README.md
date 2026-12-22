# Void Universe

Void Universe is a persistent multiplayer science fiction
video game built for the web.

Explore a shared procedural universe, discover civilizations,
gather resources, trade, develop your fleet and face the dangers
of deep space.

## Project status

Void Universe is currently under development.

The functional and technical design phases have been completed.
Milestone A0 (the public informational landing) is complete in its
operational scope as of 21 December 2026. Void 0.1.0 is live at
https://void.osumi.es. The playable game is not available yet.

Milestone A1 (the first playable vertical) is in development: 1/12 tasks.
A1.1, the initial ApiVoid backend foundation, is complete.
A1.2, migrations, ORM validation and initial persistence, is in
progress (3/8 completed).

Development is temporarily paused at A1.2.D.2.1 pending the
publication and validated integration of Osumi Framework 10.

See the [current pause checkpoint](docs/implementation/a1-2-ofw10-pause.md).
See the [A1 record](docs/implementation/milestones/a1.md),
[A0 record](docs/implementation/milestones/a0.md) and
[publication decision](docs/implementation/publication-decision-a0.md).
The backend remains closed to public access; the landing is independent.

Historical development checkpoints below describe their original state;
the current public landing status above supersedes them.

Website: https://void.osumi.es

## Technology stack

- Angular 22
- Node.js 26.15.0
- npm 12.2.3
- TypeScript 6
- SCSS
- Fontsource (local Inter and Orbitron fonts, OFL-1.1)
- RxJS
- ngx-translate
- ESLint
- Prettier
- Vitest
- Playwright

The application uses standalone Angular components and strict,
explicit TypeScript typing.

## Coding conventions

- Strict and explicit TypeScript typing.
- Files exporting a single element use `export default`.
- Files exporting multiple elements use named exports only.
- Internal application imports use the `@app/*` path alias.
- Code and identifiers are written in English.
- Code formatting follows the repository Prettier configuration.

See the [implementation records](docs/implementation/README.md)
for additional development conventions.

## File and directory names

Use Windows- and Linux-compatible paths. Avoid reserved device names such
as `NUL`, `CON`, `PRN`, `AUX`, `COM1` and `LPT1`, including names with
extensions, and case-only path collisions. Use `_nul` for Nul artwork
in both source and public directories. Do not disable Git NTFS protection.

## Getting started

Install the Node.js version specified in `.nvmrc`.

```bash
nvm use
npm ci
npx playwright install chromium
```

On Debian/Linux, Chromium also needs system libraries. A missing
`libnspr4.so` prevents browser startup before any assertions run. Review
system package changes first, especially on shared servers:

```bash
npx playwright install-deps chromium --dry-run
```

If the proposed changes are appropriate and authorized for the host:

```bash
npx playwright install-deps chromium
```

Playwright runs headless; a desktop session is not required.

Start the development server:

```bash
npm start
```

Open http://localhost:4200.

## Development commands

| Command                              | Description                             |
| ------------------------------------ | --------------------------------------- |
| `npm start`                          | Start the development server.           |
| `npm run start:preview`              | Serve the public preview configuration. |
| `npm run build:preview`              | Build the public landing page.          |
| `npm run lint`                       | Run ESLint.                             |
| `npm run typecheck`                  | Check application and test types.       |
| `npm test`                           | Run unit tests.                         |
| `npm run test:watch`                 | Run unit tests in watch mode.           |
| `npm run test:e2e`                   | Run end-to-end tests.                   |
| `npm run test:e2e:ui`                | Open the Playwright test interface.     |
| `npm run test:e2e:report`            | Open the latest E2E report.             |
| `npm run validate`                   | Run all baseline validation checks.     |
| `python scripts/validate-preview.py` | Validate the compiled public preview.   |

## Public preview

The public preview is an independent static build of the
application.

```bash
npm run build:preview
```

The browser build is generated in:

```text
dist/void-preview/browser/
```

The public preview does not require the game backend, a database,
WebSocket connections or a service worker.

## Landing assets

The approved original graphics remain in `docs/`. Optimized derivatives are
versioned in `public/assets/landing/`, with the multi-resolution favicon in
`public/favicon.ico`. The generator and its SHA-256 manifest are in `scripts/`.
Python and Pillow are development-only tools; they are not required to run
or deploy the Angular application.

Linux / Debian (Python 3.10+):

```bash
python3 -m venv .venv-assets
.venv-assets/bin/python -m pip install -r scripts/requirements-assets.txt
.venv-assets/bin/python scripts/generate-landing-assets.py
.venv-assets/bin/python scripts/generate-landing-assets.py --check
```

Windows / PowerShell:

```powershell
py -3 -m venv .venv-assets
.\.venv-assets\Scripts\python.exe -m pip install -r scripts/requirements-assets.txt
.\.venv-assets\Scripts\python.exe scripts/generate-landing-assets.py
.\.venv-assets\Scripts\python.exe scripts/generate-landing-assets.py --check
```

The `--check` mode verifies the generated bytes and manifest without writing
files. Exact binary reproduction also depends on the codec versions recorded
in `scripts/landing-assets-manifest.json`. Do not replace original art with
its derivatives or commit the virtual environment.

The Nul derivatives use `public/assets/landing/civilizations/_nul/`.
Their file contents did not change when the Windows-incompatible path was
corrected. Run `npm run validate` after changes.

## Public application structure and translations

The Angular root component hosts a router outlet. Public pages live in
`src/app/features/public/`, sharing a public layout. Home, the verified legal viewer
and the not-found page are loaded on demand.

Development routes:

| Path           | Page                                       |
| -------------- | ------------------------------------------ |
| `/`            | Landing with all seven integrated sections |
| `/terms`       | Terms and conditions viewer                |
| `/privacy`     | Privacy policy viewer                      |
| Unknown routes | Not-found page with a link back home       |

The legal viewer displays the initial Spanish terms and privacy editions
(version 1.0). Direct routes and real static-resource 404 behavior were
validated by the operator on the public landing. Legal review limitations
are recorded in the publication decision.

Public interface translations are in `public/i18n/es/public.json` and
loaded from the same origin using ngx-translate. Application initialization
waits for Spanish translations; Spanish is also the fallback language.
Keep user-facing template strings in translation files. Do not expose a
language selector until another complete translation is available.

The public layout shares a header, a main content region and a footer.
Navigation currently exposes Home, History (`/#history`), Pillars
(`/#pillars`), Civilizations (`/#civilizations`), Nul (`/#nul-threat`),
Technology (`/#ecosystem`), Development (`/#status`), the Void GitHub
repository and the legal document pages. The language is informational.

The public layout provides a keyboard-accessible skip link, focuses the
main region after page activation without overriding scroll restoration,
and adapts its footer below 768 px. The header uses two columns below
480 CSS px, four below 1024 px and flexible horizontal navigation
above that threshold (default root font size). The E2E suite includes the
eight design-catalog viewports for Home and Terms, landmark visibility,
44×44 CSS px header/footer link targets, horizontal overflow, keyboard
focus and navigation history. The A0.3 closure records 5 unit tests and
27 E2E tests passing on Windows by user confirmation. Full landing
accessibility, performance and static deployment checks remain pending.

A0.4.A adds the approved Hero and History sections under
`src/app/features/public/home/sections/`, with separate TS/HTML/SCSS,
Spanish copy, the official responsive logo and working History links.
The user confirmed all 6 unit and 31 E2E tests passed and reviewed the
result in the browser.

A0.4.B adds the four gameplay pillars with approved Spanish copy,
decorative SVG icons and responsive 4/2/1-column cards. The user
confirmed all 7 unit and 34 E2E tests passed and reviewed the result
in the browser.

A0.4.C adds the six playable civilizations with approved Spanish copy,
responsive 3/2/1-column cards, official WebP illustrations and emblems,
and lazy loading. The user confirmed 8 unit and 38 E2E tests passed,
including image selection at 1280×720 DPR 1, and reviewed the result
in the browser.

A0.4.D adds the separate, non-playable Nul threat section with approved
Spanish narrative, official WebP artwork under `_nul`, a responsive
60/40 desktop composition and single-column mobile layout. The user
confirmed 9 unit and 42 E2E tests passed, including Nul image selection
at 1280×720 DPR 1, and reviewed the result in the browser.

A0.4.E adds the technical ecosystem and development status sections,
with seven verified public GitHub repositories, static links, responsive
project cards and the approved closing copy. The user confirmed 11 unit
and 46 E2E tests passed and reviewed the result in the browser. All
seven landing sections are implemented.

A0.4.F completes landing integration, with visible responsive navigation,
URL-based active links, fragment focus, history restoration and seven
integration tests. Playwright disables live reload and HMR to avoid the
development server WebSocket without weakening the zero-socket assertion.
The user confirmed the final 11 unit and 53 E2E tests passed. A0.4 is
complete; A0.5 legal pages and contact are in development. The landing is
not yet ready for publication; static artifact, accessibility and performance
validation remain pending.

A0.5.A adds the [versioned legal editorial source](docs/legal/README.md),
explicit publication catalog, generated public manifest and Python 3.10+
generator with SHA-256 byte verification and local history protection.
Both candidate Spanish documents remain drafts; no legal editions are
exported. The user confirmed 18 Python, 11 unit and 53 E2E tests passed.
To verify the generator separately from npm validation:

```powershell
python scripts/generate-legal-documents.py --check
python scripts/test-legal-documents.py
```

On Linux use `python3` instead of `python`. The additional publication gate
`--require-published` must reject the initial empty catalog; CI enforcement
and comparison against the last release remain pending.

A0.5.B adds a shared `LegalPage` and `LegalDocumentService` for `/terms`
and `/privacy`, including `?version=...` selection, exact manifest paths,
byte length and SHA-256 verification through Web Crypto, and safe rendering
of validated text blocks. HTTPS or a trusted local development origin is
required for cryptographic verification. The UI distinguishes loading,
unpublished, unavailable version, error and available document; synthetic
fixtures are intercepted by tests and never exported. The user confirmed
18 unit and 62 E2E tests passed after a redundant type assertion was removed.
The 18 Python tests are unchanged. Real contact, legal review and authorized
current editions are still required.

A0.5.C prepares Spanish landing-only legal drafts (terms: 10 sections;
privacy: 14 sections). Both remain draft with null dates; the catalog and
public manifest still have no editions. Contact, controller identification,
actual hosting/mail data processing, retention, rights and legal review
remain publication blockers. No Angular changes or additional test runs
were confirmed in this editorial step.

A0.5.D completes the legal viewer with edition navigation, the explicit
current pointer first and other editions ordered by publication date,
keyboard focus on version changes, and independent verification of each
edition. Six additional E2E tests cover both histories, absent current
edition, altered historical bytes, cancellation and malformed identifiers.
The user confirms all tests passed (18 unit, 68 E2E, 18 Python expected).
Technical A0.5 work is complete; legal completion of C remains mandatory
before publication. No authorized edition exists yet.

A0.6.A introduces a route-specific PublicSeoStrategy for titles,
descriptions, canonical URLs and robots directives, plus initial HTML
metadata for the landing. Five additional Playwright tests cover initial
HTML without JavaScript and navigation metadata. The user confirmed the
SEO tests passed (18 unit and 73 E2E expected; 18 Python previously
validated). Legal and unknown routes use noindex after Angular runs;
server-side indexability remains pending. A0.6.B adds the official
social JPEG and Open Graph/Twitter Cards to the initial HTML, with route-
specific updates after Angular navigation. The shared static entry point
provides a generic landing preview to crawlers that do not execute JS.

The social image uses the six playable civilization illustrations and the
official logo, without modifying original artwork. It is 1200×630 pixels,
436,619 bytes (426.39 KiB), JPEG quality 90, below the 500 KiB limit.
The derivative lives at `public/assets/social/void-universe-1200x630.jpg`;
its source hashes and codec versions are in `scripts/social-image-manifest.json`.
Generate and verify using the current Pillow 13.0.0 pin:

```powershell
python -m pip install -r scripts/requirements-assets.txt
python scripts/generate-social-image.py
python scripts/generate-social-image.py --check
```

Use `python3` on Debian. The initial local attempt with Pillow 13.0.0
was rejected by the version check; reinstalling the pinned version
resolved it. A0.7.A subsequently adopted Pillow 13.0.0 after an isolated
comparison and visual approval. Both manifests now reflect the new baseline. The user confirmed
all tests passed (18 unit and 77 E2E expected; 18 legal Python tests
previously validated). Social crawlers and deployed HTTP metadata have
not yet been verified.

A0.6.C adds `public/robots.txt` with an unrestricted public crawl policy
and a sitemap reference, plus `public/sitemap.xml` listing only
https://void.osumi.es/. Legal routes remain accessible but excluded from
the sitemap and marked noindex after Angular navigation. The public
policy is intended only for the authorized public release. Private or
unpublished environments require real access restrictions and separate
indexing controls. Server-side noindex, HTTP 404 behavior, MIME and
social preview checks remain pending at deployment. Three new E2E tests
cover robots, sitemap XML and legal navigation/indexing directives.
The user confirmed the suite passed (18 unit and 80 E2E expected;
18 legal Python tests previously validated).

A0.6.D completes SEO integration on the compiled preview. The standard
library Python validator checks the initial HTML against translations,
all 16 social tags, robots, sitemap and the social JPEG size/signature
and SHA-256 against its manifest. It also checks the relevant copied
public files byte for byte. Run from the repository root:

```powershell
npm run build:preview
python scripts/validate-preview-seo.py
$env:VOID_E2E_ARTIFACT = "1"
try {
    npx playwright test e2e/public-seo.spec.ts e2e/public-social.spec.ts e2e/public-indexing.spec.ts
} finally {
    Remove-Item Env:VOID_E2E_ARTIFACT
}
```

On Debian/Linux use `python3` and prefix the Playwright command with
`VOID_E2E_ARTIFACT=1`. The loopback server serves the checked existing
artifact without rebuilding; it returns noindex/nofollow and no-store
for testing only, not production. The default Playwright configuration
and `npm run validate` remain unchanged. The user confirmed the requested
validation passed (18 unit and 80 E2E expected, plus 12 repeat executions
of existing SEO E2E against the artifact; 18 legal Python tests previously
validated). No new tests or dependencies. A0.6 is complete locally; HTTP
production behavior, actual indexing and social previews remain pending.
A0.7 quality checks are next. Public deployment remains blocked by A0.5.C.

The subsequent dependency update specifies npm 12.2.3 with Node 26.15.0,
Angular 22.3.3 and TypeScript 6.0.3 (compiler-cli requires >=6.0 <6.1).
typescript-eslint is now 8.76.0. Do not force TypeScript 7. The user
reported updating dependencies to address vulnerabilities. A0.7.A verified
clean npm ci (402 audited packages), npm audit (0 vulnerabilities), lint,
typecheck, 18 unit tests, preview build and 80 E2E from the supplied logs.
Pillow 13.0.0 adopted: 40/42 derivatives identical; favicon and social JPEG
updated along with their manifests. Originals unchanged. Exact binary
reproduction depends on recorded codec versions. No npm dependency changes.
A0.7.B adds reduced-motion handling for native Router View Transitions
and a global CSS fallback, plus keyboard traversal, axe accessibility audits
and conservative gradient contrast checks. @axe-core/playwright 4.14.1 is
pinned as a dev-only dependency. The reported 14 axe scans detected zero
violations; two home scans required manual gradient contrast review, covered
by two supplemental E2E tests. The user confirmed the final validation passed
(18 unit, 94 E2E expected; 18 legal Python tests previously validated).
No independent final logs or separate manual 200% zoom confirmation;
these checks are not a full WCAG conformance claim.

A0.7.C optimizes the preview's initial rendering: local font preloads,
responsive hero image preload scoped to the landing, and 14 extra WebP
variants (720 px illustrations, 128 px emblems; original quality preserved).
The 17 originals and 41 earlier derivatives retain their manifest hashes.
Use `npm run build:preview` to produce the landing index.html and shared
app-shell.html; direct legal routes use the latter on the local artifact
server. Plesk routing remains pending. Generic ng build/ng serve do not
prepare both documents.

Run the optional local performance audit after building, with port 4300 free:

```bash
npm run build:preview
python scripts/audit-preview-performance.py
```

Lighthouse 13.8.0 is a pinned development-only tool. The script runs three
simulated mobile and desktop audits each, writes JSON and medians under
tmp/lighthouse and stops the server. Targets are advisory, not a CI score
gate. C04 scored 100 in all six runs; automated medians 96 mobile/100
desktop (LCP 1,679/402 ms, TBT 187/0 ms, CLS 0, same transfer weights).
These are laboratory results on Windows, not production metrics or INP
measurements.

A0.7.D adds complete local preview validation. Run from the repository root:

```bash
python scripts/validate-preview.py
```

The command builds, checks the closed file inventory and resource hashes,
validates bundle statistics and authorized inputs/packages, verifies SEO,
GET/HEAD and local HTTP responses, and runs all Chromium E2E tests against
the compiled artifact. Python 3.10+, Node/npm and Chromium are required;
keep port 4300 free. On Linux use python3 if python is unavailable.
The build generates browser-stats.json and third-party licenses outside
browser/; publish only browser/, never the whole dist/void-preview tree.
The 13 new E2E cover public storage, connections and private-route
boundaries. The user supplied a 107/107 E2E log (1.5 min) and confirmed
the final integrated validation passed. Expected suite: 18 Vitest,
107 E2E, 18 previously validated legal Python tests. The command does not
replace npm run validate, the legal Python suite or optional Lighthouse.
A0.7.E completes local regression and quality closure (17/12/2026).
The user confirms all tests and manual browser checks passed. Local
Lighthouse mobile/desktop: performance 100/100, LCP 1433.007/530.017 ms,
TBT 34.5/0 ms, CLS 0/0; all four targets passed in each profile.
No separate audit, legal gate or zoom checklist output was supplied.
A0.8.A completes CI in `.github/workflows/ci.yml`. Pushes and pull
requests to main and manual runs trigger two independent required-for-CI
jobs: Windows asset regeneration and Ubuntu 24.04 full validation.
[Run 2](https://github.com/igorosabel/Void/actions/runs/50163739805)
passed both jobs: 18 Vitest, 18 legal Python and 107 E2E in each mode,
250 executions of 143 distinct tests; npm audit reported zero vulnerabilities.
Node from .nvmrc, npm 12.2.3, Python 3.13.x and Pillow 13.0.0 (Windows).
Playwright reports are retained separately for 14 days. The initial Linux
asset regeneration failed only on ICO and manifest due to zlib differences;
Windows matches the committed bytes; Linux still checks artifact integrity.
CI uses SHA-pinned actions, read-only contents and no deployment secrets.
A0.8.B adds deterministic preview candidate packaging and SHA-256 manifest,
legal Git history verification and a separate publication prerequisite check.
[Run 6](https://github.com/igorosabel/Void/actions/runs/50174701787)
passed both jobs: 173 distinct tests, 280 executions, zero npm vulnerabilities.
The clean candidate contains 71 files and is retained for 30 days; it is not
an authorized release. A0.8.C completed restricted Plesk hosting configuration:
TLS, Basic Auth, real routing/404s, security headers, enforced CSP and selective
Gzip. Private no-store/noindex remain active. See `deploy/plesk/README.md` and
`python scripts/check-preview-server.py` (synthetic fixture only). [CI](https://github.com/igorosabel/Void/actions/runs/50406523754)
passed 107 development E2E (3 skipped) and 110 compiled-artifact E2E, including
three CSP-specific tests. A0.8.D.1 completed: isolated deployment directories,
32/32 synthetic activation/rollback checks and 24/24 permission checks.
A0.8.D.2 completed: dedicated restricted SSH identity, verified server host key,
30/30 access checks and 8/8 remote SSH checks.
A0.8.D.3 completed technically: bounded binary receipt over SSH, private
administrative quarantine, positive synthetic transfer and 13/13 negative
SSH reception tests; at D.3 close incoming/public/releases were empty.
A0.8.D.4 completed technically: safe synthetic release preparation, provisional
activation, recovery, rollback and retained bundles; 117 unit tests and 750 HTTP
checks confirmed by operator. At D.4 close, synthetic A was active (operation 4),
no pending transaction, seven retained bundles; private access maintained.

A0.8.D.5.4.9 checkpoint (2026-12-20): CI provenance verified, real Angular
candidate explicitly selected, manually transferred, prepared and materialized.
Operator confirms provisional activation, HTTPS/browser checks, rollback to A,
reactivation and explicit private confirmation. Active real candidate commit
`cdf0ccc86436e5f42426c15cf9546f7f4da2e7a5`, not latest main. CI 34 passed;
20 new offline HTTP tests added in `3cdf3eb46332c1fe563e68d448626e612cec976f`,
CI 35 success, 339 deployment unit tests across 17 suites verified in logs. See docs/implementation/milestones/a0.md and
deploy/plesk/README.md. At that checkpoint, no deployment secrets or runner
transfer had been configured.

A0.8.D.5.5 checkpoint (2026-12-20): GitHub Actions manual approved runner
transfer validated; CI 41 passed (380 deployment tests across 19 suites).
Operator confirms the new candidate is quarantined with recorded provenance,
not prepared or activated. Previous real release remains confirmed in private
preview. At that checkpoint D.1–5 were complete (5/6).

A0.8.D.6 checkpoint (2026-12-20): deployment infrastructure complete
for private preview; D.1–6 (6/6), A0.8 (4/5), A0 (6/9). CI 42 passed,
380 deployment tests in 19 suites confirmed in logs; operator confirms
integrity, permissions, SSH and private mixed state. See the
[private preview operations runbook](deploy/plesk/preview-operations.md).
At that checkpoint A0.8.E was next.

A0.8.E.5 checkpoint (2026-12-20): private environment validation complete.
Operator confirmed domain-scoped Plesk regeneration, 452 HTTP checks before
and after, certificate/TLS checks and legal gate rejection. Active private
operation ID 6, no pending transaction. A0.8 technically 5/5, fully 4/5;
A0 technically 8/9, fully 6/9. Next A0.9 private acceptance. A0.5.C still
blocks public authorization. Keep Basic Auth, noindex/no-store and
publicationAuthorized=false. No automatic activation or destructive retention.

### Angular component files

All first-party Angular components must have separate TypeScript, HTML
and SCSS files with the same base name. Use `templateUrl` and `styleUrl`
(or `styleUrls` where appropriate), never inline `template` or `styles`.
Keep the SCSS file even when no component-specific styles are needed.
This convention also applies to VoidAdmin, Void UI and other first-party
Angular libraries. App and NotFound were adapted in A0.3.C. A0.5.B removed
LegalPlaceholder and its temporary exception.
See the [development conventions](docs/implementation/README.md#archivos-de-componentes-angular).

## Documentation

The functional and technical documentation is available in
the `docs` directory.

- [Documentation index](docs/README.md)
- [Game Design Document](docs/void-universe-gdd.md)
- [Technical Design Document](docs/technical-design.md)
- [Implementation roadmap](docs/implementation/roadmap.md)
- [Implementation records](docs/implementation/README.md)
- [Project continuity](docs/continuity.md)

The original graphical resources are preserved in the
documentation directory.

## Project ecosystem

- [Void](https://github.com/igorosabel/Void):
  Web application and main project documentation.
- [ApiVoid](https://github.com/igorosabel/ApiVoid):
  Game backend.
- [VoidAdmin](https://github.com/igorosabel/VoidAdmin):
  Game administration application.
- [Void UI](https://github.com/osumionline/void-ui):
  Reusable Angular UI component library.
- [Osumi Framework](https://github.com/osumionline/framework):
  PHP application framework.
- [Plugin WebSocket](https://github.com/osumionline/plugin-websocket):
  WebSocket server integration.
- [swagger-to-angular](https://www.npmjs.com/package/@osumi/swagger-to-angular):
  Angular client generator for OpenAPI contracts.

Additional libraries will be incorporated as their implementation
milestones require them.

## Development policy

The source code and design documentation are publicly accessible.

Access to the playable game will remain restricted until an
explicit public release decision is made.

No public release date has been announced.
