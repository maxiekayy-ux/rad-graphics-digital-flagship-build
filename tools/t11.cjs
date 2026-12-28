const {chromium}=require('playwright');const S='/tmp/claude-0/s/779834628120/scratchpad/shots-new/';
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
const ctx=await b.newContext({viewport:{width:1280,height:900}});const p=await ctx.newPage();const errs=[];
p.on('pageerror',e=>errs.push('PE '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push('CE '+m.text())});p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
await p.goto('http://localhost:8081/index.html',{waitUntil:'networkidle'});await p.waitForTimeout(2500);
console.log('hero video on:',await p.evaluate(()=>{const v=document.querySelector('.ptile__vid');return v&&[v.classList.contains('is-on'),!v.paused,v.currentTime>0]}));
await p.screenshot({path:S+'t-hero.png'});
await p.locator('.vclip-grid').scrollIntoViewIfNeeded();await p.waitForTimeout(2500);
console.log('clips playing:',await p.evaluate(()=>[...document.querySelectorAll('.vclip video')].map(v=>!v.paused)));
await p.locator('.vclip-grid').screenshot({path:S+'t-clips.png'});await p.locator('.play').screenshot({path:S+'t-play.png'});
console.log('toast pts:',await p.evaluate(()=>JSON.stringify(RadPoints.get())));
// match
await p.goto('http://localhost:8081/rad-world/match/index.html',{waitUntil:'networkidle'});await p.click('#mt-start');
const keys=await p.$$eval('.mt-card',c=>c.map(x=>x.dataset.k));const seen={};const cards=await p.$$('.mt-card');
for(let i=0;i<keys.length;i++){if(!(keys[i] in seen))seen[keys[i]]=[];seen[keys[i]].push(i)}
await cards[0].click();await cards[keys.findIndex((k,i)=>i!==0&&k!==keys[0])].click();await p.waitForTimeout(1100);
await p.screenshot({path:S+'t-match1.png'});
for(const k in seen){await cards[seen[k][0]].click();await cards[seen[k][1]].click();await p.waitForTimeout(150)}
await p.waitForTimeout(900);await p.screenshot({path:S+'t-match2.png'});
console.log('end visible:',await p.isVisible('#mt-end'),await p.textContent('#mt-result'),await p.textContent('#mt-pts'));
await p.goto('http://localhost:8081/rad-club/index.html',{waitUntil:'networkidle'});await p.waitForTimeout(500);
console.log('club pts',await p.textContent('#rc-pts'));
await p.click('button[data-s]:not([disabled])').catch(e=>console.log('no unlock btn'));
await p.screenshot({path:S+'t-club.png',fullPage:false});
console.log('unlocked links',await p.$$eval('a[download]',a=>a.length));
// mobile overflow
for(const u of ['index.html','rad-club/index.html','rad-world/match/index.html']){const m=await b.newPage({viewport:{width:390,height:844}});await m.goto('http://localhost:8081/'+u,{waitUntil:'networkidle'});console.log(u,'overflow',await m.evaluate(()=>document.documentElement.scrollWidth-innerWidth));if(u.includes('match')){await m.click('#mt-start');await m.screenshot({path:S+'t-match-m.png'})}await m.close()}
console.log('errs',errs);await b.close()})();
