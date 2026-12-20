import { expect, test, type Locator, type Page } from '@playwright/test';

test.describe('Void Universe public layout', (): void => {
  test('should display the shared public layout', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    await expect(page.getByRole('banner')).toHaveCount(1);
    await expect(page.getByRole('main')).toHaveCount(1);
    await expect(page.getByRole('contentinfo')).toHaveCount(1);

    const navigation: Locator = page.getByRole('navigation', {
      name: 'Navegación principal',
    });

    await expect(navigation).toBeVisible();

    await expect(
      navigation.getByRole('link', {
        name: 'Inicio',
        exact: true,
      }),
    ).toHaveAttribute('aria-current', 'page');

    await expect(navigation.getByRole('link', { name: 'GitHub' })).toHaveAttribute(
      'href',
      'https://github.com/igorosabel/Void',
    );

    await expect(
      page.getByRole('navigation', {
        name: 'Información legal y contacto',
      }),
    ).toBeVisible();
  });

  test('should expose the official contact email', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    for (const route of ['/', '/terms', '/privacy']) {
      await page.goto(route);

      const contact: Locator = page
        .getByRole('contentinfo')
        .getByRole('link', {
          name: 'Contacto: voiduniversegame@gmail.com',
          exact: true,
        });

      await expect(contact).toBeVisible();
      await expect(contact).toHaveAttribute(
        'href',
        'mailto:voiduniversegame@gmail.com',
      );
    }
  });

  test('should navigate between public pages using the footer', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const footer: Locator = page.getByRole('contentinfo');

    const terms: Locator = footer.getByRole('link', {
      name: 'Términos y condiciones',
    });

    const privacy: Locator = footer.getByRole('link', {
      name: 'Política de privacidad',
    });

    await terms.click();

    await expect(page).toHaveURL('/terms');
    await expect(terms).toHaveAttribute('aria-current', 'page');

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'Términos y condiciones',
      }),
    ).toBeVisible();

    await privacy.click();

    await expect(page).toHaveURL('/privacy');
    await expect(privacy).toHaveAttribute('aria-current', 'page');

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'Política de privacidad',
      }),
    ).toBeVisible();

    await page.goBack();

    await expect(page).toHaveURL('/terms');
    await expect(terms).toHaveAttribute('aria-current', 'page');

    await expect(page.getByRole('banner')).toBeVisible();
    await expect(page.getByRole('contentinfo')).toBeVisible();
    await expect(page.getByRole('main')).toHaveCount(1);
  });

  test('should return to the home page using the header brand', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/privacy');

    const brand: Locator = page.getByRole('link', {
      name: 'Void Universe — Inicio',
      exact: true,
    });

    await brand.click();

    await expect(page).toHaveURL('/');

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'El universo está por descubrir.',
      }),
    ).toBeVisible();
  });
});
