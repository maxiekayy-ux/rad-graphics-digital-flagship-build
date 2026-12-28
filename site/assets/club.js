(function(){
var COST=15,list=document.getElementById('rc-list'),W=window.RADWALL||[];
var BOOK=[['stag-beetle','Stag Beetle'],['moth','Moth'],['donkey','Donkey'],['bad-odds','Bad Odds'],['seems-fine','Seems Fine'],['after-dark-sounds-better','After Dark Sounds Better',1],['bad-influence-club','Bad Influence Club'],['nothing-to-see-here','Nothing To See Here'],['i-can-handle-it','I Can Handle It'],['peace-wasnt-available','Peace Wasn\u2019t Available'],['xmas-vibes-truck','Christmas Vibes Truck'],['xmas-santa-trees','Santa'],['xmas-santa-checker-green','Checkerboard Santa'],['xmas-santa-peace','Peace Santa'],['xmas-santa-sparkle','Sparkle Santa']];
var BADGES=[['first','First pair'],['combo5','Hot streak (5 in a row)'],['perfect','Perfect round'],['rush','Disco Rush survivor'],['half','Half the sticker book'],['book','Full sticker book']];
function render(){var s=RadPoints.get();var T=function(id,v){var e=document.getElementById(id);if(e)e.textContent=v};
 T('rc-pts',s.pts);T('rc-best-match',s.best.matchscore!=null?s.best.matchscore:'\u2014');T('rc-combo',s.best.combo!=null?'x'+Math.max(1,s.best.combo):'\u2014');T('rc-best-print',s.best.print!=null?s.best.print+'/100':'\u2014');
 try{var d=JSON.parse(localStorage.getItem('rad.daily')||'null');var el=document.getElementById('rc-daily');
  if(el){el.textContent=d&&d.streak?('Daily Groove streak: '+d.streak+(d.streak===1?' day':' days')+(d.best>d.streak?' (best '+d.best+')':'')):'Play today\u2019s Daily Groove in Rad Match to start a streak.';}}catch(x){}
 var bk=document.getElementById('rc-book');if(bk){bk.innerHTML='';var n=0;BOOK.forEach(function(b){var has=s.stickers.indexOf(b[0])>-1;if(has)n++;var li=document.createElement('li');li.className='rc-s'+(has?'':' is-no');if(b[2])li.dataset.d='1';li.innerHTML='<span class="rc-s__img"><img src="../art/'+b[0]+'.webp" alt="" width="120" height="150" loading="lazy" decoding="async"></span><span>'+(has?b[1]:'? ? ?')+'</span>';li.setAttribute('aria-label',has?b[1]+', collected':'Not found yet');bk.appendChild(li)});T('rc-bookn',n+' / '+BOOK.length)}
 var bd=document.getElementById('rc-badges');if(bd){bd.innerHTML='';BADGES.forEach(function(b){var has=s.badges.indexOf(b[0])>-1;var li=document.createElement('li');li.className='rc-b'+(has?'':' is-no');li.textContent=(has?'\u2605 ':'')+b[1];bd.appendChild(li)})}
 list.innerHTML='';W.forEach(function(w){var open=s.unlocked.indexOf(w.slug)>-1,can=s.pts>=COST;var li=document.createElement('li');li.className='rc-w'+(open?' is-open':'');
  var img='<img src="../rewards/thumb/'+w.slug+'.jpg" alt="'+w.name+' phone wallpaper preview" width="270" height="585" loading="lazy" decoding="async">';
  var act=open?'<a class="btn btn--sm" href="../rewards/'+w.file+'" download>Download</a>':'<button class="btn btn--sm btn--ghost" type="button" data-s="'+w.slug+'"'+(can?'':' disabled aria-disabled="true"')+'>Unlock \u00b7 '+COST+' pts</button>';
  li.innerHTML='<div class="rc-w__img'+(open?'':' is-lock')+'">'+img+'</div><p class="mono rc-w__n">'+w.name+'</p>'+act;list.appendChild(li)})}
list.addEventListener('click',function(e){var b=e.target.closest('button[data-s]');if(!b)return;if(RadPoints.unlock(b.dataset.s,COST)){render();var a=list.querySelector('a[href$="wallpaper-'+b.dataset.s+'.jpg"]');if(a)a.focus()}});
document.addEventListener('radpoints',render);
var rs=document.getElementById('rc-reset');if(rs)rs.addEventListener('click',function(){if(confirm('Reset your Rad Points, stickers and unlocks on this device?'))RadPoints.reset()});
render();
})();
