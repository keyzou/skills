// proof(page, locator, label): frame the element that proves a step in magenta,
// caption it, dim the rest, hold 5 s, then remove the frame.
// tighten.py recognises the magenta frame and keeps these holds whole.
// Inline it into `explore.sh run-code` with: H=$(sed '1,/^$/d' proof.js)
// (works in any Playwright-style page whose locators have boundingBox).

async function proof(page, loc, label, holdMs = 5000) {
  await loc.scrollIntoViewIfNeeded();
  await page.waitForTimeout(500);
  const b = await loc.boundingBox();
  await page.evaluate(({ b, label }) => {
    const pad = 8, fs = Math.round(18 * Math.max(1, innerWidth / 1280));
    const d = document.createElement('div');
    d.id = 'qa-proof';
    d.style.cssText = `position:fixed;left:${b.x - pad}px;top:${b.y - pad}px;width:${b.width + 2 * pad}px;height:${b.height + 2 * pad}px;`
      + 'border:4px solid #ff00ff;border-radius:10px;z-index:2147483647;pointer-events:none;box-shadow:0 0 0 4000px rgba(0,0,0,.28)';
    const l = document.createElement('div');
    l.textContent = label;
    l.style.cssText = `position:absolute;left:-4px;${b.y > 3 * fs ? 'bottom:100%;margin-bottom:8px' : 'top:100%;margin-top:8px'};`
      + `background:#ff00ff;color:#fff;font:600 ${fs}px/1.25 sans-serif;padding:7px 12px;border-radius:7px;white-space:nowrap`;
    d.appendChild(l);
    document.body.appendChild(d);
  }, { b, label });
  await page.waitForTimeout(holdMs);
  await page.evaluate(() => document.getElementById('qa-proof')?.remove());
}
