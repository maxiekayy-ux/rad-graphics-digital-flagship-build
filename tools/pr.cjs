const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('http://localhost:8081/rad-world/print-run/index.html',{waitUntil:'networkidle'});
await p.click('#pr-start');for(let i=0;i<3;i++){await p.waitForTimeout(600);await p.click('#pr-go')}
await p.waitForTimeout(1500);console.log(await p.textContent('#pr-grade-no'),JSON.stringify(await p.evaluate(()=>RadPoints.get())));await b.close()})();
