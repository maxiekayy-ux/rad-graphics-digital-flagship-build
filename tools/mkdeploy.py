import os, re, shutil, glob
SRC = '/home/user/rad-recovered'
DST = '/home/user/rad-deploy'
shutil.rmtree(DST, ignore_errors=True)
shutil.copytree(SRC, DST)
os.chdir(DST)

# 1) index.html: the saved copy is the host's skeleton + our fragment. Build a proper full document.
s = open('index.html', encoding='utf-8').read()
frag = s.split('</head><body>', 1)[1].rsplit('</body></html>', 1)[0].strip()
frag = frag.replace('<meta name="claude:viewport-fit-sides" content="cover">', '', 1).strip()
i = frag.index('<a class="skip"')
head, body = frag[:i], frag[i:]
doc = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
       '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
       + head + '</head><body>' + body + '</body></html>')
open('index.html', 'w', encoding='utf-8').write(doc)

# 2) remove placeholder-domain tags (a canonical pointing at a domain that doesn't exist hurts SEO).
#    set-domain.py puts the real ones back.
for f in glob.glob('**/*.html', recursive=True):
    t = open(f, encoding='utf-8').read(); o = t
    t = re.sub(r'<link rel="canonical" href="https://radgraphics\.example[^"]*">', '', t)
    t = re.sub(r'<meta property="og:url" content="https://radgraphics\.example[^"]*">', '', t)
    t = t.replace('https://radgraphics.example', '')   # ld+json urls become relative-safe until set-domain runs
    if t != o: open(f, 'w', encoding='utf-8').write(t)

open('robots.txt', 'w').write('User-agent: *\nAllow: /\nDisallow: /checkout/\nDisallow: /secret/\nDisallow: /account/\nDisallow: /search/\n')

open('set-domain.py', 'w').write('''#!/usr/bin/env python3
"""Run once you know the live address:  python3 set-domain.py https://www.yourdomain.com
Adds canonical + og:url + og:image to every page, writes sitemap.xml and links it in robots.txt."""
import sys, os, glob, re
dom = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else sys.exit(__doc__)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NOINDEX = ('checkout/', 'account/', 'search/', 'secret/', '404.html')
urls = []
for f in sorted(glob.glob('**/*.html', recursive=True)):
    path = '/' + f[:-10] if f.endswith('/index.html') else ('/' if f == 'index.html' else '/' + f)
    path = path.replace('//', '/')
    if f.endswith('index.html'): path = '/' + f[:-len('index.html')]
    if f == 'index.html': path = '/'
    url = dom + path
    t = open(f, encoding='utf-8').read()
    t = re.sub(r'<link rel="canonical"[^>]*>|<meta property="og:url"[^>]*>|<meta property="og:image"[^>]*>', '', t)
    tags = f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta property="og:image" content="{dom}/photo/pack/01-homepage-hero.webp">'
    t = t.replace('</head>', tags + '</head>', 1)
    open(f, 'w', encoding='utf-8').write(t)
    if not any(n in f for n in NOINDEX): urls.append(url)
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\\n' + ''.join(f'<url><loc>{u}</loc></url>\\n' for u in urls) + '</urlset>\\n')
r = open('robots.txt').read().split('Sitemap:')[0].rstrip() + f'\\nSitemap: {dom}/sitemap.xml\\n'
open('robots.txt', 'w').write(r)
print('done:', len(urls), 'pages in sitemap.xml')
''')
print('deploy copy ready')
