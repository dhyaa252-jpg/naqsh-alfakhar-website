# Turns the layers from layers.py into the small files the website moves: assets/live/*.webp and live.json
# Usage: python3 liveimg.py <layers folder> [folder with cat-NN.png, the words of the catalogue's picture pages]
import sys,os,json,glob; from multiprocessing import Pool; from PIL import Image; from pack import P,shade,cut,off
HERE=os.path.dirname(os.path.abspath(__file__)); L=os.path.abspath(sys.argv[1])+'/'; O=os.path.abspath(HERE+'/../../united-flowers/assets/live')+'/'; os.makedirs(O,exist_ok=True)
sv=lambda i,n,q:i.save(O+n+'.webp',quality=q,method=6)
FALL={'sprout':.55,'i-olive':.80,'i-corn':.60,'i-soy':.72,'i-palm':.70,'i-oil':.80,'oils':.80}; RING={'i-oil','oils'}; REST={'nakhil':9,'linda':9,'own':.55,'saba-ghee':.62}; SIZZLE={'khlood':(.44,.68,.42),'w-khlood':(.485,.74,.18),'shortening':(.70,.74,.20)}       # where a drop lands, whether it makes a ring, where a pan spits
# what bursts out of each world when it is touched (bits.py); 'oil' is a drop
BURST={'hanan-oil':'petal petal oil','lamia':'cherry rice','zlight':'flour oil','khlood':'samosa oil','nakhil':'fry','uf-sunflower':'petal bean oil','ghoson':'olive olive oil','unigold-sheet':'crumb curl','unigold-pastry':'crumb curl','buttercup':'curl','bakers':'flour crumb','hanan-ghee':'almond rice','linda':'pist','saba-ghee':'curl oil','shortening':'fry','hanan-butter':'curl crumb','saba-margarine':'curl','saba-fenugreek':'pist oil','hanan-canola':'canola','hanan-corn':'kernel popcorn','lamia-sfo':'petal','lamia-corn':'kernel','i-corn-lamia':'kernel bean','i-corn-z':'kernel','uf-soy':'bean','i-oil':'palm oil','w-lamia':'cherry rice','w-olive':'olive oil','w-ufvo':'petal bean oil','w-khlood':'samosa oil',
 'i-sunflower':'petal','i-corn':'kernel kernel popcorn','i-canola':'canola','i-soy':'bean','i-palm':'palm','i-olive':'olive','d-popcorn':'popcorn popcorn kernel','d-donuts':'spr0 spr1 spr2 spr3 spr4','d-cookies':'choc crumb','d-pancakes':'berry rasp','d-kunafa':'pist','d-salad':'cherry olive parsley','d-eggs':'cherry parsley','d-falafel':'parsley crumb','cover':'petal olive kernel','fats':'curl'}
def scene(n):
    j=json.load(open(L+n+'.json')); W,H=j['w'],j['h']; ls=[]; need={}; w=min(W,1200 if W>H else 900); k=w/W
    sv(Image.open(L+n+'-bg.png').convert('RGB').resize((w,round(H*k)),Image.LANCZOS),n+'-bg',78); s={'r':round(H/W,5),'bg':n+'-bg.webp'}
    if any(l['k']=='pack' for l in j['layers']): sv(shade(L,n,520),n+'-sh',82); s['sh']=n+'-sh.webp'
    if n in FALL: s['fall']=FALL[n]
    if n in BURST: s['b']=BURST[n].split()
    if n=='zlight': s['fl']=2
    if n in RING: s['ring']=1
    if n in SIZZLE: s['siz']=SIZZLE[n]
    for l in j['layers']:
        if off(l): continue
        o={q:round(l[q],5) for q in('x','y','w','h','cx','cy') if q in l}; o['k']='rest' if l['k']=='fly' and l['y']+l['h']/2>REST.get(n,.69) else l['k']       # lying on something: lifting it would bare the dark spot under it
        if l['k']=='pack': o['f']='p-'+l['f']+'.webp'; need[l['f']]=max(need.get(l['f'],0),l['w']*(1240 if H>W else 2000))
        else:
            c=cut(L,n,l,W,H)
            if not c: continue
            p,x,y=c; name=f"{n}-{l['i']}"; o.update(f=name+'.webp',x=round(x/W,5),y=round(y/H,5),w=round(p.width/W,5),h=round(p.height/H,5)); sv(p.resize((max(1,round(p.width*k)),max(1,round(p.height*k))),Image.LANCZOS),name,80)
        ls.append(o)
    s['l']=ls; return n,s,need
def pack(a):
    n,w=a; i=Image.open(P+n+'.webp').convert('RGBA'); w=min(i.width,round(w)); sv(i.resize((w,round(i.height*w/i.width)),Image.LANCZOS),'p-'+n,86)
def worldnames():
    import re; return set(re.findall(r"'([\w-]+)':\('#",open(HERE+'/worlds.py').read()))
def page(f): sv(Image.open(f).convert('RGBA').resize((900,1273),Image.LANCZOS),os.path.basename(f)[:-4],88)
if __name__=='__main__':
    pages=glob.glob(sys.argv[2]+'/cat-*.png') if len(sys.argv)>2 else []; need={}; out=json.load(open(O+'live.json')) if os.path.exists(O+'live.json') else {}       # worlds not rendered this time keep what they have
    with Pool(int(os.environ.get('JOBS','2'))) as pool:
        for n,s,q in pool.imap_unordered(scene,[os.path.basename(f)[:-5] for f in sorted(glob.glob(L+'*.json'))]):
            out[n]=s
            for a,b in q.items(): need[a]=max(need.get(a,0),b)
        pool.map(pack,need.items()); pool.map(page,pages)
    out={n:s for n,s in out.items() if n in worldnames()}; json.dump(dict(sorted(out.items())),open(O+'live.json','w'),separators=(',',':'))
    for f in glob.glob(L+'bits/*.png'):
        i=Image.open(f).convert('RGBA'); i=i.crop(i.getbbox()); m=max(i.size); q=Image.new('RGBA',(m,m)); q.alpha_composite(i,((m-i.width)//2,(m-i.height)//2)); sv(q.resize((84,84),Image.LANCZOS),'b-'+os.path.basename(f)[:-4],86)
    keep={'live.json','oil.webp'}|{f for f in os.listdir(O) if f.startswith('b-')}|{f for f in os.listdir(O) if f.startswith('cat-')}|{f for s in out.values() for f in [s['bg'],s.get('sh')]+[l['f'] for l in s['l']] if f}
    for f in os.listdir(O):
        if f not in keep: os.remove(O+f)       # left over from an earlier version of a scene
    print(len(out),'scenes,',sum(os.path.getsize(f) for f in glob.glob(O+'*'))//1024,'KB in',len(os.listdir(O)),'files')
