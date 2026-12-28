# The catalogue's pictures: one small world per brand. Usage: python worlds.py <scale> <samples> <threads> <output folder/> <name> [name...]
# e.g.  python worlds.py .28 20 4 out/ hanan-oil      a quick look; layers.py makes the finished pictures and their moving parts
# Pack photos are in packs/ and are shown unaltered. 1 unit = 10 cm. The top third of a tall picture stays calm: the headline goes there.
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import lib,props,dishes; from props import *
def PK(n,h,x,y,z=0,**k): return lib.packimg(os.path.join(HERE,'packs',n+'.webp'),h,(x,y,z),**k)
B=dict(shape='cyl',depth=.8,base=.7)
def fg(fn,*a,**k): return act('fg',fn,*a,**k)          # stands in front of the packs; drifts a little with the mouse
def tufts(n=260,seed=5,y0=-3.2,y1=1.5):
    r=random.Random(seed); m=vmat('blade',.6,sub=.1,subc='#a0d050',spec=.2); M=[grid(f'bld{k}',2,8,lambda u,v,b=b:((u*2-1)*.045*(1-v)**.7,b*v*v,.55*v),lambda u,v:mixc('#6c9a2e','#cbe878',v)) for k,b in enumerate((.12,.3,-.2))]
    for i in range(n): obj('bld',M[i%3],m,(r.uniform(-3.4,3.4),r.uniform(y0,y1),-.05),(0,0,r.uniform(0,6.3)),r.uniform(.5,1.1))
def stemflower(P,seed=1,moving=()):
    """sunflowers on leafy stems; P: x,y,height,size. Those whose number is in moving sway on the website"""
    r=random.Random(seed); F=[proto(f'sf{k}',sunflower,(0,0,0),(0,0,0),1,k+1) for k in range(3)]; st=mat('stem2','#5f8a2c',.6,noise=('#7ba63c',5,.3,.7)); lf=vmat('sleaf',.55,sub=.12,subc='#8abf3a',spec=.3)
    big=proto('bigleaf',lambda:[obj('bl',grid('bl',14,20,lambda u,v:((u*2-1)*.42*sin(pi*min(1,v*.9+.07))**.8,1.0*v,.22*sin(v*pi)-.25*v*v+.12*abs(u*2-1)-.04*cos(v*22)*abs(u*2-1)),lambda u,v:mixc('#a9cf5e','#4f8a26',min(1,abs(u*2-1)*8*(1-.3*v)+.15+.3*abs(sin(v*18))))),lf)])
    for i,(x,y,z,s) in enumerate(P):
        tube([(x+r.uniform(-.2,.2),y+.25,-.3),(x+.05,y+.2,z*.5),(x,y+.10,z-.05)],.055*max(.7,s),st,'stm')
        for k in range(3+int(z*1.2) if z>1.2*s else 0): a=r.uniform(0,6.28); h=r.uniform(.02,max(.05,z-.95*s)); place(big,(x,y+.30,h),(r.uniform(-.2,.5),0,a),s*r.uniform(.7,1.05))
        f=lambda:place(F[i%3],(x,y,z),(1.30+r.uniform(-.25,.12),r.uniform(-.2,.2),r.uniform(-.35,.35)),s)
        act('sun',f) if i in moving else f()

def hanan_oil():
    r=random.Random(4); P=[(-2.05,-1.0,1.05,.74),(2.15,-1.25,.85,.66),(-2.35,.9,2.7,.72),(2.30,.8,2.75,.74)]
    for row in range(6):
        y=2.2+row*1.35; n=6+row; P+=[((k-(n-1)/2)*(1.12+.02*row)+r.uniform(-.22,.22),y+r.uniform(-.3,.3),1.75+.12*row+r.uniform(-.3,.35),.60+r.uniform(-.05,.1)) for k in range(n)]
    stemflower(P,2,(0,1,2,3)); lower(.4); box((40,24,.2),mat('grass','#93bf48',.9,noise=('#6f9f30',3,.3,.7),bump=.8,bscale=6),(0,4,-.12),bev=0); tufts()
    PK('hanan-5b',3.1,-.98,.45,0,shape='cyl',depth=1.2,base=.85); PK('hanan-olive',2.85,1.02,.2,0,**B); PK('hanan-sfo2',2.85,.12,-.6,0,**B)
def lamia():
    table(0); PK('lamia-5',3.1,-.45,.7,0,shape='cyl',depth=1.2,base=.85); PK('lamia',2.85,.78,.35,0,**B)
    def dish(): plate((-1.75,-1.0,0),1.12,'#fdf8ee'); ricemound((-1.75,-1.0,.10),.86,.52,1100,2)
    fg(dish); bowl((.10,-1.35,0),.42); corn((-2.75,.9,.32),(0,.5,-1.2),.9)
    act('fly',tomato,(1.55,-1.35,0),(.05,.1,.4),.88); act('fly',tomato,(2.15,-.75,0),(0,0,1),.72); act('fly',lemon,(.72,-1.62,.29),(0,1.45,.5),.88); act('fly',lemon,(2.35,.45,.33),(0,1.4,-.4),1)
    [almond((-.95+.17*i,-2.0+.07*(i%3),.05),(1.5,0,i*1.1)) for i in range(6)]
def zlight():
    act('cloud',cloud,(-1.75,1.4,.9),.95,3); act('cloud',cloud,(1.95,1.9,1.75),.8,5); act('cloud',cloud,(2.0,-.9,-.35),.85,8); act('cloud',cloud,(-1.9,-1.1,-.45),.9,11); act('cloud',cloud,(.15,-2.3,-.80),1.0,14); act('cloud',cloud,(-.2,4.5,2.6),.8,21)
    lower(1.2); PK('zlight-big',3.25,.05,.1,.42,**B); cloud((.1,.6,-.45),1.0,17)
    [act('fly',drop,(x,y,z),q,3,gold=True) for x,y,z,q in((-1.35,-.4,2.75,.15),(1.45,-.3,3.0,.20),(1.75,-.5,1.95,.11),(-1.75,-.2,2.15,.10),(1.05,-.7,3.65,.09))]
def khlood():
    table(0,c1='#6a3a20',c2='#9c5c34'); PK('khlood',3.35,.35,1.1,0,depth=1.6,base=.8)
    S_=((-1.15,-1.05,.42,.3,.62),(-.25,-1.65,.42,1.7,.60),(.45,-.95,.42,2.6,.60),(-.45,-.65,.42,.9,.58),(-1.75,-.6,1.95,.7,.60),(1.95,-.7,2.1,2.0,.58),(1.85,-1.4,1.15,.2,.56))
    def cook(): pan((-.35,-.95,0),1.62,.55,.42); bubbles((-.35,-.95,0),1.38,130,3,z=.36); [samosa((x,y,z),(.25,.2*(i%3-1),a),s,i) for i,(x,y,z,a,s) in enumerate(S_[:4])]
    fg(cook); [act('fly',samosa,(x,y,z),(.75,.2*(i-1)+.3,a),s,i) for i,(x,y,z,a,s) in enumerate(S_[4:])]
    fg(palmfruit,(2.05,-1.75,.24),(1.35,0,1.2),1.25); palmfruit((-2.25,-1.85,.24),(0,0,.4),1.25,True)
def nakhil():
    PK('nakhil-20',3.45,-.95,.7,.1,depth=1.4,base=.85); PK('nakhil-5',2.4,1.25,.35,.1,depth=1,base=.85); PK('nakhil',2.75,.12,-.55,.1,**B); r=random.Random(12)
    def pile(): fries([(r.uniform(-2.7,2.7),r.uniform(-1.9,-.75),r.uniform(.05,.42)) for _ in range(60)],3,.92); fries([(r.gauss(0,1.7),r.uniform(-2.5,-1.3),r.uniform(.04,.25)) for _ in range(46)],4,.92)
    fg(pile)
    front=[(-2.15,-1.4,2.35),(2.2,-1.3,2.75),(-1.75,-1.7,3.15),(1.85,-1.5,3.25),(-.75,-1.9,.95),(1.15,-1.9,1.05),(2.35,-1.4,1.55),(-2.35,-1.5,1.35),(.95,-1.0,3.05)]
    for i,p in enumerate(front): act('fly',fry,p,(r.uniform(0,3),r.uniform(.3,1.3),r.uniform(0,3)),.95,i)
def uf_sun():
    K=('uf-jerry','uf-sunflower','uf-soy'); belt(-.55,.1,2.4); belt(1.45,3.2,1.5); belt(2.95,5.6,1.4)
    for i in range(6): PK(K[i%3],1.40,(i-2.5)*1.32,3.2,1.45,depth=.9)
    for i in range(8): PK(K[(i+1)%3],1.10,(i-3.5)*1.15,5.6,2.95,depth=.8)
    PK('uf-jerry',2.85,-1.25,.3,-.55,depth=1.2,base=.85); PK('uf-sunflower',2.65,.98,.0,-.55,depth=1.4,base=.75); lower(2.2)
def ghoson():
    lower(.5); g=random.Random(3)
    for i in range(4): stone((1.9+.2*(i%2),1.5,.62),(-3+i*2.0,.55,-.31),(0,0,g.uniform(-.02,.02)))
    for i in range(4): stone((2.0,1.2,.62),(-3.4+i*2.1,-.95,-.62),(0,0,g.uniform(-.02,.02)))
    for i in range(4): stone((2.1,1.3,.62),(-2.9+i*2.2,-2.3,-.93),(0,0,g.uniform(-.02,.02)))
    PK('ghoson-tin',2.55,-.75,.65,0,depth=1.8,base=.7); PK('ghoson-4l',1.95,1.2,.55,0,depth=1,base=.9); PK('ghoson-bottle',2.65,.42,.0,0,shape='cyl',depth=.55,base=.85)
    branch([(-3.4,.4,3.35),(-2.6,-.1,3.55),(-1.9,-.4,3.35),(-1.45,-.5,3.0)],20,.75,6,7,1.25); branch([(3.3,.3,3.3),(2.6,-.2,3.35),(2.05,-.4,3.0),(1.75,-.5,2.55)],16,.7,9,6,1.2)
    branch([(-5,-3.5,8),(-4,-3.2,8.4),(-2.8,-3,8.3),(-1.6,-2.8,8.0)],34,1.0,11,3,1.7)
    bowl((-1.55,-.95,-.31),.5)
    for i,(x,y,z) in enumerate(((1.35,-.95,-.2),(1.65,-.80,-.2),(1.95,-1.05,-.2),(.75,-1.05,-.2),(-.35,-2.2,-.51),(.0,-2.35,-.51))): act('fly',olive,(x,y,z),(1.45,.2*i,1.3*i),1.25)
def dough(loc,rot=0,n=13,sc=1):
    """folded pastry: dough and butter, dough and butter"""
    e=empty(loc,(0,0,rot),sc); d=mat('dough','#f3dfb4',.6,sub=.25,subc='#f3d9a0',bump=.2,bscale=8); g=random.Random(6)
    for k in range(n):
        h=.105 if k%2==0 else .062; w=1.0+g.uniform(-.02,.02); p=g.uniform(0,6); me=grid('dg',60,3,lambda u,v:((u-.5)*2.3*w,(-.62 if v<.5 else .62)*w,(0 if v in(0,1) else h)+.018*sin(u*9+p)))
        o=box((2.3*w,1.3*w,h*.96),d if k%2==0 else buttermat(),(g.uniform(-.02,.02),g.uniform(-.02,.02),sum(.105 if q%2==0 else .062 for q in range(k))+h/2),(0,0,g.uniform(-.012,.012)),.03 if k%2==0 else .02); o.parent=e
    return e
def unigold_sheet():
    table(0,c1='#d9b48c',c2='#f0d6b4'); PK('unigold-sheet',2.45,.12,1.1,0,depth=.5,base=.95)
    fg(lambda:(dough((-1.55,-1.45,0),.22,9,.72),croissant((-1.55,-1.52,.555),(.12,0,-.15),.62,3))); fg(croissant,(1.15,-1.45,.12),(.42,0,.15),1.05)
    for i,(p,q,s) in enumerate((((1.95,.1,3.15),(1.0,.3,.5),.62),((-1.95,.0,3.0),(1.0,-.3,-.4),.60))): act('fly',croissant,p,q,s,i+3)
    fg(curl,(-.28,-2.05,.24),(0,0,.5),.62)
def buttercup():
    from mathutils import noise as N; lower(.6)
    obj('wave',grid('wave',240,210,lambda u,v:((u-.5)*13,-5.2+v*10,.32*sin((u-.5)*13*.85+v*4.2)+.16*sin((u-.5)*13*2.1-v*7)+.055*sin(((u-.5)*13*.55+v*8*1.0+.5*sin((u-.5)*5))*9)-.28+.35*v*v)),buttermat())
    PK('buttercup-2kg',2.2,.35,.75,.05,depth=.5,base=.95); PK('buttercup-brick',1.05,-.55,-.45,.0,depth=.8,base=.95)
    fg(rosette,(1.75,-1.35,-.12),.72,1.05); fg(rosette,(-2.0,-1.35,-.1),.5,.75,2.6)
    for i,(p,q,s) in enumerate((((-1.95,.1,2.75),(.4,.5,.5),.72),((2.05,.1,3.0),(-.3,-.5,1.0),.66),((.45,-1.9,.22),(0,0,.45),.72))): act('fly',curl,p,q,s,2.1,.75,i)
def bakers():
    table(0,c1='#c39b74',c2='#e6cba6'); PK('bakers-set',2.95,-.15,.55,0,depth=1.2); heap((-1.5,-1.75,0),.95,.42,seed=4)
    fg(loaf,(1.55,-1.25,0),(0,0,.32),1.02,.46,4,1,3); act('fly',loaf,(-1.95,-.9,0),(0,0,-.5),.85,.42,4,1,5)
    for i in range(3): loaf((1.9+.36*i,1.5+.1*i,1.4+.1*i),(0,-1.42+.05*i,.1),1.55,.24,7,1,8+i)
    [wheat((-2.45+i*.28,1.1+i*.15,1.75+.16*i),(0,-.22+.12*i,.4*i),1.1,i) for i in range(3)]; crumbs([(random.Random(i).uniform(-2.6,2.6),random.Random(i+99).uniform(-3,-1),.01) for i in range(120)],4,.022,'fl',('#efe6d6','#fff8ea'))
def hanan_ghee():
    table(0,c1='#8f4e2a',c2='#c07a45'); PK('hanan-ghee',3.05,.15,1.05,0,depth=1.6,base=.78)
    def dish(): 
        g=random.Random(9); plate((-.05,-1.15,0),2.05,'#fff8ec',1,.18); ricemound((-.05,-1.15,.10),1.72,.72,3000,5,.30)
        for i in range(46): v=math.sqrt(g.random())*.86; a=g.uniform(0,6.28); q=(-.05+1.7*v*cos(a),-1.15+1.7*v*sin(a),.13+.72*(1-v*v)**.8); (almond if i%2 else raisin)(q,(1.4+g.uniform(-.4,.4),g.uniform(0,1),g.uniform(0,6)),1.05)
    fg(dish)
    g=random.Random(5); [act('fly',almond if i%2 else raisin,(x,-1.2,z),(g.uniform(0,3),g.uniform(0,3),g.uniform(0,3)),1.5) for i,(x,z) in enumerate(((-1.9,1.6),(-1.55,2.35),(1.95,1.75),(1.7,2.5),(-2.1,2.9),(2.15,3.05),(1.45,1.35)))]
    act('fly',tomato,(2.2,-.2,0),(0,0,.4),.72)
def linda():
    table(0,c1='#7a5a34',c2='#b98d58'); PK('linda-range',3.05,.1,1.05,0,depth=1.6,base=.78)
    def tray():
        lathe([(0,.0),(1.95,.0),(2.12,.16),(2.16,.16),(2.0,-.0),(0,-.02)],mat('brass','#d9a441',.25,metal=1),(-.05,-1.15,.03),seg=96)
        P=[(x*1.02,y*.66,0) for x,y in((-1.12,.62),(0,.62),(1.12,.62),(-.56,0),(.56,0),(-1.12,-.62),(0,-.62),(1.12,-.62),(-1.65,0),(1.65,0))]
        [baklava((-.05+x*.86,-1.15+y,.06),0,.80,i) for i,(x,y,z) in enumerate(P)]; [baklava((-.05+x*.86,-1.10+y,.54),0,.80,i+20) for i,(x,y) in enumerate(((-.56,.2),(.56,.2),(0,-.2)))]
        g=random.Random(2); crumbs([(g.uniform(-1.3,1.2),g.uniform(-2.95,-2.55),.075) for _ in range(34)],5,.045)
    fg(tray); act('fly',baklava,(-.05,-1.05,1.02),0,.80,31); act('fly',baklava,(-2.0,.0,2.5),.4,.62,33); act('fly',baklava,(2.0,.0,2.75),-.3,.62,34)
def saba_ghee():
    table(0,c1='#a9743f',c2='#d8a868'); PK('saba-ghee',2.75,.35,1.35,0,depth=1.4,base=.85)
    fg(copperpot,(-1.62,-1.35,0),.74,.80); act('fly',spoon,(-1.30,-1.25,.72),(1.05,.25,-.65),.70)
    bowl((1.35,-1.75,0),.52); [act('fly',drop,(x,-1.2,z),q,3,gold=True) for x,z,q in((-2.0,2.7,.13),(2.15,2.75,.10),(-1.55,3.15,.08))]; fenugreek((-2.4,-.1,.1),(0,0,-.6),1.2,3); [wheat((2.1+i*.3,1.3+i*.15,1.95+.18*i),(0,.12+.12*i,.4*i),1.1,i+2) for i in range(3)]
# ---------- opening pages ----------
def cover():
    """the harvest laid in a ring, seen from above"""
    F=lambda k:proto(f'sf{k}',sunflower,(0,0,0),(0,0,0),1,k+1); R=2.02; at=lambda a,r=R:(r*cos(math.radians(a)),r*1.18*sin(math.radians(a)))
    for i,(a,s,r) in enumerate(((78,.78,2.15),(262,.74,2.2),(168,.58,2.12),(20,.52,2.2))): x,y=at(a,r); act('spin',place,F(i%3),(x,y,.35),(.12*sin(i),.1,i),s)
    for a in(38,52): x,y=at(a,1.95); corn((x+.35,y+.35,.34),(0,1.57,math.radians(a+200)),.72,seed=a)
    x,y=at(128); branch([at(150,2.1)+(.2,),at(136,2.2)+(.34,),at(120,2.2)+(.34,),at(104,2.1)+(.2,)],20,.6,5,8,1.2)
    for i,a in enumerate((204,214,224,209,219,234)): x,y=at(a,1.95+.42*(i%2)); palmfruit((x,y,.24+.02*i),(1.4*(i%3>0),.3*i,i),1.15,i==1)
    r=random.Random(4)
    for i in range(6): a=304+i*7; x,y=at(a,1.95+.36*(i%2)); soypod((x,y,.16),(0,.2,i*1.3),1.75,3)
    for i in range(46): a=r.uniform(296,346); x,y=at(a,r.uniform(1.6,2.6)); soybean((x,y,.07),(r.uniform(0,3),r.uniform(0,3),0),1.2)
    for i,a in enumerate((354,2,346)): x,y=at(a,1.9); wheat((x+.1,y,.2),(1.5,0,math.radians(a+80)),.85,i)
    for i,a in enumerate((186,194)): x,y=at(a,2.05); wheat((x,y,.25),(1.5,0,math.radians(a+95)),.85,i+5)
    for i in range(22): a=r.uniform(0,360); x,y=at(a,r.uniform(1.5,2.7)); l=obj('l',leafmesh(.62,.10,.2,name='cl'),vmat('oleaf2',.45,sub=.1),(x,y,.04),(0,0,r.uniform(0,6)))
    lathe([(0,.10)]+[(1.12*i/6,.10) for i in range(1,7)]+[(1.12+.28*(i/8),.10+.42*(i/8)**1.5) for i in range(1,9)]+[(1.44,.53)]+[(1.12+.32*(1-i/8),.42*(1-i/8)**1.5) for i in range(1,9)]+[(0,0)],mat('platew','#fffdf6',.15,spec=.6,coat=.6),seg=96)
    obj('gold',grid('gold',96,30,lambda u,v:(1.33*v*cos(u*2*pi),1.33*v*sin(u*2*pi),.40+.075*cos(v*24)*math.exp(-2.2*v))),mat('gold2','#ffb81a',.05,spec=.6,coat=1,sub=.3,subc='#ffc93a'))
def sprout(): soil(); lower(.5); act('sun',seedling,(0,-.4,.50),1.42); act('drop',drop,(.0,-.4,4.0),.17,3,True); [act('fly',drop,(x,-.9,z),q,3,gold=True) for x,z,q in((-1.2,1.55,.07),(1.35,1.75,.09))]
def fats():
    lower(.2); plate((0,-.2,0),2.35,'#ffffff',1,.22); rosette((0,-.1,.06),1.75,2.7,3.6)
    for i,(p,q,s) in enumerate((((-1.35,-1.75,.42),(0,0,.4),.80),((1.35,-1.75,.42),(0,0,2.5),.76),((.05,-2.35,.24),(0,0,.1),.62),((-2.0,.2,2.9),(.4,.5,.5),.62),((2.0,.1,3.15),(-.3,-.5,1.0),.56))): act('fly',curl,p,q,s,2.1,.75,i)
def oils(): ripples((0,-.2,0),6.5,7); crown((0,-.6,.0),1.35,1.75,17); act('drop',drop,(0,-.6,3.27),.42,3.2,True,gold=True); lower(.1)
def label(n):
    im=bpy.data.images.load(os.path.join(HERE,'labels',n+'.png')); m=bpy.data.materials.new('lab'); m.use_nodes=True; t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=im; b=m.node_tree.nodes['Principled BSDF']; m.node_tree.links.new(t.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.45; return m
def quad(w,h,m,loc,rot=(0,0,0),curve=0):
    me=grid('lab',32,2,lambda u,v:((curve*sin((u-.5)*w/curve) if curve else (u-.5)*w),(-curve*cos((u-.5)*w/curve) if curve else 0),(v-.5)*h)); uv=me.uv_layers.new(); 
    for p in me.polygons:
        for li in p.loop_indices: k=me.loops[li].vertex_index; uv.data[li].uv=((k%33)/32,(k//33)/2)
    return obj('lab',me,m,loc,rot)
def own():
    lower(.0); w=mat('blank','#ffffff',.32,spec=.5,coat=.3); c=mat('capc','#ef6a2a',.35,coat=.4)
    def tin(): box((1.75,1.5,2.35),w,(-1.25,.55,1.18),(0,0,.25),.09,6); lathe([(0,.0),(.28,.0),(.28,.16),(0,.16)],c,(-1.55,.35,2.36),seg=48); quad(1.45,1.75,label('en'),(-1.25+.757*sin(.25),.55-.757*cos(.25),1.2),(0,0,.25))
    def btl():
        P=[(0,0),(.50,0),(.56,.06),(.56,1.55)]+[(.56-.36*(1-cos(i/8*pi))/2,1.55+.62*i/8) for i in range(1,9)]+[(.20,2.42),(0,2.42)]; lathe(P,w,(.38,-.55,0),seg=96); lathe([(0,0),(.25,0),(.25,.30),(.23,.33),(0,.33)],c,(.38,-.55,2.36),seg=48); quad(1.0,1.2,label('ar'),(.38,-.55,.82),(0,0,-.05),.568)
    def crt(): box((1.35,1.1,1.25),mat('kraft','#fdf3e4',.7),(1.74,.55,.63),(0,0,-.3),.03,3); quad(1.08,.86,label('en2'),(1.74-.557*sin(.3),.55-.557*cos(.3),.63),(0,0,-.3))
    act('fly',tin); act('fly',crt); act('fly',btl); [act('fly',drop,(x,-1.2,z),q,3,gold=True) for x,z,q in((-1.9,3.2,.13),(1.7,2.75,.17),(2.05,3.35,.09))]
# ---------- one product at a time: each pack stands in what it is made of. The square crop keeps z from about -.4 to 4.2 ----------
def corncobs(P): return [corn(p,(0,t,a),s,h,k+2) for k,(p,t,a,s,h) in enumerate(P)]
def unigold_pastry():
    table(0,c1='#d9b48c',c2='#f0d6b4'); PK('unigold-pastry',1.42,.05,.35,0,depth=.9,base=.93); PK('unigold-pastry',1.42,.2,1.25,1.30,depth=.5,base=.9); fg(dough,(-1.55,-1.6,0),.3,7,.66); fg(lambda:(dough((1.55,-1.75,0),-.35,5,.62),croissant((1.55,-1.82,.265),(.12,0,.2),.54,3))); act('fly',croissant,(-1.95,.3,3.0),(1.0,-.3,-.4),.56); act('fly',croissant,(2.0,.3,2.95),(1.0,.3,.5),.52)
def shortening():
    table(0,c1='#d9b48c',c2='#f0d6b4'); PK('shortening',3.1,-.25,.7,0,depth=1.3,base=.92)
    def cook(): pan((1.15,-1.5,0),1.02,.4,.35); bubbles((1.15,-1.5,0),.84,70,4,z=.26); fries([(1.15+.5*cos(a),-1.5+.45*sin(a),.36) for a in range(7)],5,.55)
    fg(cook); [act('fly',fry,p,(i,.6*i,i*1.3),.75,i) for i,p in enumerate(((1.75,-1.2,2.3),(2.05,-1.0,1.35),(-2.1,-.9,2.5),(-2.0,-1.0,1.3),(1.3,-1.0,2.95)))]; fg(rosette,(-1.75,-1.6,0),.5,.7,2.6,mat('short','#fffdf6',.3,sub=.3,subc='#ffffff',coat=.2))
def hanan_butter():
    table(0,c1='#8f4e2a',c2='#c07a45'); PK('hanan-butter',2.75,.05,.6,0,depth=1.8,base=.72); fg(butter,(-1.35,-1.6,0),(0,0,.3),.86); fg(curl,(1.45,-1.7,.27),(0,0,.4),.78); [act('fly',curl,p,q,.6,2.1,.75,i) for i,(p,q) in enumerate((((-2.0,.1,2.75),(.4,.5,.5)),((2.0,.1,2.95),(-.3,-.5,1.0))))]; fg(loaf,(.35,-2.15,0),(0,0,.1),.62,.28,4,1,3)
def saba_margarine():
    table(0,c1='#a9743f',c2='#d8a868'); PK('saba-margarine',2.75,0,.7,0,depth=1.4,base=.8); fg(butter,(-1.35,-1.75,0),(0,0,.25),.82); fg(rosette,(1.45,-1.65,0),.62,.85,2.8); [act('fly',curl,p,q,.58,2.1,.75,i) for i,(p,q) in enumerate((((-2.0,.1,3.0),(.4,.5,.5)),((2.0,.1,3.1),(-.3,-.5,1.0))))]
def saba_fenugreek():
    table(0,c1='#a9743f',c2='#d8a868'); PK('saba-fenugreek',2.75,0,.7,0,depth=1.4,base=.8); r=random.Random(3)
    fg(lambda:[fenugreek((-1.7+.35*i,-1.7-.12*i,.08),(0,0,-1.1+.3*i),1.2,3+i) for i in range(2)]); fg(lambda:[fenugreek((1.75-.3*i,-1.7-.1*i,.08),(0,0,1.9-.3*i),1.2,5+i) for i in range(2)]); m=mat('fenuseed','#c9913a',.55,noise=('#a56f22',5,.3,.7)); fg(lambda:[box((.10,.07,.07),m,(r.gauss(0,.55),-2.0+r.gauss(0,.17),.04+.10*r.random()),(r.uniform(0,3),r.uniform(0,3),r.uniform(0,3)),.02,2) for _ in range(130)])
    [act('fly',drop,(x,-.6,z),q,3,gold=True) for x,z,q in((-1.95,2.9,.13),(1.95,3.05,.11),(1.6,3.45,.07))]
def canolafield(P,mv=()):
    for i,(x,y,z,s_) in enumerate(P):
        f=lambda:canola((x,y,z),(0,.05*sin(i*2),i),s_,i+3); act('sway',f) if i in mv else f()
def hanan_canola():
    lower(.4); box((40,24,.2),mat('grass','#93bf48',.9,noise=('#6f9f30',3,.3,.7),bump=.8,bscale=6),(0,4,-.12),bev=0); tufts(200); r=random.Random(2); canolafield([(-1.95,-.6,2.0,1.25),(1.95,-.7,1.85,1.25),(-1.35,1.0,3.0,1.2),(1.45,1.1,3.1,1.2),(-2.3,.6,2.7,1.2),(2.35,.5,2.65,1.2)]+[((k-3)*.85+r.uniform(-.2,.2),2.4+.9*(k%2),2.55+r.uniform(-.2,.4),1.1) for k in range(7)],(0,1,2,3)); PK('hanan-sfo',2.95,0,.1,0,**B)
def hanan_corn():
    PK('hanan-corn',2.95,0,.3,.30,**B); corncobs([((-3.3,.6,.4),1.35,-1.3,1.15,True),((.9,1.3,.4),1.5,-1.75,1.2,True),((-2.6,1.5,.95),1.3,-1.5,1.1,False),((1.0,1.0,1.0),1.35,-1.2,1.1,False)])
    fg(corncobs,[((-2.7,-.9,.34),1.45,-1.35,1.0,False),((.1,-1.0,.34),1.5,-1.75,1.0,False),((-1.2,-1.6,.34),1.45,-1.45,.95,True)]); r=random.Random(5); k=mat('kern','#ffc61c',.25,sub=.2,subc='#ffd84a',coat=.4); me=lambda:sphere('kn',12,10,lambda c:(c.x*.085,c.y*.06,c.z*.10)); K=me()
    K.materials.append(k); fg(lambda:[obj('kn',K,None,(r.gauss(0,1.2),-2.3+r.gauss(0,.18),.07),(r.uniform(0,3),r.uniform(0,3),0)) for _ in range(70)]); [act('fly',lambda p=p:obj('kn',K,None,p,(1,1,0),1.6)) for p in((-1.6,-.6,2.6),(1.6,-.6,2.9),(1.85,-.8,2.1),(-1.95,-.7,1.9))]
def lamia_sfo(p=('lamia-5',3.2,dict(shape='cyl',depth=1.2,base=.8))):
    lower(.4); box((40,24,.2),mat('grass','#93bf48',.9,noise=('#6f9f30',3,.3,.7),bump=.8,bscale=6),(0,4,-.12),bev=0); tufts(200); r=random.Random(8)
    stemflower([(-1.75,-.7,1.35,.80),(1.8,-.8,1.15,.74),(-1.85,.9,2.95,.78),(1.9,.9,2.85,.78)]+[((k-3)*1.05,2.6+.8*(k%2),2.3+r.uniform(-.3,.4),.66) for k in range(7)],3,(0,1,2,3)); PK(*p[:2],0,.2,0,**p[2])
def uf_tin(): lamia_sfo(('uf-sunflower',3.0,dict(depth=1.5,base=.75)))
def zlight_sfo(): lamia_sfo(('zlight-big',3.0,B))
def lamia_corn():
    table(0); PK('lamia-carton',2.75,.1,.8,0,depth=1.3,base=.9); corncobs([((-3.2,1.2,.4),1.4,-1.5,1.15,True)]); fg(corncobs,[((-2.75,-1.0,.34),1.45,-1.35,.98,True),((.35,-1.25,.34),1.5,-1.8,.92,True),((-1.1,-1.8,.32),1.45,-1.55,.80,False)])
def zlight_corn(): lamia_blend('zlight-big')
def lamia_blend(p='lamia'):
    PK(p,2.95,0,.3,.30,**B); corncobs([((-3.3,.6,.4),1.35,-1.3,1.15,True),((.9,1.3,.4),1.5,-1.75,1.2,True)]); fg(corncobs,[((-2.7,-.9,.34),1.45,-1.35,1.0,False),((.1,-1.1,.34),1.5,-1.75,1.0,True)])
    if p=='lamia': fg(beans,-.3,-2.1,40,5,1.5,1.0); fg(soypod,(-1.5,-2.0,.14),(0,.2,.8),1.7); fg(soypod,(1.6,-2.15,.14),(0,.2,2.0),1.7,2)
    [act('fly',drop,(x,-.6,z),q,3,gold=True) for x,z,q in((-1.65,2.9,.15),(1.75,3.05,.12),(1.95,2.4,.08))]
def beans(x,y,n=16,seed=1,sc=1.5,w=.6):
    r=random.Random(seed); [soybean((x+r.gauss(0,w*.5),y+r.gauss(0,w*.28),.058*sc+max(0,.12*r.gauss(0,1))),(r.uniform(0,3),r.uniform(0,3),0),sc) for i in range(n)]
def soyfield(): 
    r=random.Random(4); [soypod((r.gauss(0,1.5),r.uniform(-2.5,-1.1),.14+.12*r.random()),(r.uniform(-.2,.2),.2,r.uniform(0,6)),r.uniform(1.7,2.2),2+i%2) for i in range(16)]; beans(0,-1.9,110,5,1.6,1.9)
def uf_soy(): PK('uf-soy',3.25,0,.5,.1,depth=1.6,base=.72); r=random.Random(9); [soypod((r.uniform(-2.6,2.6),r.uniform(-.6,1.0),.15),(0,.2,r.uniform(0,6)),2,3) for i in range(10)]; fg(soyfield); [act('fly',soypod,p,(.4,.6*i,1.2*i),1.7,3) for i,p in enumerate(((-2.0,-.4,2.5),(2.0,-.5,2.9),(1.9,-.7,1.6)))]
def palmheap(n=26,seed=2,sc=1.35,y0=-2.3,y1=-.9,w=1.35):
    r=random.Random(seed); [palmfruit((r.gauss(0,w),r.uniform(y0,y1),.22*sc+.34*r.random()*(1 if i%2 else 0)),(1.35+r.uniform(-.5,.5),r.uniform(-.4,.4),r.uniform(0,6)),sc*r.uniform(.9,1.1)) for i in range(n)]
def olein_tin():
    PK('khlood',3.25,0,.5,.1,depth=1.6,base=.78); r=random.Random(3); [palmfruit((x,y,.26),(1.3,.2*x,x*3),1.35) for x,y in((-2.3,.2),(2.35,.1),(-2.0,1.2),(2.1,1.3),(-2.6,-.4),(2.6,-.5))]; fg(lambda:(palmheap(),palmfruit((.85,-2.75,.30),(0,0,.35),1.45,True))); [act('fly',palmfruit,p,(1.0,.5*i,i),1.1) for i,p in enumerate(((-2.0,-.4,2.6),(2.0,-.5,2.9)))]
# plants on their own
def i_sun(): lower(1.0); stemflower([(-1.35,.6,1.55,1.30),(1.45,.9,2.35,1.35),(-.15,-.9,.35,1.25),(-2.0,1.6,3.3,1.05),(.35,2.4,3.75,1.0),(2.2,-.4,.55,.95),(-2.3,-.5,.1,.9)],4,(0,1,2)); [act('fly',drop,(x,-1.6,z),q,3,gold=True) for x,z,q in((.55,3.35,.16),(-.9,3.0,.09))]
def i_corn(): corncobs([((-3.0,.5,.45),1.4,-1.35,1.5,True),((.2,1.0,.45),1.5,-1.8,1.5,True),((-2.3,1.1,1.15),1.35,-1.5,1.4,False),((-1.9,.8,1.75),1.35,-1.7,1.3,True)]); corncobs([((-3.0,-1.1,.42),1.45,-1.35,1.35,False),((-.3,-1.2,.42),1.5,-1.75,1.35,True),((-1.7,-1.2,1.0),1.45,-1.5,1.25,False),((-1.5,-2.2,.38),1.45,-1.5,1.15,False)]); act('fly',drop,(.1,-.6,3.45),.34,3.2,True,gold=True); act('fly',drop,(-.75,-.6,3.1),.10,3,gold=True)
def i_canola():
    r=random.Random(6); lower(.4); box((40,24,.2),mat('grass','#93bf48',.9,noise=('#6f9f30',3,.3,.7),bump=.8,bscale=6),(0,4,-.12),bev=0); tufts(260); canolafield([(-1.0,-.5,2.05,1.75),(1.05,-.4,2.5,1.75),(.05,.6,3.35,1.6),(-2.0,.5,2.8,1.5),(2.1,.6,3.1,1.5),(.1,-1.2,1.25,1.5),(-1.9,-1.1,.9,1.4),(1.9,-1.2,1.0,1.4)]+[((k-3)*.9,2.0+.6*(k%2),2.9+r.uniform(-.4,.5),1.35) for k in range(7)],(0,1,2)); act('fly',drop,(.6,-1.6,4.05),.13,3,gold=True)
def i_soy(): r=random.Random(7); [soypod((r.gauss(0,1.35),r.uniform(-2.2,1.0),.2+.55*max(0,1-abs(r.gauss(0,.8)))),(r.uniform(-.3,.3),.2,r.uniform(0,6)),r.uniform(2.6,3.2),2+i%2) for i in range(34)]; beans(0,-1.7,170,5,2.4,2.4); act('fly',soypod,(-1.0,-.5,2.75),(.5,.5,.6),2.6,3); act('fly',soypod,(1.15,-.5,2.3),(.4,.3,2.2),2.4,3); act('fly',drop,(.15,-.6,3.4),.32,3.4,True,gold=True)
def i_palm(): palmheap(44,5,2.1,-2.2,1.4,1.5); palmheap(16,6,2.1,-.6,1.2,.9); act('fly',palmfruit,(1.05,-2.45,.62),(0,0,.35),2.35,True); act('fly',palmfruit,(-1.25,-.8,2.5),(1.0,.4,1),1.7); act('fly',drop,(.25,-.6,3.35),.34,3.2,True,gold=True)
def i_olive(): r=random.Random(8); branch([(-3.2,.4,2.6),(-1.7,0,3.1),(-.2,-.2,3.0),(1.5,-.1,2.35)],26,1.0,5,9,1.75); [olive((r.gauss(0,1.25),r.uniform(-2.2,.9),.19+.28*(i%3>1)),(1.45,r.uniform(-.4,.4),r.uniform(0,6)),r.uniform(1.8,2.15),i%4==0) for i in range(64)]; branch([(2.9,-1.0,.5),(1.9,-1.6,.8),(.9,-1.9,.75),(0,-2.2,.45)],16,.9,9,3,1.6); [act('fly',olive,(x,-1.2,z),(.6,.4*i,i),1.9) for i,(x,z) in enumerate(((-1.35,1.75),(1.6,1.55)))]; act('fly',drop,(.2,-1.2,1.95),.26,3.4,True)
def i_oil():
    bowl((0,-.8,0),1.55); r=random.Random(7); fg(lambda:[palmfruit((x,y,.28),(1.35+r.uniform(-.3,.3),r.uniform(-.3,.3),i*1.9),1.5) for i,(x,y) in enumerate(((-1.9,-2.2),(-1.35,-2.55),(-2.4,-1.6),(1.95,-2.15),(2.45,-1.5)))]+[palmfruit((1.25,-2.7,.33),(0,0,-.3),1.7,True)])
    act('drop',drop,(0,-.7,3.45),.34,3.2,True); [act('fly',palmfruit,(x,-.9,z),(1+.4*i,.5*i,i),1.45,i%4==1) for i,(x,z) in enumerate(((-1.15,3.35),(1.2,3.1),(-1.85,2.45),(1.95,2.15),(-.85,2.2),(.85,1.95),(-2.2,3.5),(2.25,3.6)))]; [act('fly',drop,(x,-.7,z),q,3) for x,z,q in((-.45,2.75,.12),(.55,2.65,.09))]
S={'hanan-oil':('#8fd0f2',hanan_oil),'lamia':('#ffb347',lamia),'zlight':('#9cc6f7',zlight),'khlood':('#ee6a2c',khlood),'nakhil':('#cdea3a',nakhil),'uf-sunflower':('#ffd84a',uf_sun),
 'ghoson':('#c6d884',ghoson),'unigold-sheet':('#f7b89a',unigold_sheet),'buttercup':('#9cc4f5',buttercup),'bakers':('#cbb8e8',bakers),'hanan-ghee':('#f7a45c',hanan_ghee),'linda':('#8ed6a2',linda),'saba-ghee':('#f6dd8c',saba_ghee),
 'unigold-pastry':('#f7b89a',unigold_pastry),'shortening':('#f3a486',shortening),'hanan-butter':('#f7a45c',hanan_butter),'saba-margarine':('#f6dd8c',saba_margarine),'saba-fenugreek':('#e9d27a',saba_fenugreek),
 'hanan-canola':('#8fd0f2',hanan_canola),'hanan-corn':('#ffd23c',hanan_corn),'lamia-sfo':('#ffb347',lamia_sfo),'lamia-corn':('#ffb347',lamia_corn),'i-corn-lamia':('#ff9f3a',lamia_blend),'i-corn-z':('#9cc6f7',zlight_corn),'uf-soy':('#d3e35e',uf_soy),'khlood-tin':('#ee7a3a',olein_tin),'uf-tin':('#ffd23c',uf_tin),'zlight-sfo':('#9cc6f7',zlight_sfo),
 'i-sunflower':('#8fd0f2',i_sun),'i-corn':('#ffcb2e',i_corn),'i-canola':('#8fc8f5',i_canola),'i-soy':('#b9dc7a',i_soy),'i-palm':('#f58a4a',i_palm),'i-olive':('#c6d884',i_olive),'i-oil':('#f58a4a',i_oil),
 'cover':('#ffc928',cover),'sprout':('#bfe08a',sprout),'fats':('#a8ccf8',fats),'oils':('#ffc21c',oils),'own':('#ffa25c',own)}
CAM={'d-eggs':((0,-13.6,6.4),(0,-.35,1.95),71),'d-kunafa':((0,-13.8,5.9),(0,-.35,1.95),71),'d-falafel':((0,-14.1,5.3),(0,-.25,2.0),71),'hanan-oil':((0,-14.5,2.7),(0,0,2.25),71),'uf-sunflower':((0,-14.5,4.3),(0,0,2.35),71),'cover':((0,-.22,17.5),(0,-.20,0),71),'sprout':((0,-14.5,3.4),(0,-.15,2.12),71),'oils':((0,-14.5,5.2),(0,-.15,1.75),71)}
# ---------- wide pictures for the website ----------
def w_lamia():
    table(0); PK('lamia-5',3.15,-1.35,.7,0,shape='cyl',depth=1.2,base=.85); PK('lamia',2.9,.05,.3,0,**B); PK('lamia-carton',2.45,2.1,.9,0,depth=1.3,base=.9)
    def dish(): plate((-3.35,-.8,0),1.35,'#fdf8ee'); ricemound((-3.35,-.8,.10),1.05,.62,1600,2)
    fg(dish); bowl((-.95,-1.25,0),.46); corncobs([((3.6,.5,.38),1.5,-1.3,1.15,True)]); act('fly',tomato,(1.35,-1.25,0),(.05,.1,.4),.88); act('fly',tomato,(3.55,-1.0,0),(0,0,1),.95); act('fly',tomato,(4.35,-.7,0),(0,.1,2),.8); act('fly',lemon,(.55,-1.55,.29),(0,1.45,.5),.88); act('fly',lemon,(2.65,-1.35,.33),(0,1.4,-.4),1)
def w_olive():
    lower(.5); g=random.Random(3)
    for k,(y,z,d) in enumerate(((.55,-.31,1.6),(-.95,-.62,1.3),(-2.3,-.93,1.4))): [stone((2.05,d,.62),(-7+i*2.15+.6*k,y,z),(0,0,g.uniform(-.02,.02))) for i in range(8)]
    PK('ghoson-tin',2.55,-1.75,.65,0,depth=1.8,base=.7); PK('ghoson-4l',1.9,.55,.6,0,depth=1,base=.9); PK('ghoson-flat',2.1,1.95,.6,0,depth=.8,base=.9); PK('ghoson-bottle',2.65,-.42,.0,0,shape='cyl',depth=.55,base=.85); PK('ghoson-500',2.35,2.95,.2,0,shape='cyl',depth=.5,base=.85)
    branch([(-6.9,.4,1.9),(-5.7,-.1,2.25),(-4.6,-.4,2.0),(-3.9,-.5,1.5)],22,.85,6,7,1.4); branch([(7.0,.3,1.8),(5.8,-.2,2.15),(4.8,-.4,1.9),(4.2,-.5,1.4)],20,.8,9,6,1.35)
    bowl((-3.3,-.95,-.31),.6); [act('fly',olive,(x,y,-.17),(1.45,.2*i,1.3*i),1.35) for i,(x,y) in enumerate(((-2.4,-1.0),(-2.05,-1.15),(1.6,-1.0),(1.95,-.85),(2.3,-1.1),(4.0,-1.0),(4.35,-.9)))]
def w_uf():
    K=('uf-jerry','uf-sunflower','uf-soy'); belt(-.35,.1,2.4,40); belt(1.85,3.6,1.5,40); lower(2)
    for i in range(12): PK(K[i%3],1.45,(i-5.5)*1.4,3.6,1.85,depth=.9)
    for i,(k,x) in enumerate((('uf-soy',-4.45),('uf-jerry',-2.15),('uf-sunflower',.15),('uf-soy',2.45),('uf-jerry',4.7))): PK(k,2.7,x,.1+.02*i,-.35,depth=1.3,base=.78)
def w_khlood():
    table(0,c1='#6a3a20',c2='#9c5c34'); PK('khlood',3.25,-1.35,1.1,0,depth=1.6,base=.8); PK('khlood',3.25,1.35,1.3,0,depth=1.6,base=.8)
    def cook(): pan((-.25,-1.05,0),1.6,.5,.35); bubbles((-.25,-1.05,0),1.36,130,3,z=.33); [samosa((x,y,.40),(.25,.2*(i%3-1),a),.6,i) for i,(x,y,a) in enumerate(((-1.05,-1.15,.3),(-.15,-1.7,1.7),(.55,-1.05,2.6),(-.35,-.75,.9)))]
    fg(cook); [act('fly',samosa,p,(.75,.3,i),.6,i) for i,p in enumerate(((-3.6,-.5,2.3),(3.65,-.5,2.6),(-2.95,-.9,1.35),(3.1,-.9,1.4)))]; fg(lambda:[palmfruit((x,y,z),(1.3+.2*sin(x*5),.3*sin(x*9),x*3),1.4) for x,y,z in((-4.5,-1.0,.27),(-3.9,-1.3,.27),(-4.2,-.6,.27),(-4.15,-1.0,.72),(3.9,-1.2,.27),(4.5,-1.0,.27),(4.25,-1.5,.27),(4.9,-.6,.27))])
WS={'w-lamia':('#ffb347',w_lamia),'w-olive':('#c6d884',w_olive),'w-ufvo':('#ffd84a',w_uf),'w-khlood':('#ee6a2c',w_khlood)}
def bread():
    table(0,c1='#c39b74',c2='#e6cba6'); loaf((-1.7,.2,0),(0,0,.25),1.25,.55,4,1,3); loaf((1.35,.35,0),(0,0,-.2),1.3,.56,4,1,9); loaf((-.15,-.75,0),(0,0,.06),1.0,.44,4,1,5); loaf((-.25,1.15,.05),(0,0,.1),1.1,.6,4,1,11)
    for i in range(3): loaf((-3.6+.12*i,.9-.5*i,.02+.0*i),(0,0,1.15+.1*i),1.6,.24,7,1,8+i)
    heap((2.75,-.85,0),1.05,.5,seed=4); r=random.Random(3); crumbs([(r.uniform(-4,4),r.uniform(-3,-1),.01) for i in range(220)],4,.022,'fl',('#efe6d6','#fff8ea')); [wheat((3.3+i*.25,.6+i*.3,.35+.12*i),(1.35,0,-.9+.15*i),1.2,i) for i in range(4)]
def olives_laid():
    lower(.4); g=random.Random(3); [stone((2.6,2.2,.4),(-6.5+i*2.7+.8*(j%2),-2.2+j*2.3,-.2),(0,0,g.uniform(-.01,.01))) for i in range(6) for j in range(4)]
    bowl((-1.45,-.35,0),.95); branch([(-4.4,.7,.6),(-3.3,.3,.9),(-2.4,.2,.8),(-1.6,.6,.5)],18,.85,4,6,1.5); branch([(4.4,-.3,.4),(3.2,-.4,.75),(2.0,-.2,.7),(.9,.2,.35)],22,.85,7,8,1.5); r=random.Random(5)
    [olive((r.gauss(1.5,.8),r.gauss(-.75,.35),.17+.24*(i%4>2)),(1.45,r.uniform(-.4,.4),r.uniform(0,6)),r.uniform(1.4,1.7),i%5==0) for i in range(34)]
def butterland():
    buttercup(); [curl(p,(0,.0,a),.72,2.1,.75,i) for i,(p,a) in enumerate((((-.55,-2.3,.30),.2),((-1.05,-1.35,.36),1.1),((1.0,-.6,.42),-.4)))]; rosette((-.1,-.4,.05),.85,1.35); rosette((2.9,-.2,.1),.6,.9); rosette((-3.0,-.3,.1),.6,.9)
dishes.props_tufts=lambda n:tufts(n)
S.update({'d-popcorn':('#ff9a86',dishes.d_popcorn),'d-donuts':('#ffb6d2',dishes.d_donuts),'d-cookies':('#93dcd4',dishes.d_cookies),'d-pancakes':('#a9d2ff',dishes.d_pancakes),'d-kunafa':('#ffcb74',dishes.d_kunafa),'d-salad':('#d3ecA0',dishes.d_salad),'d-eggs':('#ffe384',dishes.d_eggs),'d-falafel':('#f5bd8c',dishes.d_falafel),
 'i-sunflower':('#8fd0f2',lambda:dishes.p_sun(stemflower)),'i-corn':('#ffcb2e',dishes.p_corn),'i-canola':('#8fc8f5',lambda:dishes.p_canola(None)),'i-soy':('#b9dc7a',dishes.p_soy),'i-palm':('#f58a4a',dishes.p_palm),'i-olive':('#c6d884',dishes.p_olive)})
S.update({'bread':('#cbb8e8',bread),'olives-laid':('#c6d884',olives_laid),'butterland':('#9cc4f5',butterland)})
# ---------- close-ups without packs for the inside pages: scene, camera, size ----------
CLOSE={'b-buttercup':('butterland',((0,-9.5,3.0),(0,-1.0,.65),58),(1400,740)),'b-bakers':('bread',((0,-9.5,3.6),(-.1,-.2,.35),56),(1400,740)),'b-linda':('linda',((0,-8.6,3.7),(-.05,-1.1,.50),62),(1400,740)),'b-nakhil':('nakhil',((0,-9.5,2.6),(0,-1.4,.75),62),(1400,740)),'b-ghoson':('olives-laid',((0,-9.5,3.8),(0,-.3,.30),56),(1400,740)),
 'c-croissant':('unigold-sheet',((.9,-9,4.0),(1.12,-1.45,.34),96),(700,700)),'c-rice':('hanan-ghee',((0,-9,4.4),(-.05,-1.1,.36),72),(700,700)),'c-pot':('saba-ghee',((-1.6,-9.5,3.9),(-1.6,-1.35,.55),105),(700,700))}
def build(n):
    global PK; pk=PK
    props.actors.clear(); lib.reset(); lib._m.clear(); base=CLOSE[n][0] if n in CLOSE else n; col,f=(WS.get(base) or S[base])[:2]; lib.sweep(col); lib.lights(key=900)
    if n in CLOSE: PK=lambda *a,**k:None
    try: f()
    finally: PK=pk
def size(n,scale=1): w,h=CLOSE[n][2] if n in CLOSE else (1600,704) if n in WS else (1240,1754); return round(w*scale),round(h*scale)
def cam(n,res):
    a,b,l=CLOSE[n][1] if n in CLOSE else ((0,-17,4.3),(0,-.2,1.62),57) if n in WS else CAM.get(n,((0,-14.5,4.1),(0,-.15,2.12),71)); lib.camera(a,b,l,res)
if __name__=='__main__':
    sc,sm,th,out=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),os.path.abspath(sys.argv[4])+'/'
    for n in sys.argv[5:]: build(n); cam(n,size(n,sc)); lib.render(out+n+'.png',sm,th)
