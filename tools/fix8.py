import re,sys,os,glob,shutil
os.chdir(sys.argv[1])
for f in glob.glob('/tmp/claude-0/s/779834628120/scratchpad/out/*.webp'):
    shutil.copy(f,'mock/'+os.path.basename(f))
for f in glob.glob('**/*.html',recursive=True):
    s=open(f).read();o=s
    s=re.sub(r'(src="[^"]*mock/[^"]+\.webp"[^>]*?)width="800" height="1000"',r'\1width="800" height="800"',s)
    if s!=o: open(f,'w').write(s)
p='assets/Base.a11y1.css';c=open(p).read()
if '/*fix8*/' not in c:
    c+='/*fix8*/.pc__media,.lb__fig,.studio3__img{aspect-ratio:1/1}'
    open(p,'w').write(c)
print('ok')
