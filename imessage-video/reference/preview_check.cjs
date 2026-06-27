// Fast pre-render check: load index.html, seek the GSAP timeline, screenshot key moments.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const proj = 'C:\\Users\\holme\\skill\\videos\\heating-pad-chat';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(proj, 'index.html').replace(/\\/g, '/'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);

  const times = [1, 12, 22, 39, 50, 82, 99, 110, 117];
  for (const t of times) {
    await page.evaluate((tt) => {
      const tl = window.__timelines.main;
      tl.seek(tt, false); // seek WITH events so sets/tweens apply
    }, t);
    await page.waitForTimeout(120);
    await page.screenshot({ path: path.join(proj, 'verify', `chk_${t}s.png`) });
  }
  console.log('preview screenshots written for', times.join(', '));
  await browser.close();
})();
