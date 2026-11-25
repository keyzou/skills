// Harness smoke test: admin session opens, and Login As works when SMOKE_USER names an active user.
import { test, expect, step } from '../harness/salesforce';

test('harness smoke', async ({ sf, page }) => {
  await step('SMOKE · étape 1 — session admin', async () => {
    await sf.open('/lightning/page/home');
    await expect(page.getByRole('searchbox').or(page.getByRole('button', { name: /^(Rechercher|Search)/ })).first()).toBeVisible();
  });
  const user = process.env.SMOKE_USER;
  if (!user) return;
  await step(`SMOKE · étape 2 — Login As ${user}`, async () => {
    await sf.loginAs(user);
    await sf.open('/lightning/o/Account/home');
    await sf.expectLoggedInAs(user);
  });
  await step('SMOKE · étape 3 — retour admin', async () => {
    await sf.backToAdmin();
  });
});
