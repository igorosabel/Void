import { expect, test, type Locator, type Page, type Request, type Route } from '@playwright/test';
import { createHash } from 'node:crypto';
import auditAccessibility from './helpers/audit-accessibility';

interface FixtureReference {
  readonly url: string;
  readonly sha256: string;
  readonly bytes: number;
  readonly publishedAt: string;
  readonly effectiveAt: string;
}

interface FixtureCatalog {
  readonly currentVersion: string | null;
  readonly versions: readonly {
    readonly version: string;
    readonly languages: { readonly es: FixtureReference };
  }[];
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

function fixture(
  kind: 'terms' | 'privacy' = 'terms',
  changes: Record<string, unknown> = {},
  version: string = '1.0',
  publishedAt: string = '2020-01-01',
  effectiveAt: string = '2020-01-02',
): LegalFixture {
  const body: Buffer = Buffer.from(
    JSON.stringify({
      schemaVersion: 1,
      document: kind,
      version,
      language: 'es',
      status: 'published',
      publishedAt,
      effectiveAt,
      title: kind === 'terms' ? 'Términos y condiciones' : 'Política de privacidad',
      sections: [
        {
          heading: 'Documento sintético de prueba',
          blocks: [
            { type: 'paragraph', text: 'Texto de prueba: áéíóú. <strong>Texto literal</strong>' },
            { type: 'list', items: ['Primer elemento', 'Segundo elemento'] },
          ],
        },
      ],
      ...changes,
    }) + '\n',
    'utf8',
  );
  const reference: FixtureReference = {
    url: `/legal/${kind}/${version}/es.json`,
    sha256: createHash('sha256').update(body).digest('hex'),
    bytes: body.byteLength,
    publishedAt,
    effectiveAt,
  };
  const catalog: FixtureCatalog = {
    currentVersion: version,
    versions: [{ version, languages: { es: reference } }],
  };
  return {
    body,
    reference,
    manifest: {
      schemaVersion: 1,
      documents: {
        terms: kind === 'terms' ? catalog : emptyCatalog,
        privacy: kind === 'privacy' ? catalog : emptyCatalog,
      },
    },
  };
}

async function mockManifest(page: Page, manifest: FixtureManifest): Promise<void> {
  await page.route('**/legal/manifest.json', async (route: Route): Promise<void> => {
    await route.fulfill({ json: manifest });
  });
}

async function mockEdition(
  page: Page,
  edition: LegalFixture,
  body: Buffer = edition.body,
): Promise<void> {
  await mockManifest(page, edition.manifest);
  await page.route(`**${edition.reference.url}`, async (route: Route): Promise<void> => {
    await route.fulfill({ body, contentType: 'application/json; charset=utf-8' });
  });
}

const errorMessage: string =
  'No se ha podido cargar o verificar el documento legal. Inténtalo de nuevo más tarde.';

test('should display an unpublished state for both legal pages', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  await mockManifest(page, emptyManifest);
  const kinds: readonly string[] = ['terms', 'privacy'];
  for (const kind of kinds) {
    await page.goto(`/${kind}`);
    await expect(page.getByRole('status')).toHaveText(
      'El contenido de esta página está pendiente de preparación y revisión.',
    );
    await expect(page.locator('.legal-document')).toHaveCount(0);
    await expect(page.locator('.legal-metadata')).toHaveCount(0);
    await expect(page.locator('.legal-editions')).toHaveCount(0);
  }
});

const documentKinds: readonly ('terms' | 'privacy')[] = ['terms', 'privacy'];

for (const kind of documentKinds) {
  test(`should verify and render the ${kind} document as text`, async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    const edition: LegalFixture = fixture(kind);
    await mockEdition(page, edition);
    await page.goto(`/${kind}`);
    await expect(
      page.getByRole('heading', {
        level: 1,
        name: kind === 'terms' ? 'Términos y condiciones' : 'Política de privacidad',
      }),
    ).toBeVisible();
    await expect(
      page.getByRole('heading', { level: 2, name: 'Documento sintético de prueba' }),
    ).toBeVisible();
    await expect(page.locator('.legal-metadata')).toContainText('1.0');
    await expect(page.locator('.legal-editions')).toHaveCount(0);
    await expect(page.locator('time[datetime="2020-01-01"]')).toBeVisible();
    await expect(page.locator('time[datetime="2020-01-02"]')).toBeVisible();
    await expect(page.locator('.legal-document')).toContainText('<strong>Texto literal</strong>');
    await expect(page.locator('.legal-document strong')).toHaveCount(0);
    await expect(page.locator('.legal-document li')).toHaveText([
      'Primer elemento',
      'Segundo elemento',
    ]);
    await auditAccessibility(page, `${kind}-published`);
  });
}

test('should reject altered bytes even when their length matches', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  const edition: LegalFixture = fixture();
  const changed: Buffer = Buffer.from(edition.body);
  changed[0] = 32;
  await mockEdition(page, edition, changed);
  await page.goto('/terms');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  await expect(page.locator('.legal-document')).toHaveCount(0);
});

test('should reject a document with an unexpected size', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  const edition: LegalFixture = fixture();
  await mockEdition(page, edition, Buffer.concat([edition.body, Buffer.from(' ')]));
  await page.goto('/terms');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  await expect(page.locator('.legal-document')).toHaveCount(0);
});

test('should reject an unsupported block even with a matching hash', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  const edition: LegalFixture = fixture('terms', {
    sections: [{ heading: 'Invalid', blocks: [{ type: 'html', text: '<b>Invalid</b>' }] }],
  });
  await mockEdition(page, edition);
  await page.goto('/terms');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  await expect(page.locator('.legal-document')).toHaveCount(0);
});

test('should reject a manifest reference outside the expected path', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  const edition: LegalFixture = fixture();
  const manifest: FixtureManifest = {
    schemaVersion: 1,
    documents: {
      privacy: emptyCatalog,
      terms: {
        currentVersion: '1.0',
        versions: [
          {
            version: '1.0',
            languages: { es: { ...edition.reference, url: '/legal/foreign.json' } },
          },
        ],
      },
    },
  };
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

test('should display an error if the manifest cannot be loaded', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  await page.route('**/legal/manifest.json', async (route: Route): Promise<void> => {
    await route.fulfill({ status: 503, body: 'Unavailable' });
  });
  await page.goto('/privacy');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  await expect(page.locator('.legal-document')).toHaveCount(0);
});

test('should report an unavailable version without falling back silently', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  await mockEdition(page, fixture());
  await page.goto('/terms?version=9.9');
  await expect(page.getByRole('status')).toHaveText('La versión solicitada no está disponible.');
  await expect(page.locator('.legal-document')).toHaveCount(0);
  await page.getByRole('link', { name: 'Consultar versión vigente' }).click();
  await expect(page).toHaveURL('/terms');
  await expect(page.locator('.legal-document')).toBeVisible();
});

interface LegalHistoryFixture {
  readonly manifest: FixtureManifest;
  readonly current: LegalFixture;
  readonly previous: LegalFixture;
  readonly oldest: LegalFixture;
}

function historyFixture(kind: 'terms' | 'privacy'): LegalHistoryFixture {
  const current: LegalFixture = fixture(
    kind,
    {
      sections: [
        {
          heading: 'Edición sintética vigente',
          blocks: [{ type: 'paragraph', text: 'Contenido actual.' }],
        },
      ],
    },
    '2.0',
    '2020-03-01',
    '2020-03-02',
  );
  const previous: LegalFixture = fixture(
    kind,
    {
      sections: [
        {
          heading: 'Edición sintética anterior',
          blocks: [{ type: 'paragraph', text: 'Contenido histórico.' }],
        },
      ],
    },
    '10.0',
    '2020-02-01',
    '2020-02-02',
  );
  const oldest: LegalFixture = fixture(
    kind,
    {
      sections: [
        {
          heading: 'Primera edición sintética',
          blocks: [{ type: 'paragraph', text: 'Primer contenido.' }],
        },
      ],
    },
    '1.0',
  );
  // Deliberately unsorted, with a higher-looking historical version.
  const catalog: FixtureCatalog = {
    currentVersion: '2.0',
    versions: [
      { version: '1.0', languages: { es: oldest.reference } },
      { version: '10.0', languages: { es: previous.reference } },
      { version: '2.0', languages: { es: current.reference } },
    ],
  };
  return {
    current,
    previous,
    oldest,
    manifest: {
      schemaVersion: 1,
      documents: {
        terms: kind === 'terms' ? catalog : emptyCatalog,
        privacy: kind === 'privacy' ? catalog : emptyCatalog,
      },
    },
  };
}

async function mockHistory(page: Page, history: LegalHistoryFixture): Promise<void> {
  await mockManifest(page, history.manifest);
  const editions: readonly LegalFixture[] = [history.current, history.previous, history.oldest];
  for (const edition of editions) {
    await page.route(`**${edition.reference.url}`, async (route: Route): Promise<void> => {
      await route.fulfill({ body: edition.body, contentType: 'application/json; charset=utf-8' });
    });
  }
}

for (const kind of documentKinds) {
  test(`should navigate the ${kind} history using the explicit current version`, async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    const history: LegalHistoryFixture = historyFixture(kind);
    await mockHistory(page, history);
    await page.setViewportSize({ width: 320, height: 568 });
    await page.goto(`/${kind}`);
    const navigation: Locator = page.getByRole('navigation', { name: 'Ediciones disponibles' });
    const title: Locator = page.locator('#legal-title');
    const current: Locator = navigation.getByRole('link', { name: /^Versión 2\.0/ });
    const previous: Locator = navigation.getByRole('link', { name: /^Versión 10\.0/ });
    await expect(page.getByRole('heading', { name: 'Edición sintética vigente' })).toBeVisible();
    await expect(navigation.getByRole('link')).toHaveCount(3);
    await expect(navigation.locator('.legal-edition-name')).toHaveText([
      'Versión 2.0',
      'Versión 10.0',
      'Versión 1.0',
    ]);
    await expect(current).toHaveAttribute('href', `/${kind}`);
    await expect(current).toHaveAttribute('aria-current', 'page');
    await expect(previous).toHaveAttribute('href', `/${kind}?version=10.0`);
    const fits: boolean = await navigation.getByRole('link').evaluateAll(
      (links: HTMLElement[]): boolean =>
        links.every((link: HTMLElement): boolean => {
          const bounds: DOMRect = link.getBoundingClientRect();
          return (
            bounds.width >= 44 &&
            bounds.height >= 44 &&
            bounds.left >= -0.5 &&
            bounds.right <= document.documentElement.clientWidth + 0.5
          );
        }) && document.documentElement.scrollWidth <= document.documentElement.clientWidth,
    );
    expect(fits).toBe(true);
    await auditAccessibility(page, `${kind}-current-edition`);
    await previous.focus();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(`/${kind}?version=10.0`);
    await expect(page.getByRole('heading', { name: 'Edición sintética anterior' })).toBeVisible();
    await expect(title).toBeFocused();
    await expect(previous).toHaveAttribute('aria-current', 'page');
    await expect(navigation.locator('a[aria-current]')).toHaveCount(1);
    await expect(
      page.getByText('Estás consultando una edición histórica de este documento.'),
    ).toBeVisible();
    await auditAccessibility(page, `${kind}-historical-edition`);
    await page.goBack();
    await expect(page).toHaveURL(`/${kind}`);
    await expect(page.getByRole('heading', { name: 'Edición sintética vigente' })).toBeVisible();
    await expect(current).toHaveAttribute('aria-current', 'page');
    await page.goForward();
    await expect(page).toHaveURL(`/${kind}?version=10.0`);
    await expect(page.getByRole('heading', { name: 'Edición sintética anterior' })).toBeVisible();
    await expect(previous).toHaveAttribute('aria-current', 'page');
    await page.getByRole('link', { name: 'Consultar versión vigente' }).click();
    await expect(page).toHaveURL(`/${kind}`);
    await expect(page.getByRole('heading', { name: 'Edición sintética vigente' })).toBeVisible();
  });
}

test('should allow explicit historical access without a current edition', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  const history: LegalHistoryFixture = historyFixture('terms');
  await mockHistory(page, history);
  await mockManifest(page, {
    schemaVersion: 1,
    documents: {
      privacy: emptyCatalog,
      terms: {
        currentVersion: null,
        versions: [{ version: '10.0', languages: { es: history.previous.reference } }],
      },
    },
  });
  await page.goto('/terms');
  await expect(page.getByRole('status')).toHaveText(
    'El contenido de esta página está pendiente de preparación y revisión.',
  );
  await expect(page.locator('.legal-document')).toHaveCount(0);
  const navigation: Locator = page.getByRole('navigation', { name: 'Ediciones disponibles' });
  await expect(navigation.locator('a[aria-current]')).toHaveCount(0);
  await navigation.getByRole('link', { name: /^Versión 10\.0/ }).click();
  await expect(page).toHaveURL('/terms?version=10.0');
  await expect(page.getByRole('heading', { name: 'Edición sintética anterior' })).toBeVisible();
});

test('should verify a historical document independently of the current edition', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  const history: LegalHistoryFixture = historyFixture('terms');
  await mockHistory(page, history);
  const altered: Buffer = Buffer.from(history.previous.body);
  altered[0] = 32;
  await page.route(`**${history.previous.reference.url}`, async (route: Route): Promise<void> => {
    await route.fulfill({ body: altered, contentType: 'application/json; charset=utf-8' });
  });
  await page.goto('/terms?version=10.0');
  await expect(page.getByRole('status')).toHaveText(errorMessage);
  await expect(page.locator('.legal-document')).toHaveCount(0);
  await page.getByRole('link', { name: 'Consultar versión vigente' }).click();
  await expect(page.getByRole('heading', { name: 'Edición sintética vigente' })).toBeVisible();
});

test('should cancel a pending historical request when returning to the current edition', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  const history: LegalHistoryFixture = historyFixture('terms');
  await mockHistory(page, history);
  let release: () => void = (): void => {
    throw new Error('Request gate has not been initialized');
  };
  const gate: Promise<void> = new Promise<void>((resolve: () => void): void => {
    release = resolve;
  });
  await page.route(`**${history.previous.reference.url}`, async (route: Route): Promise<void> => {
    await gate;
    // The browser may already have cancelled the intercepted request.
    await route
      .fulfill({ body: history.previous.body, contentType: 'application/json; charset=utf-8' })
      .catch((): void => {
        // A cancelled request no longer accepts a response.
      });
  });
  try {
    await page.goto('/terms');
    await expect(page.getByRole('heading', { name: 'Edición sintética vigente' })).toBeVisible();
    const pending: Promise<Request> = page.waitForRequest(
      (request: Request): boolean =>
        new URL(request.url()).pathname === history.previous.reference.url,
    );
    const failed: Promise<Request> = page.waitForEvent('requestfailed', {
      predicate: (request: Request): boolean =>
        new URL(request.url()).pathname === history.previous.reference.url,
    });
    await page
      .getByRole('navigation', { name: 'Ediciones disponibles' })
      .getByRole('link', { name: /^Versión 10\.0/ })
      .click();
    await pending;
    await expect(page.getByRole('status')).toHaveText('Cargando documento...');
    await expect(page.locator('.legal-document')).toHaveCount(0);
    await page.getByRole('link', { name: 'Consultar versión vigente' }).click();
    await expect(page).toHaveURL('/terms');
    await expect(page.getByRole('heading', { name: 'Edición sintética vigente' })).toBeVisible();
    release();
    await failed;
    await expect(page.getByRole('heading', { name: 'Edición sintética anterior' })).toHaveCount(0);
    await expect(page.getByRole('heading', { name: 'Edición sintética vigente' })).toBeVisible();
  } finally {
    release();
  }
});

test('should not load a document for a malformed version identifier', async ({
  page,
}: {
  page: Page;
}): Promise<void> => {
  const requests: string[] = [];
  page.on('request', (request: Request): void => {
    const path: string = new URL(request.url()).pathname;
    if (path.startsWith('/legal/')) {
      requests.push(path);
    }
  });
  await page.goto('/terms?version=..%2F1.0');
  await expect(page.getByRole('status')).toHaveText('La versión solicitada no está disponible.');
  await expect(page.locator('.legal-document')).toHaveCount(0);
  expect(requests).toEqual([]);
});
