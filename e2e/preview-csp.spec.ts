import { expect, test, type Page, type Response, type Route } from '@playwright/test';

interface CspViolation {
  readonly directive: string;
  readonly blockedURI: string;
  readonly disposition: string;
}

declare global {
  interface Window {
    readonly voidCspViolations: CspViolation[];
  }
}

async function observeViolations(page: Page): Promise<void> {
  await page.addInitScript((): void => {
    const violations: CspViolation[] = [];

    Object.defineProperty(window, 'voidCspViolations', {
      value: violations,
    });

    document.addEventListener(
      'securitypolicyviolation',
      (event: SecurityPolicyViolationEvent): void => {
        violations.push({
          directive: event.effectiveDirective,
          blockedURI: event.blockedURI,
          disposition: event.disposition,
        });
      },
    );
  });
}

async function readViolations(page: Page): Promise<CspViolation[]> {
  return page.evaluate((): CspViolation[] => window.voidCspViolations);
}

test.describe('Void Universe preview CSP', (): void => {
  test.skip(
    process.env['VOID_E2E_ARTIFACT'] !== '1',
    'CSP enforcement requires the compiled preview server',
  );

  test('should render public routes without CSP violations', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await observeViolations(page);

    const response: Response | null = await page.goto('/');

    expect(response?.status()).toBe(200);

    expect(response?.headers()['content-security-policy']).toContain("default-src 'none'");

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'El universo está por descubrir.',
      }),
    ).toBeVisible();

    await expect(page.locator('main section[id]')).toHaveCount(7);

    for (const section of await page.locator('main section[id]').all()) {
      await section.scrollIntoViewIfNeeded();
    }

    await page.evaluate(async (): Promise<void> => {
      await document.fonts.ready;
    });

    expect(await readViolations(page)).toEqual([]);

    for (const path of ['/terms', '/privacy']) {
      const legalResponse: Response | null = await page.goto(path);

      expect(legalResponse?.status()).toBe(200);

      await expect(page.locator('#legal-title')).toBeVisible();

      await expect(page.locator('.legal-content')).not.toContainText('Cargando documento...');

      await expect(page.locator('.legal-content')).not.toContainText(
        'No se ha podido cargar o verificar el documento legal.',
      );

      expect(await readViolations(page)).toEqual([]);
    }

    const notFoundResponse: Response | null = await page.goto('/unknown-route');

    expect(notFoundResponse?.status()).toBe(404);

    await expect(
      page.getByRole('heading', {
        level: 1,
        name: 'Página no encontrada',
      }),
    ).toBeVisible();

    expect(await readViolations(page)).toEqual([]);
  });

  test('should block inline scripts and event handlers', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await observeViolations(page);
    await page.goto('/');

    await expect(page.getByRole('heading', { level: 1 })).toBeVisible();

    await page.evaluate((): void => {
      const script: HTMLScriptElement = document.createElement('script');

      script.textContent = 'document.documentElement.setAttribute("data-csp-inline", "executed");';

      document.head.appendChild(script);

      const button: HTMLButtonElement = document.createElement('button');

      button.setAttribute(
        'onclick',
        'document.documentElement.setAttribute("data-csp-event", "executed");',
      );

      document.body.appendChild(button);
      button.click();
      button.remove();
      script.remove();
    });

    await expect
      .poll(async (): Promise<string[]> => {
        const violations: CspViolation[] = await readViolations(page);

        return violations
          .filter((violation: CspViolation): boolean => violation.disposition === 'enforce')
          .map((violation: CspViolation): string => violation.directive)
          .sort();
      })
      .toEqual(['script-src-attr', 'script-src-elem']);

    expect(await page.locator('html').getAttribute('data-csp-inline')).toBeNull();

    expect(await page.locator('html').getAttribute('data-csp-event')).toBeNull();
  });

  test('should block external scripts and connections', async ({
    page,
  }: {
    page: Page;
  }): Promise<void> => {
    await observeViolations(page);

    const externalRequests: string[] = [];

    await page.route('https://csp-probe.invalid/**', async (route: Route): Promise<void> => {
      externalRequests.push(route.request().url());

      await route.fulfill({
        status: 200,
        contentType: 'application/javascript',
        headers: {
          'access-control-allow-origin': '*',
        },
        body: 'document.documentElement.setAttribute("data-csp-external", "executed");',
      });
    });

    await page.goto('/');

    await expect(page.getByRole('heading', { level: 1 })).toBeVisible();

    await page.evaluate(async (): Promise<void> => {
      const script: HTMLScriptElement = document.createElement('script');

      script.src = 'https://csp-probe.invalid/probe.js';
      document.head.appendChild(script);

      try {
        await fetch('https://csp-probe.invalid/probe.json');
      } catch {
        // The enforced CSP is expected to reject the request.
      }
    });

    await expect
      .poll(async (): Promise<string[]> => {
        const violations: CspViolation[] = await readViolations(page);

        return violations
          .filter((violation: CspViolation): boolean => violation.disposition === 'enforce')
          .map((violation: CspViolation): string => violation.directive)
          .sort();
      })
      .toEqual(['connect-src', 'script-src-elem']);

    expect(externalRequests).toEqual([]);

    expect(await page.locator('html').getAttribute('data-csp-external')).toBeNull();
  });
});
