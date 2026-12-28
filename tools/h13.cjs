const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:800}});
await p.goto('http://localhost:8081/index.html');await p.waitForTimeout(800);
await p.screenshot({path:'/tmp/claude-0/s/779834628120/scratchpad/h13.png',clip:{x:0,y:0,width:390,height:70}});
console.log(await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));await b.close()})();
