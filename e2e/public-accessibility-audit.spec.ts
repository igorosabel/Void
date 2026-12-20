import type {
  LegalDocumentKind,
  LegalManifest,
} from '@app/features/public/legal/legal-document.models';
import { parseLegalManifest } from '@app/features/public/legal/legal-document.validation';
import { expect, test, type APIResponse, type Page } from '@playwright/test';
import auditAccessibility from './helpers/audit-accessibility';

interface AuditViewport {
  readonly name: string;
  readonly width: number;
  readonly height: number;
}

interface AuditRoute {
  readonly name: string;
  readonly path: string;
  readonly legalKind?: LegalDocumentKind;
}

const viewports: readonly AuditViewport[] = [
  {
    name: 'desktop',
    width: 1280,
    height: 720,
  },
  {
    name: 'mobile',
    width: 320,
    height: 568,
  },
];

const routes: readonly AuditRoute[] = [
  {
    name: 'home',
    path: '/',
  },
  {
    name: 'terms',
    path: '/terms',
    legalKind: 'terms',
  },
  {
    name: 'privacy',
    path: '/privacy',
    legalKind: 'privacy',
  },
  {
    name: 'not-found',
    path: '/unknown-route',
  },
];

/**
 * Wait for the legal page to display its expected editorial state.
 *
 * @param page Browser page containing the legal document.
 * @param kind Legal document kind.
 * @returns A promise that resolves when the legal page is ready.
 */
async function expectLegalPageReady(page: Page, kind: LegalDocumentKind): Promise<void> {
  const response: APIResponse = await page.request.get('/legal/manifest.json');

  expect(response.status()).toBe(200);

  const source: unknown = await response.json();
  const manifest: LegalManifest = parseLegalManifest(source);

  const version: string | null = manifest.documents[kind].currentVersion;

  if (version === null) {
    await expect(page.getByRole('status')).toHaveText(
      'El contenido de esta página está pendiente de preparación y revisión.',
    );

    await expect(page.locator('.legal-document')).toHaveCount(0);

    return;
  }

  await expect(page.locator('.legal-document')).toBeVisible();

  await expect(page.locator('.legal-metadata dd').first()).toHaveText(version);

  await expect(page.getByRole('status')).toHaveCount(0);
}

test.describe('Void Universe accessibility audit', (): void => {
  for (const viewport of viewports) {
    for (const route of routes) {
      test(`should audit ${route.name} on ${viewport.name}`, async ({
        page,
      }: {
        page: Page;
      }): Promise<void> => {
        await page.setViewportSize({
          width: viewport.width,
          height: viewport.height,
        });

        await page.goto(route.path);

        await expect(page.getByRole('heading', { level: 1 })).toBeVisible();

        if (route.legalKind !== undefined) {
          await expectLegalPageReady(page, route.legalKind);
        }

        await page.evaluate(async (): Promise<void> => {
          await document.fonts.ready;
        });

        await auditAccessibility(page, `${route.name}-${viewport.name}`);
      });
    }
  }
});
