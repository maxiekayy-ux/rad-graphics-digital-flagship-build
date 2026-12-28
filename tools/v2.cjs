const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto('http://localhost:8080/product/stag-beetle-tee/index.html', { waitUntil: 'networkidle' }); await p.waitForTimeout(800);
  await p.screenshot({ path: 'shots/v2-pdp.png' });
  await p.evaluate(() => scrollTo(0, 1e6)); await p.waitForTimeout(1200); await p.screenshot({ path: 'shots/v2-foot.png' });
  await b.close();
})();
