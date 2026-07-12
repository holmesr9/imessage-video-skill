const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const proj = 'C:\\\\Users\\\\holme\\\\skill\\\\videos\\\\rto-mental-health-chat';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.join(proj, 'measure.html').replace(/\\/g, '/'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const layout = await page.evaluate(() => {
    const scroll = document.getElementById('chat-scroll');
    return Array.from(scroll.querySelectorAll('.message-row')).map(r => ({
      id: r.id, top: r.offsetTop, height: r.offsetHeight, bottom: r.offsetTop + r.offsetHeight
    }));
  });
  fs.writeFileSync(path.join(proj, 'layout.json'), JSON.stringify(layout, null, 2));
  console.log('Measured', layout.length, 'rows');
  await browser.close();
})();