/* Looping product videos: muted, lazy, paused off-screen, never forced on reduced-motion or data-saver. */
(function(){
var calm=matchMedia('(prefers-reduced-motion: reduce)').matches||(navigator.connection&&navigator.connection.saveData);
var vs=[].slice.call(document.querySelectorAll('video[data-loop]'));if(!vs.length)return;
vs.forEach(function(v){v.addEventListener('playing',function(){v.classList.add('is-on')})});
if(calm){vs.forEach(function(v){v.removeAttribute('autoplay');v.pause()});return}
if(!('IntersectionObserver' in window)){vs.forEach(function(v){v.play().catch(function(){})});return}
var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(v.preload==='none')v.preload='auto';var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause()})},{threshold:.25});
vs.forEach(function(v){io.observe(v)});
})();
