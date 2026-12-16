import AxeBuilder from '@axe-core/playwright';
import { expect, test, type Page } from '@playwright/test';

export default async function auditAccessibility(page: Page, label: string): Promise<void> {
  const result: Awaited<ReturnType<AxeBuilder['analyze']>> = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();

  await test.info().attach(`accessibility-${label}`, {
    body: JSON.stringify(
      {
        violations: result.violations,
        incomplete: result.incomplete,
      },
      null,
      2,
    ),
    contentType: 'application/json',
  });

  console.log(
    `[Accessibility: ${label}] ` +
      `${result.violations.length} violations, ` +
      `${result.incomplete.length} rules requiring review`,
  );

  if (result.incomplete.length > 0) {
    console.log(JSON.stringify(result.incomplete, null, 2));
  }

  expect(result.violations).toEqual([]);
}
