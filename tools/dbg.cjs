const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
await p.goto('http://localhost:8081/product/stag-beetle-tee/index.html',{waitUntil:'networkidle'});
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){scrollTo(0,y);await new Promise(r=>setTimeout(r,150));}});
await p.waitForTimeout(1500);
console.log(JSON.stringify(await p.$$eval('.pc__face img',a=>a.map(i=>({s:i.getAttribute('src'),nw:i.naturalWidth,c:i.complete,op:getComputedStyle(i.parentElement).opacity,w:i.getBoundingClientRect().width})))));
await b.close();})();
