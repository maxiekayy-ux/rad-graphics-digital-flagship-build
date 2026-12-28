const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1200,height:1500}});
await p.goto('http://localhost:8081/lookbook/index.html',{waitUntil:'networkidle'});
const items=await p.$$eval('.lb',a=>a.map((e,i)=>({i,slug:e.getAttribute('href').split('/')[2],col:e.textContent.trim().split('·').pop().trim().toLowerCase()})));
const pick={};for(const it of items){if(!pick[it.slug]||it.col==='cream')pick[it.slug]=it;}
await p.addStyleTag({content:'header,.hdr,footer{display:none!important}'});
for(const slug of Object.keys(pick)){
  const i=pick[slug].i;
  await p.evaluate(i=>{const f=document.querySelectorAll('.lb__fig')[i];f.style.cssText='width:1200px;height:1500px;aspect-ratio:auto;position:relative;overflow:hidden';f.scrollIntoView();},i);
  await p.waitForTimeout(350);
  const el=(await p.$$('.lb__fig'))[i];
  await el.screenshot({path:`shots/og-${slug}.png`});
  await p.evaluate(i=>{document.querySelectorAll('.lb__fig')[i].style.cssText='';},i);
}
console.log(Object.keys(pick).length);await b.close();})();
