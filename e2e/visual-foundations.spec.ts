import {
  expect,
  test,
  type APIResponse,
  type Locator,
  type Page,
} from '@playwright/test';

test.describe('Void Universe visual foundations', (): void => {
  test('should display the official logo', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const logo: Locator = page.getByRole('img', {
      name: 'Void Universe',
    });

    await expect(logo).toBeVisible();

    await expect
      .poll(
        async (): Promise<boolean> =>
          await logo.evaluate(
            (image: HTMLImageElement): boolean =>
              image.complete && image.naturalWidth > 0,
          ),
      )
      .toBe(true);
  });

  test('should serve the official favicon', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    await expect(
      page.locator('link[rel="icon"]'),
    ).toHaveAttribute('href', '/favicon.ico');

    const response: APIResponse =
      await page.request.get('/favicon.ico');

    expect(response.ok()).toBe(true);

    const data: Buffer = await response.body();

    expect([...data.subarray(0, 4)]).toEqual([0, 0, 1, 0]);
  });

  test('should apply the neutral dark theme', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const root: Locator = page.locator('html');

    await expect(root).toHaveCSS(
      'background-color',
      'rgb(9, 14, 22)',
    );

    await expect(root).toHaveCSS(
      'color',
      'rgb(226, 231, 237)',
    );

    await expect(root).toHaveCSS('color-scheme', 'dark');
  });

  test('should load both local font families', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    const loaded: boolean = await page.evaluate(
      async (): Promise<boolean> => {
        const inter: FontFace[] = await document.fonts.load(
          '400 16px "Inter Variable"',
          'Void Universe — Exploración',
        );

        const orbitron: FontFace[] = await document.fonts.load(
          '700 32px "Orbitron Variable"',
          'Void Universe',
        );

        return (
          inter.length > 0 &&
          orbitron.length > 0 &&
          inter.every(
            (face: FontFace): boolean => face.status === 'loaded',
          ) &&
          orbitron.every(
            (face: FontFace): boolean => face.status === 'loaded',
          )
        );
      },
    );

    expect(loaded).toBe(true);
  });

  test('should respect reduced motion preferences', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.emulateMedia({ reducedMotion: 'no-preference' });
    await page.goto('/');

    const readMotionDuration: () => Promise<string> = async (): Promise<string> =>
  	await page.evaluate(
    	(): string =>
      getComputedStyle(document.documentElement)
        .getPropertyValue('--vui-motion-normal')
        .trim(),
  );

    await expect.poll(readMotionDuration).toBe('180ms');

    await page.emulateMedia({ reducedMotion: 'reduce' });

    await expect.poll(readMotionDuration).toBe('0ms');
  });

  test('should provide a visible keyboard focus indicator', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    await page.evaluate((): void => {
      const button: HTMLButtonElement =
        document.createElement('button');

      button.type = 'button';
      button.textContent = 'Focus probe';

      document.body.append(button);
    });

    const button: Locator = page.getByRole('button', {
      name: 'Focus probe',
    });

    await page.keyboard.press('Tab');

    await expect(button).toBeFocused();
    await expect(button).toHaveCSS('outline-style', 'solid');
    await expect(button).toHaveCSS('outline-width', '2px');
    await expect(button).toHaveCSS('outline-offset', '2px');
    await expect(button).toHaveCSS(
      'outline-color',
      'rgb(126, 181, 235)',
    );
  });

  test('should fit a narrow mobile viewport', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.setViewportSize({
      width: 320,
      height: 568,
    });

    await page.goto('/');

    const logo: Locator = page.getByRole('img', {
      name: 'Void Universe',
    });

    await expect(logo).toBeVisible();

    const fits: boolean = await logo.evaluate(
      (image: HTMLImageElement): boolean => {
        const bounds: DOMRect = image.getBoundingClientRect();

        return (
          bounds.width > 0 &&
          bounds.left >= 0 &&
          bounds.right <= window.innerWidth &&
          document.documentElement.scrollWidth <=
            document.documentElement.clientWidth
        );
      },
    );

    expect(fits).toBe(true);
  });
});