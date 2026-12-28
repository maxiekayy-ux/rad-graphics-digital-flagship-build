const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1400,height:1400},deviceScaleFactor:3});
const p=await c.newPage();await p.goto('http://localhost:8081/lookbook/index.html',{waitUntil:'networkidle'});
await p.addStyleTag({content:'*{mix-blend-mode:normal!important;filter:none!important;animation:none!important;transition:none!important}.mock__art{opacity:1!important;transform:none}body,.mock__in{background:transparent!important}'});
const figs=await p.$$('figure.mock');console.log('figs',figs.length);
const out=[];
for(const f of figs){
 const info=await f.evaluate(el=>{const a=el.closest('a');const href=a?a.getAttribute('href'):'';const slug=(href.match(/product\/([^/]+)\//)||[])[1];const dark=el.classList.contains('mock--dark');const art=el.querySelector('.mock__art');const r=art.getBoundingClientRect();const cs=el.getAttribute('style');return {slug,dark,cs,cls:el.className,w:r.width,h:r.height}});
 const art=await f.$('.mock__art');await art.scrollIntoViewIfNeeded();
 const name=`${info.slug}-${info.dark?'black':'cream'}`;
 await art.screenshot({path:`artpng2/${name}.png`,omitBackground:true});
 out.push({name,...info});}
require('fs').writeFileSync('artpng2/index.json',JSON.stringify(out,null,1));
console.log(out.map(o=>o.name+' '+o.cls.trim()+' '+o.cs).join('\n'));
await b.close();})();
