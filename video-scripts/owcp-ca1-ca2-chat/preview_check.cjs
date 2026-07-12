const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const proj = 'C:\\Users\\holme\\skill\\videos\\owcp-ca1-ca2-chat';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(proj, 'index.html').replace(/\\/g, '/'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);

  const times = [1, 30, 61, 89, 111, 134, 149, 170];
  for (const t of times) {
    await page.evaluate((tt) => { window.__timelines.main.seek(tt, false); }, t);
    await page.waitForTimeout(120);
    await page.screenshot({ path: path.join(proj, 'verify', `chk_${t}s.png`) });
  }
  console.log('preview screenshots written for', times.join(', '));
  await browser.close();
})();
