import { expect, test, type Page } from '@playwright/test';

test.describe('Void Universe view transitions', (): void => {
  test('should honour motion preference changes during navigation', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.emulateMedia({
      reducedMotion: 'no-preference',
    });

    await page.addInitScript((): void => {
      if (typeof document.startViewTransition !== 'function') {
        return;
      }

      const start: Document['startViewTransition'] = document.startViewTransition.bind(document);

      Object.defineProperty(document, 'startViewTransition', {
        configurable: true,
        value: (...args: Parameters<Document['startViewTransition']>): ViewTransition => {
          const transition: ViewTransition = start(...args);

          document.documentElement.setAttribute('data-test-view-transition', 'started');

          const skip: () => void = transition.skipTransition.bind(transition);

          Object.defineProperty(transition, 'skipTransition', {
            configurable: true,
            value: (): void => {
              document.documentElement.setAttribute('data-test-view-transition', 'skipped');

              skip();
            },
          });

          return transition;
        },
      });
    });

    await page.goto('/');

    await expect(page.getByRole('heading', { level: 1 })).toBeVisible();

    await page.evaluate((): void => {
      document.documentElement.removeAttribute('data-test-view-transition');
    });

    await page.getByRole('link', { name: 'Términos y condiciones' }).click();

    await expect(page).toHaveURL('/terms');

    await expect(page.locator('html')).toHaveAttribute('data-test-view-transition', 'started');

    await expect(page.getByRole('main')).toBeFocused();

    await page.emulateMedia({
      reducedMotion: 'reduce',
    });

    await page.getByRole('link', { name: 'Política de privacidad' }).click();

    await expect(page).toHaveURL('/privacy');

    await expect(page.locator('html')).toHaveAttribute('data-test-view-transition', 'skipped');

    await expect(page.getByRole('main')).toBeFocused();

    await page.goBack();

    await expect(page).toHaveURL('/terms');
    await expect(page.getByRole('main')).toBeFocused();

    await page.goForward();

    await expect(page).toHaveURL('/privacy');
    await expect(page.getByRole('main')).toBeFocused();
  });

  test('should navigate without native view transition support', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.addInitScript((): void => {
      Object.defineProperty(document, 'startViewTransition', {
        configurable: true,
        value: undefined,
      });
    });

    await page.goto('/');

    await page.getByRole('link', { name: 'Términos y condiciones' }).click();

    await expect(page).toHaveURL('/terms');
    await expect(page.getByRole('main')).toBeFocused();

    await page.goBack();

    await expect(page).toHaveURL('/');
    await expect(page.getByRole('main')).toBeFocused();

    await page.goForward();

    await expect(page).toHaveURL('/terms');
    await expect(page.getByRole('main')).toBeFocused();
  });
});
