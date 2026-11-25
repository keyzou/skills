import { defineConfig } from '@playwright/test';
import { project } from './harness/project';

// Recette replays against a Salesforce sandbox (org alias: harness/project.ts or SF_ORG).
// One worker: replays share the org and its test data. FILM=1 holds 2 s after each step.
export default defineConfig({
  testDir: './specs',
  timeout: 10 * 60_000,
  expect: { timeout: 30_000 },
  workers: 1,
  fullyParallel: false,
  retries: 0,
  reporter: [['list'], ['json', { outputFile: 'results/last-run.json' }], ['html', { outputFolder: 'results/html', open: 'never' }]],
  outputDir: 'results/artifacts',
  use: {
    browserName: 'chromium',
    headless: true,
    viewport: { width: 1280, height: 800 },
    locale: project.locale,
    timezoneId: project.timezoneId,
    video: { mode: 'on', size: { width: 1280, height: 800 } },
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
    actionTimeout: 30_000,
    navigationTimeout: 90_000,
  },
});
