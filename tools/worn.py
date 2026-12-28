import json,os,numpy as np
from PIL import Image
W=os.path.join(os.getcwd(),'worn')
import sys
V=sys.argv[1] if len(sys.argv)>1 else '1'
base={'cream':np.asarray(Image.open(W+f'/w{V}.png').convert('RGB')).astype(float),
      'black':np.asarray(Image.open(W+f'/b{V}.png').convert('RGB')).astype(float)}
CFG={'1':{'cream':dict(cx=638,top=118,BW=250,BH=290),'black':dict(cx=642,top=112,BW=250,BH=290)},'2':{'cream':dict(cx=630,top=108,BW=232,BH=270),'black':dict(cx=638,top=108,BW=246,BH=285)}}[V]
CX=CFG['cream']['cx']
def place(b,art,dark,c):
    bb=art.getchannel('A').getbbox(); art=art.crop(bb)
    bw=c['BW']*(1.1 if art.width/art.height>1.15 else 0.95)
    s=min(bw/art.width,c['BH']/art.height); w,h=int(art.width*s),int(art.height*s)
    art=art.resize((w,h),Image.LANCZOS)
    x0=int(c['cx']-w/2); y0=c['top']
    a=np.asarray(art).astype(float); al=a[...,3:4]/255
    reg=b[y0:y0+h,x0:x0+w]
    luma=reg.mean(2,keepdims=True); ref=np.percentile(luma,60)
    shade=np.clip((luma/ref),0.6,1.2)   # carries window-light shadows & folds
    ink=a[...,:3]
    if not dark: res=reg*((ink/255)*0.97+0.03)
    else: res=ink*np.clip(shade,0.65,1.1)*0.95
    out=reg*(1-al)+res*al
    out=out+np.random.default_rng(3).normal(0,2.0,out.shape)*al
    o=b.copy(); o[y0:y0+h,x0:x0+w]=out.clip(0,255); return o
OUT='worn/out' if V=='1' else 'worn/out2'
os.makedirs(OUT,exist_ok=True)
for o in json.load(open('artpng2/index.json')):
    col='black' if o['dark'] else 'cream'
    art=Image.open(f"artpng2/{o['name']}.png").convert('RGBA')
    im=Image.fromarray(place(base[col],art,o['dark'],CFG[col]).astype('uint8'))
    im.save(f"{OUT}/{o['name']}-wide.png")
    im.crop((CX-288,0,CX+288,720)).resize((1080,1350),Image.LANCZOS).save(f"{OUT}/{o['name']}-4x5.png")
print('ok')
