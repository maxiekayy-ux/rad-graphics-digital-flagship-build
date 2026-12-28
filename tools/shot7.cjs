const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for(const [vn,vp,mob] of [['d',{width:1280,height:800},false],['m',{width:390,height:844},true]]){
 const c=await b.newContext({viewport:vp,isMobile:mob});const p=await c.newPage();
 await p.goto('http://localhost:8081/index.html',{waitUntil:'networkidle'});await p.waitForTimeout(1500);
 await p.screenshot({path:`/tmp/claude-0/s/779834628120/scratchpad/shots-new/hero-${vn}.png`});
 if(vn==='d'){await p.goto('http://localhost:8081/lookbook/index.html',{waitUntil:'networkidle'});await p.evaluate(async()=>{for(let y=0;y<3000;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,150))}scrollTo(0,0)});await p.waitForTimeout(1200);await p.screenshot({path:'/tmp/claude-0/s/779834628120/scratchpad/shots-new/lb-d.png'});}
 await c.close();}
await b.close();})();
