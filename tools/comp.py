import json,os,sys
import numpy as np
from PIL import Image, ImageFilter
CW,CH=1000,1250; CX=636; OFFY=269; COLLAR=115
def canvas(name):
    src=Image.open(f'base/{name}.png').convert('RGB')
    crop=src.crop((CX-CW//2,0,CX+CW//2,720))
    a=np.asarray(crop).astype(float)
    out=np.zeros((CH,CW,3))
    top=a[:10].mean(0);bot=a[-10:].mean(0)
    def gf(x):
        k=np.ones(121)/121
        return np.stack([np.convolve(np.pad(x[:,c],60,mode='edge'),k,mode='valid') for c in range(3)],1)
    top=gf(top);bot=gf(bot)
    # slowly drift to flat colour
    topc=top.mean(0);botc=bot.mean(0)
    for y in range(OFFY):
        t=(OFFY-y)/OFFY; out[y]=top*(1-0.5*t)+topc*(0.5*t)
    for y in range(OFFY+720,CH):
        t=(y-OFFY-720)/(CH-OFFY-720); out[y]=bot*(1-0.5*t)+botc*(0.5*t)
    out[OFFY:OFFY+720]=a
    # feather seams
    for s,(y0,y1) in enumerate([(OFFY-30,OFFY+30),(OFFY+690,OFFY+750)]):
        pass
    img=Image.fromarray(out.clip(0,255).astype('uint8'))
    # blur only seam bands
    bl=img.filter(ImageFilter.GaussianBlur(18))
    m=np.zeros((CH,CW));
    for y0,y1 in [(OFFY-24,OFFY+24),(OFFY+696,OFFY+744)]:
        for y in range(y0,y1): m[y]=1-abs((y-(y0+y1)/2))/((y1-y0)/2)
    mm=Image.fromarray((m*255).astype('uint8'))
    img=Image.composite(bl,img,mm)
    arr=np.asarray(img).astype(float); rng=np.random.default_rng(1); arr+=rng.normal(0,1.6,arr.shape)
    return arr.clip(0,255)
def place(base,art,dark):
    bb=art.getchannel('A').getbbox(); art=art.crop(bb)
    BW,BH=(380 if art.width/art.height>1.15 else 340),440
    s=min(BW/art.width,BH/art.height); w,h=int(art.width*s),int(art.height*s)
    art=art.resize((w,h),Image.LANCZOS)
    cx=CW//2; top=OFFY+COLLAR+52; cy=top+h/2
    x0=int(cx-w/2); y0=int(cy-h/2)
    a=np.asarray(art).astype(float); alpha=a[...,3:4]/255
    reg=base[y0:y0+h,x0:x0+w]
    luma=reg.mean(2,keepdims=True)
    ref=np.percentile(luma,60)
    shade=(luma/ref)**(0.9 if not dark else 1.1)
    shade=np.clip(shade,0.55,1.18)
    ink=a[...,:3]
    if not dark:
        res=reg*(ink/255*0.96+0.04)*(0.35+0.65*1)  # multiply
        res=reg*((ink/255)*0.97+0.03)
        out=reg*(1-alpha)+res*alpha
    else:
        ink2=ink*np.clip(shade,0.7,1.08)*0.96
        out=reg*(1-alpha)+ink2*alpha
    # soft ink grain
    n=np.random.default_rng(3).normal(0,2.2,out.shape)
    out=out+n*alpha
    base=base.copy(); base[y0:y0+h,x0:x0+w]=out.clip(0,255); return base
if __name__=='__main__':
    os.makedirs('out',exist_ok=True)
    bases={c:canvas(c) for c in ('cream','black')}
    idx=json.load(open('artpng2/index.json'))
    only=sys.argv[1:] 
    for o in idx:
        if only and o['name'] not in only: continue
        art=Image.open(f"artpng2/{o['name']}.png").convert('RGBA')
        res=place(bases['black' if o['dark'] else 'cream'],art,o['dark'])
        im=Image.fromarray(res.astype('uint8')); im.save(f"out/{o['name']}.png")
        im.resize((800,1000),Image.LANCZOS).save(f"out/{o['name']}.webp",quality=84)
    print('ok')
