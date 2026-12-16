import { expect, test, type Page } from '@playwright/test';
import auditAccessibility from './helpers/audit-accessibility';

interface AuditViewport {
  readonly name: string;
  readonly width: number;
  readonly height: number;
}

interface AuditRoute {
  readonly name: string;
  readonly path: string;
  readonly legal: boolean;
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
    legal: false,
  },
  {
    name: 'terms',
    path: '/terms',
    legal: true,
  },
  {
    name: 'privacy',
    path: '/privacy',
    legal: true,
  },
  {
    name: 'not-found',
    path: '/unknown-route',
    legal: false,
  },
];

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

        if (route.legal) {
          await expect(
            page.locator('.legal-document, .legal-notice[role="status"]').first(),
          ).toBeVisible();

          await expect(page.getByRole('status')).not.toHaveText('Cargando documento...');
        }

        await page.evaluate(async (): Promise<void> => {
          await document.fonts.ready;
        });

        await auditAccessibility(page, `${route.name}-${viewport.name}`);
      });
    }
  }
});
