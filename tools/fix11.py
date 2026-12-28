import re,sys,os
root=sys.argv[1];os.chdir(root)
pr=open('rad-world/print-run/index.html').read()
i=pr.find('<main');j=pr.find('</main>')+7
head,tail=pr[:i],pr[j:]
tail=tail[:tail.find('</html>')+7]
def page(path,depth,title,desc,main,scripts):
    h=head.replace('Print Run — Rad Graphics',title).replace('Print Run: a 30-second game. Line up three ink layers and print a real Rad graphic.',desc)
    t=tail
    if depth==1:
        h=h.replace('../../','../');t=t.replace('../../','../')
    else: pass
    sc=''.join(f'<script src="{"../"*depth}assets/{s}" defer></script>' for s in scripts)
    h=h.replace('aria-current="page" data-track="rad_world_entry"','data-track="rad_world_entry"') if depth==1 else h
    out=h+main+t.replace('</body>',sc+'</body>')
    os.makedirs(os.path.dirname(path),exist_ok=True);open(path,'w').write(out)
# Rad Match
m='''<main id="main" tabindex="-1"><div class="wrap"><nav class="mono crumbs" aria-label="Breadcrumb"><a class="ink-link" href="../../rad-world/index.html">Rad World</a> / Arcade</nav>
<section class="mt" aria-labelledby="mt-h"><p class="mono"><span class="reg"></span> Arcade · Rad Match</p><h1 class="display h2" id="mt-h">Rad Match</h1>
<p class="mt__lede">Flip two cards at a time and find the six matching pairs of Rad graphics. Fewer moves earn more Rad Points.</p>
<div class="mt__hud mono"><span>Moves <b id="mt-moves">0</b></span><a class="ink-link" href="../../rad-club/index.html">Rad Club →</a></div>
<button class="btn btn--orange" id="mt-start" type="button">Deal the cards <span class="arr" aria-hidden="true">→</span></button>
<div class="mt-board" id="mt-board" hidden></div>
<div class="mt__end" id="mt-end" hidden><h2 class="display h3" id="mt-result"></h2><p id="mt-pts"></p><div class="pr__actions"><button class="btn" id="mt-again" type="button">Play again</button><a class="btn btn--ghost" href="../../rad-club/index.html">Spend points at Rad Club</a></div></div>
<p class="muted mt__note">Points stay in this browser only. They are for fun and unlock free wallpapers — no coupons, no cash value.</p></section></div></main>'''
page('rad-world/match/index.html',2,'Rad Match — Rad Graphics','Rad Match: a cute memory game. Match six pairs of Rad graphics and earn Rad Points for free wallpapers.',m,['points.js','match.js'])
# Rad Club
c='''<main id="main" tabindex="-1"><div class="wrap"><section class="rc" aria-labelledby="rc-h"><p class="mono"><span class="reg"></span> Rad Club</p><h1 class="display h1" id="rc-h">Rad Club</h1>
<p class="rc__lede">Play the games, earn Rad Points, unlock free phone wallpapers of the graphics. That is the whole deal.</p>
<div class="rc__stats"><div><p class="mono">Rad Points</p><p class="display rc__big" id="rc-pts">0</p></div><div><p class="mono">Best Rad Match</p><p class="display rc__big" id="rc-best-match">—</p></div><div><p class="mono">Best Print Run</p><p class="display rc__big" id="rc-best-print">—</p></div></div>
<div class="rc__how"><h2 class="display h3">How to earn</h2><ul class="plain mono"><li><b>+3</b> for visiting each day</li><li><b>up to +14</b> for a Rad Match win (fewer moves, more points)</li><li><b>up to +15</b> for a Print Run (cleaner print, more points)</li></ul><p class="muted">Daily limit of 40 points. Points live in this browser only and are not money — they can’t be spent in the store and there are no discount codes. <button class="ink-link" type="button" id="rc-reset">Reset my points</button></p><p><a class="btn btn--orange" href="../rad-world/match/index.html">Play Rad Match</a> <a class="btn btn--ghost" href="../rad-world/print-run/index.html">Play Print Run</a></p></div>
<h2 class="display h3 rc__wh">Free wallpapers</h2><p class="muted">15 points each. Phone size, 1170 × 2532.</p><ul class="plain rc-grid" id="rc-list"></ul></section></div></main>'''
page('rad-club/index.html',1,'Rad Club — Rad Graphics','Play the Rad Graphics games, earn Rad Points and unlock free phone wallpapers.',c,['wall-data.js','points.js','club.js'])
# Print Run page: honest copy + points
p='rad-world/print-run/index.html';s=open(p).read()
s=s.replace('Playing earns nothing but a good print and a discovery in Rad World. No coupons, no timers.','Every print earns Rad Points, which unlock free phone wallpapers at <a class="ink-link" href="../../rad-club/index.html">Rad Club</a>. No coupons, no cash prizes, no timers.')
if 'points.js' not in s: s=s.replace('</body>','<script src="../../assets/points.js" defer></script></body>',1)
open(p,'w').write(s)
# home
h=open('index.html').read()
if 'data-loop' not in h:
    h=h.replace('<figure class="ptile ptile--kb" style="--r:1200 / 630"><img src="./og/stag-beetle-tee.jpg" alt="Stag Beetle Tee on a cream tee" width="1200" height="630" loading="eager" fetchpriority="high" decoding="async"></figure>',
     '<figure class="ptile ptile--kb ptile--vid" style="--r:1200 / 630"><img src="./og/stag-beetle-tee.jpg" alt="Stag Beetle Tee on a cream tee" width="1200" height="630" loading="eager" fetchpriority="high" decoding="async"><video class="ptile__vid" data-loop autoplay muted loop playsinline preload="metadata" poster="./og/stag-beetle-tee.jpg" aria-hidden="true" tabindex="-1"><source src="./video/hero-stag.mp4" type="video/mp4"></video></figure>')
    clips=[('stag-beetle-tee-cream','Stag Beetle Tee','stag-beetle-tee'),('merry-christmas-santa-tee-black','Merry Christmas Santa Tee','merry-christmas-santa-tee'),('off-air-tee-black','Off Air Tee','off-air-tee'),('donkey-tee-cream','Donkey Tee','donkey-tee')]
    cs=''.join(f'<a class="vclip" href="./product/{pg}/index.html"><video data-loop muted loop playsinline preload="none" poster="./video/{v}.jpg" aria-label="{n}, short looping video" width="540" height="960"><source src="./video/{v}.mp4" type="video/mp4"></video><span class="mono">{n} →</span></a>' for v,n,pg in clips)
    sec=f'<section class="section section--tight" aria-labelledby="mo-h"><div class="wrap"><div class="sec-head"><h2 class="display sec-title" id="mo-h">In motion</h2><p class="mono"><a class="ink-link" href="./lookbook/index.html">Lookbook →</a></p></div><div class="vclip-grid">{cs}</div></div></section>'
    play='<section class="section section--tight play" aria-labelledby="pl-h"><div class="wrap"><div class="sec-head"><h2 class="display sec-title" id="pl-h">Play &amp; earn</h2><p class="mono"><a class="ink-link" href="./rad-club/index.html">Rad Club →</a></p></div><div class="play__grid"><a class="play__c" href="./rad-world/match/index.html"><span class="mono">New · 1 minute</span><b class="display">Rad Match</b><span>Find the matching pairs of graphics.</span></a><a class="play__c" href="./rad-world/print-run/index.html"><span class="mono">30 seconds</span><b class="display">Print Run</b><span>Line up three inks for a clean print.</span></a><a class="play__c play__c--o" href="./rad-club/index.html"><span class="mono">Free rewards</span><b class="display">Rad Club</b><span>Earn points, unlock phone wallpapers. No coupons, no catch.</span></a></div></div></section>'
    k=h.find('<section class="section" aria-labelledby="gx-h">')
    h=h[:k]+sec+play+h[k:]
    h=h.replace('</body>','<script src="./assets/points.js" defer></script><script src="./assets/motion.js" defer></script></body>',1)
    open('index.html','w').write(h)
# rad-world index link
p='rad-world/index.html';s=open(p).read()
if 'rad-club' not in s:
    s=s.replace('</main>','<div class="wrap" style="padding-block:var(--s-6)"><p class="mono"><a class="ink-link" href="./match/index.html">Play Rad Match →</a> &nbsp; <a class="ink-link" href="../rad-club/index.html">Rad Club: free wallpapers →</a></p></div></main>',1)
    s=s.replace('</body>','<script src="../assets/points.js" defer></script></body>',1);open(p,'w').write(s)
css='''/*fix11*/.rpts{position:fixed;left:50%;bottom:calc(16px + env(safe-area-inset-bottom));transform:translate(-50%,20px);background:#1c1c1c;color:#f4efe6;font:500 .8rem/1.3 'IBM Plex Mono',ui-monospace,monospace;padding:.7rem 1rem;border-radius:2px;border-bottom:3px solid #b5451b;opacity:0;pointer-events:none;transition:opacity .25s,transform .25s;z-index:90;max-width:calc(100vw - 32px)}.rpts.is-on{opacity:1;transform:translate(-50%,0)}
.ptile--vid{position:relative;overflow:hidden}.ptile__vid{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .6s}.ptile__vid.is-on{opacity:1}
.vclip-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--s-5)}.vclip{display:grid;gap:var(--s-3);text-decoration:none;color:inherit}.vclip video{width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;display:block;background:var(--paper-2)}
.play__grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s-5)}.play__c{display:grid;gap:var(--s-3);align-content:start;padding:var(--s-5);border:2px solid var(--black);background:var(--cream);text-decoration:none;color:inherit;box-shadow:6px 6px 0 var(--black);transition:transform .15s,box-shadow .15s}.play__c b{font-size:clamp(1.8rem,3.4vw,2.6rem);line-height:.95}.play__c:hover,.play__c:focus-visible{transform:translate(-2px,-2px);box-shadow:8px 8px 0 var(--black)}.play__c--o{background:#b5451b;color:#fff}.play__c--o{box-shadow:6px 6px 0 var(--black)}
.mt{padding-block:var(--s-6);display:grid;gap:var(--s-4);justify-items:start}.mt__lede{max-width:46ch}.mt__hud{display:flex;gap:var(--s-5);align-items:center}.mt-board{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--s-3);width:min(100%,640px)}
.mt-card{all:unset;box-sizing:border-box;cursor:pointer;aspect-ratio:4/5;perspective:700px;display:block}.mt-card:focus-visible{outline:3px solid #b5451b;outline-offset:2px}.mt-in{position:relative;display:block;width:100%;height:100%;transform-style:preserve-3d;transition:transform .45s}.is-up .mt-in,.is-done .mt-in{transform:rotateY(180deg)}
.mt-back,.mt-front{position:absolute;inset:0;backface-visibility:hidden;display:grid;place-items:center;border:2px solid var(--black)}.mt-back{background:var(--black);color:var(--cream)}.mt-front{background:var(--cream);transform:rotateY(180deg);padding:8%}.mt-front img{max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain}.is-done .mt-front{background:#efe3cf;border-color:#b5451b}
.mt__end{padding:var(--s-5);border:2px solid var(--black);background:var(--cream);width:min(100%,640px);display:grid;gap:var(--s-3)}.mt__note{font-size:.85rem}
@media(prefers-reduced-motion:reduce){.mt-in{transition:none}.ptile__vid,.rpts{transition:none}}
.rc{padding-block:var(--s-7);display:grid;gap:var(--s-5)}.rc__lede{max-width:46ch;font-size:var(--step-1)}.rc__stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s-5);border-block:1px solid var(--black);padding-block:var(--s-4)}.rc__big{font-size:clamp(2rem,6vw,4rem);line-height:.9}.rc__how ul{display:grid;gap:var(--s-2);padding:0;margin:var(--s-3) 0}.rc__how b{color:#963614}
.rc-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:var(--s-4);padding:0;margin:0;list-style:none}.rc-w{display:grid;gap:var(--s-2);align-content:start}.rc-w__img img{width:100%;height:auto;aspect-ratio:270/585;object-fit:cover;display:block;border:1px solid var(--black)}.rc-w__img.is-lock img{filter:grayscale(1) contrast(.9);opacity:.55}.rc-w__n{font-size:.78rem}
@media(max-width:760px){.vclip-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s-4)}.play__grid{grid-template-columns:1fr}.rc__stats{grid-template-columns:1fr 1fr 1fr;gap:var(--s-3)}.mt-board{gap:var(--s-2)}}
'''
c=open('assets/Base.a11y1.css').read()
if '/*fix11*/' not in c: open('assets/Base.a11y1.css','a').write(css)
print('ok')
