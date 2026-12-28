const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
const c=await b.newContext({viewport:{width:1280,height:1000},deviceScaleFactor:2});const p=await c.newPage();
await p.goto('http://localhost:8081/lookbook/index.html',{waitUntil:'networkidle'});
await p.addStyleTag({content:'.hdr{display:none!important}.mock__in{transition:none!important}'});
const items=await p.$$eval('.lb',a=>a.map(e=>({slug:e.getAttribute('href').split('/')[2],col:e.textContent.trim().split('·').pop().trim().toLowerCase()})));
const figs=await p.$$('.lb__fig');
for(let i=0;i<figs.length;i++){await figs[i].scrollIntoViewIfNeeded();await p.waitForTimeout(350);await figs[i].screenshot({path:`shots/mock/${items[i].slug}--${items[i].col}.png`});}
console.log(JSON.stringify(items));await b.close();})();
