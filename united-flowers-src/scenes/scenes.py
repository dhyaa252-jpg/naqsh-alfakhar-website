# The product sets. Usage: python scenes.py <scale> <samples> <threads> <output folder/> <name> [name...]
# e.g.  python scenes.py 1 40 4 out/ lamia ghoson w-olive      (1 = full size; .3 for a quick look)
# Needs Python with Blender's module (pip install bpy) and Pillow. Real pack photos are in packs/ and are shown unaltered.
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import lib; from lib import *
PK=lambda n,h,x,y,z=0,**k:packimg(os.path.join(HERE,'packs',n+'.webp'),h,(x,y,z),**k)
def lighter(c,t=.25): c=c.lstrip('#'); return '#'+''.join('%02x'%round(int(c[i:i+2],16)+(255-int(c[i:i+2],16))*t) for i in(0,2,4))
def olives(x,y,n=4,seed=1,sc=1.1):
    r=random.Random(seed)
    for i in range(n): olive((x+r.uniform(-.5,.5),y+r.uniform(-.25,.25),.105*sc),(1.45,r.uniform(-.4,.4),r.uniform(0,6)),sc)
def beans(x,y,n=16,seed=1,sc=1.5,w=.6):
    r=random.Random(seed)
    for i in range(n): soybean((x+r.gauss(0,w*.5),y+r.gauss(0,w*.28),.058*sc),(r.uniform(0,3),r.uniform(0,3),0),sc)
def palms(x,y,seed=1,sc=1.35,z=0,n=5):
    r=random.Random(seed); P=[(0,0,.17),(.36,.1,.17),(.62,-.12,.17),(.2,-.3,.17),(.3,-.06,.45),(-.3,-.22,.17),(.9,.12,.17)]
    for i,(a,b,c) in enumerate(P[:n]): palmfruit((x+a*sc,y+b*sc,z+c*sc),(1.3+r.uniform(-.2,.2),r.uniform(-.3,.3),r.uniform(0,6)),sc)
# name: (backdrop, builder). Pack sizes in real proportion, 1 unit = 10 cm.
def unigold_sheet(): podium((0,.2,0),2.25,.4,'#fbe0cd'); PK('unigold-sheet',2.15,-.1,.35,.4,depth=.5,base=.93); sheets3d((1.3,-2.3,0),-.12,.85); [wheat((-2.35+i*.33,.9+i*.2,2.05+.2*i),(0,-.22+.13*i,.4*i),1.15,i) for i in range(3)]; butter((-1.6,-2.05,0),(0,0,.3),.6,False)
def unigold_pastry(): podium((0,.2,0),2.35,.4,'#fbe0cd'); PK('unigold-pastry',1.32,0,.0,.4,depth=.9,base=.93); PK('unigold-pastry',1.32,.12,.75,1.6,depth=.5,base=.9); butter((-1.15,-2.4,0),(0,0,.22),.72); [wheat((1.75+i*.3,.6+i*.2,2.0+.15*i),(0,.15+.13*i,.4*i),1.1,i+4) for i in range(3)]
def shortening(): podium((0,.2,0),1.75,.4,'#f7d3b8'); PK('shortening',3.1,0,-.1,.4,depth=1.3,base=.92); puddle((1.35,-1.75,0),.72,seed=3); drop((2.15,-1.95,.17),.17); drop((-1.5,-1.75,.24),.24); drop((-1.05,-2.05,.12),.12); bowl((-1.95,-.55,0),.55)
def buttercup(): podium((0,.3,0),2.3,.4,'#d9e6fb'); PK('buttercup-2kg',2.1,.45,.55,.4,depth=.5,base=.95); PK('buttercup-brick',1.0,-.75,-.55,.4,depth=.8,base=.95); butter((1.0,-1.85,0),(0,0,-.25),.85); [wheat((-2.3+i*.3,1.3,2.2+.15*i),(0,-.15+.12*i,.4*i),1.05,i) for i in range(2)]
def bakers(): podium((0,.2,0),2.35,.4,'#e6dcf0'); PK('bakers-set',3.05,-.05,-.1,.4,depth=1.2); butter((-1.15,-2.4,0),(0,0,.22),.72); [wheat((1.8+i*.3,.7+i*.2,2.0+.15*i),(0,.12+.14*i,.4*i),1.1,i+2) for i in range(3)]
def hanan_butter(): podium((0,.2,0),2.0,.35,'#f8d6ab'); PK('hanan-butter',2.75,0,-.1,.35,depth=1.8,base=.72); butter((-1.35,-1.95,0),(0,0,.3),.8); drop((1.75,-1.75,.2),.2)
def hanan_ghee(): podium((0,.2,0),2.0,.35,'#f8d6ab'); PK('hanan-ghee',3.35,.1,-.1,.35,depth=1.6,base=.72); bowl((-1.55,-1.7,0),.62); [wheat((1.95+i*.28,.6,2.0+.2*i),(0,.18+.12*i,.4*i),1.1,i) for i in range(2)]
def linda(): podium((0,.2,0),2.0,.35,'#c6e4c7'); PK('linda-range',3.4,.1,-.1,.35,depth=1.6,base=.72); bowl((1.7,-1.75,0),.6); drop((-1.75,-1.7,.2),.2); drop((-1.4,-1.95,.11),.11)
def saba(n,c):
    def f():
        podium((0,.2,0),2.3,.35,c); PK(n,2.75,0,-.1,.35,depth=1.4,base=.8)
        if n=='saba-margarine': butter((-1.15,-2.4,0),(0,0,.22),.75)
        elif n=='saba-fenugreek': fenugreek((-1.5,-1.75,.08),(0,0,-1.1),1.25,3); fenugreek((1.55,-1.8,.08),(0,0,1.9),1.15,5); beans(.1,-2.5,16,4,.8,.6)
        else: bowl((1.55,-1.8,0),.58); [wheat((-2.2+i*.3,.9,2.0+.15*i),(0,-.2+.13*i,.4*i),1.05,i) for i in range(2)]
    return f
def hanan_oil(): podium((0,.35,0),2.3,.4,'#ffe070'); PK('hanan-5b',3.2,-1.05,.55,.4,depth=1.2,shape='cyl',base=.8); PK('hanan-olive',2.95,1.1,.35,.4,depth=.8,shape='cyl',base=.7); PK('hanan-sfo2',2.95,.18,-.5,.4,depth=.8,shape='cyl',base=.7); sunflower((-1.75,-1.75,.42),(.75,-.2,-.3),.62,1); sunflower((2.15,-1.0,.75),(1.15,.1,.35),.6,2); olives(.75,-1.95,3,2)
def hanan_canola(): podium((0,.2,0),1.6,.4,'#ffe070'); PK('hanan-sfo',2.95,0,-.1,.4,depth=.8,shape='cyl',base=.7); [canola((x,y,z),(0,t,i),s_,i+3) for i,(x,y,z,t,s_) in enumerate([(-1.95,.9,2.75,-.16,1.3),(-1.35,1.5,3.3,-.06,1.2),(-2.05,.1,1.75,-.24,1.15),(1.75,1.0,2.9,.13,1.3),(2.1,.3,1.9,.24,1.1)])]
def hanan_corn(): podium((0,.2,0),1.6,.4,'#ffe070'); PK('hanan-corn',2.95,0,-.1,.4,depth=.8,shape='cyl',base=.7); corn((-2.25,-1.35,.36),(0,.3,-1.15),1.0); corn((1.15,-1.95,.36),(0,1.4,-1.05),.85,seed=8)
def lamia(): podium((0,.2,0),1.9,.4,'#ffc868'); PK('lamia-5',3.2,-.55,.4,.4,depth=1.2,shape='cyl',base=.8); PK('lamia',2.95,.95,-.25,.4,depth=.8,shape='cyl',base=.7); sunflower((-1.8,-1.3,.62),(.95,-.15,-.25),.75,1); beans(1.55,-1.9,18,3); soypod((1.9,-1.45,.12),(0,.2,.9),1.5)
def lamia_sfo(): podium((0,.2,0),1.6,.4,'#ffc868'); PK('lamia-5',3.3,0,-.1,.4,depth=1.2,shape='cyl',base=.8); sunflower((-1.75,-.5,1.0),(1.2,-.1,-.25),.95,1); sunflower((1.75,-1.45,.45),(.8,.2,.35),.66,2)
def lamia_corn(): podium((0,.2,0),1.8,.4,'#ffc868'); PK('lamia-carton',2.7,0,-.1,.4,depth=1.3,base=.9); corn((-2.3,-1.4,.36),(0,.3,-1.15),1.0); corn((1.2,-1.95,.36),(0,1.4,-1.05),.85,seed=8)
def zlight(): podium((0,.2,0),1.6,.4,'#dbe8ff'); PK('zlight-big',3.05,0,-.1,.4,depth=.8,shape='cyl',base=.7); sunflower((-1.7,-.35,1.1),(1.2,-.1,-.25),.95,3); sunflower((1.7,-1.45,.45),(.8,.2,.35),.66,2); drop((.5,-1.85,.15),.15)
def khlood(): podium((0,.2,0),1.85,.4,'#ffbe7a'); PK('khlood',3.45,0,-.1,.4,depth=1.6,base=.78); palms(-2.2,-1.45,2); bowl((1.6,-1.6,0),.62); palmfruit((.55,-1.95,.24),(0,0,.4),1.35,True)
def nakhil(): podium((0,.35,0),2.4,.4,'#ebf58f'); PK('nakhil-20',3.7,-1.05,.55,.4,depth=1.4,base=.85); PK('nakhil-5',2.55,1.4,.3,.4,depth=1.0,base=.85); PK('nakhil',2.95,.1,-.55,.4,depth=.8,shape='cyl',base=.7); palms(-2.2,-1.5,4); palmfruit((1.5,-1.7,.24),(0,0,.5),1.35,True); palmfruit((1.95,-1.5,.23),(1.35,0,2),1.35)
def uf_sun(): podium((0,.35,0),2.2,.4,'#ffdb5c'); PK('uf-jerry',3.7,-.85,.65,.4,depth=1.3,base=.85); PK('uf-sunflower',3.35,.8,-.15,.4,depth=1.6,base=.72); sunflower((-1.75,-1.25,.62),(.95,-.15,-.25),.78,1); sunflower((1.95,-1.75,.4),(.75,.2,.4),.55,2)
def uf_soy(): podium((0,.2,0),1.85,.4,'#ffdb5c'); PK('uf-soy',3.4,0,-.1,.4,depth=1.6,base=.72); beans(-1.45,-1.8,30,5,1.6,.8); soypod((-1.9,-1.3,.14),(0,.2,.8),1.9); soypod((-1.25,-1.45,.14),(0,.2,2.0),1.7,2); soypod((1.65,-1.7,.14),(0,.2,.5),1.9); drop((1.1,-1.95,.15),.15)
def ghoson(): podium((0,.35,0),2.3,.4,'#cddb86'); PK('ghoson-tin',2.7,-.6,.4,.4,depth=2,base=.7); PK('ghoson-4l',2.0,1.35,.25,.4,depth=1,base=.9) ; PK('ghoson-bottle',2.75,.55,-.7,.4,depth=.55,shape='cyl',base=.85); branch([(-2.6,-1.5,.12),(-1.7,-1.75,.24),(-.8,-1.85,.2),(-.1,-1.7,.14)],16,.7,3,3,1.1); olives(1.45,-1.85,5,3,1.2)
# plants on their own
def i_corn(gold=False): corn((-1.9,-.2,.4),(0,.3,-1.0),1.55); corn((-1.0,-1.55,.42),(0,1.1,-1.25),1.35,seed=9); drop((.2,.3,2.55),.42,3.2,True,gold=gold)
def i_olive(): branch([(-2.2,.2,.5),(-1.0,-.2,.95),(.2,-.3,1.05),(1.6,0,.75)],20,.95,5,6,1.7); olives(-.6,-1.6,6,8,1.8); drop((.3,.4,3.0),.4,3.4,True)
def i_palm(): palms(-1.55,-.7,2,2.3,0,7); palmfruit((1.15,-1.75,.42),(0,0,.35),2.4,True); drop((.1,.5,2.9),.42,3.2,True)
def i_oil(): bowl((0,-.6,0),1.35); palmfruit((-1.5,-1.75,.3),(1.35,.2,.8),1.7); palmfruit((1.45,-1.8,.3),(0,0,-.3),1.7,True); drop((0,-.5,2.6),.36,3.2,True); drop((.95,-1.95,.14),.14)
def i_sun(): sunflower((0,.3,1.85),(1.32,0,.0),1.85,1); drop((1.35,-1.5,.3),.3); drop((.85,-1.85,.16),.16)
def i_soy(): beans(0,-1.0,70,5,2.6,1.7); [soypod((x,y,.2),(0,.2,a),2.9,n) for x,y,a,n in((-1.0,-.1,.8,3),(.9,.2,2.1,3),(.1,-1.75,1.5,2))]; drop((.1,.5,2.6),.4,3.4,True,gold=True)
def cover(): sunflower((0,.9,3.35),(1.42,0,.15),1.62,4); drop((0,-.75,1.12),.44,.9,True); puddle((0,-.75,0),1.5,.09,seed=5); drop((-1.35,-1.7,.17),.17); drop((1.2,-1.85,.11),.11); drop((-1.05,-2.0,.07),.07)
def i_canola(): [canola((x,y,z),(0,t,i),s_,i+3) for i,(x,y,z,t,s_) in enumerate([(-1.25,-.2,2.15,-.16,1.75),(1.2,.1,2.55,.14,1.85),(-.1,.9,3.35,0,1.7),(.35,-1.0,1.25,.05,1.25)])]; drop((-1.45,-1.7,.22),.22); drop((1.35,-1.75,.14),.14)
def i_butter(): butter((-.75,-.6,0),(0,0,.28),1.75); sheets3d((1.15,-1.95,0),-.25,1.15,5); [wheat((-2.3+i*.36,1.2+.25*i,1.95+.2*i),(0,-.2+.12*i,.4*i),1.45,i) for i in range(4)]; drop((-1.75,-1.95,.2),.2)
# wide sets
def w_lamia(): podium((0,1.15,0),3.6,.4,'#ffc868'); PK('lamia-5',3.3,-1.9,.4,.4,depth=1.2,shape='cyl',base=.8); PK('lamia',3.0,-.45,-.2,.4,depth=.8,shape='cyl',base=.7); PK('lamia-carton',2.5,1.75,.5,.4,depth=1.3,base=.9); sunflower((-4.6,.2,1.15),(1.2,-.1,-.3),1.15,1); corn((3.6,-.9,.38),(0,1.2,-1.0),1.1); beans(-3.0,-1.7,24,3); soypod((-3.6,-1.5,.14),(0,.2,.8),1.8); drop((.4,-2.0,.17),.17)
def w_olive(): podium((0,1.15,0),3.6,.4,'#cddb86'); PK('ghoson-tin',2.75,-1.9,.45,.4,depth=2,base=.7); PK('ghoson-4l',2.0,.35,.4,.4,depth=1,base=.9); PK('ghoson-flat',2.2,1.75,.45,.4,depth=.8,base=.9); PK('ghoson-bottle',2.8,-.55,-.6,.4,depth=.55,shape='cyl',base=.85); PK('ghoson-500',2.4,2.8,.1,.4,depth=.5,shape='cyl',base=.85); branch([(-5.8,-.6,.3),(-4.9,-1.1,.6),(-3.9,-1.4,.5),(-3.0,-1.7,.2)],18,.85,3,4,1.4); branch([(3.2,-1.7,.15),(4.1,-1.4,.4),(5.0,-1.1,.55),(5.9,-.7,.5)],16,.85,7,4,1.4); olives(-1.4,-2.0,5,3,1.3); drop((1.3,-2.0,.18),.18)
def w_uf(): podium((0,1.15,0),3.6,.4,'#ffdb5c'); PK('uf-soy',3.35,-2.0,.45,.4,depth=1.6,base=.72); PK('uf-jerry',3.75,.05,.7,.4,depth=1.3,base=.85); PK('uf-sunflower',3.4,1.95,.1,.4,depth=1.6,base=.72); sunflower((5.0,.2,1.2),(1.2,.1,.3),1.2,1); sunflower((3.9,-1.6,.5),(.85,.1,.3),.7,2); beans(-4.0,-1.4,40,5,1.8,1.1); [soypod((-4.6+i*.7,-.9-.3*i,.15),(0,.2,.8+i),2.1) for i in range(3)]; drop((-.6,-2.0,.17),.17)
def w_khlood(): podium((0,1.15,0),3.3,.4,'#ffbe7a'); PK('khlood',3.5,-1.0,.4,.4,depth=1.6,base=.78); PK('khlood',3.5,1.35,.75,.4,depth=1.6,base=.78); palms(-4.9,-.6,2,1.8,0,7); bowl((3.6,-.8,0),.85); palmfruit((4.75,-1.2,.3),(0,0,-.35),1.8,True); palms(2.2,-1.8,5,1.3,0,3)
def plants(oil=True):
    sunflower((-4.75,1.2,1.75),(1.22,.0,.16),1.5,1); corn((-4.3,-1.35,.42),(0,.3,-1.2),1.25); branch([(-1.6,-1.0,.25),(-.8,-1.25,.6),(.1,-1.3,.55),(.9,-1.1,.3)],16,.85,3,4,1.35); olives(-.6,-1.95,4,3,1.3); palms(1.5,-.9,4,1.7,0,5); palmfruit((2.75,-1.75,.3),(0,0,.4),1.7,True); beans(4.2,-1.6,34,5,1.9,1.1); soypod((3.9,-1.0,.16),(0,.2,.8),2.2); soypod((4.8,-1.1,.16),(0,.2,2.0),2.0,2); canola((5.0,1.2,3.0),(0,.1,0),1.75); canola((4.0,1.7,2.5),(0,-.08,1),1.5,9)
    if oil: drop((.35,.6,2.5),.62,2.4,True)
S={'unigold-sheet':('#f0b996',unigold_sheet),'unigold-pastry':('#f0b996',unigold_pastry),'shortening':('#f0b996',shortening),'buttercup':('#a9c4ee',buttercup),'bakers':('#c3b2d8',bakers),'hanan-butter':('#eeb478',hanan_butter),'hanan-ghee':('#eeb478',hanan_ghee),'linda':('#93c796',linda),'saba-ghee':('#e6cf62',saba('saba-ghee','#f2e296')),'saba-margarine':('#e6cf62',saba('saba-margarine','#f2e296')),'saba-fenugreek':('#e6cf62',saba('saba-fenugreek','#f2e296')),
 'hanan-oil':('#ffcb1f',hanan_oil),'hanan-canola':('#ffcb1f',hanan_canola),'hanan-corn':('#ffcb1f',hanan_corn),'lamia':('#ffa51f',lamia),'lamia-sfo':('#ffa51f',lamia_sfo),'lamia-corn':('#ffa51f',lamia_corn),'zlight':('#a9c6ff',zlight),'khlood':('#f58a2a',khlood),'nakhil':('#d3e43c',nakhil),'uf-sunflower':('#ffbf0a',uf_sun),'uf-soy':('#ffbf0a',uf_soy),'ghoson':('#a9bb55',ghoson),
 'i-corn-lamia':('#ffa51f',i_corn),'i-olive':('#a9bb55',i_olive),'i-corn-z':('#a9c6ff',lambda:i_corn(True)),'i-palm':('#f58a2a',i_palm),'i-oil':('#f58a2a',i_oil),'i-sunflower':('#ffbf0a',i_sun),'i-soy':('#8fb04a',i_soy),'i-butter':('#8db6ea',i_butter),'i-canola':('#7fae3f',i_canola),'cover':('#ffc107',cover)}
WS={'w-lamia':('#ffa51f',w_lamia),'w-olive':('#a9bb55',w_olive),'w-ufvo':('#ffbf0a',w_uf),'w-khlood':('#f58a2a',w_khlood),'plants':('#ffc914',plants),'share':('#ffc914',lambda:plants(False))}
def make(n,scale=1,samples=48,threads=4,out='out/final/'):
    reset(); lib._m.clear(); w=n in WS; col,f=(WS if w else S)[n]; sweep(col); lights(key=900); f()
    if n=='share': camera((0,-17,4.4),(0,-.2,2.15),50,(round(1200*scale),round(630*scale)))
    elif w: camera((0,-17,4.3),(0,-.2,{'w-ufvo':2.0,'w-khlood':1.95,'plants':1.7}.get(n,1.75)),{'w-ufvo':53,'w-khlood':54,'plants':52}.get(n,57),(round(2000*scale),round(880*scale)))
    elif n=='cover': camera((0,-14.5,3.3),(0,0,2.85),70,(round(1240*scale),round(1754*scale)))
    else: camera((0,-14.5,4.1),(0,-.15,2.12),71,(round(1240*scale),round(1754*scale)))
    os.makedirs(out,exist_ok=True); render(os.path.abspath(out+n+'.png'),samples,threads)
if __name__=='__main__':
    a=sys.argv[1:]; sc=float(a[0]); sm=int(a[1]); th=int(a[2]); out=a[3]
    for n in a[4:]: 
        if not os.path.exists(out+n+'.png'): make(n,sc,sm,th,out)
