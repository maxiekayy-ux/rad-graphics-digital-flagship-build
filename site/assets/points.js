/* Rad Points: fun-only points kept in this browser. They unlock free wallpapers. Not money, no discounts. */
(function(){
var K='rad.points',CAP=60;
function today(){return new Date().toISOString().slice(0,10)}
function load(){var d={pts:0,unlocked:[],day:'',earned:0,visit:'',best:{},stickers:[],badges:[],stats:{}};try{var j=JSON.parse(localStorage.getItem(K)||'{}');for(var k in j)d[k]=j[k]}catch(e){}if(d.day!==today()){d.day=today();d.earned=0}return d}
function save(s){try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}}
function fire(s){document.dispatchEvent(new CustomEvent('radpoints',{detail:s}))}
var live;function toast(m){if(!live){live=document.createElement('div');live.className='rpts';live.setAttribute('role','status');live.setAttribute('aria-live','polite');document.body.appendChild(live)}live.textContent=m;live.classList.add('is-on');clearTimeout(toast.t);toast.t=setTimeout(function(){live.classList.remove('is-on')},3200)}
var P=window.RadPoints={
 get:load,
 add:function(n,why,quiet){var s=load();var room=Math.max(0,CAP-s.earned);var g=Math.min(n,room);if(g<=0){if(!quiet)toast('Daily points limit reached — come back tomorrow');return 0}s.pts+=g;s.earned+=g;save(s);if(!quiet)toast('+'+g+' Rad Points · '+why+' · total '+s.pts);fire(s);return g},
 best:function(k,v,lowerBetter){var s=load();var b=s.best[k];if(b==null||(lowerBetter?v<b:v>b)){s.best[k]=v;save(s)}return s.best[k]},
 stat:function(k,inc){var s=load();s.stats[k]=(s.stats[k]||0)+(inc==null?1:inc);save(s);return s.stats[k]},
 sticker:function(id){var s=load();if(s.stickers.indexOf(id)>-1)return false;s.stickers.push(id);save(s);fire(s);return true},
 badge:function(id){var s=load();if(s.badges.indexOf(id)>-1)return false;s.badges.push(id);save(s);fire(s);return true},
 unlock:function(id,cost){var s=load();if(s.unlocked.indexOf(id)>-1)return true;if(s.pts<cost)return false;s.pts-=cost;s.unlocked.push(id);save(s);fire(s);return true},
 reset:function(){try{localStorage.removeItem(K)}catch(e){}fire(load())}
};
var s0=load();if(s0.visit!==today()){s0.visit=today();save(s0);setTimeout(function(){P.add(3,'daily visit')},1200)}
var end=document.getElementById('pr-end');
if(end&&window.MutationObserver){var armed=true;new MutationObserver(function(){if(end.hidden){armed=true;return}if(!armed)return;armed=false;var m=(document.getElementById('pr-grade-no')||{}).textContent||'';var n=parseInt((m.match(/(\d+)\s*\/\s*100/)||[])[1],10);if(isNaN(n))return;P.best('print',n);P.add(Math.round(n/10)+(n>=94?5:0),'Print Run')}).observe(end,{attributes:true,attributeFilter:['hidden']})}
})();
