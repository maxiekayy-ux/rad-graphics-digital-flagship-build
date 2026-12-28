const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); 
  for (const u of ['index.html','shop/index.html','new/index.html','product/stag-beetle-tee/index.html','rad-world/index.html']) {
    const p = await b.newPage(); let bytes = 0, n = 0; const big = [];
    p.on('response', async r => { try { const l = +(r.headers()['content-length'] || 0); bytes += l; n++; if (l > 150000) big.push(r.url().split('/').slice(-2).join('/') + ' ' + Math.round(l/1024) + 'KB'); } catch {} });
    await p.goto('http://localhost:8081/' + u, { waitUntil: 'networkidle' });
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { scrollTo(0, y); await new Promise(r => setTimeout(r, 80)); } });
    await p.waitForTimeout(800);
    console.log(u.padEnd(36), Math.round(bytes/1024) + ' KB', n + ' requests', big.length ? ' big: ' + big.slice(0,6).join(', ') : '');
    await p.close(); }
  await b.close(); })();
