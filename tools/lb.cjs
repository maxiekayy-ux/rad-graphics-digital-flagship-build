const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const [n,vp] of [['d',{width:1280,height:900}],['m',{width:390,height:844}]]) {
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
await p.goto('http://localhost:8081/lookbook/index.html',{waitUntil:'networkidle'});
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}scrollTo(0,0)});
await p.waitForTimeout(800);
console.log(n,'figs',await p.$$eval('.lb',e=>e.length),'h',await p.evaluate(()=>document.documentElement.scrollHeight),'errs',JSON.stringify(errs));
await p.screenshot({path:`shots/lb-${n}.png`,fullPage:false});
if(n==='d'){await p.evaluate(()=>scrollTo(0,1100));await p.waitForTimeout(500);await p.screenshot({path:'shots/lb-d2.png'});}
await p.close();}
await b.close();})();
