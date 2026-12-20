import type {
  LegalCatalog,
  LegalDocumentKind,
  LegalManifest,
  LegalVersion,
} from '@app/features/public/legal/legal-document.models';
import { parseLegalManifest } from '@app/features/public/legal/legal-document.validation';
import {
  expect,
  test,
  type APIResponse,
  type BrowserContext,
  type Locator,
  type Page,
  type Request,
  type WebSocket,
} from '@playwright/test';

interface LegalRoute {
  readonly kind: LegalDocumentKind;
  readonly version?: string;
}

interface PublicRoute {
  readonly path: string;
  readonly heading: string;
  readonly legal?: LegalRoute;
}

interface BrowserStorage {
  readonly cookies: string;
  readonly localStorage: number;
  readonly sessionStorage: number;
  readonly indexedDB: number;
  readonly caches: number;
  readonly serviceWorkers: number;
}

const routes: readonly PublicRoute[] = [
  {
    path: '/',
    heading: 'El universo está por descubrir.',
  },
  {
    path: '/terms',
    heading: 'Términos y condiciones',
    legal: {
      kind: 'terms',
    },
  },
  {
    path: '/privacy',
    heading: 'Política de privacidad',
    legal: {
      kind: 'privacy',
    },
  },
  {
    path: '/terms?version=1.0',
    heading: 'Términos y condiciones',
    legal: {
      kind: 'terms',
      version: '1.0',
    },
  },
  {
    path: '/privacy?version=1.0',
    heading: 'Política de privacidad',
    legal: {
      kind: 'privacy',
      version: '1.0',
    },
  },
  {
    path: '/unknown-route',
    heading: 'Página no encontrada',
  },
];

/**
 * Verify that the legal page matches the actual published catalog.
 *
 * @param page Browser page containing the legal document.
 * @param route Requested legal document and optional edition.
 * @returns A promise that resolves when the expected state is visible.
 */
async function expectLegalState(page: Page, route: LegalRoute): Promise<void> {
  const response: APIResponse = await page.request.get('/legal/manifest.json');

  expect(response.status()).toBe(200);

  const source: unknown = await response.json();
  const manifest: LegalManifest = parseLegalManifest(source);
  const catalog: LegalCatalog = manifest.documents[route.kind];

  const version: string | null = route.version ?? catalog.currentVersion;

  if (version === null) {
    await expect(page.getByRole('status')).toHaveText(
      'El contenido de esta página está pendiente de preparación y revisión.',
    );

    await expect(page.locator('.legal-document')).toHaveCount(0);

    return;
  }

  const edition: LegalVersion | undefined = catalog.versions.find(
    (entry: LegalVersion): boolean => entry.version === version,
  );

  if (edition === undefined) {
    await expect(page.getByRole('status')).toHaveText('La versión solicitada no está disponible.');

    await expect(page.locator('.legal-document')).toHaveCount(0);

    return;
  }

  await expect(page.locator('.legal-document')).toBeVisible();

  await expect(page.locator('.legal-metadata dd').first()).toHaveText(version);
}

/**
 * Read the storage mechanisms available to the current page.
 *
 * @param page Browser page to inspect.
 * @returns Current browser storage usage.
 */
async function readBrowserStorage(page: Page): Promise<BrowserStorage> {
  return page.evaluate(async (): Promise<BrowserStorage> => {
    return {
      cookies: document.cookie,
      localStorage: window.localStorage.length,
      sessionStorage: window.sessionStorage.length,
      indexedDB: (await indexedDB.databases()).length,
      caches: (await window.caches.keys()).length,
      serviceWorkers: (await navigator.serviceWorker.getRegistrations()).length,
    };
  });
}

test.describe('Void Universe public privacy', (): void => {
  for (const route of routes) {
    test(`should not store visitor data or open unnecessary connections on ${route.path}`, async ({
      page,
    }: {
      page: Page;
    }): Promise<void> => {
      const context: BrowserContext = page.context();
      const requests: Request[] = [];
      const sockets: string[] = [];

      context.on('request', (request: Request): void => {
        requests.push(request);
      });

      page.on('websocket', (socket: WebSocket): void => {
        sockets.push(socket.url());
      });

      await page.goto(route.path);

      await expect(
        page.getByRole('heading', {
          level: 1,
          name: route.heading,
        }),
      ).toBeVisible();

      if (route.legal !== undefined) {
        await expectLegalState(page, route.legal);
      }

      if (route.path === '/') {
        const sections: Locator = page.locator('main section[id]');

        await expect(sections).toHaveCount(7);

        for (let index: number = 0; index < 7; index += 1) {
          await sections.nth(index).scrollIntoViewIfNeeded();
        }
      }

      const storage: BrowserStorage = await readBrowserStorage(page);

      expect(storage).toEqual({
        cookies: '',
        localStorage: 0,
        sessionStorage: 0,
        indexedDB: 0,
        caches: 0,
        serviceWorkers: 0,
      });

      expect(await context.cookies()).toEqual([]);
      expect(context.serviceWorkers()).toEqual([]);

      const origin: string = new URL(page.url()).origin;

      const externalRequests: string[] = requests
        .filter((request: Request): boolean => new URL(request.url()).origin !== origin)
        .map((request: Request): string => request.url());

      expect(externalRequests).toEqual([]);

      const backendRequests: string[] = requests
        .filter((request: Request): boolean => {
          const pathname: string = new URL(request.url()).pathname;

          return pathname === '/api' || pathname.startsWith('/api/');
        })
        .map((request: Request): string => request.url());

      expect(backendRequests).toEqual([]);

      const unexpectedMethods: string[] = requests
        .filter((request: Request): boolean => !['GET', 'HEAD'].includes(request.method()))
        .map((request: Request): string => `${request.method()} ${request.url()}`);

      expect(unexpectedMethods).toEqual([]);
      expect(sockets).toEqual([]);
    });
  }
});
