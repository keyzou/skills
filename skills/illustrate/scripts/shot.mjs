#!/usr/bin/env node
// Screenshot a web page, or one element of it, with optional highlight boxes.
// Usage: shot.mjs <url> <out.png> [--el CSS] [--mark CSS]... [--width 1200] [--height 800]
//                 [--dark] [--pad 24] [--full] [--wait ms] [--click CSS]... [--redact CSS]...
//   --el    crop to this element (plus --pad px around it)
//   --mark  draw a box around each matching element before capture (repeatable)
//   --full  capture the whole page instead of the viewport
//   --redact cover each matching element with an opaque box: emails, tokens, names (repeatable)
//   --click click this element first, e.g. a tab or an accordion (repeatable, in order)
import { createRequire } from 'node:module';
import { homedir } from 'node:os';
const require = createRequire(import.meta.url);
const pw = require(`${homedir()}/.local/share/mise/installs/npm-playwright/latest/node_modules/playwright`);

const args = process.argv.slice(2);
const [url, out] = args;
if (!url || !out) { console.error('usage: shot.mjs <url> <out.png> [--el CSS] [--mark CSS]... [--width N] [--height N] [--dark] [--pad N] [--full] [--wait ms] [--click CSS]... [--redact CSS]...'); process.exit(2); }
const opt = (name, dflt) => { const i = args.indexOf(name); return i > -1 ? args[i + 1] : dflt; };
const marks = args.flatMap((a, i) => (a === '--mark' ? [args[i + 1]] : []));
const width = +opt('--width', 1200), height = +opt('--height', 800), pad = +opt('--pad', 24);

// System Chromium: survives Playwright updates that leave ~/.cache/ms-playwright behind.
const browser = await pw.chromium.launch({ executablePath: process.env.SHOT_CHROMIUM || '/usr/bin/chromium' });
const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2,
  colorScheme: args.includes('--dark') ? 'dark' : 'light' });
await page.goto(url, { waitUntil: 'networkidle' });
for (const sel of args.flatMap((a, i) => (a === '--click' ? [args[i + 1]] : []))) {
  await page.locator(sel).filter({ visible: true }).first().click();
}
await page.waitForTimeout(+opt('--wait', 300));
// Sticky and fixed bars repeat over stitched full-page and element captures: pin them in place.
if (args.includes('--full') || opt('--el')) await page.evaluate(() => {
  for (const e of document.querySelectorAll('*')) {
    const p = getComputedStyle(e).position;
    if (p === 'sticky' || p === 'fixed') e.style.position = p === 'fixed' ? 'absolute' : 'static';
  }
});
// Marks are overlay boxes, not outlines: outlines get clipped on table rows and overflow:hidden parents.
const overlay = (sel, style) => page.locator(sel).evaluateAll((els, style) => els.map(e => {
  const r = e.getBoundingClientRect(), box = document.createElement('div');
  Object.assign(box.style, { position: 'absolute', left: `${r.left + scrollX - 4}px`, top: `${r.top + scrollY - 4}px`,
    width: `${r.width + 8}px`, height: `${r.height + 8}px`, borderRadius: '6px', boxSizing: 'border-box',
    pointerEvents: 'none', zIndex: 2147483647 }, style);
  document.body.appendChild(box);
}).length, style);
const list = name => args.flatMap((a, i) => (a === name ? [args[i + 1]] : []));
for (const sel of list('--redact')) {
  // A redaction that matches nothing must stop the capture: the secret would ship.
  if (!(await overlay(sel, { background: '#1f2937' }))) { console.error(`error: --redact matched nothing: ${sel}`); process.exit(1); }
}
for (const sel of marks) {
  if (!(await overlay(sel, { border: '3px solid #e5484d' }))) console.error(`warn: --mark matched nothing: ${sel}`);
}
const el = opt('--el');
if (el) {
  const all = page.locator(el), loc = all.filter({ visible: true }).first();
  if (!(await loc.count())) {
    console.error(`error: --el matched ${await all.count()} element(s), none visible. A closed tab or accordion? Open it with --click.`);
    process.exit(1);
  }
  await loc.scrollIntoViewIfNeeded();
  const b = await loc.boundingBox();
  if (!b) { console.error(`error: --el matched nothing visible: ${el}`); process.exit(1); }
  const vp = await page.evaluate(() => ({ x: scrollX, y: scrollY }));
  await page.screenshot({ path: out, fullPage: true, clip: {
    x: Math.max(0, b.x + vp.x - pad), y: Math.max(0, b.y + vp.y - pad), width: b.width + 2 * pad, height: b.height + 2 * pad } });
} else {
  await page.screenshot({ path: out, fullPage: args.includes('--full') });
}
await browser.close();
console.log(out);
