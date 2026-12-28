const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [n,u,w] of [['home','index.html',1280],['shop','shop/index.html',1280],['pdp','product/stag-beetle-tee/index.html',1280]]){
const p=await b.newPage({viewport:{width:w,height:900}});await p.goto('http://localhost:8081/'+u,{waitUntil:'networkidle'});
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){scrollTo(0,y);await new Promise(r=>setTimeout(r,120))}scrollTo(0,0)});await p.waitForTimeout(1500);
await p.screenshot({path:`/tmp/claude-0/s/779834628120/scratchpad/shots-new/fp-${n}.png`,fullPage:true});await p.close()}
await b.close()})();
