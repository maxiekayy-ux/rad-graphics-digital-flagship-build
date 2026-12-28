import json,os,re,sys,glob
from PIL import Image
root=sys.argv[1];os.chdir(root)
idx=json.load(open('/tmp/claude-0/s/779834628120/scratchpad/artpng2/index.json'))
by={}
for o in idx: by.setdefault(o['slug'],{})['black' if o['dark'] else 'cream']=o['name']
pick={s:(v.get('cream') or v['black']) for s,v in by.items()}
for s,n in pick.items():
    Image.open(f'/tmp/claude-0/s/779834628120/scratchpad/worn/out/{n}-4x5.png').convert('RGB').resize((800,1000),Image.LANCZOS).save(f'mock/worn-{s}.webp',quality=82)
n_done=0
for s,n in pick.items():
    p=f'product/{s}/index.html'
    if not os.path.exists(p): continue
    h=open(p).read()
    if 'class="pdw' in h: continue
    i=h.find('class="section section--tight pdx'); 
    if i<0: continue
    j=h.find('</section>',i)+len('</section>')
    name=re.search(r'<h1[^>]*>(.*?)</h1>',h,re.S).group(1)
    name=re.sub('<[^>]+>','',name)
    blk=(f'<section class="section section--tight pdw" aria-label="Shown worn"><div class="wrap pdw__in"><figure class="pdw__fig"><img src="../../mock/worn-{s}.webp" alt="{name} shown worn, front view" width="800" height="1000" loading="lazy" decoding="async"></figure>'
         f'<div class="pdw__copy"><p class="mono"><span class="reg"></span> On the body</p><h2 class="display pdw__h">How it wears</h2><p>A boxy, relaxed shape with the graphic sitting high on the chest.</p><p class="mono pdw__note">Illustrative image: a generated visualisation of this graphic on a plain tee. Fit and colour on the real tee may differ slightly.</p></div></div></section>')
    open(p,'w').write(h[:j]+blk+h[j:]);n_done+=1
print('pdp',n_done)
# home
h=open('index.html').read()
if 'class="section section--tight pdw-home' not in h:
    picks=['stag-beetle-tee','merry-christmas-santa-tee','off-air-tee','no-requests-tee']
    figs=''
    for s in picks:
        nm=s.replace('-',' ').title()
        figs+=f'<a class="pdwh" href="./product/{s}/index.html"><img src="./mock/worn-{s}.webp" alt="{nm} shown worn" width="800" height="1000" loading="lazy" decoding="async"><span class="mono">{nm} →</span></a>'
    sec=f'<section class="section section--tight pdw-home" aria-labelledby="worn-h"><div class="wrap"><div class="sec-head"><h2 class="display sec-title" id="worn-h">On the body</h2><p class="mono"><a class="ink-link" href="./shop/index.html">Shop all →</a></p></div><div class="pdwh-grid">{figs}</div><p class="mono pdw__note">Illustrative images: generated visualisations of each graphic on a plain tee.</p></div></section>'
    k=h.find('<section class="section" aria-labelledby="gx-h">')
    h=h[:k]+sec+h[k:]
    open('index.html','w').write(h);print('home ok')
css='''/*fix10*/.pdw__in{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:var(--s-7);align-items:center}
.pdw__fig{margin:0;aspect-ratio:4/5;overflow:hidden;background:var(--paper-2)}.pdw__fig img{width:100%;height:100%;object-fit:cover;display:block}
.pdw__copy{display:grid;gap:var(--s-4);align-content:center;justify-items:start}.pdw__h{font-size:clamp(2.2rem,5vw,4rem);line-height:.92}.pdw__note{font-size:.78rem;opacity:.75;max-width:52ch}
.pdwh-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--s-5);margin-bottom:var(--s-4)}.pdwh{display:grid;gap:var(--s-3);text-decoration:none;color:inherit}
.pdwh img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:var(--paper-2)}
@media(max-width:760px){.pdw__in{grid-template-columns:1fr;gap:var(--s-5)}.pdwh-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s-4)}}
'''
c=open('assets/Base.a11y1.css').read()
if '/*fix10*/' not in c: open('assets/Base.a11y1.css','a').write(css)
