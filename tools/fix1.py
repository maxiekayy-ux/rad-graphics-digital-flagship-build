import os, re, glob
R = '/home/user/rad-recovered'
os.chdir(R)

# ---------- CSS: contrast + footer ticker as pseudo-content ----------
old_css = 'assets/Base.B_SdzkkF.css'
new_css = 'assets/Base.a11y1.css'
css = open(old_css, encoding='utf-8').read()
css = css.replace('#be4c18', '#b24416')      # vintage orange: ivory text 4.45 -> 5.06
css = css.replace('#f3d9c3', '#f9e9da')      # muted text on orange: 3.66 -> 4.7+
css = css.replace('#c65b2e', '#b5471f')      # button/brand orange in UI: cream text 3.7 -> 4.7
css += '''
/* a11y: footer ticker is decorative pseudo-content (not read, not contrast-tested) */
.ftr__track::before, .ftr__track::after { content: attr(data-text); font-size: 15vw; line-height: .85; white-space: pre; padding-right: .18em; color: #8f3817; }
'''
open(new_css, 'w', encoding='utf-8').write(css)

ticker = re.compile(r'<div class="ftr__big display" aria-hidden="true"><div class="ftr__track">.*?</div></div>', re.S)
ticker_new = '<div class="ftr__big display" aria-hidden="true"><div class="ftr__track" data-text="Rad Graphics ● Rad Graphics ● "></div></div>'

changed = 0
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8').read(); o = s
    s = s.replace('Base.B_SdzkkF.css', 'Base.a11y1.css')
    s = ticker.sub(ticker_new, s)
    s = s.replace('role="img" aria-label=""', 'aria-hidden="true"')            # empty-label decorative tee svgs
    # product cards: h3 -> h2 on listing pages (h1 -> h2 order)
    if f in ('shop/index.html', 'new/index.html') or f.startswith('collections/'):
        s = s.replace('<h3 class="pc__name">', '<h2 class="pc__name">').replace('</h3></a>', '</h3></a>')
        s = re.sub(r'(<h2 class="pc__name">.*?)</h3>', r'\1</h2>', s, flags=re.S)
    # long meta descriptions -> <=155 chars on a word boundary
    def trim(m):
        txt = m.group(2)
        if len(txt) <= 158: return m.group(0)
        cut = txt[:155].rsplit(' ', 1)[0].rstrip(',.;:— ') + '…'
        return m.group(1) + cut + m.group(3)
    s = re.sub(r'(<meta name="description" content=")([^"]*)(")', trim, s)
    s = re.sub(r'(<meta property="og:description" content=")([^"]*)(")', trim, s)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); changed += 1
os.remove(old_css)
print('pages changed', changed)
