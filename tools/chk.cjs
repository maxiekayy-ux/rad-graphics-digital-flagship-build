const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
const pages=['index.html','shop/index.html','new/index.html','collections/index.html','collections/christmas/index.html','product/stag-beetle-tee/index.html','product/off-air-tee/index.html','rad-world/index.html','rad-world/print-run/index.html','help/index.html','legal/index.html','about/index.html','checkout/index.html','lookbook/index.html','search/index.html','archive/index.html','404.html'];
for(const [vn,vp,mob] of [['d',{width:1280,height:800},false],['m',{width:390,height:844},true]]){
 const c=await b.newContext({viewport:vp,isMobile:mob});
 for(const u of pages){const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,120)));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url().split('/').slice(-2).join('/'))});
  await p.goto('http://localhost:8081/'+u,{waitUntil:'networkidle'});
  await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,120));}scrollTo(0,0)});
  await p.waitForTimeout(1500);
  const ov=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);
  if(errs.length||ov>1)console.log(vn,u,'overflow',ov,JSON.stringify(errs));
  const n=u.replace(/\/index.html$/,'').replace(/[\/.]/g,'_')||'home';
  if(['index.html','shop/index.html','product/stag-beetle-tee/index.html','product/off-air-tee/index.html','help/index.html','rad-world/index.html'].includes(u))await p.screenshot({path:`shots/v3-${n}-${vn}.png`,fullPage:u!=='rad-world/index.html'});
  await p.close();}
 await c.close();}
console.log('done');await b.close();})();
