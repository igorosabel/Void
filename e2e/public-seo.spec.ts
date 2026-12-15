import { expect, test, type Locator, type Page } from '@playwright/test';

const homeDescription: string =
  'Void Universe es un videojuego web multijugador de ciencia ficción en desarrollo. Explora un universo persistente compartido, descubre mundos, comercia y desarrolla tu propia nave.';

const termsDescription: string =
  'Consulta la información legal y las condiciones de utilización del sitio web de presentación de Void Universe.';

const privacyDescription: string =
  'Consulta la información sobre privacidad y tratamiento de datos personales en el sitio web de presentación de Void Universe.';

const notFoundDescription: string =
  'La página solicitada no está disponible en el sitio web de Void Universe.';

const origin: string = 'https://void.osumi.es';

async function expectMetadata(
  page: Page,
  title: string,
  description: string,
  robots: string,
  canonical: string | null,
): Promise<void> {
  const descriptionTag: Locator = page.locator('head meta[name="description"]');

  const robotsTag: Locator = page.locator('head meta[name="robots"]');

  const canonicalTag: Locator = page.locator('head link[rel="canonical"]');

  await expect(page).toHaveTitle(title);

  await expect(descriptionTag).toHaveCount(1);
  await expect(descriptionTag).toHaveAttribute('content', description);

  await expect(robotsTag).toHaveCount(1);
  await expect(robotsTag).toHaveAttribute('content', robots);

  if (canonical === null) {
    await expect(canonicalTag).toHaveCount(0);
  } else {
    await expect(canonicalTag).toHaveCount(1);
    await expect(canonicalTag).toHaveAttribute('href', canonical);
  }
}

test.describe('Initial HTML metadata', (): void => {
  test.use({
    javaScriptEnabled: false,
  });

  test('should provide the initial metadata without JavaScript', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    await expect(page).toHaveTitle('Void Universe');

    await expect(page.locator('html')).toHaveAttribute('lang', 'es');

    await expect(page.locator('head meta[name="description"]')).toHaveCount(1);

    await expect(page.locator('head meta[name="description"]')).toHaveAttribute(
      'content',
      homeDescription,
    );

    await expect(page.locator('head link[rel="canonical"]')).toHaveCount(0);

    await expect(page.locator('head meta[name="robots"]')).toHaveCount(0);
  });
});

test.describe('Public SEO metadata', (): void => {
  test('should use the home canonical URL without query parameters or fragments', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/?utm_source=test#history');

    await expectMetadata(page, 'Void Universe', homeDescription, 'index, follow', `${origin}/`);

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'El universo está por descubrir.',
      }),
    ).toBeVisible();

    await page
      .getByRole('link', {
        name: 'Civilizaciones',
        exact: true,
      })
      .click();

    await expect(page).toHaveURL('/#civilizations');

    await expectMetadata(page, 'Void Universe', homeDescription, 'index, follow', `${origin}/`);
  });

  test('should provide separate metadata for legal pages and explicit versions', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/terms');

    await expectMetadata(
      page,
      'Términos y condiciones · Void Universe',
      termsDescription,
      'noindex, follow',
      `${origin}/terms`,
    );

    await page.goto('/terms?version=1.0');

    await expectMetadata(
      page,
      'Términos y condiciones · Void Universe',
      termsDescription,
      'noindex, follow',
      null,
    );

    await page.goto('/privacy');

    await expectMetadata(
      page,
      'Política de privacidad · Void Universe',
      privacyDescription,
      'noindex, follow',
      `${origin}/privacy`,
    );

    await page.goto('/privacy?version=1.0');

    await expectMetadata(
      page,
      'Política de privacidad · Void Universe',
      privacyDescription,
      'noindex, follow',
      null,
    );
  });

  test('should prevent unknown routes from inheriting the home canonical URL', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/unknown-route');

    await expectMetadata(
      page,
      'Página no encontrada · Void Universe',
      notFoundDescription,
      'noindex, follow',
      null,
    );

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'Página no encontrada',
      }),
    ).toBeVisible();

    await page
      .getByRole('link', {
        name: 'Volver al inicio',
        exact: true,
      })
      .click();

    await expectMetadata(page, 'Void Universe', homeDescription, 'index, follow', `${origin}/`);
  });

  test('should update metadata during navigation and browser history without duplicates', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await page.goto('/');

    await expectMetadata(page, 'Void Universe', homeDescription, 'index, follow', `${origin}/`);

    await page
      .getByRole('link', {
        name: 'Términos y condiciones',
        exact: true,
      })
      .click();

    await expectMetadata(
      page,
      'Términos y condiciones · Void Universe',
      termsDescription,
      'noindex, follow',
      `${origin}/terms`,
    );

    await page
      .getByRole('link', {
        name: 'Política de privacidad',
        exact: true,
      })
      .click();

    await expectMetadata(
      page,
      'Política de privacidad · Void Universe',
      privacyDescription,
      'noindex, follow',
      `${origin}/privacy`,
    );

    await page.goBack();

    await expectMetadata(
      page,
      'Términos y condiciones · Void Universe',
      termsDescription,
      'noindex, follow',
      `${origin}/terms`,
    );

    await page.goForward();

    await expectMetadata(
      page,
      'Política de privacidad · Void Universe',
      privacyDescription,
      'noindex, follow',
      `${origin}/privacy`,
    );

    await page
      .getByRole('link', {
        name: 'Inicio',
        exact: true,
      })
      .click();

    await expectMetadata(page, 'Void Universe', homeDescription, 'index, follow', `${origin}/`);
  });
});
