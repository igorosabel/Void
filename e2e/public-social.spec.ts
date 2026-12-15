import { expect, test, type Page, type Locator, type APIResponse } from '@playwright/test';

const origin: string = 'https://void.osumi.es';
const imagePath: string = '/assets/social/void-universe-1200x630.jpg';
const imageUrl: string = `${origin}${imagePath}`;
const imageAlt: string = 'Logotipo de Void Universe y las seis civilizaciones jugables.';
const homeDescription: string = 'Void Universe es un videojuego web multijugador de ciencia ficción en desarrollo. Explora un universo persistente compartido, descubre mundos, comercia y desarrolla tu propia nave.';

async function expectTag(page: Page, selector: string, value: string | null): Promise<void> {
  const tag: Locator = page.locator(`head meta[${selector}]`);
  if (value === null) {
    await expect(tag).toHaveCount(0);
  } else {
    await expect(tag).toHaveCount(1);
    await expect(tag).toHaveAttribute('content', value);
  }
}

async function expectSocial(page: Page, title: string, description: string, url: string | null): Promise<void> {
  await expectTag(page, 'property="og:title"', title);
  await expectTag(page, 'property="og:description"', description);
  await expectTag(page, 'property="og:url"', url);
  await expectTag(page, 'property="og:type"', 'website');
  await expectTag(page, 'property="og:site_name"', 'Void Universe');
  await expectTag(page, 'property="og:locale"', 'es_ES');
  await expectTag(page, 'property="og:image"', imageUrl);
  await expectTag(page, 'property="og:image:type"', 'image/jpeg');
  await expectTag(page, 'property="og:image:width"', '1200');
  await expectTag(page, 'property="og:image:height"', '630');
  await expectTag(page, 'property="og:image:alt"', imageAlt);
  await expectTag(page, 'name="twitter:card"', 'summary_large_image');
  await expectTag(page, 'name="twitter:title"', title);
  await expectTag(page, 'name="twitter:description"', description);
  await expectTag(page, 'name="twitter:image"', imageUrl);
  await expectTag(page, 'name="twitter:image:alt"', imageAlt);
}

test.describe('Static social metadata', (): void => {
  test.use({ javaScriptEnabled: false });

  test('should provide the landing social card in the initial HTML', async ({ page }: { page: Page }): Promise<void> => {
    await page.goto('/');
    await expectSocial(page, 'Void Universe', homeDescription, `${origin}/`);
  });
});

test('should serve a valid local social JPEG with the expected dimensions', async ({ page }: { page: Page }): Promise<void> => {
  await page.goto('/');
  const response: APIResponse = await page.request.get(imagePath);
  expect(response.ok()).toBe(true);
  expect(response.headers()['content-type']).toContain('image/jpeg');
  const bytes: Buffer = await response.body();
  expect(bytes.byteLength).toBeLessThanOrEqual(500 * 1024);
  expect(bytes.subarray(0, 3).toString('hex')).toBe('ffd8ff');
  const dimensions: { width: number; height: number } = await page.evaluate(async (path: string): Promise<{ width: number; height: number }> => {
    const image: HTMLImageElement = new Image();
    image.src = path;
    await image.decode();
    return { width: image.naturalWidth, height: image.naturalHeight };
  }, imagePath);
  expect(dimensions).toEqual({ width: 1200, height: 630 });
});

test('should update social metadata without duplicates on navigation', async ({ page }: { page: Page }): Promise<void> => {
  await page.goto('/');
  await expectSocial(page, 'Void Universe', homeDescription, `${origin}/`);
  await page.getByRole('link', { name: 'Términos y condiciones', exact: true }).click();
  await expectSocial(page, 'Términos y condiciones · Void Universe', 'Consulta la información legal y las condiciones de utilización del sitio web de presentación de Void Universe.', `${origin}/terms`);
  await page.getByRole('link', { name: 'Política de privacidad', exact: true }).click();
  await expectSocial(page, 'Política de privacidad · Void Universe', 'Consulta la información sobre privacidad y tratamiento de datos personales en el sitio web de presentación de Void Universe.', `${origin}/privacy`);
  await page.goBack();
  await expectTag(page, 'property="og:url"', `${origin}/terms`);
  await page.getByRole('link', { name: 'Inicio', exact: true }).click();
  await expectSocial(page, 'Void Universe', homeDescription, `${origin}/`);
});

test('should omit the social URL on explicit legal versions and unknown routes', async ({ page }: { page: Page }): Promise<void> => {
  await page.goto('/terms?version=1.0');
  await expectSocial(page, 'Términos y condiciones · Void Universe', 'Consulta la información legal y las condiciones de utilización del sitio web de presentación de Void Universe.', null);
  await page.goto('/unknown-route');
  await expectSocial(page, 'Página no encontrada · Void Universe', 'La página solicitada no está disponible en el sitio web de Void Universe.', null);
  await page.getByRole('link', { name: 'Volver al inicio', exact: true }).click();
  await expectSocial(page, 'Void Universe', homeDescription, `${origin}/`);
});
