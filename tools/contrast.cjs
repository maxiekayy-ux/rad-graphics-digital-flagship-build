const { chromium } = require('playwright'); const fs = require('fs');
const axeSrc = fs.readFileSync('axe/node_modules/axe-core/axe.min.js', 'utf8');
(async () => {
  const b = await chromium.launch(); const groups = {};
  for (const [vp, mobile] of [[{ width: 1440, height: 900 }, false], [{ width: 390, height: 844 }, true]]) {
    const ctx = await b.newContext({ viewport: vp, isMobile: mobile });
    for (const u of ['index.html', 'shop/index.html', 'product/off-air-tee/index.html', 'collections/christmas/index.html', 'rad-world/index.html', 'archive/index.html', 'checkout/index.html']) {
      const p = await ctx.newPage(); await p.goto('http://localhost:8080/' + u, { waitUntil: 'networkidle' }); await p.waitForTimeout(400);
      await p.evaluate(() => document.querySelectorAll('[data-reveal],[data-wipe],.lines').forEach(e => e.classList.add('is-in')));
      await p.addScriptTag({ content: axeSrc });
      const r = await p.evaluate(async () => { const x = await axe.run(document, { runOnly: ['color-contrast'] }); return x.violations.flatMap(v => v.nodes.map(n => { const d = n.any[0]?.data || {}; const el = document.querySelector(n.target.join(',')); return { fg: d.fgColor, bg: d.bgColor, ratio: d.contrastRatio, size: d.fontSize, cls: (el?.className?.baseVal ?? el?.className ?? '').toString().slice(0, 40), tag: el?.tagName, par: (el?.closest('[class]')?.className || '').toString().slice(0, 30), txt: (el?.textContent || '').trim().slice(0, 24) }; })); });
      for (const n of r) { const k = `${n.fg} on ${n.bg} (${n.ratio}) [${n.tag}.${n.cls}] ex:"${n.txt}"`; groups[k] = (groups[k] || 0) + 1; }
      await p.close();
    }
    await ctx.close();
  }
  Object.entries(groups).sort((a, b) => b[1] - a[1]).slice(0, 22).forEach(([k, n]) => console.log(n, k));
  await b.close();
})();
