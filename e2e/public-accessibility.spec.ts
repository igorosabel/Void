import { expect, test, type Locator, type Page } from '@playwright/test';

test.describe('Void Universe public accessibility', (): void => {
  test('should skip the header navigation using the keyboard', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const skipLink: Locator = page.getByRole('link', {
      name: 'Saltar al contenido principal',
    });

    await expect(skipLink).toBeAttached();

    await page.keyboard.press('Tab');

    await expect(skipLink).toBeFocused();

    await page.keyboard.press('Enter');

    await expect(page.getByRole('main')).toBeFocused();
    await expect(page).toHaveURL('/');
  });

  test('should skip to content without leaving a legal page', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/terms');

    const skipLink: Locator = page.getByRole('link', {
      name: 'Saltar al contenido principal',
    });

    await expect(skipLink).toHaveAttribute('href', '/terms#main-content');

    await page.keyboard.press('Tab');
    await expect(skipLink).toBeFocused();

    await page.keyboard.press('Enter');

    await expect(page.getByRole('main')).toBeFocused();
    await expect(page).toHaveURL('/terms');
  });

  test('should focus the main content after page navigation', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const footer: Locator = page.getByRole('contentinfo');
    const main: Locator = page.getByRole('main');

    await footer
      .getByRole('link', {
        name: 'Términos y condiciones',
      })
      .click();

    await expect(page).toHaveURL('/terms');
    await expect(main).toBeFocused();

    await footer
      .getByRole('link', {
        name: 'Política de privacidad',
      })
      .click();

    await expect(page).toHaveURL('/privacy');
    await expect(main).toBeFocused();

    await page.goBack();

    await expect(page).toHaveURL('/terms');
    await expect(main).toBeFocused();

    await page.goForward();

    await expect(page).toHaveURL('/privacy');
    await expect(main).toBeFocused();
  });

  for (const width of [320, 1280]) {
    test(`should provide a visible keyboard focus in DOM order at ${width}px`, async ({
      page,
    }: {
      page: Page;
    }): Promise<void> => {
      await page.setViewportSize({
        width,
        height: 720,
      });

      await page.goto('/');

      await expect(page.getByRole('heading', { level: 1 })).toBeVisible();

      const links: Locator = page.locator('a[href]');
      const count: number = await links.count();

      expect(count).toBeGreaterThan(0);

      for (let index: number = 0; index < count; index++) {
        const link: Locator = links.nth(index);

        await page.keyboard.press('Tab');

        await expect(link).toBeFocused();
        await expect(link).toBeInViewport();
        await expect(link).toHaveCSS('outline-style', 'solid');
        await expect(link).toHaveCSS('outline-width', '2px');
      }

      for (let index: number = count - 2; index >= 0; index--) {
        await page.keyboard.press('Shift+Tab');

        await expect(links.nth(index)).toBeFocused();
        await expect(links.nth(index)).toBeInViewport();
      }
    });
  }
});
