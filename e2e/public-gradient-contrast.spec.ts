import { expect, test, type Locator, type Page } from '@playwright/test';

type Rgb = readonly [number, number, number];

interface GradientSection {
  readonly selector: string;
  readonly texts: string;
  readonly count: number;
}

const sections: readonly GradientSection[] = [
  {
    selector: '#hero',
    texts: [
      '.hero-status',
      '#hero-title',
      '.hero-subtitle',
      '.hero-description',
      '.hero-metadata',
    ].join(', '),
    count: 5,
  },
  {
    selector: '#nul-threat',
    texts: [
      '.nul-eyebrow',
      '#nul-threat-title',
      '.nul-subtitle',
      '.nul-description > p',
      '.nul-classification',
    ].join(', '),
    count: 6,
  },
  {
    selector: '#status',
    texts: ['.status-label', '.status-title', '.status-subtitle', '.status-description'].join(', '),
    count: 4,
  },
];

function parseRgb(value: string): Rgb {
  const match: RegExpMatchArray | null = /^rgb\(\s*(\d+),\s*(\d+),\s*(\d+)\s*\)$/.exec(value);

  if (!match) {
    throw new Error(`Unsupported colour: ${value}`);
  }

  return [Number(match[1]), Number(match[2]), Number(match[3])];
}

function linearize(channel: number): number {
  const value: number = channel / 255;

  return value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4;
}

function luminance(color: Rgb): number {
  return 0.2126 * linearize(color[0]) + 0.7152 * linearize(color[1]) + 0.0722 * linearize(color[2]);
}

test.describe('Void Universe gradient contrast', (): void => {
  for (const width of [320, 1280]) {
    test(`should maintain text contrast over gradients at ${width}px`, async ({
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

      for (const group of sections) {
        const section: Locator = page.locator(group.selector);

        const gradient: string = await section.evaluate(
          (element: HTMLElement): string => getComputedStyle(element).backgroundImage,
        );

        expect(gradient.replace(/rgb\([^)]*\)/g, 'COLOR')).toMatch(
          /^radial-gradient\([^,]*,\s*COLOR,\s*COLOR\s+70%\)$/,
        );

        const stops: string[] = gradient.match(/rgb\([^)]*\)/g) ?? [];

        expect(stops).toHaveLength(2);

        const firstStop: string | undefined = stops[0];
        const secondStop: string | undefined = stops[1];

        if (firstStop === undefined || secondStop === undefined) {
          throw new Error('Expected two gradient colour stops');
        }

        const first: Rgb = parseRgb(firstStop);
        const second: Rgb = parseRgb(secondStop);

        const brightest: Rgb = [
          Math.max(first[0], second[0]),
          Math.max(first[1], second[1]),
          Math.max(first[2], second[2]),
        ];

        const background: number = luminance(brightest);

        const texts: Locator = section.locator(group.texts);

        await expect(texts).toHaveCount(group.count);

        const colors: string[] = await texts.evaluateAll((elements: Element[]): string[] =>
          elements.map((element: Element): string => getComputedStyle(element).color),
        );

        for (const color of colors) {
          const foreground: number = luminance(parseRgb(color));

          expect(foreground).toBeGreaterThan(background);

          const ratio: number = (foreground + 0.05) / (background + 0.05);

          expect(
            ratio,
            `${group.selector}: ${color} against brightest gradient background`,
          ).toBeGreaterThanOrEqual(4.5);
        }
      }
    });
  }
});
