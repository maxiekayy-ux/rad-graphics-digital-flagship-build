import re,sys,os,glob,html,shutil
root=sys.argv[1]; os.chdir(root)
for f in glob.glob('/tmp/claude-0/s/779834628120/scratchpad/out/*.webp'):
    shutil.copy(f,'mock/'+os.path.basename(f))
have={os.path.basename(f)[:-5] for f in glob.glob('mock/*.webp')}
def img(rel,slug,col,alt,cls=''):
    return f'<img{cls} src="{rel}mock/{slug}-{col}.webp" alt="{alt}" width="800" height="1000" loading="lazy" decoding="async">'
# 1 attrs on cards
for f in glob.glob('**/*.html',recursive=True):
    s=open(f).read();o=s
    s=re.sub(r'(src="[^"]*mock/[^"]+\.webp" alt="" )width="640" height="800"',r'\1width="800" height="1000"',s)
    if f=='lookbook/index.html':
        def lb(m):
            slug=m.group(1); fig=m.group(2)
            col='black' if 'mock--dark' in fig else 'cream'
            alt=re.search(r'aria-label="([^"]*)"',fig).group(1).replace('in the Rad Graphics studio','')
            alt=alt.strip()
            return m.group(0).split('<div class="lb__fig">')[0]+'<div class="lb__fig">'+img('../',slug,col,alt)+'</div>'
        s=re.sub(r'<a class="lb" href="\.\./product/([^/]+)/index\.html"[^>]*>(?:(?!</a>).)*?<div class="lb__fig">(<figure.*?</figure>)</div>',
                 lambda m: lb(m)+'',s,flags=re.S)
    if f.startswith('product/'):
        slug=f.split('/')[1]
        def pp(m):
            col=m.group(1); fig=m.group(3)
            if f'{slug}-{col}' not in have: return m.group(0)
            alt=re.search(r'aria-label="([^"]*)"',fig).group(1)
            return m.group(0).replace(fig,img('../../',slug,col,alt))
        s=re.sub(r'<div class="gal__col" data-colour-pane="(\w+)">((?:(?!data-colour-pane).)*?data-view-pane="photo">)(<figure.*?</figure>)',pp,s,flags=re.S)
    if f=='index.html':
        def st(m):
            slug=m.group(1); dark='mock--dark' in m.group(2)
            return m.group(0)
        for slug,col,alt in [('stag-beetle-tee','cream','Stag Beetle Tee on a cream tee'),('merry-christmas-santa-tee','black','Merry Christmas Santa Tee on a washed black tee'),('donkey-tee','cream','Donkey Tee on a cream tee')]:
            s=re.sub(r'(<a class="studio3__item" href="\./product/%s/index\.html"[^>]*><div class="studio3__img">)<figure.*?</figure>(</div>)'%slug,
                     lambda m: m.group(1)+img('./',slug,col,alt)+m.group(2),s,count=1,flags=re.S)
        s=s.replace('id="studio-h">In the studio<','id="studio-h">On the tee<')
    if s!=o: open(f,'w').write(s)
p='assets/Base.a11y1.css';c=open(p).read()
if '/*fix6*/' not in c:
    c+='/*fix6*/.gal__pane--photo>img{width:100%;height:100%;object-fit:cover;display:block}.lb__fig>img,.studio3__img>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}.studio3__img{position:relative;aspect-ratio:4/5;overflow:hidden;background:var(--paper-2)}'
    open(p,'w').write(c)
print('done')
