const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto('http://localhost:8081/product/stag-beetle-tee/index.html',{waitUntil:'networkidle'});
console.log(JSON.stringify(await p.evaluate(()=>[650,700,760,820].map(y=>document.elementsFromPoint(8,y).map(e=>e.tagName+'.'+String(e.className).slice(0,30)+':'+getComputedStyle(e).backgroundColor+'|'+getComputedStyle(e).backgroundImage.slice(0,60)).slice(0,5)))));
console.log(await p.evaluate(()=>{const b=getComputedStyle(document.body);return b.backgroundImage.slice(0,300)+' || '+b.backgroundSize+' || '+b.backgroundAttachment+'||'+getComputedStyle(document.body,'::before').backgroundImage.slice(0,200)+getComputedStyle(document.body,'::before').position}));
await b.close();})();
