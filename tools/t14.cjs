const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
async function deck(p){await p.goto('http://localhost:8081/rad-world/match/index.html');await p.waitForTimeout(500);await p.click('input[value=daily]',{force:true});await p.click('#mt-start');await p.waitForTimeout(300);return p.$$eval('.mt-card',e=>e.map(x=>x.dataset.k+(x.classList.contains('is-gold')?'*':'')).join(','))}
const c1=await b.newContext({viewport:{width:1280,height:900}});const p1=await c1.newPage();p1.on('pageerror',e=>errs.push(e.message));
const d1=await deck(p1);const c2=await b.newContext();const p2=await c2.newPage();const d2=await deck(p2);console.log('deterministic',d1===d2,d1.includes('*'));
await p1.click('#mt-music');await p1.waitForTimeout(800);
for(let r=0;r<4;r++){await p1.waitForTimeout(3500);const keys=await p1.$$eval('.mt-card',els=>els.map(e=>e.dataset.k));const seen={};keys.forEach((k,i)=>{(seen[k]=seen[k]||[]).push(i)});const cards=await p1.$$('.mt-card');
 for(const k in seen){for(const i of seen[k]){await cards[i].click({force:true});await p1.waitForTimeout(120)}await p1.waitForTimeout(550)}await p1.waitForTimeout(900);if(r<3)await p1.click('#e-next')}
console.log(await p1.textContent('#e-extra'),'|',await p1.textContent('#e-pts'));
console.log(await p1.evaluate(()=>localStorage.getItem('rad.daily')));
await p1.goto('http://localhost:8081/rad-world/match/index.html');console.log(await p1.textContent('#mt-daily-note'));
console.log('overflow',await p1.evaluate(()=>document.documentElement.scrollWidth-innerWidth),errs);
await p1.screenshot({path:'/tmp/claude-0/s/779834628120/scratchpad/m14.png',fullPage:false});await b.close()})();
