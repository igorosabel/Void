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

  test('should display the four approved gameplay pillars', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const pillars: Locator = page.locator('#pillars');

    await expect(
      pillars.getByRole('heading', {
        level: 2,
        name: 'Cuatro pilares',
      }),
    ).toBeVisible();

    const cards: Locator = pillars.getByRole('article');

    await expect(cards).toHaveCount(4);

    await expect(pillars.getByRole('heading', { level: 3 })).toHaveText([
      'Recursos',
      'Comercio',
      'Exploración',
      'Combate',
    ]);

    await expect(cards.nth(0)).toContainText(
      'Extrae minerales y gases, encuentra materiales excepcionales y especializa tu nave para aumentar su rendimiento.',
    );

    await expect(cards.nth(1)).toContainText(
      'Descubre oportunidades comerciales, intercambia mercancías y participa en una economía compartida con otros jugadores.',
    );

    await expect(cards.nth(2)).toContainText(
      'Adéntrate en un universo de generación procedural que crece a medida que los jugadores lo exploran. Descubre nuevos sistemas estelares, planetas y lunas, vive tu propia aventura y contribuye a reconstruir la cartografía del universo.',
    );

    await expect(cards.nth(3)).toContainText(
      'Configura tu nave, mejora su equipamiento y afronta los peligros de otros jugadores y de los misteriosos Nul.',
    );
  });

  test('should navigate to the pillars from a legal page', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/privacy');

    const navigation: Locator = page.getByRole('navigation', {
      name: 'Navegación principal',
    });

    await navigation
      .getByRole('link', {
        name: 'Pilares',
        exact: true,
      })
      .click();

    await expect(page).toHaveURL('/#pillars');

    await expect(
      page.getByRole('heading', {
        level: 2,
        name: 'Cuatro pilares',
      }),
    ).toBeInViewport();

    await page.goto('/#pillars');

    await expect(
      page.getByRole('heading', {
        level: 2,
        name: 'Cuatro pilares',
      }),
    ).toBeInViewport();
  });

  test('should arrange the pillars in four, two or one columns', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.setViewportSize({
      width: 1280,
      height: 720,
    });

    await page.goto('/');

    const grid: Locator = page.locator('#pillars .pillars-grid');

    await expect(grid.getByRole('article')).toHaveCount(4);

    const readColumnCount: () => Promise<number> = async (): Promise<number> =>
      await grid.evaluate((element: HTMLElement): number => {
        const columns: string = getComputedStyle(element).gridTemplateColumns;

        return columns.trim().split(/\s+/).length;
      });

    await expect.poll(readColumnCount).toBe(4);

    await page.setViewportSize({
      width: 768,
      height: 1024,
    });

    await expect.poll(readColumnCount).toBe(2);

    await page.setViewportSize({
      width: 390,
      height: 844,
    });

    await expect.poll(readColumnCount).toBe(1);

    await page.setViewportSize({
      width: 320,
      height: 568,
    });

    await expect.poll(readColumnCount).toBe(1);
  });
});
