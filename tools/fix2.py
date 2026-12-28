"""fix2: review fixes + Lookbook page. Usage: python3 fix2.py <site root>  (idempotent)"""
import os, re, sys, html

root = sys.argv[1]
os.chdir(root)

def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)

# ---------- 1. product pages: placeholder note, story sentence ----------
ORIGINAL = {f'RG-00{i}' for i in range(1, 7)}
products = []
for d in sorted(os.listdir('product')):
    p = f'product/{d}/index.html'
    if not os.path.exists(p): continue
    s = rd(p)
    sku = re.search(r'data-sku="(RG-\d+)"', s).group(1)
    note = re.compile(r'<p class="mono muted placeholder-note">[^<]*</p>')
    if sku in ORIGINAL:
        s = note.sub('<p class="mono muted placeholder-note">Concept artwork. Final print files are confirmed before each drop.</p>', s)
    else:
        s = note.sub('', s)
    s = s.replace(' Story to be added.', '')
    wr(p, s)
    products.append((d, sku))

# ---------- 2. home: count link + title ----------
s = rd('index.html')
s = s.replace('<a class="ink-link" href="./new/index.html">View all 15 →</a>',
              '<a class="ink-link" href="./shop/index.html">Shop all 21 →</a>')
s = re.sub(r'<title>Rad Graphics</title>', '<title>Rad Graphics — retro graphic tees and an interactive print shop</title>', s)
wr('index.html', s)

# ---------- 3. CSS: tap targets, price nowrap, lookbook ----------
css_path = 'assets/Base.a11y1.css'
css = rd(css_path)
if '/*fix2*/' not in css:
    css += '''
/*fix2*/
.pc__price{white-space:nowrap}
.pc__quick,.crumbs a,.gal__thumbs button,.opt label span,.ink-link.mono,.hdr__tool{min-height:44px;display:inline-flex;align-items:center}
.opt label span{min-width:44px;justify-content:center}
.ftr a{display:inline-block;padding-block:.6em}
.lookbook{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:var(--s-5,2rem);padding-bottom:var(--s-7,5rem)}
.lb{display:block;text-decoration:none;color:inherit}
.lb__fig{overflow:hidden;background:#e9e1d1;position:relative;aspect-ratio:4/5}
.lb__fig .mock{margin:0}
.lb p{margin:.75rem 0 0}
.lb:hover p{color:#b24416}
'''
    wr(css_path, css)

# ---------- 4. Lookbook page (built from existing studio mockups) ----------
items = []
for d, sku in products:
    s = rd(f'product/{d}/index.html')
    name = html.unescape(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))
    for m in re.finditer(r'<figure class="mock mock--crop.*?</figure>', s, re.S):
        col = re.findall(r'data-colour-pane="(\w+)"', s[:m.start()])[-1]
        fig = m.group(0).replace('../../photo/', '../photo/').replace('loading="lazy"', 'loading="lazy"')
        items.append((sku, name, col, d, fig))
items.sort(key=lambda x: (x[0], x[2]))
cards = ''.join(
    f'<a class="lb" href="../product/{d}/index.html" data-track="product_click" data-track-sku="{sku}">'
    f'<div class="lb__fig">{fig}</div><p class="mono">{sku} · {html.escape(name)} · {col.title()}</p></a>'
    for sku, name, col, d, fig in items)
main = ('<main id="main" tabindex="-1"><div class="wrap"><header class="phead phead--tight">'
        '<p class="mono"><span class="reg"></span> Studio</p><h1 class="display h1">Lookbook</h1>'
        '<p class="lead">Every graphic in the shop, shown on the tee in the studio. Tap one to open it.</p></header>'
        f'<div class="lookbook">{cards}</div></div></main>')
t = rd('about/index.html')
t = re.sub(r'<main id="main".*?</main>', lambda m: main, t, flags=re.S)
t = re.sub(r'<title>.*?</title>', '<title>Lookbook — Rad Graphics</title>', t, flags=re.S)
t = re.sub(r'(<meta name="description" content=")[^"]*', r'\1Every Rad Graphics design shown on the tee in the studio. Browse the full lookbook.', t)
t = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\1Lookbook — Rad Graphics', t)
t = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\1Every Rad Graphics design shown on the tee in the studio.', t)
t = t.replace(' aria-current="page"', '')
os.makedirs('lookbook', exist_ok=True)
# lookbook sits one level deep like about/, so relative paths already match
wr('lookbook/index.html', t)

# ---------- 5. nav + footer link to the Lookbook on every page ----------
anchor = re.compile(r'<a ([^>]*?)href="((?:\.\./|\./)*)collections/index\.html"([^>]*)>Collections</a>(</li>)?')
old_link = re.compile(r'<a [^>]*lookbook/index\.html[^>]*>Lookbook</a>')
def add_link(m):
    attrs = (m.group(1) + 'href="' + m.group(2) + 'lookbook/index.html"' + m.group(3)).replace(' aria-current="page"', '')
    if m.group(4):
        return m.group(0)[:-5] + '</li><li><a ' + attrs + '>Lookbook</a></li>'
    return m.group(0) + '<a ' + attrs + '>Lookbook</a>'
for dp, dn, fn in os.walk('.'):
    for f in fn:
        if not f.endswith('.html'): continue
        p = os.path.join(dp, f)
        s = rd(p)
        n = old_link.sub('', s)
        n = n.replace('</li><li></li>', '</li>')
        n = anchor.sub(add_link, n)
        if n != s: wr(p, n)
print('products', len(products), 'lookbook items', len(items))
