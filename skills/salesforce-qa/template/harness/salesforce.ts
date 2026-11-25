// Generic harness for recette replays on Salesforce Lightning.
// Specs import { test, expect, step } from here instead of '@playwright/test'.
import { test as base, expect, type Page } from '@playwright/test';
import { execFileSync } from 'child_process';
import fs from 'fs';
import os from 'os';
import path from 'path';
import { project } from './project';

export const ORG = process.env.SF_ORG || project.org;
const FILM = process.env.FILM === '1';

function sf(args: string[]): any {
  let out: string;
  try {
    out = execFileSync('sf', [...args, '--json'], {
      encoding: 'utf8', maxBuffer: 64 * 1024 * 1024,
      env: { ...process.env, FORCE_COLOR: '0', NO_COLOR: '1', SF_DISABLE_AUTOUPDATE: 'true' },
    });
  } catch (e: any) {
    out = String(e.stdout || '');
    if (!out.includes('{')) throw e;
  }
  // sf may print warnings before the JSON document: parse from its first line starting with "{".
  const json = JSON.parse(out.slice(out.search(/^\{/m)));
  if (json.status !== 0) throw new Error(`sf ${args[0]} ${args[1]} failed: ${json.message}`);
  return json.result;
}

/** Refuse anything that is not a sandbox: replays write test data. */
let sandboxChecked = false;
function assertSandbox() {
  if (sandboxChecked) return;
  const org = sf(['data', 'query', '-o', ORG, '-q', 'SELECT IsSandbox FROM Organization']).records[0];
  if (!org.IsSandbox) throw new Error(`${ORG} is not a sandbox: replays run in sandboxes only`);
  sandboxChecked = true;
}

/** Run anonymous Apex; returns the JSON it printed with System.debug('RESULT:' + JSON.serialize(...)). */
export function apex(code: string): any {
  assertSandbox();
  const file = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'apex-')), 'run.apex');
  fs.writeFileSync(file, code);
  const result = sf(['apex', 'run', '-o', ORG, '-f', file]);
  if (!result.success) throw new Error(`Apex failed: ${result.compileProblem || result.exceptionMessage}`);
  const m = String(result.logs).match(/RESULT:(\{.*\}|\[.*\])/);
  return m ? JSON.parse(m[1]) : null;
}

/** Read-only SOQL: prepares a step (find an Id) or adds a check after the on-screen one, never replaces it. */
export function soql(query: string): any[] {
  return sf(['data', 'query', '-o', ORG, '-q', query]).records;
}

/** Open a fresh admin session (the sf CLI user) through a one-time frontdoor URL, which is never logged or printed. */
async function adminSession(page: Page) {
  await page.goto(sf(['org', 'open', '-o', ORG, '--url-only']).url, { waitUntil: 'domcontentloaded' });
  await page.waitForURL(/lightning\.force\.com\/(lightning|one)/, { timeout: 90_000 });
}

let currentCaption = '';
const LOGIN_AS_BANNER = (name: string) => new RegExp(`(Connecté en tant que|Logged in as) ${name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`, 'i');

export class SalesforceSession {
  constructor(public page: Page) {}

  get origin(): string {
    return new URL(this.page.url()).origin;
  }

  /** Open a record or Lightning path and wait until `readyText` is visible. */
  async open(pathOrUrl: string, readyText?: string | RegExp) {
    const url = pathOrUrl.startsWith('http') ? pathOrUrl : this.origin + pathOrUrl;
    await this.page.goto(url, { waitUntil: 'domcontentloaded' });
    if (readyText) await this.waitText(readyText);
  }

  /** Wait for visible text, case-insensitive (Lightning renders some headings in capitals). */
  async waitText(text: string | RegExp, timeout = 60_000) {
    const re = text instanceof RegExp ? new RegExp(text.source, text.flags.includes('i') ? text.flags : text.flags + 'i')
      : new RegExp(text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'i');
    await this.page.getByText(re).first().waitFor({ state: 'visible', timeout });
  }

  /** Become `userName` (the User's full name) with Login As, in the same page so the video continues. */
  async loginAs(userName: string) {
    const users = soql(`SELECT Id FROM User WHERE Name = '${userName.replace(/'/g, "\\'")}' AND IsActive = true`);
    if (users.length !== 1) throw new Error(`Login As: ${users.length} active users named ${userName}`);
    const orgId = soql('SELECT Id FROM Organization')[0].Id;
    const home = encodeURIComponent('/lightning/page/home');
    for (let attempt = 1; ; attempt++) {
      if (attempt > 1) {
        await adminSession(this.page);
        await this.page.goto(`${this.origin}/lightning/r/User/${users[0].Id}/view`, { waitUntil: 'domcontentloaded' });
        await this.page.getByRole('heading', { name: /\S/ }).first().waitFor({ state: 'visible', timeout: 60_000 });
        if (await this.page.getByText(LOGIN_AS_BANNER(userName)).count()) throw new Error(`Login As ${userName}: could not get back to the admin session before retrying`);
      }
      await this.page.goto(`${this.origin}/servlet/servlet.su?oid=${orgId}&suorgadminid=${users[0].Id}&retURL=${home}&targetURL=${home}`, { waitUntil: 'domcontentloaded' });
      await this.page.waitForURL(/\/lightning\/page\/home/, { timeout: 30_000 }).catch(() => this.page.goto(`${this.origin}/lightning/page/home`, { waitUntil: 'domcontentloaded' }));
      await this.page.waitForURL(/\/lightning\/page\/home/, { timeout: 60_000 });
      await this.page.getByRole('searchbox').or(this.page.getByRole('button', { name: /^(Rechercher|Search)/ })).first().waitFor({ timeout: 60_000 });
      await this.page.goto(`${this.origin}/lightning/r/User/${users[0].Id}/view`, { waitUntil: 'domcontentloaded' });
      if (await this.page.getByText(LOGIN_AS_BANNER(userName)).first().waitFor({ state: 'visible', timeout: 20_000 }).then(() => true, () => false)) return;
      if (attempt === 3) throw new Error(`Login As ${userName}: the banner never showed after 3 attempts (still the admin session)`);
    }
  }

  /** The Login As banner shows on record pages (not always on Home): call it after opening a record. */
  async expectLoggedInAs(userName: string) {
    await expect(this.page.getByText(LOGIN_AS_BANNER(userName)).first()).toBeVisible({ timeout: 30_000 });
  }

  /** Leave Login As: back to the admin session the replay started with. */
  async backToAdmin() {
    const link = this.page.getByRole('link', { name: /(Se déconnecter en tant que|Log out as)/i });
    if (await link.count()) {
      await link.first().click();
      await this.page.waitForLoadState('domcontentloaded');
    }
    const lightning = this.origin.replace(/\.my\.salesforce\.com$/, '.lightning.force.com');
    await this.page.goto(lightning + '/lightning/page/home', { waitUntil: 'domcontentloaded' });
    // Leaving Login As sometimes ends the admin session too (measured 25/11: 1 run in 3): open a fresh one.
    if (!/\/lightning\//.test(this.page.url()) || await this.page.getByRole('button', { name: /Se connecter|Log In/ }).count()) {
      await adminSession(this.page);
    }
    await expect(this.page.getByText(/(Connecté en tant que|Logged in as) /i)).toHaveCount(0, { timeout: 60_000 });
  }
}

/**
 * One scenario step: shows "REC-xx · étape n — label" over the page for the video,
 * runs `body` inside test.step (so the report names the step), then holds 2 s when FILM=1.
 */
export async function step(label: string, body: () => Promise<void>) {
  currentCaption = label;
  await base.step(label, body);
  if (FILM) await new Promise((r) => setTimeout(r, 2000));
}

export const test = base.extend<{ sf: SalesforceSession }>({
  sf: async ({ page, context }, use) => {
    assertSandbox();
    // Caption overlay, redrawn on every top-level document (Lightning, Setup, servlet pages).
    await context.exposeFunction('__recetteCaption', () => currentCaption);
    await context.addInitScript(() => {
      if (window.top !== window) return;
      const draw = async () => {
        const text = await (window as any).__recetteCaption?.();
        let el = document.getElementById('__recette_caption');
        if (!text) { el?.remove(); return; }
        if (!el) {
          el = document.createElement('div');
          el.id = '__recette_caption';
          el.setAttribute('aria-hidden', 'true');
          el.style.cssText = 'position:fixed;left:12px;bottom:12px;z-index:2147483647;max-width:70%;padding:6px 10px;border-radius:6px;background:rgba(18,18,18,.85);color:#fff;font:600 14px/1.3 system-ui,sans-serif;pointer-events:none';
          (document.body || document.documentElement).appendChild(el);
        }
        el.textContent = text;
      };
      document.addEventListener('DOMContentLoaded', draw);
      setInterval(draw, 500);
    });
    await adminSession(page);
    await use(new SalesforceSession(page));
    currentCaption = '';
  },
});

export { expect };
