# Eight dishes for the catalogue and the "What are you cooking?" part of the home page, the six plants, and the little things that burst out of a scene.
import props; from props import *
from mathutils import noise as N
fly=lambda fn,*a,**k:act('fly',fn,*a,**k)
fg=lambda fn,*a,**k:act('fg',fn,*a,**k)
def blob(name,m,balls,vox=.05,rough=.0,scale=.3,smooth=4):
    """round lumps melted into one shape"""
    b=bmesh.new()
    for (x,y,z),r in balls:
        c=bmesh.ops.create_icosphere(b,subdivisions=3,radius=r)
        for v in c['verts']: v.co+=V((x,y,z))
    me=bpy.data.meshes.new(name); b.to_mesh(me); b.free(); o=obj(name,me,m); q=o.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=vox; q.use_smooth_shade=True; s=o.modifiers.new('s','SMOOTH'); s.iterations=smooth; s.factor=.7
    if rough: t=bpy.data.textures.new(name,'CLOUDS'); t.noise_scale=scale; t.noise_depth=3; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=rough; d.mid_level=.5
    return o
def popcorn(k):
    r=random.Random(k*11+3); B=[((0,0,0),.30)]
    for i in range(6+k%3): a=r.uniform(0,6.28); e=r.uniform(-.7,1.2); q=r.uniform(.24,.36); B.append(((q*cos(a)*cos(e),q*sin(a)*cos(e),q*sin(e)),r.uniform(.15,.26)))
    blob('pop',mat('pop','#fff6dc',.75,sub=.25,subc='#ffe9a8',noise=('#ffd873',2.6,.58,.86),spec=.15),B,.035,.07,.16,2); obj('hull',sphere('hull',14,10,lambda c:(c.x*.11,c.y*.11,c.z*.05-.25)),mat('hull','#d98a1c',.4))
pop=lambda k:proto(f'pop{k%5}',popcorn,k%5)
def bucket(loc,h=2.2,r0=.78,r1=1.12):
    m=vmat('stripe',.6,spec=.2); P=[(r0+(r1-r0)*i/20,h*i/20) for i in range(21)]
    obj('bucket',grid('bucket',160,20,lambda u,v:(lambda p:(p[0]*cos(u*2*pi),p[0]*sin(u*2*pi),p[1]+(.05*abs(sin(u*20*pi)) if v>.99 else 0)))(P[round(v*20)]),lambda u,v:lin('#ffffff') if int(u*20)%2 else lin('#e23b26')),m,loc); lathe([(0,.02),(r0,.02)],mat('white','#ffffff',.6),loc)
def donut(loc,rot=(0,0,0),sc=1,ice='#f58bb4',seed=1,sprinkle=True):
    e=empty(loc,rot,sc); R,q=.62,.33; r=random.Random(seed); dgh=vmat('dough2',.55,sub=.1,subc='#f0b45a',spec=.25,bump=.2,bscale=9)
    obj('dn',grid('dn',96,40,lambda u,v:((R+q*cos(v*2*pi))*cos(u*2*pi),(R+q*cos(v*2*pi))*sin(u*2*pi),q*.82*sin(v*2*pi)),lambda u,v:mixc('#c97f2f','#f6d9a0',max(0,1-abs(sin(v*2*pi))/.28))),dgh,parent=e)
    w=[r.uniform(0,6.28) for _ in range(3)]; lim=lambda u,s:.10+.07*sin(5*u*2*pi+w[0])+.05*sin(9*u*2*pi+w[1]) if s else .06+.05*sin(4*u*2*pi+w[2])
    def f(u,v): a0=-lim(u,1)*pi; a1=pi+lim(u,0)*pi; a=a0+(a1-a0)*v; t=q*(1+.10*min(1,sin(v*pi)*3)); return ((R+t*cos(a))*cos(u*2*pi),(R+t*cos(a))*sin(u*2*pi),t*.82*sin(a)+.012)
    obj('ice',grid('ice',140,34,f),mat('ice'+ice,ice,.12,spec=.55,coat=.6,sub=.12),parent=e)
    if sprinkle:
        cols=['#ffffff','#ffd23c','#6cc7f5','#7bd66f','#f5532f'] if ice!='#fff6ea' else ['#f58bb4','#ffc21c','#6cc7f5','#7bd66f','#ef6a2a']; me=sphere('spk',8,6,lambda c:(c.x*.017,c.y*.017,c.z*.062))
        for i in range(58): u=r.random()*2*pi; a=r.uniform(.22,.78)*pi; t=q*1.12; k=me.copy(); k.materials.append(mat('spk'+cols[i%5],cols[i%5],.35,spec=.5)); obj('spk',k,None,((R+t*cos(a))*cos(u),(R+t*cos(a))*sin(u),t*.82*sin(a)+.02),(pi/2+r.uniform(-.3,.3)*0,a-pi/2,r.uniform(0,6)),parent=e)
    return e
def cookie(loc,rot=(0,0,0),sc=1,seed=1):
    e=empty(loc,rot,sc); s=random.Random(seed).uniform(0,60); r=random.Random(seed)
    def f(u,v):
        a=u*2*pi; R=.80*(1+.03*sin(3*a+s)+.02*sin(7*a+s)); t=v*2; top=t<=1; q=t if top else 2-t; x,y=R*q*cos(a),R*q*sin(a); h=.17*(1-q**5)**.5; cr=abs(N.noise((x*3.1+s,y*3.1,0))); z=(h+.035*N.noise((x*4,y*4,s))-.05*max(0,.10-cr)/.10*(1-q**4)) if top else -.03*(1-q)-.0; return (x,y,z+.03)
    obj('ck',grid('ck',110,60,f,lambda u,v:mixc('#e2aa62','#a8662a',max(0,(v*2 if v<.5 else 1.3)-.55)*1.3+.18*N.noise((cos(u*6.28)*v*7+s,sin(u*6.28)*v*7,1)))),vmat('ckm',.8,spec=.15,bump=.7,bscale=14),parent=e); m=mat('choc','#3a1a0c',.28,spec=.5,coat=.35)
    for i in range(11): a=r.uniform(0,6.28); q=.66*math.sqrt(r.random()); o=box((r.uniform(.12,.2),r.uniform(.1,.17),r.uniform(.09,.14)),m,(q*cos(a),q*sin(a),.17+r.uniform(-.01,.03)),(r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,3)),.025,3); o.parent=e
    return e
def chunk(loc,rot,sc=1): return box((.2*sc,.17*sc,.14*sc),mat('choc','#3a1a0c',.28,spec=.5,coat=.35),loc,rot,.03,3)
def milk(loc,sc=1):
    """a full glass: milk to near the rim, then a short clear lip"""
    e=empty(loc,sc=sc); lathe([(0,0),(.46,0),(.49,.03),(.545,1.50),(.52,1.52),(0,1.515)],mat('milk','#fffcf4',.10,sub=.3,subc='#ffffff',coat=.9,spec=.6),parent=e,seg=96); lathe([(.548,1.50),(.556,1.74),(.545,1.745),(.536,1.50)],mat('lip','#eaf6fb',.05,spec=.8,coat=1,sub=.1),parent=e,seg=96); return e
def pancake(loc,r=1.15,seed=1,h=.20):
    s=random.Random(seed).uniform(0,50)
    def f(u,v): a=u*2*pi; t=v*2; q=t if t<=1 else 2-t; R=r*(1+.018*sin(3*a+s)+.012*sin(5*a+s)); return (R*q**.98*cos(a),R*q**.98*sin(a),(h*(.5+.5*(1-q**7)**.5) if t<=1 else h*(.5-.5*(1-q**7)**.5)))
    def c(u,v): t=v*2; q=t if t<=1 else 2-t; n=N.noise((cos(u*6.28)*q*3+s,sin(u*6.28)*q*3,2)); return mixc('#f8dda0','#f2c878',.3) if q>.93 else mixc('#d98f3a','#a85f1c',.45+.7*n+(.25 if q>.82 else 0))
    return obj('pcake',grid('pcake',90,60,f,c),vmat('pcm',.6,sub=.1,subc='#f0c070',spec=.25,bump=.25,bscale=16),loc)
def blueberry(loc,rot=(0,0,0),sc=1): e=empty(loc,rot,sc); obj('bb',sphere('bb',28,20,lambda c:(c.x*.17,c.y*.17,c.z*.155-(.05*math.exp(-((c.x**2+c.y**2)/.08)) if c.z>0 else 0))),mat('bb','#3b4a8c',.5,noise=('#7284c4',3,.45,.8),spec=.3,coat=.1),parent=e); lathe([(.05,.115),(.075,.155),(.085,.15),(.06,.105)],mat('bbc','#2b3566',.6),parent=e,seg=10); return e
def raspberry(loc,rot=(0,0,0),sc=1):
    e=empty(loc,rot,sc); m=mat('rasp','#d81f45',.22,sub=.25,subc='#ff5a72',coat=.5); q=sphere('ra',14,10,lambda c:(c.x*.058,c.y*.058,c.z*.058)); q.materials.append(m)
    for i in range(46): z=1-2*(i+.5)/46; a=i*GA; k=math.sqrt(1-z*z)*(1.0 if z<0 else 1-.25*z); obj('rd',q,None,(.155*k*cos(a),.155*k*sin(a),.19*z),parent=e)
    return e
def strands(loc,r=1.6,n=900,seed=2,z=.0,cols=('#f79a24','#f08418','#ffbb4a','#e8780f')):
    """fine crisp pastry threads"""
    g=random.Random(seed); M=[]
    for k in range(8):
        L=g.uniform(.45,.95); b=g.uniform(-.3,.3); me=grid(f'str{k}',5,14,lambda u,v,L=L,b=b:(.0115*cos(u*2*pi)+b*sin(v*pi)*L*.6,(v-.5)*L,.0115*sin(u*2*pi)+.05*sin(v*pi))); me.materials.append(mat('kun'+cols[k%4],cols[k%4],.4,sub=.15,subc='#ffa040',spec=.4,coat=.25)); M.append(me)
    for i in range(n): a=g.uniform(0,6.28); q=r*math.sqrt(g.random())*.97; obj('st',M[i%8],None,(loc[0]+q*cos(a),loc[1]+q*sin(a),loc[2]+z+g.uniform(0,.05)),(g.uniform(-.12,.12),g.uniform(-.12,.12),g.uniform(0,3.14)))
def leaf(loc,rot=(0,0,0),sc=1,seed=1,c1='#e6f5b4',c2='#79bf3a',name='let'):
    s=random.Random(seed).uniform(0,40)
    def f(u,v): w=(.52*sin(pi*min(1,v*.86+.09))**.6); x=(u*2-1)*w; rf=abs(u*2-1)**2.2; return (x,v*1.35,.13*rf*sin(v*13+s)+.05*rf*sin(v*23+s*2)+.28*v*v+.10*x*x)
    return obj(name,grid(name,40,96,f,lambda u,v:mixc(c1,c2,min(1,abs(u*2-1)*1.25+.22*v+.06*abs(sin(v*24))))),vmat('lett',.38,sub=.3,subc='#b8e060',spec=.45,coat=.15),loc,rot,sc)
def cucumber(loc,rot=(0,0,0),sc=1):
    def f(u,v): t=v*3; q=t if t<1 else 1 if t<2 else 3-t; z=.05 if t<1 else .05-.10*(t-1) if t<2 else -.05; return (.36*q*cos(u*2*pi),.36*q*sin(u*2*pi),z)
    def c(u,v): t=v*3; q=t if t<1 else 1 if t<2 else 3-t; sd=max(0,sin(u*6*pi*2)*.6-.1)*math.exp(-((q-.45)/.16)**2); return mixc('#2f7a24','#4c9a35',.5+.5*sin(u*44)) if 1<=t<=2 or q>.93 else mixc('#eef7c4','#cfe89a',min(1,q*.8+sd))
    return obj('cuc',grid('cuc',72,48,f,c),vmat('cucm',.25,sub=.3,subc='#e4f5b0',coat=.35),loc,rot,sc)
def cherry(loc,rot=(0,0,0),sc=1): return obj('cher',sphere('cher',32,22,lambda c:(c.x*.25,c.y*.25,c.z*.26)),mat('tomato','#d3230f',.16,sub=.18,subc='#ff3a16',coat=.7,noise=('#e2401a',1.6,.3,.8)),loc,rot,sc)
def feta(loc,rot=(0,0,0),sc=1): return box((.30*sc,.30*sc,.26*sc),mat('feta','#fffdf4',.7,sub=.3,subc='#ffffff',bump=.6,bscale=11,spec=.2),loc,rot,.035*sc,3)
def onion(loc,rot=(0,0,0),sc=1): return obj('oni',grid('oni',60,14,lambda u,v:((.33+.035*cos(v*2*pi))*cos(u*2*pi),(.33+.035*cos(v*2*pi))*sin(u*2*pi),.05*sin(v*2*pi)),lambda u,v:mixc('#a03a86','#f6e4f2',.5+.5*cos(v*2*pi+2.6))),vmat('onim',.2,sub=.25,coat=.4),loc,rot,sc)
def egg(loc,rot=0,sc=1,seed=1):
    e=empty(loc,(0,0,rot),sc); s=random.Random(seed).uniform(0,30); rr=lambda a:.82*(1+.13*sin(2*a+s)+.09*sin(3*a+s*2)+.05*sin(5*a+s))
    obj('ew',grid('ew',110,34,lambda u,v:(rr(u*2*pi)*v*cos(u*2*pi),rr(u*2*pi)*v*sin(u*2*pi),.10*(1-v**5)**.6+.035*math.exp(-((v-.30)/.13)**2)+.012*N.noise((v*5*cos(u*6.28)+s,v*5*sin(u*6.28),0))),lambda u,v:mixc('#ffffff','#d99a4a',max(0,(v-.93)/.07)**1.5)),vmat('eww',.25,sub=.35,subc='#ffffff',spec=.5,coat=.3),parent=e)
    obj('yolk',sphere('yolk',40,26,lambda c:(c.x*.29,c.y*.29,max(0,c.z)*.20+.10)),mat('yolk','#ffa800',.08,sub=.35,subc='#ff9000',coat=.9,spec=.6),parent=e); return e
def falafel(loc,rot=(0,0,0),sc=1,seed=1,cutin=False):
    s=random.Random(seed).uniform(0,60)
    def f(c): n=1+.09*N.noise((c.x*3+s,c.y*3,c.z*3))+.06*N.noise((c.x*8+s,c.y*8,c.z*8))+.035*N.noise((c.x*19+s,c.y*19,c.z*19)); return (c.x*.36*n,c.y*.36*n,c.z*.29*n)
    e=empty(loc,rot,sc); obj('fal',sphere('fal',90,60,f),mat('falm','#8f4f1a',.85,noise=('#c98336',9,.38,.68),spec=.2,bump=.9,bscale=24),parent=e)
    if cutin: obj('fin',grid('fin',60,18,lambda u,v:(.335*v*cos(u*2*pi),-.09+.02*N.noise((v*9*cos(u*6.28),v*9*sin(u*6.28),s)),.27*v*sin(u*2*pi))),mat('fini','#86a83c',.9,noise=('#c3cf7a',14,.35,.65),bump=.8,bscale=30),parent=e)
    return e
def sesame(P,seed=1): r=random.Random(seed); me=sphere('ses',10,8,lambda c:(c.x*.022,c.y*.014,c.z*.036)); me.materials.append(mat('ses','#fbeecb',.5,spec=.4)); return [obj('ses',me,None,p,(pi/2+r.uniform(-.3,.3),0,r.uniform(0,6))) for p in P]
def parsley(loc,rot=(0,0,0),sc=1):
    e=empty(loc,rot,sc); L=vmat('pars',.5,sub=.2,subc='#8fce40',spec=.3)
    for k,(a,s) in enumerate(((0,1),(.9,.8),(-.9,.8))): me=grid('pl',16,14,lambda u,v:((u*2-1)*.16*(sin(pi*min(1,v*.9+.05))**.6)*(1+.28*sin(v*20)),.36*v,.05*sin(u*12)+.05*v),lambda u,v:mixc('#8fcf4a','#2f7d22',.35+.6*abs(u*2-1))); obj('pl',me,L,(0,0,0),(0,0,a),s,parent=e)
    t=tube([(0,0,0),(0,-.2,.01),(.02,-.42,-.02)],.014,mat('stem','#8cbf4a',.4),'ps'); t.parent=e; return e

# ---------- the dishes: calm top third, food below ----------
def d_popcorn():
    table(0,c1='#c98d5a',c2='#ecc593'); bucket((0,.1,0)); r=random.Random(3)
    def pile():
        for i in range(74): a=r.uniform(0,6.28); q=1.05*math.sqrt(r.random()); place(pop(i),(q*cos(a),.1+q*sin(a),2.18+.72*(1-(q/1.1)**2)+r.uniform(-.08,.10)),(r.uniform(0,6),r.uniform(0,6),0),r.uniform(.44,.58))
    pile(); g=random.Random(5); [place(pop(i),(g.uniform(-2.7,2.7),g.uniform(-2.9,1.2),.17),(g.uniform(0,6),g.uniform(0,6),0),.5) for i in range(26) if True]
    for i,(x,z) in enumerate(((-.95,3.35),(.85,3.55),(-.2,3.75),(-1.75,2.75),(1.75,2.95),(-1.5,1.9),(1.65,2.0),(-2.2,3.45),(2.15,3.65),(.35,3.25),(-2.15,1.2),(2.2,1.25))): fly(place,pop(i),(x,-.9,z),(i,i*2,0),.60)
def d_donuts():
    table(0,c1='#e6b9c8',c2='#ffe0ea'); C=('#f58bb4','#5a2b17','#fff6ea')
    fg(lambda:(donut((-.15,-.3,.27),(0,0,.4),1.35,C[1],1),donut((-.05,-.25,.80),(.06,.03,1),1.32,C[0],2),donut((-.12,-.3,1.33),(-.04,.05,2),1.30,C[2],3)))
    fg(donut,(1.62,-1.15,.92),(1.28,0,-.30),1.05,C[0],4); fg(donut,(-1.72,-1.5,.24),(0,0,.5),1.0,C[2],5)
    for i,(p,q,s) in enumerate((((-1.75,-.2,3.05),(.9,.4,.3),.78),((1.65,-.2,3.25),(1.0,-.5,.2),.74),((.05,-.4,2.75),(.75,.2,0),.80),((-2.15,-.5,1.75),(1.1,.6,0),.56),((2.25,-.4,2.0),(.9,-.7,0),.56))): fly(donut,p,q,s,C[(i+i//3)%3],i+6)
def d_cookies():
    table(0,c1='#b98d62',c2='#e2bd8c'); fg(lambda:[cookie((.04*(-1)**i-.55,-.5+.03*(i%3),.02+.22*i),(.03*(i%2),.03,i*1.3),1.12,i+1) for i in range(6)]); milk((1.32,.1,0),1.12); fg(cookie,(.75,-1.75,.62),(1.18,.0,.25),.92,9); fg(cookie,(-1.95,-1.6,0),(0,0,1),.86,12)
    for i,(p,q,s) in enumerate((((-1.7,-.3,2.9),(.9,.4,.3),.72),((.25,-.4,2.95),(1.0,-.2,.2),.76),((2.0,-.4,3.1),(.8,-.6,0),.62))): fly(cookie,p,q,s,i+20)
    [fly(chunk,(x,-.8,z),(i,i*2,i),1.25) for i,(x,z) in enumerate(((-1.0,2.15),(.95,2.45),(-2.3,2.0),(2.35,2.1),(-.6,3.55),(1.2,3.6)))]
def d_pancakes():
    table(0,c1='#8a5a36',c2='#bb8656'); plate((0,-.4,0),1.95,'#ffffff',1,.16)
    def stack():
        for i in range(8): pancake((.05*sin(i*2.1),-.4+.04*cos(i*3),.10+.225*i),1.28-.012*i,i+1,.235)
        m=film(); top=.10+.225*8; obj('syr',grid('syr',120,30,lambda u,v:(lambda a,R:(R*v*cos(a),-.4+R*v*sin(a),top+.045*(1-v**6)**.5))(u*2*pi,.92*(1+.10*sin(3*u*2*pi+1)+.07*sin(7*u*2*pi)))),m)
        for a,L in((-1.9,1.15),(-1.35,.75),(-.95,1.35),(-2.5,.85),(-.45,.7),(-1.62,.45)): x,y=1.30*cos(a),-.4+1.30*sin(a); tube([(.75*cos(a),-.4+.75*sin(a),top+.02),(1.15*cos(a),-.4+1.15*sin(a),top+.03),(x*1.03,-.4+(y+.4)*1.03,top-.10),(x*1.03,-.4+(y+.4)*1.03,top-L*.6),(x*1.03,-.4+(y+.4)*1.03,top-L)],.075,m,'dr',taper=lambda t:.7+.9*t**2)
        box((.62,.50,.24),buttermat(),(.0,-.45,top+.17),(.03,.04,.35),.06,5)
    fg(stack); [fg(raspberry,(x,y,z),(.4,0,i),1.25) for i,(x,y,z) in enumerate(((-1.55,-1.55,.32),(-1.15,-1.85,.30),(1.5,-1.65,.32)))]; [fg(blueberry,(x,y,.24),(.5,.2,i),1.2) for i,(x,y) in enumerate(((-1.9,-1.15),(1.1,-1.95),(1.85,-1.3),(-.72,-2.05)))]
    [fly(blueberry if i%2 else raspberry,(x,-.9,z),(.5,i,i),1.45) for i,(x,z) in enumerate(((-1.75,2.85),(1.6,3.0),(-1.95,1.85),(2.0,1.95),(-1.0,3.45),(1.05,3.55),(2.3,2.9)))]
def d_kunafa():
    table(0,c1='#7a4a2a',c2='#ad7446')
    def tray():
        lathe([(0,.0),(2.05,.0),(2.16,.34),(2.21,.34),(2.10,-.0),(0,-.02)],mat('copper2','#c8693a',.22,metal=1),(0,-.8,.03),seg=96); lathe([(0,.0),(2.02,.0),(2.05,.27),(0,.27)],mat('chz','#fff3cf',.4,sub=.3,subc='#fff0c0'),(0,-.8,.05),seg=96); strands((0,-.8,.33),2.03,6200,3); g=random.Random(4)
        crumbs([(q*cos(a),-.8+q*sin(a),.42) for q,a in((g.uniform(1.45,1.82),g.uniform(0,6.28)) for _ in range(330))],5,.055); crumbs([(g.gauss(0,.2),-.8+g.gauss(0,.2),.43) for _ in range(70)],6,.06)
    fg(tray)
    def wedge(loc,rot,sc,seed):
        e=empty(loc,rot,sc); b=set(bpy.data.objects); A=.42
        me=lambda z0,z1,k:grid('wd',18,5,lambda u,v:(lambda a,q:(q*cos(a),q*sin(a),z0+(z1-z0)*(0 if v<.3 else 1)))(-A+2*A*u,1.75*(0 if v<.05 or v>.95 else 1)))
        obj('wc',me(0,.25,0),mat('chz','#fff3cf',.4,sub=.3,subc='#fff0c0')); g=random.Random(seed); M=[o for o in bpy.data.meshes if o.name.startswith('str')]
        for i in range(760): a=g.uniform(-A,A)*.94; q=1.70*math.sqrt(g.random())+.03; obj('st',M[i%len(M)],None,(q*cos(a),q*sin(a),.27+g.uniform(0,.05)),(0,0,g.uniform(0,3)),.55)
        for o in crumbs([(q*cos(a),q*sin(a),.36) for q,a in((g.uniform(1.15,1.6),g.uniform(-A,A)*.9) for _ in range(60))],seed,.055): pass
        for k in range(9): a=-A+2*A*(k+.5)/9; tube([(1.6*cos(a),1.6*sin(a),.05),(1.68*cos(a),1.68*sin(a),-.15-.1*(k%3)),(1.70*cos(a),1.70*sin(a),-.35-.22*(k%3))],.03,mat('chz','#fff3cf',.4,sub=.3,subc='#fff0c0'),'str8',taper=lambda t:1-.7*t)
        for o in set(bpy.data.objects)-b:
            if not o.parent: o.parent=e
    fly(wedge,(-.95,-1.0,2.35),(.55,-.25,.1),1.0,7); g=random.Random(8); [fly(lambda x=x,z=z,i=i:crumbs([(x,-1,z)],i,.13)) for i,(x,z) in enumerate(((-1.7,3.2),(1.55,3.1),(1.9,2.2),(-2.1,2.0),(1.2,1.75),(2.2,2.75),(-1.1,3.55)))]; fly(drop,(1.35,-1.0,2.6),.17,3); fly(drop,(.75,-1.0,3.2),.11,3)
def d_salad():
    table(0,c1='#b9905f',c2='#e2c08c'); bw=(0,-.5,0); lathe([(0,.0),(.75,.0),(1.25,.32),(1.62,.92),(1.70,1.18),(1.64,1.18),(1.55,.92),(1.18,.38),(.7,.09),(0,.09)],mat('bowlb','#ffffff',.18,spec=.55,coat=.6),bw,seg=96); r=random.Random(6)
    def mix():
        for i in range(19): a=i/19*2*pi+r.uniform(-.1,.1); leaf((.62*cos(a),-.5+.62*sin(a),.72+r.uniform(-.05,.12)),(.55+r.uniform(-.2,.25),r.uniform(-.2,.2),a-pi/2),r.uniform(.85,1.08),i)
        for i in range(12): a=r.uniform(0,6.28); q=.75*r.random(); leaf((q*cos(a),-.5+q*sin(a),1.0+r.uniform(0,.2)),(.35+r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6)),r.uniform(.6,.85),i+30)
        P=[(-.75,-1.15,1.42),(.15,-1.35,1.45),(.85,-1.0,1.42),(-.25,-.85,1.62),(.55,-.55,1.68),(-.95,-.45,1.55)]
        [cucumber(p,(.9+r.uniform(-.3,.3),r.uniform(-.4,.4),r.uniform(0,3)),1.0) for p in P[::2]]; [cherry(p,(0,0,0),1.1) for p in P[1::2]]; [olive((x,y,z),(1.2,.3,i),1.45,i%2==0) for i,(x,y,z) in enumerate(((-.45,-1.3,1.45),(.5,-1.2,1.50),(1.1,-.7,1.42),(.1,-.4,1.75)))]; [feta((x,y,z),(.4*i,.3,i),1.0) for i,(x,y,z) in enumerate(((-.1,-1.1,1.60),(-.62,-.7,1.66),(.8,-.35,1.66),(.35,-.9,1.66)))]
    fg(mix)
    for i,(fn,p,s) in enumerate(((cherry,(-1.45,-.9,3.0),1.35),(cucumber,(1.35,-.9,3.1),1.25),(feta,(-.55,-.9,3.35),1.15),(cherry,(1.95,-.9,2.25),1.15),(cucumber,(-2.0,-.9,2.15),1.05),(onion,(.45,-.9,2.75),1.15),(onion,(-1.25,-.9,2.35),.9))): fly(fn,p,(.9+.3*i,.4*i,i),s)
    [fly(leaf,p,(1.1,.3*i,i*1.4),.62,i+50) for i,p in enumerate(((-2.0,-.8,3.4),(1.95,-.8,3.45),(.05,-.8,3.75)))]; [fly(olive,(x,-1,z),(.8,.3,i),1.7,i%2==0) for i,(x,z) in enumerate(((.95,2.45),(-.55,2.6),(2.3,3.0)))]
def d_eggs():
    table(0,c1='#c39b74',c2='#e6cba6'); 
    def cook():
        pan((-.10,-.75,0),2.02,.55,.42,oil=False); obj('oil3',grid('oil3',72,8,lambda u,v:(-.10+1.72*v*cos(u*2*pi),-.75+1.72*v*sin(u*2*pi),.10)),film()); egg((-.72,-.95,.11),.3,1.02,2); egg((.62,-.50,.11),1.9,1.0,5); r=random.Random(3)
        [cherry((x,y,.30),(0,0,0),.95) for x,y in((.25,-1.75),(.62,-1.62),(-.30,.30))]; [parsley((x,y,.24),(.1,.1,i*2),.75) for i,(x,y) in enumerate(((-.05,-.55),(-1.3,-.15),(1.15,-1.15)))]; crumbs([(r.gauss(-.1,.75),-.75+r.gauss(0,.55),.25) for _ in range(90)],3,.018,'pep',('#2a2320','#4a3a30','#1a1614'))
    fg(cook); fg(cherry,(-2.05,-2.05,.27),(0,0,0),1.1); fg(cherry,(-1.62,-2.3,.27),(0,0,0),1.05)
    fly(egg,(0,-.6,2.75),.6,.92,8); [fly(fn,p,(.8,.3*i,i),s) for i,(fn,p,s) in enumerate(((cherry,(-1.75,-.8,2.75),1.2),(cherry,(1.85,-.8,2.9),1.1),(parsley,(-1.1,-.8,3.35),1.0),(parsley,(1.15,-.8,3.45),1.05),(cherry,(2.15,-.8,1.85),1.0),(parsley,(-2.15,-.8,1.75),.95)))]; [fly(drop,(x,-.8,z),q,3) for x,z,q in((-.75,3.55,.10),(.75,3.2,.08))]
def d_falafel():
    table(0,c1='#8f5a34',c2='#c08a58'); plate((.95,-.35,0),1.55,'#f7f1e4',1,.14)
    def hum():
        lathe([(0,0),(.62,0),(1.05,.34),(1.22,.62),(1.17,.62),(1.0,.36),(.58,.06),(0,.06)],mat('bowlt','#2f8f8a',.2,spec=.55,coat=.6),(-1.15,-1.05,0),seg=96); s=random.Random(2)
        obj('hm',grid('hm',120,60,lambda u,v:(-1.15+1.12*v*cos(u*2*pi),-1.05+1.12*v*sin(u*2*pi),.60+.055*cos(v*15-u*2*pi)*(1-v)**.3-.12*math.exp(-(v/.28)**2)+.05*v)),mat('hum','#edd9a4',.55,sub=.2,subc='#f3e2b4',bump=.15,bscale=18),smooth=True); obj('ho',grid('ho',60,10,lambda u,v:(-1.15+.40*v*cos(u*2*pi),-1.05+.40*v*sin(u*2*pi),.585)),film()); crumbs([(-1.15+s.gauss(0,.42),-1.05+s.gauss(0,.42),.68) for _ in range(120)],3,.016,'pap',('#c23a16','#e05a1c')); parsley((-1.35,-.72,.72),(.1,0,.6),.8)
    fg(hum); P=[(.35,-.95),(1.05,-1.15),(1.75,-.85),(.55,-.15),(1.30,-.25),(1.95,.0),(.95,.5)]
    fg(lambda:([falafel((x,y,.40),(i,i*2,0),1.12,i+1) for i,(x,y) in enumerate(P)]+[falafel((.80,-.70,.92),(1,2,0),1.10,11),falafel((1.45,-.55,.92),(2,1,0),1.10,12),falafel((1.10,-.50,1.42),(0,0,.15),1.12,13,True),parsley((.25,-1.45,.24),(0,0,2),.9),parsley((1.95,-1.2,.26),(0,0,-1),.9)]))
    r=random.Random(4); fg(lambda:sesame([(r.uniform(-.3,2.3),r.uniform(-2.5,-1.9),.03) for _ in range(60)]))
    [fly(falafel,p,(i,i*2,0),s,i+30,i==1) for i,(p,s) in enumerate((((-1.3,-.7,2.55),1.1),((.35,-.7,3.0),1.15),((1.75,-.7,2.75),1.05),((-2.1,-.7,3.25),.95)))]; [fly(parsley,p,(.9,.4*i,i*1.7),1.05) for i,p in enumerate(((-.55,-.8,3.45),(1.15,-.8,3.6),(-2.2,-.8,1.95),(2.3,-.8,1.95)))]

# ---------- the six plants: everything that grows, moves ----------
def kernel(loc,rot=(0,0,0),sc=1): return obj('kn',sphere('kn',18,14,lambda c:(c.x*.115*(1+.25*c.z),c.y*.075,c.z*.13)),mat('kern','#ffc61c',.22,sub=.2,subc='#ffd84a',coat=.5,noise=('#ffe27a',5,.55,.9)),loc,rot,sc)
def p_corn():
    act('sway',corn,(0,-.6,.25),(pi/2,0,0),1.72,True,3); act('sway',corn,(-1.45,.3,.2),(pi/2,-.12,.6),1.5,True,8); act('sway',corn,(1.45,.4,.2),(pi/2,.12,-.5),1.55,True,5); act('sway',corn,(-2.6,1.2,.2),(pi/2,-.2,.2),1.4,True,12); act('sway',corn,(2.6,1.3,.2),(pi/2,.2,.3),1.4,True,14); r=random.Random(4)
    fg(lambda:[kernel((r.gauss(0,1.15),r.uniform(-2.7,-1.5),.09+.13*abs(r.gauss(0,.8))),(r.uniform(0,3),r.uniform(0,3),0),1.25) for _ in range(150)]); [fly(kernel,(x,-1.2,z),(i,i*.7,i),2.0) for i,(x,z) in enumerate(((-.62,2.9),(.65,3.2),(-.25,3.75),(.80,2.0),(-.85,1.7),(1.5,3.6),(-1.6,3.5),(2.0,2.4),(-2.05,2.2)))]; fly(drop,(.15,-1.2,4.1),.17,3)
def flower4(loc,rot=(0,0,0),sc=1):
    e=empty(loc,rot,sc); m=vmat('cpet',.4,sub=.3,subc='#ffe23a',spec=.3)
    for k in range(4): me=grid('cp',12,14,lambda u,v:((u*2-1)*.17*sin(pi*min(1,v*.62+.12))**.8,.05+.30*v,.07*v*v+.04*(u*2-1)**2),lambda u,v:mixc('#e0b400','#ffe434',v*1.4)); obj('cp',me,m,(0,0,0),(0,0,k*pi/2+.1),parent=e)
    obj('cc',sphere('cc',10,8,lambda c:(c.x*.045,c.y*.045,c.z*.09+.04)),mat('ccm','#b8c832',.5),parent=e); return e
def p_canola(base):
    r=random.Random(6); lower(.4); box((40,24,.2),mat('grass','#93bf48',.9,noise=('#6f9f30',3,.3,.7),bump=.8,bscale=6),(0,4,-.12),bev=0); props_tufts(260)
    for i,(x,y,z,s) in enumerate(((0,-.9,2.35,1.95),(-1.15,-.3,2.95,1.7),(1.15,-.2,3.05,1.7),(-.55,-1.7,1.15,1.5),(.75,-1.8,1.05,1.5),(-2.05,-.9,1.9,1.6),(2.05,-.9,1.95,1.6))): act('sway',canola,(x,y,z),(0,.05*sin(i*2),i),s,i+3)
    [canola(((k-3)*.9,2.0+.6*(k%2),2.9+r.uniform(-.4,.5)),(0,0,k),1.35,k+20) for k in range(7)]; [fly(flower4,(x,-1.9,z),(1.1,.4*i,i),1.05) for i,(x,z) in enumerate(((-.45,3.55),(.55,3.75),(-.80,1.95),(.95,2.2),(-1.7,3.6),(1.8,3.55),(2.2,2.7),(-2.2,2.9)))]
def soyleaf(loc,rot,sc=1): return obj('sl',grid('sl',18,22,lambda u,v:((u*2-1)*.42*sin(pi*min(1,v*.9+.08))**.7,1.05*v,.14*sin(v*pi)-.3*v*v+.10*abs(u*2-1)),lambda u,v:mixc('#c8e68a','#4f9630',min(1,abs(u*2-1)*7*(1-.4*v)+.3+.2*abs(sin(v*16))))),vmat('soyl',.45,sub=.25,subc='#a6d860',spec=.35),loc,rot,sc)
def p_soy():
    g=mat('stem','#8cbf4a',.4,sub=.3,subc='#a8d860',spec=.4)
    def plant(x,y,h,s,seed):
        r=random.Random(seed); tube([(x,y,0),(x+.08,y,h*.4),(x-.05,y,h*.75),(x,y,h)],.07*s,g,'ss',taper=lambda t:1.2-.6*t)
        for k in range(3): z=h*(.50+.25*k); q=s*(1.05-.12*k); [soyleaf((x,y+o,z),t,q) for o,t in((.02,(.25,-.95,1.35)),(.02,(.25,.95,-1.35)),(.06,(1.25,0,.15)))]
        for k in range(8): z=h*(.24+.085*k); d=-1 if k%2 else 1; soypod((x+d*.30*s,y-.26,z-.22),(Matrix.Rotation(-.50*d,3,'Y')@Matrix.Rotation(pi/2,3,'X')@Matrix.Rotation(pi/2,3,'Y')).to_euler(),1.45*s,3)
    act('sway',plant,0,-.5,3.6,1.15,1); act('sway',plant,-1.65,.7,3.3,1.0,2); act('sway',plant,1.65,.8,3.4,1.0,3); r=random.Random(8)
    fg(lambda:([soybean((r.gauss(0,1.2),r.uniform(-2.7,-1.5),.10+.16*abs(r.gauss(0,.8))),(r.uniform(0,3),r.uniform(0,3),0),2.1) for _ in range(120)]+[soypod((x,-2.1,.25),(0,.15,a),2.3,3) for x,a in((-.95,.5),(1.05,2.4))])); [fly(soybean,(x,-1.3,z),(i,0,i),3.2) for i,(x,z) in enumerate(((-.62,3.7),(.62,3.3),(-.70,2.0),(.85,2.4),(-1.7,3.6),(1.75,3.8),(2.1,2.4),(-2.1,2.4)))]; fly(drop,(.05,-1.3,4.15),.17,3,False)
def p_palm():
    r=random.Random(5)
    def bunch(c,R,n,s,seed):
        q=random.Random(seed)
        for i in range(n): z=1-2*(i+.5)/n; a=i*GA; k=math.sqrt(1-z*z); d=V((k*cos(a),k*sin(a),z)); e=d.to_track_quat('Z','Y').to_euler(); palmfruit((c[0]+R[0]*d.x,c[1]+R[1]*d.y,c[2]+R[2]*d.z),e,s*q.uniform(.92,1.08))
    act('sway',bunch,(0,-.3,2.15),(.92,.72,1.05),64,1.45,1); act('sway',bunch,(-1.85,.8,1.75),(.80,.62,.92),50,1.3,2); act('sway',bunch,(1.85,.9,1.8),(.80,.62,.92),50,1.3,3)
    fg(lambda:[palmfruit((r.gauss(0,1.25),r.uniform(-2.6,-1.5),.30+.26*(i%3==0)),(1.35+r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,6)),1.5) for i in range(20)]+[palmfruit((.55,-3.0,.42),(0,0,.3),1.9,True)]); [fly(palmfruit,(x,-1.4,z),(1+.4*i,.5*i,i),1.35,i%4==2) for i,(x,z) in enumerate(((-.72,3.55),(.70,3.75),(.88,1.35),(-.95,1.15),(-1.8,3.4),(1.9,3.5),(2.2,2.4)))]; fly(drop,(0,-1.4,4.15),.19,3)
def p_olive():
    r=random.Random(8); act('sway',branch,[(-3.4,.3,3.0),(-1.9,0,3.55),(-.3,-.3,3.45),(1.0,-.4,2.85),(1.5,-.4,2.35)],30,1.05,5,13,1.8); act('sway',branch,[(3.3,.6,2.2),(2.2,.3,2.6),(1.2,.1,2.35),(.5,0,1.85)],20,.9,9,8,1.6)
    fg(lambda:[olive((r.gauss(0,1.2),r.uniform(-2.6,-1.1),.20+.26*(i%3>1)),(1.45,r.uniform(-.4,.4),r.uniform(0,6)),r.uniform(1.9,2.2),i%4==0) for i in range(48)]); [fly(olive,(x,-1.4,z),(.7,.4*i,i),2.1,i%3==1) for i,(x,z) in enumerate(((-.62,1.75),(.60,1.55),(-.15,2.35),(.85,2.45),(-1.6,2.1),(1.8,1.7),(-2.1,1.3)))]; fly(drop,(.28,-1.4,2.0),.20,3)
def p_sun(stem):
    lower(1.0); stem([(-1.35,.6,1.55,1.30),(1.45,.9,2.35,1.35),(-.15,-.9,.55,1.30),(-2.0,1.6,3.3,1.05),(.25,2.4,3.65,1.05),(2.2,-.4,.55,.95),(-2.3,-.5,.1,.9)],4,(0,1,2,4)); pt=vmat('petal2',.45,sub=.25,subc='#ffb000',spec=.3)
    def petal(loc,rot,s): obj('pt',grid('pt',10,18,lambda u,v:((u*2-1)*.13*sin(pi*min(1,.10+v*.88))**.8,.62*v,.10*sin(v*2.4)+.3*(u*2-1)**2*.13),lambda u,v:mixc('#f08a06','#ffd23a',v*1.5)),pt,loc,rot,s)
    [fly(petal,(x,-2.0,z),(1+.5*i,.6*i,i),1.05) for i,(x,z) in enumerate(((-.62,2.9),(.70,1.6),(.1,3.0),(-.8,1.75),(1.7,3.4),(-1.9,2.8),(2.1,1.7)))]; fly(drop,(.45,-2,3.5),.16,3)

# ---------- small things for bursts: one picture each ----------
BITS={'popcorn':lambda:place(pop(1),(0,0,0),(.4,.2,0),1),'kernel':lambda:kernel((0,0,0),(1.1,.4,0),4),'canola':lambda:flower4((0,0,0),(1.0,0,.3),1.6),'petal':lambda:obj('pt',grid('pt',10,18,lambda u,v:((u*2-1)*.18*sin(pi*min(1,.10+v*.88))**.8,.95*v-.47,.10*sin(v*2.4)),lambda u,v:mixc('#f08a06','#ffd23a',v*1.5)),vmat('petal3',.45,sub=.25,subc='#ffb000'),(0,0,0),(1.2,.3,.5)),
 'bean':lambda:soybean((0,0,0),(.4,0,.3),8),'olive':lambda:olive((0,0,0),(1.2,.2,.8),3.3),'palm':lambda:palmfruit((0,0,0),(1.2,.3,.8),1.75),'almond':lambda:almond((0,0,0),(1.2,.3,.6),3),'rice':lambda:[obj('gr',sphere('g',12,10,lambda c:(c.x*.08,c.y*.08,c.z*.32)),mat('ricew','#fff6e0',.4,sub=.3),(x,0,z),(0,a,0)) for x,z,a in((-.2,.1,.4),(.2,-.1,-.7),(0,.28,1.3))],
 'fry':lambda:fry((0,0,0),(.3,.8,.2),.72,1),'pist':lambda:crumbs([(0,0,0)],2,.42),'choc':lambda:chunk((0,0,0),(.5,.4,.7),4),'berry':lambda:blueberry((0,0,0),(.9,.3,0),2.6),'rasp':lambda:raspberry((0,0,0),(.5,.2,0),2.3),'cherry':lambda:cherry((0,0,0),(0,0,0),1.8),'parsley':lambda:parsley((0,-.1,0),(1.1,.2,.4),1.7),'crumb':lambda:crumbs([(0,0,0),(.32,0,.2),(-.28,0,-.2)],4,.20,'brc',('#c98338','#e2b06a')),'curl':lambda:curl((0,0,0),(0,0,.5),1.15),'samosa':lambda:samosa((0,0,0),(.8,.1,.5),.75),'flour':lambda:cloud((0,0,-.2),.42,3,9)}
for k,c in enumerate(('#ffffff','#ffd23c','#6cc7f5','#7bd66f','#f58bb4')): BITS[f'spr{k}']=lambda c=c:obj('spk',sphere('spk',14,10,lambda q:(q.x*.13,q.y*.13,q.z*.46)),mat('spk'+c,c,.35,spec=.5),(0,0,0),(.3,.7,0))
