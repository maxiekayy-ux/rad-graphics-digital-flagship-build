import re,sys,os,glob,html
root=sys.argv[1]; os.chdir(root)
DARK={'after-dark-sounds-better-tee'}
# 1 collection descriptions: cut at a sentence end
for f in glob.glob('collections/*/index.html'):
    s=open(f).read()
    def fx(m):
        c=m.group(2)
        if c.endswith('…'):
            c=c[:-1]; i=c.rfind('. ')
            c=c[:i+1] if i>40 else c.rstrip(' ,;:')+'.'
        return m.group(1)+c+m.group(3)
    s=re.sub(r'(<meta name="description" content=")([^"]*)(")',fx,s,count=1)
    s=re.sub(r'(<meta property="og:description" content=")([^"]*)(")',fx,s,count=1)
    open(f,'w').write(s)
# 2 product page graphic band
n=0
for f in glob.glob('product/*/index.html'):
    s=open(f).read()
    if 'class="section section--tight pdx' in s: continue
    slug=f.split('/')[1]
    m=re.search(r'art/(?:sm/)?([a-z0-9-]+)\.webp',s)
    if not m: continue
    name=html.unescape(re.search(r'<h1[^>]*>(.*?)</h1>',s).group(1))
    story=re.search(r'<summary class="mono">Graphic story</summary><p>(.*?)</p>',s)
    story=story.group(1) if story else ''
    lab=re.search(r'class="art-graphic mock__svg"[^>]*aria-label="([^"]*)"',s)
    alt=lab.group(1) if lab else name+' artwork'
    dark=' pdx--dark' if slug in DARK else ''
    band=('<section class="section section--tight pdx%s" aria-labelledby="pdx-h"><div class="wrap pdx__in">'
      '<figure class="pdx__art"><img src="../../art/%s.webp" alt="%s" loading="lazy" decoding="async"></figure>'
      '<div class="pdx__copy"><p class="mono"><span class="reg"></span> The graphic</p><h2 class="display pdx__h" id="pdx-h">%s</h2><p class="pdx__story">%s</p>'
      '<ol class="pdx__steps plain"><li><b class="mono">01</b><span>Open this tee on our store and pick your size and colour.</span></li>'
      '<li><b class="mono">02</b><span>Pay securely at the store checkout.</span></li>'
      '<li><b class="mono">03</b><span>Your tee is printed for your order and sent to you.</span></li></ol>'
      '<a class="btn btn--orange" href="https://radgraphics.dashery.com" target="_blank" rel="noopener" data-store-link="%s" data-track="store_click" data-track-from="pdp_band">Buy on the Rad Graphics store <span class="arr" aria-hidden="true">↗</span></a>'
      '</div></div></section>')%(dark,m.group(1),html.escape(alt,quote=True),html.escape(name.replace(' Tee','')),story,slug)
    k=s.find('<section class="section" aria-labelledby="rec-h">')
    if k<0: continue
    s=s[:k]+band+s[k:]; open(f,'w').write(s); n+=1
print('bands',n)
# 3 newsletter slot in footer + legal line
NL=('<form class="nl__form" data-nl hidden method="post" target="_blank" rel="noopener"><label class="mono" for="nl-email">Get drop news by email</label>'
    '<div class="nl__row"><input id="nl-email" class="nl__input" type="email" name="email" required autocomplete="email" placeholder="you@example.com">'
    '<button class="btn" type="submit">Join the list</button></div><p class="nl__small">New tees and drops only. Unsubscribe any time.</p></form>')
for f in glob.glob('**/*.html',recursive=True):
    s=open(f).read(); o=s
    if 'data-nl' not in s:
        s=re.sub(r'(<div class="nl"><p class="nl__lede">.*?</a>)(</div>)',lambda m:m.group(1)+NL+m.group(2),s,count=1,flags=re.S)
    if s!=o: open(f,'w').write(s)
p='legal/index.html'; s=open(p).read()
if 'mailing list' not in s:
    s2=s.replace("This site does not ask for your name, email or payment details.","This site does not ask for your name or payment details. If you join our mailing list, your email address goes straight to our email provider and is used only to send Rad Graphics news; every email includes an unsubscribe link.")
    print('legal',s2!=s); open(p,'w').write(s2)
# 4 config + js + css
p='assets/site-config.js'; s=open(p).read()
if 'newsletter' not in s:
    s=s.replace('window.RAD_STORE = {','''window.RAD_STORE = {
  // Newsletter: paste the form address ("action" URL) from your email provider's signup form.
  // emailField is the name that provider uses for the email box (often "email", "EMAIL" or "email_address").
  // While action is empty the signup box stays hidden.
  newsletter: { action: "", emailField: "email" },''',1); open(p,'w').write(s)
p='assets/store.js'; s=open(p).read()
if 'data-nl' not in s:
    s=s.replace("  apply(document);","""  apply(document);
  var nl = cfg.newsletter || {};
  if (nl.action) document.querySelectorAll('[data-nl]').forEach(function (f) {
    f.action = nl.action; f.querySelector('input[type=email]').name = nl.emailField || 'email'; f.hidden = false;
  });""",1); open(p,'w').write(s)
p='assets/Base.a11y1.css'; s=open(p).read()
if '/*fix5*/' not in s:
    s+='''/*fix5*/.pdx{background:var(--paper-2);border-block:1px solid color-mix(in srgb,var(--black) 14%,transparent)}.pdx__in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:var(--s-7);align-items:center}.pdx__art{margin:0;display:grid;place-items:center;aspect-ratio:1/1;background:var(--cream);padding:9%}.pdx--dark .pdx__art{background:#26252a}.pdx__art img{max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain}.pdx__copy{display:grid;gap:var(--s-4);align-content:center;justify-items:start}.pdx__h{font-size:var(--step-5,clamp(2.2rem,5vw,4rem));line-height:.92}.pdx__story{font-size:var(--step-1);line-height:1.3;max-width:38ch}.pdx__steps{display:grid;gap:var(--s-3);margin:var(--s-2) 0;padding:0;list-style:none;border-top:1px solid currentColor;width:100%}.pdx__steps li{display:grid;grid-template-columns:3ch 1fr;gap:var(--s-3);padding-top:var(--s-3);border-bottom:1px solid color-mix(in srgb,currentColor 25%,transparent);padding-bottom:var(--s-3)}.pdx__steps b{color:var(--orange,#B5451B)}.nl__form{display:grid;gap:var(--s-2);margin-top:var(--s-4)}.nl__form[hidden]{display:none}.nl__input{flex:1;min-height:48px;padding:0 var(--s-3);background:transparent;border:1.5px solid currentColor;color:inherit;font:inherit}.nl__input::placeholder{color:inherit;opacity:.6}.nl__small{font-size:var(--step--1);opacity:.85}@media(max-width:760px){.pdx__in{grid-template-columns:1fr;gap:var(--s-5)}[aria-labelledby="xmas-h"] .grid-products,[aria-labelledby="rec-h"] .grid-products,[aria-labelledby="drop-h"] .grid-products{grid-template-columns:repeat(2,minmax(0,1fr))!important}.studio3{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:var(--s-3);padding-bottom:var(--s-2);-webkit-overflow-scrolling:touch}.studio3__item{flex:0 0 76%;scroll-snap-align:start}}'''
    open(p,'w').write(s)
