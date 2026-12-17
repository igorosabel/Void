import { expect, test, type Page, type Response } from '@playwright/test';

const privateRoutes: readonly string[] = [
  '/login',
  '/register',
  '/account',
  '/game',
  '/game/ships',
  '/admin',
];

test.describe('Void Universe public boundaries', (): void => {
  for (const route of privateRoutes) {
    test(`should not expose private functionality at ${route}`, async ({
      page,
    }: {
      page: Page;
    }): Promise<void> => {
      const response: Response | null = await page.goto(route);

      if (process.env['VOID_E2E_ARTIFACT'] === '1') {
        expect(response?.status()).toBe(404);
      }

      await expect(
        page.getByRole('heading', {
          level: 1,
          name: 'Página no encontrada',
        }),
      ).toBeVisible();

      await expect(page.getByRole('banner')).toBeVisible();
      await expect(page.getByRole('contentinfo')).toBeVisible();

      await expect(page.locator('form')).toHaveCount(0);

      await expect(page.locator('head meta[name="robots"]')).toHaveAttribute(
        'content',
        'noindex, follow',
      );

      await page
        .getByRole('link', {
          name: 'Volver al inicio',
          exact: true,
        })
        .click();

      await expect(page).toHaveURL('/');

      await expect(
        page.getByRole('heading', {
          level: 1,
          name: 'El universo está por descubrir.',
        }),
      ).toBeVisible();
    });
  }

  test('should only expose public internal navigation destinations', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'El universo está por descubrir.',
      }),
    ).toBeVisible();

    const unexpectedPaths: string[] = await page
      .locator('a[href]')
      .evaluateAll((anchors: HTMLAnchorElement[]): string[] => {
        const allowedPaths: readonly string[] = ['/', '/terms', '/privacy'];

        return anchors
          .map((anchor: HTMLAnchorElement): URL => new URL(anchor.href))
          .filter(
            (url: URL): boolean =>
              url.origin === window.location.origin && !allowedPaths.includes(url.pathname),
          )
          .map((url: URL): string => url.pathname);
      });

    expect(unexpectedPaths).toEqual([]);

    await expect(page.locator('form')).toHaveCount(0);
  });
});
