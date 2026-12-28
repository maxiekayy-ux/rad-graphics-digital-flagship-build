const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
const pages=[['home','index.html'],['shop','shop/index.html'],['product','product/stag-beetle-tee/index.html'],['world','rad-world/index.html']];
for(const [vn,vp] of [['d',{width:1280,height:800}],['m',{width:390,height:844}]]){
 const c=await b.newContext({viewport:vp,deviceScaleFactor:1,isMobile:vn==='m'});
 for(const [n,u] of pages){const p=await c.newPage();await p.goto('http://localhost:8081/'+u,{waitUntil:'networkidle'});
  await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,50));}scrollTo(0,0)});
  await p.waitForTimeout(700);
  await p.screenshot({path:`shots/rv-${n}-${vn}.png`,fullPage:n!=='world'});
  const m=await p.evaluate(()=>({h:document.documentElement.scrollHeight,small:[...document.querySelectorAll('a,button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&(r.height<40||r.width<40)&&getComputedStyle(e).visibility!=='hidden'}).length,fs:Math.min(...[...document.querySelectorAll('p,a,li,span,button')].map(e=>parseFloat(getComputedStyle(e).fontSize)).filter(x=>x>0))}));
  console.log(vn,n,JSON.stringify(m));await p.close();}
 await c.close();}
await b.close();})();
