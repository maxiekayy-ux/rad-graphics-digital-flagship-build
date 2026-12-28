const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
await p.goto('http://localhost:8081/rad-world/match/index.html');await p.waitForTimeout(800);
await p.click('#mt-start');await p.waitForTimeout(300);
for(let r=0;r<4;r++){
  // wait for board playable (chill preview)
  await p.waitForTimeout(r==0?3500:3500);
  const keys=await p.$$eval('.mt-card',els=>els.map(e=>e.dataset.k));
  const seen={};keys.forEach((k,i)=>{(seen[k]=seen[k]||[]).push(i)});
  const cards=await p.$$('.mt-card');
  for(const k in seen){for(const i of seen[k]){await cards[i].click({force:true});await p.waitForTimeout(120)}await p.waitForTimeout(550)}
  await p.waitForTimeout(900);
  const vis=await p.isVisible('#e-next');console.log('round',r+1,'endvisible',vis,await p.textContent('#h-score'));
  if(r==3)break;
  await p.click('#e-next').catch(()=>{});
}
await p.waitForTimeout(800);
console.log(await p.textContent('#e-title'),'|',await p.textContent('#e-line'),'|',await p.textContent('#e-pts'));
console.log(await p.evaluate(()=>localStorage.getItem('rad.points')));
await p.screenshot({path:'/tmp/claude-0/s/779834628120/scratchpad/m12.png'});
await p.goto('http://localhost:8081/rad-club/index.html');await p.waitForTimeout(700);
await p.screenshot({path:'/tmp/claude-0/s/779834628120/scratchpad/c12.png',fullPage:true});
console.log('errs',errs);await b.close()})();
