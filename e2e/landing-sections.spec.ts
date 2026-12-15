import { expect, test, type Locator, type Page } from '@playwright/test';

test.describe('Void Universe landing sections', (): void => {
  test('should display the approved hero and history content', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const hero: Locator = page.locator('#hero');
    const history: Locator = page.locator('#history');

    await expect(hero).toBeVisible();
    await expect(history).toBeVisible();

    await expect(
      hero.getByRole('heading', {
        level: 1,
        name: 'El universo está por descubrir.',
      }),
    ).toBeVisible();

    await expect(hero).toContainText(
      'Un universo persistente. Seis civilizaciones. Infinitas historias por escribir.',
    );

    await expect(hero).toContainText('Próximamente');

    await expect(hero).toContainText('Videojuego web multijugador · En desarrollo');

    await expect(hero.getByRole('link', { name: 'GitHub' })).toHaveAttribute(
      'href',
      'https://github.com/igorosabel/Void',
    );

    await expect(
      history.getByRole('heading', {
        level: 2,
        name: 'La Gran Ruptura',
      }),
    ).toBeVisible();

    await expect(history).toContainText('Toda conexión tiene una historia.');

    await expect(history).toContainText('Una nueva era comienza. La Era del Redescubrimiento.');
  });

  test('should navigate to history from the hero', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.setViewportSize({
      width: 390,
      height: 844,
    });

    await page.goto('/');

    await page
      .getByRole('link', {
        name: 'Descubre el universo',
      })
      .click();

    await expect(page).toHaveURL('/#history');

    await expect(
      page.getByRole('heading', {
        name: 'La Gran Ruptura',
        level: 2,
      }),
    ).toBeInViewport();
  });

  test('should navigate to history from a legal page', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/terms');

    const navigation: Locator = page.getByRole('navigation', {
      name: 'Navegación principal',
    });

    await navigation
      .getByRole('link', {
        name: 'Historia',
        exact: true,
      })
      .click();

    await expect(page).toHaveURL('/#history');

    await expect(
      page.getByRole('heading', {
        name: 'La Gran Ruptura',
        level: 2,
      }),
    ).toBeInViewport();
  });

  test('should open the history anchor directly', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.setViewportSize({
      width: 390,
      height: 844,
    });

    await page.goto('/#history');

    await expect(
      page.getByRole('heading', {
        name: 'La Gran Ruptura',
        level: 2,
      }),
    ).toBeInViewport();
  });
});
