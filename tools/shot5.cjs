const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for(const [vn,vp,mob] of [['d',{width:1280,height:800},false],['m',{width:390,height:844},true]]){
 const c=await b.newContext({viewport:vp,isMobile:mob});
 for(const [u,n] of [['product/stag-beetle-tee/index.html','pdp'],['product/after-dark-sounds-better-tee/index.html','pdpdark'],['index.html','home']]){ if(n==='home'&&vn==='d')continue; if(n==='pdpdark'&&vn==='m')continue;
  const p=await c.newPage();await p.goto('http://localhost:8081/'+u,{waitUntil:'networkidle'});
  await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,150));}scrollTo(0,0)});
  await p.waitForTimeout(1200);
  const ov=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);console.log(vn,n,'overflow',ov,await p.evaluate(()=>document.body.scrollHeight));
  await p.screenshot({path:`shots/v5-${n}-${vn}.png`,fullPage:true});await p.close();}
 await c.close();}
await b.close();})();
