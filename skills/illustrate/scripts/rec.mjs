#!/usr/bin/env node
// Record a short scripted interaction on a web page as MP4, using Chromium's screencast and system ffmpeg
// (Playwright's own recordVideo needs a separate ffmpeg download).
// Usage: rec.mjs <url> <out.mp4> [--width 1200] [--height 800] [--dark] -- <step>...
//   steps, run in order:  wait:MS  click:SEL  hover:SEL  type:SEL=TEXT  press:KEY  scroll:PX  mark:SEL
//   SEL is a Playwright selector (CSS plus :has-text("…"), :text-is("…"), :visible).
import { createRequire } from 'node:module';
import { homedir, tmpdir } from 'node:os';
import { mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { execFileSync } from 'node:child_process';
const require = createRequire(import.meta.url);
const pw = require(`${homedir()}/.local/share/mise/installs/npm-playwright/latest/node_modules/playwright`);

const argv = process.argv.slice(2), sep = argv.indexOf('--');
const args = sep > -1 ? argv.slice(0, sep) : argv, steps = sep > -1 ? argv.slice(sep + 1) : [];
const [url, out] = args;
if (!url || !out) { console.error('usage: rec.mjs <url> <out.mp4> [--width N] [--height N] [--dark] -- wait:MS click:SEL type:SEL=TEXT press:KEY scroll:PX hover:SEL mark:SEL'); process.exit(2); }
const opt = (n, d) => { const i = args.indexOf(n); return i > -1 ? args[i + 1] : d; };
const width = +opt('--width', 1200), height = +opt('--height', 800);

const browser = await pw.chromium.launch({ executablePath: process.env.SHOT_CHROMIUM || '/usr/bin/chromium' });
const page = await browser.newPage({ viewport: { width, height }, colorScheme: args.includes('--dark') ? 'dark' : 'light' });
await page.goto(url, { waitUntil: 'networkidle' });

const dir = process.env.REC_TMP || mkdtempSync(join(tmpdir(), 'rec-'));
const frames = [];
const cdp = await page.context().newCDPSession(page);
cdp.on('Page.screencastFrame', async f => {
  const file = join(dir, `f${String(frames.length).padStart(5, '0')}.jpg`);
  writeFileSync(file, Buffer.from(f.data, 'base64'));
  frames.push({ file, t: f.metadata.timestamp });
  await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {});
});
await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 85, maxWidth: width, maxHeight: height, everyNthFrame: 1 });
await page.waitForTimeout(500);

const vis = s => page.locator(s).filter({ visible: true }).first();
for (const step of steps) {
  const i = step.indexOf(':'), kind = step.slice(0, i), arg = step.slice(i + 1);
  if (kind === 'wait') await page.waitForTimeout(+arg);
  else if (kind === 'click') await vis(arg).click();
  else if (kind === 'hover') await vis(arg).hover();
  else if (kind === 'type') { const j = arg.lastIndexOf('='); await vis(arg.slice(0, j)).pressSequentially(arg.slice(j + 1), { delay: 60 }); }
  else if (kind === 'press') await page.keyboard.press(arg);
  else if (kind === 'scroll') await page.mouse.wheel(0, +arg);
  else if (kind === 'mark') await vis(arg).evaluate(e => { e.style.outline = '3px solid #e5484d'; e.style.outlineOffset = '4px'; });
  else { console.error(`unknown step: ${step}`); process.exit(2); }
  await page.waitForTimeout(250);   // let the frame after each step land
}
await page.waitForTimeout(600);
await cdp.send('Page.stopScreencast');
await browser.close();
if (frames.length < 2) { console.error(`error: only ${frames.length} frame(s) captured`); process.exit(1); }

// Screencast frames arrive only when the page repaints: hold each frame for its real duration.
const list = frames.map((f, k) => `file '${f.file}'\nduration ${Math.max(0.04, ((frames[k + 1]?.t ?? f.t + 0.6) - f.t)).toFixed(3)}`).join('\n')
  + `\nfile '${frames.at(-1).file}'\n`;
writeFileSync(join(dir, 'list.txt'), list);
execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', join(dir, 'list.txt'),
  '-vf', 'fps=24,scale=trunc(iw/2)*2:trunc(ih/2)*2', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]);
if (!process.env.REC_TMP) rmSync(dir, { recursive: true, force: true });
console.log(`${out} (${frames.length} frames)`);
