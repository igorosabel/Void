import {
  expect,
  test,
  type Locator,
  type Page,
  type Request,
  type WebSocket,
} from '@playwright/test';

interface LandingDestination {
  readonly id: string;
  readonly name: string;
  readonly href: string;
}

const destinations: readonly LandingDestination[] = [
  {
    id: 'hero',
    name: 'Inicio',
    href: '/',
  },
  {
    id: 'history',
    name: 'Historia',
    href: '/#history',
  },
  {
    id: 'pillars',
    name: 'Pilares',
    href: '/#pillars',
  },
  {
    id: 'civilizations',
    name: 'Civilizaciones',
    href: '/#civilizations',
  },
  {
    id: 'nul-threat',
    name: 'Nul',
    href: '/#nul-threat',
  },
  {
    id: 'ecosystem',
    name: 'Tecnología',
    href: '/#ecosystem',
  },
  {
    id: 'status',
    name: 'Desarrollo',
    href: '/#status',
  },
];

test('should render all seven landing sections in the approved order', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  await page.goto('/');

  const sections: Locator = page.locator('main section[id]');

  await expect(sections).toHaveCount(7);

  const ids: string[] = await sections.evaluateAll((elements: HTMLElement[]): string[] =>
    elements.map((element: HTMLElement): string => element.id),
  );

  expect(ids).toEqual(
    destinations.map((destination: LandingDestination): string => destination.id),
  );

  await expect(page.getByRole('heading', { level: 1 })).toHaveCount(1);

  await expect(page.getByRole('heading', { level: 2 })).toHaveCount(6);

  const validSections: boolean = await sections.evaluateAll((elements: HTMLElement[]): boolean =>
    elements.every((element: HTMLElement): boolean => {
      const labelId: string | null = element.getAttribute('aria-labelledby');

      if (!labelId) {
        return false;
      }

      const heading: HTMLElement | null = document.getElementById(labelId);

      return (
        element.getAttribute('tabindex') === '-1' &&
        heading !== null &&
        element.contains(heading) &&
        Boolean(heading.textContent?.trim())
      );
    }),
  );

  expect(validSections).toBe(true);

  const uniqueIds: boolean = await page.evaluate((): boolean => {
    const ids: string[] = Array.from(document.querySelectorAll<HTMLElement>('[id]')).map(
      (element: HTMLElement): string => element.id,
    );

    return new Set(ids).size === ids.length;
  });

  expect(uniqueIds).toBe(true);

  const text: string = await page.locator('body').innerText();

  expect(text).not.toMatch(/public\.(?:home|navigation|footer|brand)\./);
});

test('should expose all landing destinations and update the active link', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  await page.goto('/');

  const navigation: Locator = page.getByRole('navigation', {
    name: 'Navegación principal',
  });

  await expect(navigation.getByRole('link')).toHaveCount(8);

  for (const destination of destinations) {
    const link: Locator = navigation.getByRole('link', {
      name: destination.name,
      exact: true,
    });

    await expect(link).toHaveAttribute('href', destination.href);

    await link.click();

    await expect(page).toHaveURL(destination.href);

    await expect(link).toHaveAttribute(
      'aria-current',
      destination.id === 'hero' ? 'page' : 'location',
    );

    await expect(navigation.locator('a[aria-current]')).toHaveCount(1);

    if (destination.id !== 'hero') {
      await expect(page.locator(`#${destination.id}`)).toBeFocused();
    }
  }

  await page.goto('/terms');

  await expect(navigation.locator('a[aria-current]')).toHaveCount(0);

  await page.goto('/#hero');

  await expect(
    navigation.getByRole('link', {
      name: 'Inicio',
      exact: true,
    }),
  ).toHaveAttribute('aria-current', 'page');

  await expect(page.locator('#hero')).toBeFocused();
});

test('should focus the history section when activating the hero link with the keyboard', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  await page.goto('/');

  const discover: Locator = page.locator('#hero').getByRole('link', {
    name: 'Descubre el universo',
  });

  await discover.focus();

  await expect(discover).toBeFocused();

  await page.keyboard.press('Enter');

  await expect(page).toHaveURL('/#history');

  await expect(page.locator('#history')).toBeFocused();

  await expect(page.locator('#history-title')).toBeInViewport();

  const navigation: Locator = page.getByRole('navigation', {
    name: 'Navegación principal',
  });

  await navigation
    .getByRole('link', {
      name: 'Inicio',
      exact: true,
    })
    .click();

  await expect(page).toHaveURL('/');

  await expect(page.getByRole('main')).toBeFocused();
});

test('should restore fragment history and scroll positions', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  await page.setViewportSize({
    width: 1280,
    height: 720,
  });

  await page.goto('/#history');

  const history: Locator = page.locator('#history');
  const pillars: Locator = page.locator('#pillars');

  await expect(history).toBeFocused();

  await page.evaluate((): void => {
    window.scrollBy(0, 48);
  });

  const readScrollPosition: () => Promise<number> = async (): Promise<number> =>
    await page.evaluate((): number => window.scrollY);

  const historyPosition: number = await readScrollPosition();

  await page.evaluate((): void => {
    const link: HTMLAnchorElement | null = document.querySelector<HTMLAnchorElement>(
      'header nav a[href="/#pillars"]',
    );

    if (!link) {
      throw new Error('Missing pillars navigation link');
    }

    link.click();
  });

  await expect(page).toHaveURL('/#pillars');
  await expect(pillars).toBeFocused();

  const pillarsPosition: number = await readScrollPosition();

  expect(pillarsPosition).toBeGreaterThan(historyPosition);

  await page.goBack();

  await expect(page).toHaveURL('/#history');
  await expect(history).toBeFocused();

  await expect
    .poll(async (): Promise<number> => Math.abs((await readScrollPosition()) - historyPosition))
    .toBeLessThanOrEqual(2);

  await expect(page.locator('header nav a[href="/#history"]')).toHaveAttribute(
    'aria-current',
    'location',
  );

  await page.goForward();

  await expect(page).toHaveURL('/#pillars');
  await expect(pillars).toBeFocused();

  await expect
    .poll(async (): Promise<number> => Math.abs((await readScrollPosition()) - pillarsPosition))
    .toBeLessThanOrEqual(2);

  await expect(page.locator('header nav a[href="/#pillars"]')).toHaveAttribute(
    'aria-current',
    'location',
  );
});

test('should keep all navigation links visible in the compact layouts', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  await page.setViewportSize({
    width: 320,
    height: 568,
  });

  await page.goto('/');

  const navigation: Locator = page.getByRole('navigation', {
    name: 'Navegación principal',
  });

  await expect(navigation.getByRole('link')).toHaveCount(8);

  const readColumnCount: () => Promise<number> = async (): Promise<number> =>
    await navigation.evaluate((element: HTMLElement): number => {
      const columns: string = getComputedStyle(element).gridTemplateColumns;

      return columns.trim().split(/\s+/).length;
    });

  await expect.poll(readColumnCount).toBe(2);

  await page.setViewportSize({
    width: 390,
    height: 844,
  });

  await expect.poll(readColumnCount).toBe(2);

  await page.setViewportSize({
    width: 768,
    height: 1024,
  });

  await expect.poll(readColumnCount).toBe(4);

  await page.setViewportSize({
    width: 844,
    height: 390,
  });

  await expect.poll(readColumnCount).toBe(4);

  await page.setViewportSize({
    width: 1280,
    height: 720,
  });

  await expect(navigation).toHaveCSS('display', 'flex');
});

test('should render the landing without backend or external connections', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  const requests: string[] = [];
  const sockets: string[] = [];

  page.on('request', (request: Request): void => {
    requests.push(request.url());
  });

  page.on('websocket', (socket: WebSocket): void => {
    sockets.push(socket.url());
  });

  await page.goto('/');

  await page.locator('#civilizations').scrollIntoViewIfNeeded();
  await page.locator('#nul-threat').scrollIntoViewIfNeeded();
  await page.locator('#status').scrollIntoViewIfNeeded();

  await expect(page.locator('#status .status-action')).toBeVisible();

  const origin: string = new URL(page.url()).origin;

  const externalRequests: string[] = requests.filter(
    (url: string): boolean => new URL(url).origin !== origin,
  );

  expect(externalRequests).toEqual([]);
  expect(sockets).toEqual([]);

  const backendRequests: string[] = requests.filter((url: string): boolean => {
    const pathname: string = new URL(url).pathname;

    return pathname === '/api' || pathname.startsWith('/api/');
  });

  expect(backendRequests).toEqual([]);
});

test.describe('High-density landing images', (): void => {
  test.use({
    viewport: {
      width: 390,
      height: 844,
    },
    deviceScaleFactor: 2,
  });

  test('should select responsive images for a high-density mobile viewport', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const pixelRatio: number = await page.evaluate((): number => window.devicePixelRatio);

    expect(pixelRatio).toBe(2);

    const readLoadedImagePath: (locator: Locator) => Promise<string> = async (
      locator: Locator,
    ): Promise<string> =>
      await locator.evaluate((element: HTMLImageElement): string => {
        if (!element.complete || element.naturalWidth === 0) {
          return '';
        }

        return new URL(element.currentSrc).pathname;
      });

    const illustrations: Locator = page.locator(
      '#civilizations .civilization-image, #nul-threat .nul-image',
    );

    await expect(illustrations).toHaveCount(7);

    for (let index: number = 0; index < 7; index += 1) {
      const image: Locator = illustrations.nth(index);

      await image.scrollIntoViewIfNeeded();

      await expect
        .poll(async (): Promise<string> => await readLoadedImagePath(image))
        .toMatch(/\/civilization-720\.webp$/);
    }

    const emblems: Locator = page.locator('#civilizations .civilization-emblem');

    await expect(emblems).toHaveCount(6);

    for (let index: number = 0; index < 6; index += 1) {
      const emblem: Locator = emblems.nth(index);

      await emblem.scrollIntoViewIfNeeded();

      await expect
        .poll(async (): Promise<string> => await readLoadedImagePath(emblem))
        .toMatch(/\/emblem-128\.webp$/);
    }

    const nulEmblem: Locator = page.locator('#nul-threat .nul-emblem');

    await nulEmblem.scrollIntoViewIfNeeded();

    await expect
      .poll(async (): Promise<string> => await readLoadedImagePath(nulEmblem))
      .toMatch(/\/emblem-192\.webp$/);
  });
});
