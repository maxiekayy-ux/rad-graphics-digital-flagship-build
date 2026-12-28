import re,sys,os
os.chdir(sys.argv[1]);s=open('index.html').read()
n=re.sub(r'<figure class="ptile ptile--kb"[^>]*>.*?</figure>','<figure class="ptile ptile--kb" style="--r:1200 / 630"><img src="./og/stag-beetle-tee.jpg" alt="Stag Beetle Tee on a cream tee" width="1200" height="630" loading="eager" fetchpriority="high" decoding="async"></figure>',s,count=1,flags=re.S)
print(n!=s);open('index.html','w').write(n)
