const {chromium}=require('playwright');const fs=require('fs');
const axe=fs.readFileSync('/tmp/claude-0/s/779834628120/scratchpad/axe/node_modules/axe-core/axe.min.js','utf8');
(async()=>{const b=await chromium.launch();
for(const u of ['index.html','rad-club/index.html','rad-world/match/index.html','rad-world/print-run/index.html','rad-world/index.html']){for(const [n,vp] of [['d',{width:1280,height:800}],['m',{width:390,height:844}]]){
const p=await b.newPage({viewport:vp});await p.goto('http://localhost:8081/'+u,{waitUntil:'networkidle'});
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,120))}scrollTo(0,0)});await p.waitForTimeout(2500);
await p.addScriptTag({content:axe});
const r=await p.evaluate(async()=>{const r=await axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa','best-practice']});return r.violations.map(v=>v.id+' x'+v.nodes.length+' '+v.nodes[0].target.join(' '))});
console.log(u,n,r);await p.close()}}
await b.close()})();
