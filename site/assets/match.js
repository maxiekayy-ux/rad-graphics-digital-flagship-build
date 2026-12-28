/* Rad Match — a 70s rec-room memory game. Four rounds, combos, sound, stickers, badges. */
(function(){
var ART=[['stag-beetle','Stag Beetle'],['moth','Moth'],['donkey','Donkey'],['bad-odds','Bad Odds'],['seems-fine','Seems Fine'],['after-dark-sounds-better','After Dark Sounds Better',1],['bad-influence-club','Bad Influence Club'],['nothing-to-see-here','Nothing To See Here'],['i-can-handle-it','I Can Handle It'],['peace-wasnt-available','Peace Wasn’t Available'],['xmas-vibes-truck','Christmas Vibes Truck'],['xmas-santa-trees','Santa'],['xmas-santa-checker-green','Checkerboard Santa'],['xmas-santa-peace','Peace Santa'],['xmas-santa-sparkle','Sparkle Santa']];
var PAIRS=[4,6,8,10],COLS=[4,4,4,5],P=window.RadPoints||{add:function(){return 0},sticker:function(){return false},badge:function(){return false},best:function(k,v){return v},stat:function(){},get:function(){return{stickers:[],badges:[]}}};
var $=function(s){return document.querySelector(s)},calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
var board=$('#mt-board'),live=$('#mt-live'),S;
/* ---- sound (tiny synth, on by default after the first click, mutable) ---- */
var AC=null,snd=true;try{snd=localStorage.getItem('rad.snd')!=='0'}catch(e){}
function ac(){if(!AC){try{AC=new(window.AudioContext||window.webkitAudioContext)()}catch(e){}}if(AC&&AC.state==='suspended')AC.resume();return AC}
function tone(f,d,type,v,delay){var c=snd&&ac();if(!c)return;var t=c.currentTime+(delay||0),o=c.createOscillator(),g=c.createGain();o.type=type||'triangle';o.frequency.setValueAtTime(f,t);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v||.1,t+.01);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(c.destination);o.start(t);o.stop(t+d+.03)}
var sFlip=function(){tone(540,.07,'triangle',.09)};
var sMatch=function(c){var b=[330,370,415,466,523,587][Math.min(c,5)];[1,1.26,1.5,2].forEach(function(m,i){tone(b*m,.15,'square',.05,i*.06)})};
var sMiss=function(){tone(190,.2,'sawtooth',.06);tone(140,.26,'sawtooth',.06,.11)};
var sWin=function(){[523,659,784,1047,784,1047,1319].forEach(function(f,i){tone(f,.22,'square',.06,i*.11)})};
var sNew=function(){[880,1175,1568].forEach(function(f,i){tone(f,.12,'triangle',.08,i*.08)})};
function setSnd(on){snd=on;try{localStorage.setItem('rad.snd',on?'1':'0')}catch(e){}var b=$('#mt-snd');b.setAttribute('aria-pressed',on?'true':'false');b.textContent=on?'Sound on':'Sound off'}
/* ---- mascot ---- */
var sunTimer;function say(t,mood,ms){var s=$('#sunny');s.dataset.mood=mood||'idle';$('#sunny-say').textContent=t;clearTimeout(sunTimer);if(ms!==0)sunTimer=setTimeout(function(){s.dataset.mood='idle'},ms||1800)}
var HAPPY=['Far out!','Groovy!','Right on!','Dig it!','Solid!'],COMBO=['Hot streak!','Keep it rolling!','Funky!','You’re on fire!'],OOPS=['Oh no, so close!','Whoops. Try again.','Not that one, man.','Bummer.'];
var pick=function(a){return a[Math.floor(Math.random()*a.length)]};
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(rng()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
var rng=Math.random;function seedRng(str){var h=2166136261;for(var i=0;i<str.length;i++){h^=str.charCodeAt(i);h=Math.imul(h,16777619)}return function(){h+=0x6D2B79F5;var t=h;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}}
function today(){var d=new Date();return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function dayDiff(a,b){return Math.round((new Date(b+'T12:00:00')-new Date(a+'T12:00:00'))/864e5)}
function dget(){try{return JSON.parse(localStorage.getItem('rad.daily'))||{}}catch(e){return{}}}
function dset(o){try{localStorage.setItem('rad.daily',JSON.stringify(o))}catch(e){}}
function announce(t){live.textContent=t}
/* ---- game ---- */
function fresh(mode){return{mode:mode,round:0,score:0,combo:0,bestCombo:0,moves:0,misses:0,left:0,first:null,lock:true,time:75,tick:null,peeked:false,stickers:[],badges:[],stars:[],roundStart:0,over:false}}
function hud(){$('#h-round').textContent=(S.round+1)+'/4';$('#h-score').textContent=S.score;$('#h-combo').textContent='x'+Math.max(1,S.combo);$('#h-moves').textContent=S.moves;if(S.mode==='rush')$('#h-time').textContent=Math.max(0,Math.ceil(S.time))+'s'}
function show(id){['#mt-intro','#mt-game','#mt-end'].forEach(function(x){$(x).hidden=x!==id});}
function start(){var mode=document.querySelector('input[name=mtmode]:checked').value;S=fresh(mode);ac();$('#h-timebox').hidden=mode!=='rush';$('#mt-timebar').hidden=mode!=='rush';show('#mt-game');deal();if(mode==='rush')timer()}
function timer(){clearInterval(S.tick);S.tick=setInterval(function(){if(S.lock&&S.first===null&&false)return;S.time-=.1;$('#mt-timefill').style.width=Math.max(0,Math.min(100,S.time/75*100))+'%';hud();if(S.time<=0){clearInterval(S.tick);S.over=true;finish(true)}},100)}
function deal(){var n=PAIRS[S.round];board.innerHTML='';board.style.setProperty('--cols',COLS[S.round]);S.left=n;S.first=null;S.moves=0;S.misses=0;S.combo=0;S.peeked=false;S.roundStart=S.score;
 rng=S.mode==='daily'?seedRng(today()+'#'+S.round):Math.random;
 var picks=shuffle(ART.slice()).slice(0,n),deck=shuffle(picks.concat(picks));rng=Math.random;S.gold=picks[Math.floor((S.mode==='daily'?seedRng(today()+'g'+S.round)():Math.random())*picks.length)][0];
 deck.forEach(function(c,i){var b=document.createElement('button');b.type='button';b.className='mt-card';b.dataset.k=c[0];b.dataset.n=c[1];if(c[2])b.dataset.d='1';if(c[0]===S.gold)b.classList.add('is-gold');b.setAttribute('aria-label','Card '+(i+1)+', face down');
  b.innerHTML='<span class="mt-in"><span class="mt-back" aria-hidden="true"><i></i></span><span class="mt-front" aria-hidden="true"><img src="../../art/'+c[0]+'.webp" alt="" width="240" height="300" decoding="async"></span></span>';
  b.addEventListener('click',function(){flip(b,i)});board.appendChild(b)});
 $('#h-peek').disabled=false;hud();$('#mt-banner').textContent='Round '+(S.round+1)+' of 4 — find '+n+' pairs';
 var cards=[].slice.call(board.children);
 if(S.mode==='chill'||S.mode==='daily'){say('Memorise them! …','think',0);cards.forEach(function(c){c.classList.add('is-up')});S.lock=true;setTimeout(function(){cards.forEach(function(c){c.classList.remove('is-up')});S.lock=false;say('Go on, flip a card.','idle')},calm?900:1500+n*120)}
 else{S.lock=false;say('Disco Rush! Beat the clock.','happy')}
 var f=cards[0];if(f&&document.activeElement===document.body)f.focus()}
function flip(b,i){if(S.lock||S.over||b.classList.contains('is-up')||b.classList.contains('is-done'))return;sFlip();b.classList.add('is-up');b.setAttribute('aria-label','Card '+(i+1)+': '+b.dataset.n);
 if(!S.first){S.first=b;return}
 var a=S.first;S.first=null;S.moves++;
 if(a.dataset.k===b.dataset.k){S.combo++;S.bestCombo=Math.max(S.bestCombo,S.combo);var gold=a.dataset.k===S.gold,pts=(100+25*(S.combo-1))*(gold?3:1);S.score+=pts;a.classList.add('is-done');b.classList.add('is-done');a.disabled=b.disabled=true;S.left--;if(S.mode==='rush')S.time=Math.min(99,S.time+3);
  sMatch(S.combo-1);burst(b);if(gold){burst(a);sNew()}float(b,'+'+pts+(gold?' GOLD!':''));
  var key=a.dataset.k,nm=a.dataset.n;
  if(P.sticker(key)){S.stickers.push(nm);sNew();$('#mt-banner').textContent='NEW STICKER: '+nm+'!'}
  if(P.badge('first'))S.badges.push('first');
  if(S.combo>=5&&P.badge('combo5'))S.badges.push('combo5');
  say(S.combo>=3?pick(COMBO):pick(HAPPY),S.combo>=3?'wow':'happy');announce('Match: '+nm+'. Combo '+S.combo+'.');hud();
  if(S.left===0)setTimeout(roundDone,calm?100:650)}
 else{S.combo=0;S.misses++;S.lock=true;sMiss();if(!calm){board.classList.add('is-shake');setTimeout(function(){board.classList.remove('is-shake')},400)}say(pick(OOPS),'oh',1400);announce('No match.');hud();
  setTimeout(function(){[a,b].forEach(function(x){x.classList.remove('is-up');x.setAttribute('aria-label','Card, face down')});S.lock=false},calm?550:850)}}
function burst(el){if(calm)return;var r=el.getBoundingClientRect(),h=board.getBoundingClientRect(),cols=['#c75a1a','#e0a526','#7a8a2e','#3b2314','#f4e6c8'];for(var i=0;i<12;i++){var s=document.createElement('i');s.className='mt-conf';var a=Math.random()*6.28,d=34+Math.random()*44;s.style.cssText='left:'+(r.left-h.left+r.width/2)+'px;top:'+(r.top-h.top+r.height/2)+'px;background:'+cols[i%5]+';--dx:'+Math.cos(a)*d+'px;--dy:'+Math.sin(a)*d+'px';board.appendChild(s);setTimeout(function(x){x.remove()},800,s)}}
function float(el,t){if(calm)return;var r=el.getBoundingClientRect(),h=board.getBoundingClientRect(),s=document.createElement('b');s.className='mt-fl';s.textContent=t;s.style.left=(r.left-h.left+r.width/2)+'px';s.style.top=(r.top-h.top)+'px';board.appendChild(s);setTimeout(function(){s.remove()},900)}
function peek(){if(S.peeked||S.lock||S.over)return;S.peeked=true;$('#h-peek').disabled=true;S.score=Math.max(0,S.score-50);hud();S.lock=true;var up=[].slice.call(board.querySelectorAll('.mt-card:not(.is-done):not(.is-up)'));up.forEach(function(c){c.classList.add('is-up')});say('A quick peek… (−50)','think',0);setTimeout(function(){up.forEach(function(c){c.classList.remove('is-up')});S.lock=false;say('Remember them!','idle')},calm?800:1300)}
function stars(){var n=PAIRS[S.round];return S.moves<=n+1?3:S.moves<=Math.floor(n*1.6)?2:1}
function roundDone(){var st=stars(),bonus=st*50+(S.mode==='rush'?Math.round(S.time)*3:0);S.score+=bonus;S.stars.push(st);if(S.misses===0&&P.badge('perfect'))S.badges.push('perfect');sWin();hud();
 var last=S.round===3;if(last){finish(false);return}
 $('#e-title').textContent='Round '+(S.round+1)+' cleared';$('#e-stars').textContent='★'.repeat(st)+'☆'.repeat(3-st);$('#e-stars').setAttribute('aria-label',st+' of 3 stars');
 $('#e-line').textContent=S.moves+' moves · '+S.misses+' misses · bonus +'+bonus;$('#e-extra').textContent='';$('#e-pts').textContent='';$('#e-next').textContent='Next round →';$('#e-next').dataset.go='next';$('#e-again').hidden=true;$('#e-club').hidden=true;
 clearInterval(S.tick);show('#mt-end');say('Round done. Nice one.','wow',0);$('#e-next').focus()}
var BADGE={first:'First pair',combo5:'Hot streak',perfect:'Perfect round',rush:'Disco Rush survivor',half:'Half the sticker book',book:'Full sticker book'};
function finish(timeUp){clearInterval(S.tick);S.over=true;
 if(!timeUp){if(S.mode==='rush'&&P.badge('rush'))S.badges.push('rush');S.score+=0}
 var g=P.get();if(g.stickers.length>=8&&P.badge('half'))S.badges.push('half');if(g.stickers.length>=15&&P.badge('book'))S.badges.push('book');
 var hs=P.best('matchscore',S.score);P.best('combo',S.bestCombo);P.stat('games');
 var dl='';if(S.mode==='daily'&&!timeUp){var d=dget(),t=today();if(d.last!==t){var st=(d.last&&dayDiff(d.last,t)===1)?(d.streak||0)+1:1;dset({last:t,streak:st,best:Math.max(st,d.best||0)});S.dailyBonus=5;dl='Daily Groove done — day streak '+st+'!'}else dl='Daily Groove already banked today — replay for fun.'}
 var pts=Math.min(20,Math.floor(S.score/150))+S.stickers.length*2+S.badges.length*2+(S.dailyBonus||0),got=pts?P.add(pts,'Rad Match',true):0;
 (timeUp?sMiss:sWin)();
 $('#e-title').textContent=timeUp?'Time’s up!':'Set complete — far out!';var tot=S.stars.reduce(function(a,b){return a+b},0);
 $('#e-stars').textContent=timeUp?'':'★'.repeat(tot>9?3:tot>5?2:1)+'☆'.repeat(3-(tot>9?3:tot>5?2:1));
 $('#e-line').textContent='Score '+S.score+(hs===S.score?' — a new high score!':' · best '+hs)+' · best combo x'+Math.max(1,S.bestCombo);
 $('#e-extra').textContent=dl+' '+(S.stickers.length?'New stickers: '+S.stickers.join(', ')+'. ':'')+(S.badges.length?'Badges: '+S.badges.map(function(b){return BADGE[b]}).join(', ')+'. ':'');
 $('#e-pts').textContent=got?'+'+got+' Rad Points added.':'No points added — daily limit reached, but the stickers and score still count.';
 $('#e-next').textContent='Play another set';$('#e-next').dataset.go='again';$('#e-again').hidden=true;$('#e-club').hidden=false;show('#mt-end');say(timeUp?'Whoa, that clock is fast.':'That was a gas!','wow',0);$('#e-next').focus()}
$('#mt-start').addEventListener('click',start);
(function(){var d=dget(),t=today(),el=$('#mt-daily-note');if(!el)return;var live2=d.last&&(d.last===t||dayDiff(d.last,t)===1);el.textContent=d.last===t?'Today’s Daily Groove is banked. Day streak: '+(d.streak||1)+'.':(live2?'Day streak: '+(d.streak||0)+'. Play today to keep it going.':'Same board for everyone today. Finish it for +5 points and start a day streak.')})();
$('#e-next').addEventListener('click',function(){if(this.dataset.go==='next'){S.round++;S.lock=true;show('#mt-game');if(S.mode==='rush')timer();deal()}else{show('#mt-intro')}});
$('#h-peek').addEventListener('click',peek);
$('#mt-snd').addEventListener('click',function(){setSnd(!snd);if(snd){ac();sNew()}});
setSnd(snd);
/* ---- jukebox: a looping synth bass + hi-hat groove, off by default ---- */
var music=false,mTimer=null,mStep=0,BASS=[110,110,165,110,146.8,110,165,196];
function mTick(){var c=ac();if(!c||!snd)return;var t=mStep%8,f=BASS[t];tone(f,.22,'sawtooth',.035);if(t%2===0)tone(f*2,.08,'square',.012,.01);if(t===0||t===4)tone(55,.3,'sine',.06);if(t%2===1)tone(5200,.03,'square',.006);if(mStep%16===12)tone(f*4,.12,'triangle',.02,.1);mStep++}
function setMusic(on){music=on;var b=$('#mt-music');if(b){b.setAttribute('aria-pressed',on?'true':'false');b.textContent=on?'Jukebox on':'Jukebox off'}clearInterval(mTimer);if(on){ac();mStep=0;mTimer=setInterval(mTick,260)}}
if($('#mt-music'))$('#mt-music').addEventListener('click',function(){setMusic(!music)});
document.addEventListener('visibilitychange',function(){if(document.hidden){clearInterval(mTimer)}else if(music){clearInterval(mTimer);mTimer=setInterval(mTick,260)}});
document.addEventListener('visibilitychange',function(){if(document.hidden&&S&&S.tick&&!S.over){clearInterval(S.tick);S.tick=null}else if(!document.hidden&&S&&S.mode==='rush'&&!S.tick&&!S.over&&!$('#mt-game').hidden)timer()});
})();
