const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [n,w] of [['d',1280],['m',390]]){const p=await b.newPage({viewport:{width:w,height:900}});
await p.goto('http://localhost:8081/rad-club/index.html');await p.waitForTimeout(800);
console.log(n,'overflow',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
const el=await p.$('#rc-book');await el.screenshot({path:`/tmp/claude-0/s/779834628120/scratchpad/book-${n}.png`});
await p.goto('http://localhost:8081/rad-world/match/index.html');await p.waitForTimeout(600);await p.click('#mt-start');await p.waitForTimeout(1500);
console.log(n,'match overflow',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
await p.screenshot({path:`/tmp/claude-0/s/779834628120/scratchpad/mg-${n}.png`});}
await b.close()})();
