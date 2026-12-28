const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},isMobile:true});const p=await c.newPage();
await p.goto('http://localhost:8081/shop/index.html',{waitUntil:'networkidle'});
console.log(await p.evaluate(()=>{const W=document.documentElement.clientWidth;const out=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>W+1&&r.width>0&&getComputedStyle(e).position!=='fixed'){out.push(e.tagName+'.'+(e.className&&e.className.baseVal===undefined?e.className:'')+' '+Math.round(r.right))}});return W+' sw='+document.documentElement.scrollWidth+' '+out.slice(0,12).join(' | ')}));
await b.close();})();
