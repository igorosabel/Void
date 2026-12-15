import { expect, test, type APIResponse, type Page } from '@playwright/test';

const origin: string = 'https://void.osumi.es';

const sitemapNamespace: string = 'http://www.sitemaps.org/schemas/sitemap/0.9';

interface SitemapResult {
  readonly valid: boolean;
  readonly root: string | null;
  readonly namespace: string | null;
  readonly urlCount: number;
  readonly locations: readonly string[];
}

test.describe('Public indexing resources', (): void => {
  test('should serve the public robots policy and sitemap reference', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    const response: APIResponse = await page.request.get('/robots.txt');

    expect(response.status()).toBe(200);

    expect(response.headers()['content-type']).toContain('text/plain');

    const content: string = (await response.text()).replace(/\r\n/g, '\n').trim();

    expect(content).toBe(
      ['User-agent: *', 'Allow: /', '', `Sitemap: ${origin}/sitemap.xml`].join('\n'),
    );
  });

  test('should serve a valid sitemap containing only the public landing', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    const response: APIResponse = await page.request.get('/sitemap.xml');

    expect(response.status()).toBe(200);

    expect(response.headers()['content-type']).toMatch(/^(application|text)\/xml(?:;|$)/i);

    const content: string = await response.text();

    const sitemap: SitemapResult = await page.evaluate((source: string): SitemapResult => {
      const document: XMLDocument = new DOMParser().parseFromString(source, 'application/xml');

      const namespace: string = 'http://www.sitemaps.org/schemas/sitemap/0.9';

      const locations: string[] = Array.from(
        document.getElementsByTagNameNS(namespace, 'loc'),
        (element: Element): string => element.textContent ?? '',
      );

      return {
        valid: document.getElementsByTagName('parsererror').length === 0,
        root: document.documentElement.localName,
        namespace: document.documentElement.namespaceURI,
        urlCount: document.getElementsByTagNameNS(namespace, 'url').length,
        locations,
      };
    }, content);

    expect(sitemap).toEqual({
      valid: true,
      root: 'urlset',
      namespace: sitemapNamespace,
      urlCount: 1,
      locations: [`${origin}/`],
    });
  });

  test('should keep the landing indexable and legal documents publicly accessible', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    await expect(page.locator('head meta[name="robots"]')).toHaveAttribute(
      'content',
      'index, follow',
    );

    await expect(page.locator('head link[rel="canonical"]')).toHaveAttribute('href', `${origin}/`);

    const routes: readonly string[] = [
      '/terms',
      '/privacy',
      '/terms?version=1.0',
      '/privacy?version=1.0',
    ];

    for (const route of routes) {
      await page.goto(route);

      await expect(page.getByRole('heading', { level: 1 })).toBeVisible();

      await expect(page.locator('head meta[name="robots"]')).toHaveAttribute(
        'content',
        'noindex, follow',
      );
    }
  });
});
