# Puts the layers back together into finished stills, for the catalogue and the website. Imported by stills.py
import json,os; import numpy as np; from PIL import Image,ImageFilter,ImageChops
HERE=os.path.dirname(os.path.abspath(__file__)); P=HERE+'/packs/'
def shadow(L,n):
    """how much light each spot keeps once the packs stand there, per colour: multiplied over the backdrop"""
    a,b=(np.asarray(Image.open(L+n+s).convert('RGB')).astype(float) for s in('-s0.png','-s1.png')); r=np.clip((b+2)/(a+2),0,1); r=np.where(r>.985,1,r); return Image.fromarray((r*255).round().astype('uint8')).filter(ImageFilter.GaussianBlur(1))
def shade(L,n,w):
    """the same shadow as a picture with transparency, for the website: normal layering gives backdrop x shadow"""
    r=shadow(L,n); H=round(r.height*w/r.width); r=np.asarray(r.resize((w,H),Image.BICUBIC)).astype(float)/255; b=np.asarray(Image.open(L+n+'-bg.png').convert('RGB').resize((w,H),Image.LANCZOS)).astype(float); a=1-r.min(2); a=np.where(a<.012,0,a); k=np.maximum(a,1e-3)[...,None]; c=np.clip(b*(r-1+a[...,None])/k,0,255)
    return Image.fromarray(np.dstack([c,a*255]).round().astype('uint8'),'RGBA')
def cut(L,n,l,W,H,_c={}):
    """one moving thing from its sheet, trimmed: (picture, left, top) in pixels"""
    k=L+n+f"-a{l['s']}.png"
    if k not in _c: _c.clear(); _c[k]=Image.open(k).convert('RGBA')
    b=(max(0,round(l['x']*W)-3),max(0,round(l['y']*H)-3),min(W,round((l['x']+l['w'])*W)+3),min(H,round((l['y']+l['h'])*H)+3)); c=_c[k].crop(b); q=c.getbbox(); return (c.crop(q),b[0]+q[0],b[1]+q[1]) if q else None
def off(l): return l['x']>=.998 or l['x']+l['w']<=.002 or l['y']>=.998 or l['y']+l['h']<=.002      # wholly outside the frame
def compose(L,n,width,parts=True):
    """the whole picture at the given width; parts=False leaves the empty backdrop"""
    j=json.load(open(L+n+'.json')); w,h=j['w'],j['h']; W,H=width,round(h*width/w); up=lambda i,s:i.resize(s,Image.LANCZOS); o=up(Image.open(L+n+'-bg.png').convert('RGB'),(W,H))
    if not parts: return o
    if any(l['k']=='pack' for l in j['layers']): o=ImageChops.multiply(o,shadow(L,n).resize((W,H),Image.BICUBIC))
    o=o.convert('RGBA'); k=W/w
    for l in j['layers']:
        if off(l): continue
        if l['k']=='pack': p=Image.open(P+l['f']+'.webp').convert('RGBA'); p=up(p,(round(l['w']*W),round(l['h']*H))); x,y=round(l['x']*W),round(l['y']*H)
        else:
            c=cut(L,n,l,w,h)
            if not c: continue
            p,x,y=c; p=up(p,(max(1,round(p.width*k)),max(1,round(p.height*k)))); x,y=round(x*k),round(y*k)
        sx,sy=max(0,-x),max(0,-y); p=p.crop((sx,sy,min(p.width,W-x),min(p.height,H-y))); o.alpha_composite(p,(x+sx,y+sy))
    return o.convert('RGB')
