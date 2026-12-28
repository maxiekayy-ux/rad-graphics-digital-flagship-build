const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1200,height:1500},deviceScaleFactor:2});
const p=await c.newPage();
await p.goto('http://localhost:8081/lookbook/index.html',{waitUntil:'networkidle'});
const n=(await p.$$('figure.mock')).length;const out=[];
for(let i=0;i<n;i++){
 await p.goto('http://localhost:8081/lookbook/index.html',{waitUntil:'networkidle'});
 const info=await p.evaluate(async i=>{
  const el=document.querySelectorAll('figure.mock')[i];const a=el.closest('a');const slug=(a.getAttribute('href').match(/product\/([^/]+)\//)||[])[1];
  const dark=el.classList.contains('mock--dark');const svg=el.querySelector('.mock__art svg');
  const vb=svg.getAttribute('viewBox').split(' ').map(Number);const st=svg.getAttribute('style')||'';
  const clone=svg.cloneNode(true);clone.setAttribute('width','1000');clone.setAttribute('height',String(1000*vb[3]/vb[2]));
  clone.style.cssText='display:block;width:1000px;height:auto;'+st;
  const holder=document.createElement('div');holder.id='holder';holder.style.cssText='position:fixed;left:0;top:0;width:1000px;background:transparent';
  holder.appendChild(clone);document.body.replaceChildren(holder);
  return {slug,dark,vb};},i);
 await p.addStyleTag({content:'*{animation:none!important;mix-blend-mode:normal!important}html,body{background:transparent!important;margin:0!important}'});
 const h=await p.$('#holder');const name=`${info.slug}-${info.dark?'black':'cream'}`;
 await h.screenshot({path:`artpng2/${name}.png`,omitBackground:true});out.push({name,...info});}
require('fs').writeFileSync('artpng2/index.json',JSON.stringify(out));
console.log(out.length);await b.close();})();
