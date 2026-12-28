import os,re,sys,glob
os.chdir(sys.argv[1])
for p in glob.glob('**/*.html',recursive=True):
    s=open(p,encoding='utf-8').read(); o=s
    s=s.replace('THREE INKS OR FEWER · NEW','PRINTED TO ORDER · NEW')
    s=re.sub(r' — and add to cart without leaving the room\.?','.',s)
    s=re.sub(r'You can add to cart without leaving the room, or skip it and just shop\.','Open any tee from the rack, or skip it and just shop.',s)
    s=s.replace('Campaign film · placeholder reel','Channel guide')
    s=s.replace(' (placeholder art)','')
    s=s.replace('Every Rad graphic is drawn with three inks or fewer.','The Rad concept series is drawn with three inks or fewer.')
    s=s.replace('every rad graphic is drawn with three inks or fewer.','the rad concept series is drawn with three inks or fewer.')
    s=re.sub(r'(<strong class="display-semi">[^<]*</strong>)<span class="mono muted">\$\d+</span>',r'\1',s)
    s=re.sub(r'"price":"\$\d+",','',s)
    s=s.replace('"price":"See store",','')
    if s!=o: open(p,'w',encoding='utf-8').write(s)
