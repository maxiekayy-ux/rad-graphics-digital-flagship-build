import re,sys,os
root=sys.argv[1]
p=os.path.join(root,'index.html');s=open(p).read()
a=s.find('<section class="section on-paper2" aria-labelledby="pb-h">');b=s.find('<section class="section" aria-labelledby="gx-h">')
if a>0 and b>a: s=s[:a]+s[b:]; open(p,'w').write(s); print('removed layers')
p=os.path.join(root,'rad-world/index.html');s=open(p).read()
s,n=re.subn(r'\s*<span class="mono muted">\$\d+</span>','',s);open(p,'w').write(s);print(n)
