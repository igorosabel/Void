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

  test('should display the six approved playable civilizations', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const section: Locator = page.locator('#civilizations');

    await expect(
      section.getByRole('heading', {
        level: 2,
        name: 'Seis civilizaciones',
      }),
    ).toBeVisible();

    await expect(section.getByRole('article')).toHaveCount(6);

    await expect(section.getByRole('heading', { level: 3 })).toHaveText([
      'Humanos',
      'Nexari',
      'Varkhan',
      'Aqualis',
      'Elyth',
      'Kryon',
    ]);

    await expect(section.locator('.civilization-content p')).toHaveText([
      'Adaptables y emprendedores. Su tradición industrial y comercial les permite prosperar en un universo en constante transformación.',
      'Seres sintéticos que conquistaron su independencia. Precisión, tecnología y eficiencia definen su manera de comprender el universo.',
      'Una civilización reptiliana de profunda tradición guerrera, cuya fortaleza militar se refleja en sus naves y tecnología.',
      'Originarios de mundos acuáticos, destacan por su conocimiento de los gases, la química y la transformación de recursos.',
      'Exploradores de espíritu nómada, pioneros de la cartografía interestelar y maestros de la navegación.',
      'Seres cristalinos ligados al conocimiento de la materia. Su tecnología destaca por la resistencia y la protección.',
    ]);
  });

  test('should load the optimized civilization images', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.setViewportSize({
      width: 1280,
      height: 720,
    });

    await page.goto('/');

    const pixelRatio: number = await page.evaluate((): number => window.devicePixelRatio);

    expect(pixelRatio).toBe(1);

    const ids: readonly string[] = ['humans', 'nexari', 'varkhan', 'aqualis', 'elyth', 'kryon'];

    const cards: Locator = page.locator('#civilizations .civilization-card');

    await expect(cards).toHaveCount(6);

    const readLoadedImagePath: (locator: Locator) => Promise<string> = async (
      locator: Locator,
    ): Promise<string> =>
      await locator.evaluate((image: HTMLImageElement): string => {
        if (!image.complete || image.naturalWidth === 0) {
          return '';
        }

        return new URL(image.currentSrc).pathname;
      });

    for (let index: number = 0; index < ids.length; index += 1) {
      const id: string | undefined = ids[index];

      if (id === undefined) {
        throw new Error('Missing civilization identifier');
      }

      const card: Locator = cards.nth(index);

      const illustration: Locator = card.locator('.civilization-image');

      const emblem: Locator = card.locator('.civilization-emblem');

      await illustration.scrollIntoViewIfNeeded();

      await expect
        .poll(async (): Promise<string> => await readLoadedImagePath(illustration))
        .toBe(`/assets/landing/civilizations/${id}/civilization-480.webp`);

      await emblem.scrollIntoViewIfNeeded();

      await expect
        .poll(async (): Promise<string> => await readLoadedImagePath(emblem))
        .toBe(`/assets/landing/civilizations/${id}/emblem-96.webp`);
    }
  });

  test('should navigate to civilizations from a legal page', async ({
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
        name: 'Civilizaciones',
        exact: true,
      })
      .click();

    await expect(page).toHaveURL('/#civilizations');

    await expect(
      page.getByRole('heading', {
        level: 2,
        name: 'Seis civilizaciones',
      }),
    ).toBeInViewport();

    await page.goto('/#civilizations');

    await expect(
      page.getByRole('heading', {
        level: 2,
        name: 'Seis civilizaciones',
      }),
    ).toBeInViewport();
  });

  test('should arrange civilizations in three, two or one columns', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.setViewportSize({
      width: 1280,
      height: 720,
    });

    await page.goto('/');

    const grid: Locator = page.locator('#civilizations .civilizations-grid');

    await expect(grid.getByRole('article')).toHaveCount(6);

    const readColumnCount: () => Promise<number> = async (): Promise<number> =>
      await grid.evaluate((element: HTMLElement): number => {
        const columns: string = getComputedStyle(element).gridTemplateColumns;

        return columns.trim().split(/\s+/).length;
      });

    await expect.poll(readColumnCount).toBe(3);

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

  test('should display the approved Nul threat content', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const section: Locator = page.locator('#nul-threat');

    await expect(
      section.getByRole('heading', {
        level: 2,
        name: 'Nul',
        exact: true,
      }),
    ).toBeVisible();

    await expect(section).toContainText('Amenaza desconocida');

    await expect(section).toContainText('Nadie conoce su origen. Nadie comprende sus objetivos.');

    await expect(section).toContainText(
      'Sus naves siguen vigilando regiones del universo que las seis civilizaciones apenas recuerdan.',
    );

    await expect(section).toContainText(
      'Adentrarse en sus territorios es una decisión que puede cambiar el rumbo de tu aventura.',
    );

    await expect(section).toContainText('Civilización no jugable');

    await expect(page.locator('#civilizations').getByRole('article')).toHaveCount(6);
  });

  test('should load the optimized Nul images', async ({ page }: { page: Page }): Promise<void> => {
    await page.setViewportSize({
      width: 1280,
      height: 720,
    });

    await page.goto('/');

    const pixelRatio: number = await page.evaluate((): number => window.devicePixelRatio);

    expect(pixelRatio).toBe(1);

    const illustration: Locator = page.locator('#nul-threat .nul-image');

    const emblem: Locator = page.locator('#nul-threat .nul-emblem');

    const readLoadedImagePath: (locator: Locator) => Promise<string> = async (
      locator: Locator,
    ): Promise<string> =>
      await locator.evaluate((image: HTMLImageElement): string => {
        if (!image.complete || image.naturalWidth === 0) {
          return '';
        }

        return new URL(image.currentSrc).pathname;
      });

    await illustration.scrollIntoViewIfNeeded();

    await expect
      .poll(async (): Promise<string> => await readLoadedImagePath(illustration))
      .toBe('/assets/landing/civilizations/_nul/civilization-960.webp');

    await emblem.scrollIntoViewIfNeeded();

    await expect
      .poll(async (): Promise<string> => await readLoadedImagePath(emblem))
      .toBe('/assets/landing/civilizations/_nul/emblem-96.webp');
  });

  test('should navigate to the Nul threat from a legal page', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.setViewportSize({
      width: 1280,
      height: 720,
    });

    await page.goto('/privacy');

    const navigation: Locator = page.getByRole('navigation', {
      name: 'Navegación principal',
    });

    await navigation
      .getByRole('link', {
        name: 'Nul',
        exact: true,
      })
      .click();

    await expect(page).toHaveURL('/#nul-threat');

    await expect(
      page.locator('#nul-threat').getByRole('heading', {
        level: 2,
        name: 'Nul',
        exact: true,
      }),
    ).toBeInViewport();

    await page.setViewportSize({
      width: 390,
      height: 844,
    });

    await page.goto('/#nul-threat');

    await expect(
      page.locator('#nul-threat').getByRole('heading', {
        level: 2,
        name: 'Nul',
        exact: true,
      }),
    ).toBeInViewport();
  });

  test('should adapt the Nul threat composition to the viewport', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.setViewportSize({
      width: 1280,
      height: 720,
    });

    await page.goto('/');

    const grid: Locator = page.locator('#nul-threat .nul-content');

    await expect(grid).toBeVisible();

    const readColumnCount: () => Promise<number> = async (): Promise<number> =>
      await grid.evaluate((element: HTMLElement): number => {
        const columns: string = getComputedStyle(element).gridTemplateColumns;

        return columns.trim().split(/\s+/).length;
      });

    await expect.poll(readColumnCount).toBe(2);

    await page.setViewportSize({
      width: 1024,
      height: 768,
    });

    await expect.poll(readColumnCount).toBe(2);

    await page.setViewportSize({
      width: 768,
      height: 1024,
    });

    await expect.poll(readColumnCount).toBe(1);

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

  test('should display the public technical ecosystem', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const section: Locator = page.locator('#ecosystem');

    await expect(
      section.getByRole('heading', {
        level: 2,
        name: 'Un universo construido desde el código.',
      }),
    ).toBeVisible();

    await expect(section).toContainText(
      'Void Universe es un proyecto desarrollado públicamente que combina una arquitectura web moderna, un universo procedural persistente y herramientas propias para su gestión y evolución.',
    );

    const projects: Locator = section.locator('.projects-grid a');
    const tools: Locator = section.locator('.tools-list a');

    await expect(projects).toHaveCount(4);
    await expect(tools).toHaveCount(3);

    const urls: string[] = await section
      .getByRole('link')
      .evaluateAll((links: HTMLElement[]): string[] =>
        links.map((link: HTMLElement): string => (link as HTMLAnchorElement).href),
      );

    expect(urls).toEqual([
      'https://github.com/igorosabel/Void',
      'https://github.com/igorosabel/ApiVoid',
      'https://github.com/igorosabel/VoidAdmin',
      'https://github.com/osumionline/void-ui',
      'https://github.com/osumionline/framework',
      'https://github.com/osumionline/plugin-websocket',
      'https://github.com/osumionline/swagger-to-angular',
    ]);
  });

  test('should display the approved development status', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const section: Locator = page.locator('#status');

    await expect(
      section.getByRole('heading', {
        level: 2,
        name: 'Cada jugador escribe su propia historia. Entre todos construyen el universo.',
      }),
    ).toBeVisible();

    await expect(section).toContainText('En desarrollo');

    await expect(section).toContainText(
      'Void Universe se encuentra actualmente en desarrollo. Puedes seguir la evolución del proyecto, consultar su documentación y descubrir cómo se está construyendo este universo.',
    );

    await expect(
      section.getByRole('link', {
        name: 'Seguir el desarrollo',
      }),
    ).toHaveAttribute('href', 'https://github.com/igorosabel/Void');
  });

  test('should navigate to ecosystem and development status', async ({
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
        name: 'Tecnología',
        exact: true,
      })
      .click();

    await expect(page).toHaveURL('/#ecosystem');

    await expect(page.locator('#ecosystem-title')).toBeInViewport();

    await navigation
      .getByRole('link', {
        name: 'Desarrollo',
        exact: true,
      })
      .click();

    await expect(page).toHaveURL('/#status');

    await expect(page.locator('#status-title')).toBeInViewport();

    await page.setViewportSize({
      width: 390,
      height: 844,
    });

    await page.goto('/#status');

    await expect(page.locator('#status-title')).toBeInViewport();
  });

  test('should adapt the ecosystem links to the viewport', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.setViewportSize({
      width: 1280,
      height: 720,
    });

    await page.goto('/');

    const grid: Locator = page.locator('#ecosystem .projects-grid');

    await expect(grid.getByRole('link')).toHaveCount(4);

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

    const links: Locator = page.locator('#ecosystem a, #status a');

    await expect(links).toHaveCount(8);

    const fits: boolean = await links.evaluateAll((elements: HTMLElement[]): boolean => {
      const viewportWidth: number = document.documentElement.clientWidth;

      return elements.every((element: HTMLElement): boolean => {
        const bounds: DOMRect = element.getBoundingClientRect();

        return (
          bounds.width >= 44 &&
          bounds.height >= 44 &&
          bounds.left >= -0.5 &&
          bounds.right <= viewportWidth + 0.5
        );
      });
    });

    expect(fits).toBe(true);
  });
});
