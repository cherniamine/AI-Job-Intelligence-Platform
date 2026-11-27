import { expect, test } from '@playwright/test';

test('the interface reports a healthy stack through the real API and database', async ({
  page,
}) => {
  const consoleErrors: string[] = [];
  page.on('console', (message) => {
    if (message.type() === 'error') consoleErrors.push(message.text());
  });

  await page.goto('/');

  await expect(page).toHaveURL(/\/system$/);
  await expect(page.getByText('Operational')).toBeVisible();
  await expect(page.getByRole('row', { name: /Database.*OK.*PostgreSQL/ })).toBeVisible();
  await expect(page.getByRole('row', { name: /Vector extension.*OK.*pgvector/ })).toBeVisible();
  await expect(page.getByRole('row', { name: /Schema migrations.*OK/ })).toBeVisible();
  expect(consoleErrors).toEqual([]);
});
