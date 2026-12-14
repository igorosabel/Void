# Void Universe

Void Universe is a persistent multiplayer science fiction
video game built for the web.

Explore a shared procedural universe, discover civilizations,
gather resources, trade, develop your fleet and face the dangers
of deep space.

## Project status

Void Universe is currently under development.

The functional and technical design phases have been completed.
The current implementation milestone is A0, the public landing
page.

The playable game is not publicly available yet.

Website: https://void.osumi.es

## Technology stack

- Angular 22
- Node.js 26.15.0
- npm 11.21.3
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

## Getting started

Install the Node.js version specified in `.nvmrc`.

```bash
nvm use
npm ci
npx playwright install chromium
```

Start the development server:

```bash
npm start
```

Open http://localhost:4200.

## Development commands

| Command                   | Description                             |
| ------------------------- | --------------------------------------- |
| `npm start`               | Start the development server.           |
| `npm run start:preview`   | Serve the public preview configuration. |
| `npm run build:preview`   | Build the public landing page.          |
| `npm run lint`            | Run ESLint.                             |
| `npm run typecheck`       | Check application and test types.       |
| `npm test`                | Run unit tests.                         |
| `npm run test:watch`      | Run unit tests in watch mode.           |
| `npm run test:e2e`        | Run end-to-end tests.                   |
| `npm run test:e2e:ui`     | Open the Playwright test interface.     |
| `npm run test:e2e:report` | Open the latest E2E report.             |
| `npm run validate`        | Run all baseline validation checks.     |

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
