const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1600,height:1200}});
await p.goto('http://localhost:8081/lookbook/index.html',{waitUntil:'networkidle'});
const items=await p.$$eval('.lb',a=>a.map((e,i)=>({i,slug:e.getAttribute('href').split('/')[2],col:e.textContent.trim().split('·').pop().trim().toLowerCase()})));
const pick={};for(const it of items){if(!pick[it.slug]||it.col==='cream')pick[it.slug]=it;}
const meta={};
for(const slug of Object.keys(pick)){
  const i=pick[slug].i;
  const info=await p.evaluate(i=>{
    const src=document.querySelectorAll('.lb__fig figure')[i];
    const portrait=src.classList.contains('mock--portrait');
    const cy=parseFloat(src.style.getPropertyValue('--cy'))||0.45;
    const W=portrait?1024:1536;
    document.getElementById('og-stage')?.remove();
    const st=document.createElement('div');st.id='og-stage';st.style.cssText=`position:fixed;left:0;top:0;width:${W}px;z-index:99999;background:#fff`;
    const f=src.cloneNode(true);f.classList.remove('mock--crop');f.style.position='relative';f.style.inset='auto';
    for(const im of f.querySelectorAll('img'))im.loading='eager';
    st.appendChild(f);document.body.appendChild(st);return {portrait,cy,W};
  },i);
  await p.waitForTimeout(500);
  const st=await p.$('#og-stage');
  await st.screenshot({path:`shots/og2-${slug}.png`});
  meta[slug]=info;
}
fs.writeFileSync('shots/og2.json',JSON.stringify(meta));
console.log(Object.keys(meta).length);await b.close();})();
