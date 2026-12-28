const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('requestfailed', r => errs.push('FAILED ' + r.url()));
  const bad = []; p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url()); });
  await p.goto('http://localhost:8080/index.html', { waitUntil: 'networkidle' }); await p.waitForTimeout(1500);
  await p.screenshot({ path: 'shots/rec-home.png' });
  await p.goto('http://localhost:8080/product/stag-beetle-tee/index.html', { waitUntil: 'networkidle' }); await p.waitForTimeout(800);
  await p.screenshot({ path: 'shots/rec-pdp.png' });
  console.log('errors:', errs.join(' | ') || 'none'); console.log('bad responses:', bad.join(' | ') || 'none'); await b.close();
})();
