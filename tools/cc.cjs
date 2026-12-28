const {chromium}=require('playwright');const fs=require('fs');
const axe=fs.readFileSync('/tmp/claude-0/s/779834628120/scratchpad/axe/node_modules/axe-core/axe.min.js','utf8');
(async()=>{const b=await chromium.launch();
for(const u of ['index.html','product/off-air-tee/index.html','collections/christmas/index.html','shop/index.html']){for(const [n,vp] of [['d',{width:1280,height:800}],['m',{width:390,height:844}]]){
const p=await b.newPage({viewport:vp});await p.goto('http://localhost:8081/'+u,{waitUntil:'networkidle'});await p.waitForTimeout(2000);await p.addScriptTag({content:axe});
const r=await p.evaluate(async()=>{const r=await axe.run(document,{runOnly:['color-contrast']});return r.violations.flatMap(v=>v.nodes.map(n=>n.target.join(' ')+' :: '+(n.any[0]?.data?.fgColor)+' on '+(n.any[0]?.data?.bgColor)+' '+(n.any[0]?.data?.contrastRatio)))});
if(r.length)console.log(u,n,r.slice(0,4));await p.close()}}
await b.close()})();
