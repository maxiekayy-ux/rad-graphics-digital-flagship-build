"""fix3: make the site an honest storefront for the Dashery store.
Usage: python3 fix3.py <site root> [--fragment-index]   (run once per tree)"""
import os, re, sys, html, json, glob

root = sys.argv[1]
os.chdir(root)
STORE = 'https://radgraphics.dashery.com'
CONCEPT = {f'RG-00{i}' for i in range(1, 7)}

def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def rel(p):
    d = os.path.dirname(os.path.normpath(p))
    return './' if d in ('', '.') else '../' * (d.count('/') + 1)

pages = sorted(glob.glob('**/*.html', recursive=True))
mocks = {}
for f in sorted(os.listdir('mock')):
    m = re.match(r'(.+-tee)-(\w+)\.webp$', f)
    if m: mocks.setdefault(m.group(1), []).append(m.group(2))
for k in mocks: mocks[k].sort(key=lambda c: c != 'cream')

def store_link(cls, text, slug='', sku='', frm=''):
    return (f'<a class="{cls}" href="{STORE}" target="_blank" rel="noopener" data-store-link="{slug}" '
            f'data-track="store_click" data-track-sku="{sku}" data-track-from="{frm}">{text} <span class="arr" aria-hidden="true">↗</span></a>')

# ------------------------------------------------------------------ cards
def fix_card(a, r):
    slug = re.search(r'product/([a-z0-9-]+)/index\.html', a).group(1)
    sku = re.search(r'data-track-sku="(RG-\d+)"', a).group(1)
    concept = sku in CONCEPT
    name = html.unescape(re.search(r'class="pc__name"><a [^>]*>(.*?)</a>', a).group(1))
    cols = mocks.get(slug, [])
    if cols:
        c1 = cols[0]; c2 = cols[1] if len(cols) > 1 else cols[0]
        img = lambda c: f'<img src="{r}mock/{slug}-{c}.webp" alt="" width="640" height="800" loading="lazy" decoding="async">'
        a = re.sub(r'<span class="pc__face pc__face--f">.*?</svg></span>', lambda m: f'<span class="pc__face pc__face--f pc__face--photo">{img(c1)}</span>', a, flags=re.S)
        a = re.sub(r'<span class="pc__face pc__face--b" aria-hidden="true">.*?</svg></span>', lambda m: f'<span class="pc__face pc__face--b pc__face--photo" aria-hidden="true">{img(c2)}</span>', a, flags=re.S)
    a = re.sub(r'<p class="pc__price[^>]*>.*?</p>', '' if concept else f'<p class="pc__price display-semi" data-price-slug="{slug}" hidden></p>', a, flags=re.S)
    a = re.sub(r'aria-label="[^"]*"', f'aria-label="{html.escape(name)}' + (' (coming soon)' if concept else '') + '"', a, count=1)
    if concept:
        a = re.sub(r'(<span class="pc__badge mono">)[^<]*', r'\1Coming soon', a)
        a = a.replace('<article class="pc"', '<article class="pc pc--concept"')
    a = re.sub(r'(<a class="pc__quick mono" href="[^"#]*)#buy("[^>]*>)Quick add \+', r'\1\2' + ('Preview →' if concept else 'View tee →'), a)
    a = a.replace('data-track="quick_add_open"', 'data-track="product_click"')
    return a, concept

card_re = re.compile(r'<article class="pc".*?</article>', re.S)
shop_unit = re.compile(r'<div data-p [^>]*>(<article class="pc".*?</article>)</div>', re.S)

def fix_cards(p, s):
    r = rel(p)
    if p == 'shop/index.html':
        units = []
        def grab(m):
            a, concept = fix_card(m.group(1), r)
            head = m.group(0)[:m.group(0).index('<article')]
            units.append((concept, head, a)); return '\x00'
        s2 = shop_unit.sub(grab, s)
        units.sort(key=lambda u: u[0])
        out = ''.join(re.sub(r'data-i="\d+"', f'data-i="{i}"', h) + a + '</div>' for i, (c, h, a) in enumerate(units))
        s2 = s2.replace('\x00' * len(units), out)
        assert '\x00' not in s2
        return s2
    # other pages: runs of adjacent bare articles
    ms = list(card_re.finditer(s))
    if not ms: return s
    runs, cur = [], [ms[0]]
    for m in ms[1:]:
        if m.start() == cur[-1].end(): cur.append(m)
        else: runs.append(cur); cur = [m]
    runs.append(cur)
    drop_concepts = p in ('index.html', 'new/index.html')
    for run in reversed(runs):
        fixed = [fix_card(m.group(0), r) for m in run]
        fixed.sort(key=lambda x: x[1])
        if drop_concepts: fixed = [f for f in fixed if not f[1]]
        s = s[:run[0].start()] + ''.join(f[0] for f in fixed) + s[run[-1].end():]
    return s

# ------------------------------------------------------------------ product pages
def fix_pdp(p, s):
    slug = p.split('/')[1]
    sku = re.search(r'data-sku="(RG-\d+)"', s).group(1)
    concept = sku in CONCEPT
    name = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1)
    s = s.replace('<form data-atc novalidate>', '<form class="buy__form" novalidate>')
    s = re.sub(r'<fieldset class="field"><legend class="label">Size</legend>.*?</fieldset>', '', s, flags=re.S)
    s = s.replace('<p class="err" data-atc-error hidden role="alert"></p>', '')
    s = s.replace('<legend class="label">Colour — ', '<legend class="label">Shown on — ')
    if concept:
        cta = '<a class="btn btn--block" href="../../shop/index.html">Coming soon · see what\'s in the shop <span class="arr" aria-hidden="true">→</span></a>'
        note = 'This graphic is a studio concept and is not on sale yet.'
        price = '<p class="mono buy__status"><span class="reg"></span> Concept · coming soon</p>'
        sticky = '<a class="btn btn--orange" href="../../shop/index.html">Shop available tees</a>'
    else:
        cta = store_link('btn btn--block btn--orange', 'Buy on the Rad Graphics store', slug, sku, 'pdp')
        note = 'Printed to order. Choose your size and pay securely on our store.'
        price = f'<p class="buy__price display-semi" data-price-slug="{slug}" hidden></p>'
        sticky = store_link('btn btn--orange', 'Buy on our store', slug, sku, 'sticky')
    s = re.sub(r'<button class="btn btn--block btn--orange" type="submit">Add to cart.*?</button></form>', lambda m: '</form>' + cta, s, flags=re.S)
    s = re.sub(r'<p class="mono muted" style="margin-top:var\(--s-3\)">Checkout is standard[^<]*</p>', f'<p class="mono muted" style="margin-top:var(--s-3)">{note}</p>', s)
    s = re.sub(r'<p class="buy__price display-semi">[^<]*</p>', lambda m: price, s)
    # accordions
    s = re.sub(r'(<summary class="mono">Print details</summary>.*?)<p class="muted">.*?</p>',
               r'\1<p>Printed to order by our print partner. Each tee is made when you order it, so nothing sits in a warehouse.</p>', s, flags=re.S)
    s = re.sub(r'(<summary class="mono">Fit &amp; fabric</summary>)<p class="muted">.*?</p>',
               r'\1<p>Garment options, sizes and measurements are shown on our store before you pay, so you can check the fit first.</p>', s, flags=re.S)
    s = re.sub(r'(<summary class="mono">Delivery &amp; returns</summary>)<p class="muted">.*?</p>',
               r'\1<p>Delivery options, costs and times are shown at checkout on our store. Returns follow the store\'s policy. More on the <a class="ink-link" href="../../help/index.html">help page</a>.</p>', s, flags=re.S)
    s = re.sub(r'(<div class="sticky-atc"[^>]*><div><strong class="display-semi">.*?</strong>) <span class="mono muted">[^<]*</span></div><a class="btn btn--orange" href="#buy">[^<]*</a>',
               lambda m: m.group(1) + '</div>' + sticky, s, flags=re.S)
    s = re.sub(r',"offers":\{[^{}]*\}', '', s)
    s = re.sub(r'("@type":"Product".*?"image":")[^"]*', lambda m: m.group(1) + f'/og/{slug}.jpg', s, count=1, flags=re.S)
    return s

# ------------------------------------------------------------------ shared chrome
JOIN = re.compile(r'<div class="ftr__join">.*?</form></div>', re.S)
def fix_chrome(p, s):
    r = rel(p)
    s = re.sub(r'<a class="hdr__tool mono hdr__acct"[^>]*>Account</a>', '', s)
    s = re.sub(r'<button type="button" class="hdr__tool hdr__cart mono"[^>]*>Cart <span data-cart-count[^>]*>\d*</span></button>',
               lambda m: f'<a class="hdr__tool mono hdr__store" href="{STORE}" target="_blank" rel="noopener" data-store-link="" data-track="store_click" data-track-from="header">Store ↗</a><span data-cart-count data-n="0" hidden></span>', s)
    s = re.sub(r'<a href="[^"]*account/index\.html" class="menu__link menu__link--sm mono">Account</a>',
               lambda m: f'<a href="{r}lookbook/index.html" class="menu__link menu__link--sm mono">Lookbook</a><a href="{r}help/index.html" class="menu__link menu__link--sm mono">Help</a>', s)
    s = JOIN.sub(lambda m: '<div class="ftr__join"><div><p class="mono"><span class="reg blink"></span> Printed to order</p>'
                 '<h2 class="display ftr__h">Find your<br>next tee</h2></div><div class="nl"><p class="nl__lede">Every graphic is printed when you order it. '
                 'Sizes, prices and secure checkout are on the Rad Graphics store.</p>'
                 + store_link('btn btn--orange', 'Open the store', '', '', 'footer') + '</div></div>', s)
    if 'assets/store.js' not in s:
        tag = f'<script src="{r}assets/site-config.js"></script><script src="{r}assets/store.js" defer></script>'
        s = s.replace('</body>', tag + '</body>', 1) if '</body>' in s else s + tag
    return s

# ------------------------------------------------------------------ page copy
def set_main(s, new): return re.sub(r'<main id="main".*?</main>', lambda m: new, s, flags=re.S)

FAQ = [
 ('How do I buy a tee?', 'Open any tee and press “Buy on the Rad Graphics store”. You choose your size and pay on our store, which is hosted by Dashery.'),
 ('Are the tees printed to order?', 'Yes. Each tee is printed by our print partner when you order it.'),
 ('What sizes are there?', 'Sizes and measurements are shown on each design in our store, before you pay.'),
 ('How much is delivery and how long does it take?', 'Delivery options, costs and estimated times are shown at checkout once you enter your address.'),
 ('Can I return or exchange an order?', 'Returns and exchanges follow the store\'s policy, which is linked at checkout and in your order confirmation email.'),
 ('I have a question about an order', 'Use the order help link in your confirmation email from the store, so your order details reach the right team.'),
]
def help_main():
    ids = ['buy', 'made', 'sizes', 'delivery', 'returns', 'contact']
    body = ''.join(f'<h2 id="{i}" class="display h4">{html.escape(q)}</h2><p>{html.escape(a)}</p>' for i, (q, a) in zip(ids, FAQ))
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
    return ('<main id="main" tabindex="-1"><div class="wrap art-page"><header class="phead"><p class="mono"><span class="reg"></span> Help</p>'
            '<h1 class="display h1">Help</h1></header><div class="prose">' + body + '<p>' +
            store_link('btn btn--orange', 'Open the store', '', '', 'help') + '</p></div></div>'
            '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script></main>')

def legal_main():
    return ('<main id="main" tabindex="-1"><div class="wrap art-page"><header class="phead"><p class="mono"><span class="reg"></span> Legal</p>'
            '<h1 class="display h1">Legal</h1></header><div class="prose">'
            '<h2 id="terms" class="display h4">Terms</h2><p>This website is a showcase for Rad Graphics designs. Purchases are made on the Rad Graphics store, hosted by Dashery, and are covered by that store\'s terms of sale, delivery and returns policies, which are shown at checkout.</p>'
            '<p>All graphics, photographs and text on this site belong to Rad Graphics. Please do not reuse them without permission.</p>'
            '<h2 id="privacy" class="display h4">Privacy</h2><p>This site does not ask for your name, email or payment details. It saves your sound preference and Rad World discoveries in your browser\'s local storage so they are still there next time. That information stays on your device.</p>'
            '<p>When you follow a link to our store, the store\'s own privacy policy applies.</p>'
            '<h2 id="cookies" class="display h4">Cookies</h2><p>This site sets no cookies of its own.</p>'
            '<h2 id="accessibility" class="display h4">Accessibility</h2><p>Rad Graphics aims to meet WCAG 2.2 AA. Every Rad World object also appears as a plain link in a list view, and animated effects respect your system\'s reduced-motion setting.</p>'
            '</div></div></main>')

def checkout_main(r):
    return ('<main id="main" tabindex="-1"><div class="wrap art-page"><header class="phead"><p class="mono"><span class="reg"></span> Checkout</p>'
            '<h1 class="display h1">Checkout is on our store</h1></header><div class="prose"><p class="lead">You choose your size and pay on the Rad Graphics store. Every tee is printed to order.</p><p>'
            + store_link('btn btn--orange', 'Open the store', '', '', 'checkout') +
            f'</p><p><a class="ink-link" href="{r}shop/index.html">Back to the shop</a></p></div></div></main>')

TRUST = ('<section class="trust" aria-label="How buying works"><div class="wrap trust__in">'
         '<div><p class="mono"><span class="reg"></span> 01</p><h2 class="display-semi trust__h">Printed to order</h2><p>Your tee is made when you order it. Nothing sits in a warehouse.</p></div>'
         '<div><p class="mono"><span class="reg"></span> 02</p><h2 class="display-semi trust__h">Checkout on our store</h2><p>Pick your size and pay securely on the Rad Graphics store.</p></div>'
         '<div><p class="mono"><span class="reg"></span> 03</p><h2 class="display-semi trust__h">Original graphics</h2><p>Illustrated art, a cast of characters and a Christmas run.</p></div>'
         '</div></section>')

def fix_home(s):
    # hero: lead with a real design
    s = re.sub(r'<div class="ptile__art ptile__art--cream" role="img" aria-label="Off Air graphic[^"]*">.*?</svg></div>',
               lambda m: '<div class="ptile__art ptile__art--cream" role="img" aria-label="Stag Beetle graphic printed on a cream tee, with roller skate, denim, camera and sunglasses"><img src="./art/sm/stag-beetle.webp" alt="" width="640" height="427"></div>', s, count=1, flags=re.S)
    s = s.replace('--r:16 / 9;--cx:0.62;--cy:0.48;--pw:0.2"', '--r:16 / 9;--cx:0.62;--cy:0.47;--pw:0.22"', 1)
    s = s.replace('href="./product/off-air-tee/index.html" data-track="shop_entry" data-track-from="hero_photo"><span>RG-001 · Off Air Tee</span>',
                  'href="./product/stag-beetle-tee/index.html" data-track="shop_entry" data-track-from="hero_photo"><span>RG-008 · Stag Beetle Tee</span>')
    s = s.replace('Graphics for people who read the small print.</p>', 'Retro graphic tees, printed to order.</p>', 1)
    s = s.replace('href="./new/index.html" data-track="hero_cta" data-track-cta="shop_the_drop">Shop the drops', 'href="./shop/index.html" data-track="hero_cta" data-track-cta="shop_the_drop">Shop the tees')
    s = s.replace('<b>Three inks or fewer</b>', '<b>Printed to order</b>').replace('<b>Archive updated</b>', '<b>Christmas tees in the shop</b>')
    s = s.replace('<span>Three inks or fewer</span>', '<span>Printed to order</span>')
    s = s.replace('Shop all 21 →', 'Shop all →')
    if 'class="trust"' not in s:
        s = s.replace('<div class="kinetic" aria-hidden="true">', TRUST + '<div class="kinetic" aria-hidden="true">', 1)
    # Christmas row, built from the collection page cards
    if 'id="xmas-h"' not in s:
        x = rd('collections/christmas/index.html')
        cards = ''.join(m.group(0) for m in card_re.finditer(x))
        cards = cards.replace('../', './').replace('<h2 class="pc__name">', '<h3 class="pc__name">').replace('</a></h2>', '</a></h3>')
        sec = ('<section class="section section--tight" aria-labelledby="xmas-h"><div class="wrap"><div class="sec-head"><h2 class="display sec-title" id="xmas-h">Christmas tees</h2>'
               '<p class="mono"><a class="ink-link" href="./collections/christmas/index.html">See the collection →</a></p></div>'
               f'<div class="grid-products" style="grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr))">{cards}</div></div></section>')
        i = s.find('<section class="section section--tight" aria-labelledby="s')
        s = s[:i] + sec + s[i:]
    return s

def fix_copy(p, s):
    r = rel(p)
    if p == 'index.html': s = fix_home(s)
    if p == 'help/index.html': s = set_main(s, help_main())
    if p == 'legal/index.html': s = set_main(s, legal_main())
    if p == 'checkout/index.html':
        s = set_main(s, checkout_main(r))
        s = re.sub(r'<script type="module" src="[^"]*index\.astro_astro_type_script_index_0_lang\.jmPDEOeC\.js"></script>', '', s)
    if p == 'about/index.html':
        s = re.sub(r'<p class="lead">Rad Graphics makes tees.*?</p>', '<p class="lead">Rad Graphics makes retro graphic tees: illustrated art, a cast of characters with opinions, and a Christmas run. The website works like a place, with a print shop you can walk around in, an archive you can dig through and an arcade with one game in it.</p>', s, flags=re.S)
        s = re.sub(r'<p>You can buy a shirt in under a minute.*?</p>', '<p>Every tee is printed to order. You pick a design here, then choose your size and pay on our store. If you want to wander first, the doors are open.</p>', s, flags=re.S)
        s = re.sub(r'<p class="muted">This page is a short placeholder\..*?</p>', '', s, flags=re.S)
    if p == 'collections/index.html':
        s = s.replace('Working titles', 'Six worlds')
        s = re.sub(r'<div class="sec-head"><h2 class="mono">Accessories</h2>.*?</figure></div>', '', s, flags=re.S)
    if p == 'new/index.html':
        s = re.sub(r'Drop 001 is five original graphics.*?finished illustrated artwork\.', 'Illustrated art tees, the character series and the Christmas run. All printed to order.', s, flags=re.S)
        s = s.replace('RG-001 → RG-011', 'RG-007 → RG-021')
    if p == 'shop/index.html':
        s = s.replace('<option value="p-asc">Price: low to high</option><option value="p-desc">Price: high to low</option>', '')
    if p == 'account/index.html' and 'name="robots"' not in s:
        s = s.replace('</head>', '<meta name="robots" content="noindex"></head>', 1)
    s = s.replace('No coupons, no timers on checkout.', 'No coupons, no timers.')
    return s

for p in pages:
    s = rd(p); o = s
    s = fix_cards(p, s)
    if p.startswith('product/'): s = fix_pdp(p, s)
    s = fix_copy(p, s)
    s = fix_chrome(p, s)
    if s != o: wr(p, s)

# ------------------------------------------------------------------ assets
slugs = sorted(d for d in os.listdir('product'))
real = [d for d in slugs if re.search(r'data-sku="(RG-\d+)"', rd(f'product/{d}/index.html')).group(1) not in CONCEPT]
cfg = ['// Rad Graphics store settings. Edit this one file, then re-upload the site.',
       '// For each tee, paste its product page address from your Dashery store and its price.',
       '// Leave a value empty ("") and the site links to the store front page and shows no price.',
       'window.RAD_STORE = {', f'  storeUrl: "{STORE}",', '  products: {']
cfg += [f'    "{d}": {{ url: "", price: "" }},' for d in real]
cfg += ['  }', '};', '']
if not os.path.exists('assets/site-config.js'): wr('assets/site-config.js', '\n'.join(cfg))
wr('assets/store.js', r'''(function () {
  var cfg = window.RAD_STORE || {}, prods = cfg.products || {};
  function apply(rootEl) {
    rootEl.querySelectorAll('[data-store-link]').forEach(function (a) {
      var p = prods[a.getAttribute('data-store-link')];
      a.href = (p && p.url) || cfg.storeUrl || a.href;
    });
    rootEl.querySelectorAll('[data-price-slug]').forEach(function (el) {
      var p = prods[el.getAttribute('data-price-slug')];
      if (p && p.price) { el.textContent = p.price; el.hidden = false; }
    });
  }
  apply(document);
  // Rad World panel: send people to the product page instead of a cart
  var link = document.getElementById('pp-link');
  if (link) link.textContent = 'View this tee →';
})();
''')
css = rd('assets/Base.a11y1.css')
if '/*fix3*/' not in css:
    css += '''
/*fix3*/
.pc__face--photo{padding:0}
.pc__face--photo img{width:100%;height:100%;object-fit:cover;display:block}
.pc--concept .pc__face--photo img{filter:saturate(.75)}
.pc--concept .pc__badge{background:#b24416;color:#fff}
.ptile__art img{width:100%;height:auto;display:block}
.buy__status{margin:.75rem 0}
.hdr__store{text-decoration:none}
.trust{border-block:1px solid var(--line-strong,#1c1c1c);padding-block:var(--s-6,2.5rem)}
.trust__in{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:var(--s-5,2rem)}
.trust__h{font-size:1.35rem;margin:.5rem 0 .35rem}
.trust p{margin:0}
#pp-form button[type=submit],#pp-form fieldset+fieldset,#pp-price,#pp-form [data-atc-error]{display:none!important}
#pp-link{display:flex;justify-content:center;align-items:center;min-height:52px;background:#1c1c1c;color:#f4efe6;text-decoration:none;padding-inline:1rem}
'''
    wr('assets/Base.a11y1.css', css)
print('pages', len(pages), 'real', len(real))
