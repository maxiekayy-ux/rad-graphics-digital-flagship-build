const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [n,u,w,sel] of [['pdw-d','product/stag-beetle-tee/index.html',1280,'.pdw'],['homew-d','index.html',1280,'.pdw-home'],['homew-m','index.html',390,'.pdw-home'],['pdw-m','product/merry-christmas-santa-tee/index.html',390,'.pdw']]){
const p=await b.newPage({viewport:{width:w,height:900}});await p.goto('http://localhost:8081/'+u,{waitUntil:'networkidle'});
await p.locator(sel).first().scrollIntoViewIfNeeded();await p.waitForTimeout(1500);
console.log(n,await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
await p.locator(sel).first().screenshot({path:`/tmp/claude-0/s/779834628120/scratchpad/shots-new/${n}.png`});await p.close()}
await b.close()})();
