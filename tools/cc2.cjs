const {chromium}=require('playwright');const fs=require('fs');
const axe=fs.readFileSync('/tmp/claude-0/s/779834628120/scratchpad/axe/node_modules/axe-core/axe.min.js','utf8');
(async()=>{const b=await chromium.launch();
for(const u of ['product/stag-beetle-tee/index.html','product/merry-christmas-santa-tee/index.html','product/off-air-tee/index.html','product/no-requests-tee/index.html']){for(const [n,vp] of [['d',{width:1280,height:800}],['m',{width:390,height:844}]]){
const p=await b.newPage({viewport:vp});await p.goto('http://localhost:8081/'+u,{waitUntil:'networkidle'});
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,150))}scrollTo(0,0)});await p.waitForTimeout(2500);
await p.addScriptTag({content:axe});
const r=await p.evaluate(async()=>{const r=await axe.run(document,{runOnly:['color-contrast']});return r.violations.flatMap(v=>v.nodes.map(n=>n.target.join(' ')+' :: '+(n.any[0]?.data?.fgColor)+' on '+(n.any[0]?.data?.bgColor)+' '+(n.any[0]?.data?.contrastRatio)))});
console.log(u,n,r.length,r.slice(0,3));await p.close()}}
await b.close()})();
