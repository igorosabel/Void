import { expect, test, type Page } from '@playwright/test';

interface Viewport {
  width: number;
  height: number;
}

const viewports: readonly Viewport[] = [
  { width: 320, height: 568 },
  { width: 390, height: 844 },
  { width: 844, height: 390 },
  { width: 768, height: 1024 },
  { width: 1024, height: 768 },
  { width: 1280, height: 720 },
  { width: 1920, height: 1080 },
  { width: 2560, height: 1440 },
];

async function expectResponsiveLayout(page: Page): Promise<void> {
  await expect(page.getByRole('banner')).toBeVisible();
  await expect(page.getByRole('main')).toBeVisible();
  await expect(page.getByRole('contentinfo')).toBeVisible();

  const fits: boolean = await page.evaluate((): boolean => {
    const links: HTMLAnchorElement[] = Array.from(
      document.querySelectorAll<HTMLAnchorElement>('header a, footer a'),
    );

    const viewportWidth: number = document.documentElement.clientWidth;

    return (
      document.documentElement.scrollWidth <= viewportWidth &&
      links.every((link: HTMLAnchorElement): boolean => {
        const bounds: DOMRect = link.getBoundingClientRect();

        return (
          bounds.left >= -0.5 &&
          bounds.right <= viewportWidth + 0.5 &&
          bounds.height >= 44 &&
          bounds.width >= 44
        );
      })
    );
  });

  expect(fits).toBe(true);
}

test.describe('Void Universe responsive public layout', (): void => {
  viewports.forEach((viewport: Viewport): void => {
    test(`should fit ${viewport.width}x${viewport.height}`, async ({
      page,
    }: {
      page: Page;
    }): Promise<void> => {
      await page.setViewportSize(viewport);

      await page.goto('/');

      await expect(page.getByRole('heading', { level: 1 })).toBeVisible();

      await expectResponsiveLayout(page);

      await page.goto('/terms');

      await expect(page.getByRole('heading', { level: 1 })).toBeVisible();

      await expectResponsiveLayout(page);
    });
  });
});
