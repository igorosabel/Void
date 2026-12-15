import { expect, test, type Page, type Response } from '@playwright/test';

test.describe('Void Universe preview', (): void => {
  test('should load the public application', async ({ page }: { page: Page }): Promise<void> => {
    const response: Response | null = await page.goto('/');

    expect(response?.ok()).toBe(true);

    await expect(page).toHaveTitle('Void Universe');

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'El universo está por descubrir.',
      }),
    ).toBeVisible();

    await expect(page.locator('html')).toHaveAttribute('lang', 'es');
  });

  test('should not register a service worker', async ({ page }: { page: Page }): Promise<void> => {
    await page.goto('/');

    const registrations: number = await page.evaluate(async (): Promise<number> => {
      if (!('serviceWorker' in navigator)) {
        return 0;
      }

      const workers: readonly ServiceWorkerRegistration[] =
        await navigator.serviceWorker.getRegistrations();

      return workers.length;
    });

    expect(registrations).toBe(0);
  });
});
