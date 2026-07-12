// Measure real layout of each message-row using Playwright + the same Chromium HyperFrames renders with.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const proj = 'C:\\Users\\holme\\skill\\videos\\heating-pad-chat';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.join(proj, 'measure.html').replace(/\\/g, '/'));
  // Wait for fonts to settle so wrapping is accurate
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);

  const layout = await page.evaluate(() => {
    const scroll = document.getElementById('chat-scroll');
    const rows = Array.from(scroll.querySelectorAll('.message-row'));
    return rows.map((r) => ({
      id: r.id,
      top: r.offsetTop,          // top edge relative to chat-scroll
      height: r.offsetHeight,    // real rendered height (post-wrap)
      bottom: r.offsetTop + r.offsetHeight,
    }));
  });

  fs.writeFileSync(path.join(proj, 'layout.json'), JSON.stringify(layout, null, 2));
  console.log('Measured', layout.length, 'rows. Total content height:', layout[layout.length - 1].bottom + 40);
  layout.forEach((l) => console.log(`  ${l.id}: top=${l.top} h=${l.height} bottom=${l.bottom}`));
  await browser.close();
})();
