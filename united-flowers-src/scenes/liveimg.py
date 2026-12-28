# Turns the layers from layers.py into the small files the website moves: assets/live/*.webp and live.json
# Usage: python3 liveimg.py <layers folder> [folder with cat-NN.png backdrops]
import sys,os,json,glob; import numpy as np; from PIL import Image,ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); L=os.path.abspath(sys.argv[1])+'/'; P=HERE+'/packs/'; O=os.path.abspath(HERE+'/../../united-flowers/assets/live')+'/'; os.makedirs(O,exist_ok=True)
sv=lambda i,n,q:i.save(O+n+'.webp',quality=q,method=6)
def shadow(n):
    # how much light each spot keeps once the pack stands there, per colour: multiplied over the backdrop
    a,b=(np.asarray(Image.open(L+n+s).convert('RGB')).astype(float) for s in ('-s0.png','-s1.png')); r=np.clip((b+2)/(a+2),0,1); r=np.where(r>.985,1,r)
    return Image.fromarray((r*255).round().astype('uint8')).filter(ImageFilter.GaussianBlur(1))
out={}; need={}
for f in sorted(glob.glob(L+'*.json')):
    n=os.path.basename(f)[:-5]; j=json.load(open(f)); W,H=j['w'],j['h']; ls=[]; art=None
    sv(Image.open(L+n+'-bg.png').convert('RGB'),n+'-bg',80); s={'r':round(H/W,5),'bg':n+'-bg.webp'}
    if any(l['k']=='pack' for l in j['layers']): sv(shadow(n),n+'-sh',82); s['sh']=n+'-sh.webp'
    for l in j['layers']:
        o={k:round(l[k],5) for k in ('x','y','w','h','cx','cy','face') if k in l}; o['k']=l['k']
        if l['k']=='pack': o['f']='p-'+l['f']+'.webp'; need[l['f']]=max(need.get(l['f'],0),l['w']*(1240 if H>W else 2000))
        else:
            art=art or Image.open(L+n+'-a.png').convert('RGBA'); b=(max(0,round(l['x']*W)-4),max(0,round(l['y']*H)-4),min(W,round((l['x']+l['w'])*W)+4),min(H,round((l['y']+l['h'])*H)+4))
            c=art.crop(b); q=c.getbbox()
            if not q: continue
            b=(b[0]+q[0],b[1]+q[1],b[0]+q[2],b[1]+q[3]); name=f"{n}-{l['k']}{l['i']}"; sv(art.crop(b),name,84); o.update(f=name+'.webp',x=round(b[0]/W,5),y=round(b[1]/H,5),w=round((b[2]-b[0])/W,5),h=round((b[3]-b[1])/H,5))
        ls.append(o)
    s['l']=ls; out[n]=s
for n,w in need.items():
    i=Image.open(P+n+'.webp').convert('RGBA'); w=min(i.width,round(w)); sv(i.resize((w,round(i.height*w/i.width)),Image.LANCZOS),'p-'+n,86)
if len(sys.argv)>2:
    for f in glob.glob(sys.argv[2]+'/cat-*.png'): sv(Image.open(f).convert('RGB').resize((900,1273),Image.LANCZOS),os.path.basename(f)[:-4],80)
json.dump(out,open(O+'live.json','w'),separators=(',',':'))
print(len(out),'scenes,',sum(os.path.getsize(f) for f in glob.glob(O+'*'))//1024,'KB in',len(os.listdir(O)),'files')
