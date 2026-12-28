import os, re, sys, json
from PIL import Image

root = sys.argv[1]
art = os.path.join(root, 'art')
sm = os.path.join(art, 'sm')
os.makedirs(sm, exist_ok=True)
names = [f for f in os.listdir(art) if f.endswith('.webp')]
for f in names:
    im = Image.open(os.path.join(art, f)).convert('RGBA')
    w, h = im.size
    nw = 640
    if w > nw:
        im = im.resize((nw, round(h * nw / w)), Image.LANCZOS)
    im.save(os.path.join(sm, f), 'WEBP', quality=82, method=6)
    print(f, os.path.getsize(os.path.join(art, f)) // 1024, '->', os.path.getsize(os.path.join(sm, f)) // 1024, 'KB')

# repoint card images (everything except product detail pages) to small versions
pat = re.compile(r'((?:\.\./)*|/)art/(?!sm/)([a-z0-9-]+\.webp)')
changed = 0
for dp, dn, fn in os.walk(root):
    rel = os.path.relpath(dp, root)
    if rel.startswith('product'):
        continue
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        n = pat.sub(lambda m: m.group(1) + 'art/sm/' + m.group(2), s)
        if n != s:
            open(p, 'w', encoding='utf-8').write(n)
            changed += 1
print('pages changed', changed)

# drop price-0 offers from product JSON-LD (store-linked items have no price here)
fixed = 0
for dp, dn, fn in os.walk(os.path.join(root, 'product')):
    for f in fn:
        if f != 'index.html':
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        n = re.sub(r',"offers":\{"@type":"Offer","url":"[^"]*","price":0,"priceCurrency":"USD"\}', '', s)
        if n != s:
            open(p, 'w', encoding='utf-8').write(n)
            fixed += 1
print('price-0 offers removed on', fixed, 'pages')
