import { expect, test, type Page, type Response } from '@playwright/test';

test.describe('Void Universe public navigation', (): void => {
  test('should load the local Spanish translations', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    const translationResponse: Promise<Response> = page.waitForResponse(
      (response: Response): boolean => new URL(response.url()).pathname === '/i18n/es/public.json',
    );

    await page.goto('/');

    const response: Response = await translationResponse;

    expect(response.ok()).toBe(true);

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'El universo está por descubrir.',
      }),
    ).toBeVisible();

    await expect(page.locator('html')).toHaveAttribute('lang', 'es');
  });

  test('should load the terms route directly', async ({ page }: { page: Page }): Promise<void> => {
    await page.goto('/terms');

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'Términos y condiciones',
      }),
    ).toBeVisible();
  });

  test('should load the privacy route directly', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/privacy');

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'Política de privacidad',
      }),
    ).toBeVisible();
  });

  test('should provide a way back from unknown routes', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/unknown-route');

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'Página no encontrada',
      }),
    ).toBeVisible();

    await page.getByRole('link', { name: 'Volver al inicio' }).click();

    await expect(page).toHaveURL('/');

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'El universo está por descubrir.',
      }),
    ).toBeVisible();
  });
});
