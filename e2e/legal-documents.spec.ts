import { createHash } from 'node:crypto';
import { expect, test, type Page, type Route } from '@playwright/test';

interface FixtureReference {
  readonly url: string;
  readonly sha256: string;
  readonly bytes: number;
  readonly publishedAt: string;
  readonly effectiveAt: string;
}

interface FixtureCatalog {
  readonly currentVersion: string | null;
  readonly versions: readonly { readonly version: string; readonly languages: { readonly es: FixtureReference } }[];
}

interface FixtureManifest {
  readonly schemaVersion: number;
  readonly documents: { readonly terms: FixtureCatalog; readonly privacy: FixtureCatalog };
}

interface LegalFixture {
  readonly manifest: FixtureManifest;
  readonly reference: FixtureReference;
  readonly body: Buffer;
}

const emptyCatalog: FixtureCatalog = { currentVersion: null, versions: [] };
const emptyManifest: FixtureManifest = {
  schemaVersion: 1,
  documents: { terms: emptyCatalog, privacy: emptyCatalog },
};

function fixture(kind: 'terms' | 'privacy' = 'terms', changes: Record<string, unknown> = {}): LegalFixture {
  const body: Buffer = Buffer.from(JSON.stringify({
    schemaVersion: 1,
    document: kind,
    version: '1.0',
    language: 'es',
    status: 'published',
    publishedAt: '2020-01-01',
    effectiveAt: '2020-01-02',
    title: kind === 'terms' ? 'Términos y condiciones' : 'Política de privacidad',
    sections: [{ heading: 'Documento sintético de prueba', blocks: [
      { type: 'paragraph', text: 'Texto de prueba: áéíóú. <strong>Texto literal</strong>' },
      { type: 'list', items: ['Primer elemento', 'Segundo elemento'] },
    ] }],
    ...changes,
  }) + '\n', 'utf8');
  const reference: FixtureReference = {
    url: `/legal/${kind}/1.0/es.json`,
    sha256: createHash('sha256').update(body).digest('hex'),
    bytes: body.byteLength,
    publishedAt: '2020-01-01',
    effectiveAt: '2020-01-02',
  };
  const catalog: FixtureCatalog = { currentVersion: '1.0', versions: [{ version: '1.0', languages: { es: reference } }] };
  return {
    body, reference,
    manifest: { schemaVersion: 1, documents: { terms: kind === 'terms' ? catalog : emptyCatalog, privacy: kind === 'privacy' ? catalog : emptyCatalog } },
  };
}

async function mockManifest(page: Page, manifest: FixtureManifest): Promise<void> {
  await page.route('**/legal/manifest.json', async (route: Route): Promise<void> => {
    await route.fulfill({ json: manifest });
  });
}

async function mockEdition(page: Page, edition: LegalFixture, body: Buffer = edition.body): Promise<void> {
  await mockManifest(page, edition.manifest);
  await page.route(`**${edition.reference.url}`, async (route: Route): Promise<void> => {
    await route.fulfill({ body, contentType: 'application/json; charset=utf-8' });
  });
}

const errorMessage: string = 'No se ha podido cargar o verificar el documento legal. Inténtalo de nuevo más tarde.';

test('should display an unpublished state for both legal pages', async ({ page }: { page: Page }): Promise<void> => {
  await mockManifest(page, emptyManifest);
  const kinds: readonly string[] = ['terms', 'privacy'];
  for (const kind of kinds) {
    await page.goto(`/${kind}`);
    await expect(page.getByRole('status')).toHaveText('El contenido de esta página está pendiente de preparación y revisión.');
    await expect(page.locator('.legal-document')).toHaveCount(0);
    await expect(page.locator('.legal-metadata')).toHaveCount(0);
  }
});

const documentKinds: readonly ('terms' | 'privacy')[] = ['terms', 'privacy'];

for (const kind of documentKinds) {
  test(`should verify and render the ${kind} document as text`, async ({ page }: { page: Page }): Promise<void> => {
    const edition: LegalFixture = fixture(kind);
    await mockEdition(page, edition);
    await page.goto(`/${kind}`);
    await expect(page.getByRole('heading', { level: 1, name: kind === 'terms' ? 'Términos y condiciones' : 'Política de privacidad' })).toBeVisible();
    await expect(page.getByRole('heading', { level: 2, name: 'Documento sintético de prueba' })).toBeVisible();
    await expect(page.locator('.legal-metadata')).toContainText('1.0');
    await expect(page.locator('time[datetime="2020-01-01"]')).toBeVisible();
    await expect(page.locator('time[datetime="2020-01-02"]')).toBeVisible();
    await expect(page.locator('.legal-document')).toContainText('<strong>Texto literal</strong>');
    await expect(page.locator('.legal-document strong')).toHaveCount(0);
    await expect(page.locator('.legal-document li')).toHaveText(['Primer elemento', 'Segundo elemento']);
  });
}

test('should reject altered bytes even when their length matches', async ({ page }: { page: Page }): Promise<void> => {
  const edition: LegalFixture = fixture();
  const changed: Buffer = Buffer.from(edition.body);
  changed[0] = 32;
  await mockEdition(page, edition, changed);
  await page.goto('/terms');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  await expect(page.locator('.legal-document')).toHaveCount(0);
});

test('should reject a document with an unexpected size', async ({ page }: { page: Page }): Promise<void> => {
  const edition: LegalFixture = fixture();
  await mockEdition(page, edition, Buffer.concat([edition.body, Buffer.from(' ')]));
  await page.goto('/terms');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  await expect(page.locator('.legal-document')).toHaveCount(0);
});

test('should reject an unsupported block even with a matching hash', async ({ page }: { page: Page }): Promise<void> => {
  const edition: LegalFixture = fixture('terms', { sections: [{ heading: 'Invalid', blocks: [{ type: 'html', text: '<b>Invalid</b>' }] }] });
  await mockEdition(page, edition);
  await page.goto('/terms');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  await expect(page.locator('.legal-document')).toHaveCount(0);
});

test('should reject a manifest reference outside the expected path', async ({ page }: { page: Page }): Promise<void> => {
  const edition: LegalFixture = fixture();
  const manifest: FixtureManifest = { schemaVersion: 1, documents: { privacy: emptyCatalog, terms: {
    currentVersion: '1.0', versions: [{ version: '1.0', languages: { es: { ...edition.reference, url: '/legal/foreign.json' } } }],
  } } };
  const unexpectedRequests: string[] = [];
  await page.route('**/legal/foreign.json', async (route: Route): Promise<void> => {
    unexpectedRequests.push(route.request().url());
    await route.abort();
  });
  await mockManifest(page, manifest);
  await page.goto('/terms');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  expect(unexpectedRequests).toEqual([]);
});

test('should display an error if the manifest cannot be loaded', async ({ page }: { page: Page }): Promise<void> => {
  await page.route('**/legal/manifest.json', async (route: Route): Promise<void> => {
    await route.fulfill({ status: 503, body: 'Unavailable' });
  });
  await page.goto('/privacy');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  await expect(page.locator('.legal-document')).toHaveCount(0);
});

test('should report an unavailable version without falling back silently', async ({ page }: { page: Page }): Promise<void> => {
  await mockEdition(page, fixture());
  await page.goto('/terms?version=9.9');
  await expect(page.getByRole('status')).toHaveText('La versión solicitada no está disponible.');
  await expect(page.locator('.legal-document')).toHaveCount(0);
  await page.getByRole('link', { name: 'Consultar versión vigente' }).click();
  await expect(page).toHaveURL('/terms');
  await expect(page.locator('.legal-document')).toBeVisible();
});
