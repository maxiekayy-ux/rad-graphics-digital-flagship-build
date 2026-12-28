const { chromium } = require('playwright');
const fs = require('fs');
const axeSrc = fs.readFileSync('/tmp/claude-0/s/779834628120/scratchpad/axe/node_modules/axe-core/axe.min.js', 'utf8');
const pages = [
  'index.html', 'shop/index.html', 'new/index.html', 'collections/index.html', 'collections/christmas/index.html', 'collections/off-air/index.html',
  'product/off-air-tee/index.html', 'product/stag-beetle-tee/index.html', 'product/bad-influence-club-tee/index.html', 'archive/index.html', 'archive/registration-marks/index.html',
  'rad-world/index.html', 'rad-world/print-run/index.html', 'about/index.html', 'lookbook/index.html', 'checkout/index.html', 'search/index.html', 'help/index.html', 'legal/index.html', 'account/index.html', '404.html', 'secret/index.html',
];
(async () => {
  const b = await chromium.launch();
  const agg = {};
  for (const [label, vp, mobile] of [['desktop', { width: 1440, height: 900 }, false], ['mobile', { width: 390, height: 844 }, true]]) {
    const ctx = await b.newContext({ viewport: vp, isMobile: mobile, hasTouch: mobile });
    for (const u of pages) {
      const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', e => errs.push(e.message));
      await p.goto('http://localhost:8081/' + u, { waitUntil: 'networkidle' }); await p.waitForTimeout(500);
      await p.evaluate(() => document.querySelectorAll('[data-reveal],[data-wipe],.lines').forEach(e => e.classList.add('is-in'))); await p.waitForTimeout(1800);
      await p.waitForTimeout(2500);await p.addScriptTag({ content: axeSrc });
      const res = await p.evaluate(async () => {
        const r = await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa', 'best-practice'] });
        const seo = {
          title: document.title, tlen: document.title.length,
          desc: document.querySelector('meta[name=description]')?.content?.length || 0,
          h1: document.querySelectorAll('h1').length,
          ogimg: !!document.querySelector('meta[property="og:image"]'),
          canon: document.querySelector('link[rel=canonical]')?.href,
          imgNoAlt: [...document.querySelectorAll('img:not([alt])')].length,
          overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
        };
        return { v: r.violations.map(v => ({ id: v.id, impact: v.impact, n: v.nodes.length, sample: v.nodes[0].target.join(' ').slice(0, 90), help: v.help })), seo };
      });
      const key = label + ' ' + u;
      agg[key] = { errs, ...res };
      await p.close();
    }
    await ctx.close();
  }
  fs.writeFileSync('/tmp/claude-0/s/779834628120/scratchpad/audit2.json', JSON.stringify(agg, null, 1));
  // summarise violations by id
  const byId = {};
  for (const [k, r] of Object.entries(agg)) for (const v of r.v) { (byId[v.id] ||= { impact: v.impact, help: v.help, pages: new Set(), n: 0, sample: v.sample }); byId[v.id].pages.add(k); byId[v.id].n += v.n; }
  for (const [id, o] of Object.entries(byId).sort((a, b) => b[1].n - a[1].n)) console.log(`${o.impact?.padEnd(9)} ${id} ×${o.n} on ${o.pages.size} page-views — ${o.help} — e.g. ${o.sample}`);
  console.log('--- SEO/structure');
  for (const [k, r] of Object.entries(agg)) if (k.startsWith('desktop')) console.log(k.replace('desktop ', '').padEnd(46), 'title', r.seo.tlen, 'desc', r.seo.desc, 'h1', r.seo.h1, 'og:image', r.seo.ogimg, 'noAlt', r.seo.imgNoAlt, r.errs.length ? 'ERR ' + r.errs[0] : '');
  console.log('mobile overflow:', Object.entries(agg).filter(([k, r]) => k.startsWith('mobile') && r.seo.overflow).map(([k]) => k).join(', ') || 'none');
  await b.close();
})();
