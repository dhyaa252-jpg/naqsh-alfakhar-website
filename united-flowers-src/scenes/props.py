# Food, tableware and places for the catalogue pictures, modelled from code. Same units as lib.py: 1 unit = 10 cm.
import lib; from lib import *
sin,cos,pi=math.sin,math.cos,math.pi
actors=[]                                      # (kind, objects) that move on the website; see layers.py
def grab(fn,*a,**k):
    """run a builder and return every object it made"""
    b=set(bpy.data.objects); fn(*a,**k); return [o for o in bpy.data.objects if o not in b]
def act(kind,fn,*a,**k):
    if fn is drop: k["gold"]=True          # moving drops are cut out on their own, so they are solid gold rather than clear
    o=grab(fn,*a,**k); actors.append((kind,o)); return o
def proto(name,fn,*a,**k):
    """build once off stage, then place() as many copies as needed"""
    c=bpy.data.collections.get(name)
    if c: return c
    c=bpy.data.collections.new(name)
    for o in grab(fn,*a,**k):
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    return c
def place(c,loc,rot=(0,0,0),sc=1): e=empty(loc,rot,sc); e.instance_type='COLLECTION'; e.instance_collection=c; return e
def vmat(name,rough=.5,**k):
    m=mat(name,'#ffffff',rough,**k)
    if not m.get('a'): attr(m); m['a']=1
    return m
def box(size,m,loc=(0,0,0),rot=(0,0,0),bev=.03,seg=4,name='box'):
    b=bmesh.new(); bmesh.ops.create_cube(b,size=1)
    for v in b.verts: v.co=V((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
    me=bpy.data.meshes.new(name); b.to_mesh(me); b.free(); o=obj(name,me,m,loc,rot)
    if bev: x=o.modifiers.new('b','BEVEL'); x.width=bev; x.segments=seg; o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def lathe(prof,m,loc=(0,0,0),rot=(0,0,0),seg=72,name='lathe',parent=None,sc=1):
    n=len(prof)-1; return obj(name,grid(name,seg,n,lambda u,v:(lambda p:(p[0]*cos(u*2*pi),p[0]*sin(u*2*pi),p[1]))(prof[round(v*n)])),m,loc,rot,sc,parent=parent)
def stretch(m,s=(1,14,1),scale=1.4,c1='#a86f3c',c2='#d9a566',rough=.55):
    """long grain, for wood"""
    t=m.node_tree; b=t.nodes['Principled BSDF']; o=t.nodes.new('ShaderNodeTexCoord'); p=t.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value=s; x=t.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=8; x.inputs['Distortion'].default_value=.6; r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=lin(c1); r.color_ramp.elements[1].color=lin(c2)
    q=t.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value=.18; q.inputs['Distance'].default_value=.02
    t.links.new(o.outputs['Object'],p.inputs['Vector']); t.links.new(p.outputs[0],x.inputs['Vector']); t.links.new(x.outputs['Fac'],r.inputs['Fac']); t.links.new(r.outputs['Color'],b.inputs['Base Color']); t.links.new(x.outputs['Fac'],q.inputs['Height']); t.links.new(q.outputs['Normal'],b.inputs['Normal']); b.inputs['Roughness'].default_value=rough; return m
def wood(c1='#a86f3c',c2='#d9a566'):
    k='wood'+c1; new=k not in lib._m; m=mat(k,c1)
    if new or not m.get('w'): stretch(m,c1=c1,c2=c2); m['w']=1
    return m
def lower(d):
    o=bpy.data.objects.get('sweep')
    if o: o.location.z=-d
def table(z=0,front=-3.6,back=5,c1='#a86f3c',c2='#d9a566',w=26,n=9):
    """planks running left to right"""
    lower(.34-z)
    d=(back-front)/n
    box((w,.10,1.4),wood(c1,c2),(0,front+.06,z-.72),bev=.02)       # the front edge, deep enough to reach the bottom of the picture
    for i in range(n): box((w,d-.03,.3),wood(c1,c2),((i%3-1)*.8,front+d*(i+.5),z-.15),bev=.03)

# ---------- food ----------
def frymesh(k):
    r=random.Random(k*7+1); L=r.uniform(1.0,1.75); w=r.uniform(.082,.105); bx,by=r.uniform(-.12,.12),r.uniform(-.1,.1); tw=r.uniform(-.3,.3); sq=lambda c:math.copysign(abs(c)**.42,c)
    def f(u,v):
        a=u*2*pi+tw*v; e=min(1,min(v,1-v)/.035)**.5; s=sin(v*pi); return (w*e*sq(cos(a))+bx*s,w*e*sq(sin(a))+by*s,(v-.5)*L)
    return grid(f'fry{k}',24,26,f,lambda u,v:mixc('#f6cb58','#c97a1c',max(0,1-min(v,1-v)/.13)*.75+.22*(.5+.5*cos(u*8*pi))*(.4+.6*sin(v*23+k))))
def fry(loc,rot,sc=1,k=0): return obj('fry',bpy.data.meshes.get(f'fry{k%7}') or frymesh(k%7),vmat('fry',.5,sub=.15,subc='#ffc04a',spec=.35,bump=.25,bscale=16),loc,rot,sc)
def fries(P,seed=1,sc=1):
    r=random.Random(seed); return [fry(p,(r.uniform(0,3),r.uniform(0,3),r.uniform(0,3)),sc*r.uniform(.85,1.15),i) for i,p in enumerate(P)]
def croissant(loc,rot=(0,0,0),sc=1,seed=1):
    g_=random.Random(seed); J=[g_.uniform(-.10,.10) for _ in range(12)]
    def g(u,v):
        t=v*2-1; ph=u*2*pi; a=t*1.62; q=(1-abs(t))*4.6+.42*sin(ph+1.1)*(1 if t>0 else -1)*.6; k=int(max(0,q)); w=q-math.floor(q); R=(.10+.40*sin(pi/2*min(1,(1-abs(t))*1.12))**1.25)*(.86+.24*w**.7+J[k%12]*.35); return t,ph,a,w,R
    def f(u,v):
        t,ph,a,w,R=g(u,v); n=(sin(a),-cos(a)); B=.98-.16*abs(t); rr=B+R*cos(ph)*.92; z=R*.86*sin(ph); return (n[0]*rr*1.12,n[1]*rr+.6,max(z,-.20)+.20)
    def c(u,v):
        t,ph,a,w,R=g(u,v); top=max(0,sin(ph)); ln=.5+.5*sin(ph*34+w*9); k=.22+.72*w**1.1*(.35+.65*top)+.20*ln*w; return mixc('#f5d08a','#dd9a42',w/.14) if w<.14 else mixc('#e39a3c','#7a3606',k)
    return obj('croissant',grid('croissant',80,220,f,c),vmat('crust',.34,sub=.06,subc='#d98a34',spec=.45,coat=.4,bump=.35,bscale=13),loc,rot,sc)
def loaf(loc,rot=(0,0,0),L=1.5,r=.52,cuts=4,sc=1,seed=1,flour=.5):
    g=random.Random(seed); h=[g.uniform(0,6) for _ in range(6)]
    def cut(u,v): 
        ph=u*2*pi; x=(v*2-1)*cuts*.62+.42*(ph-pi/2); d=abs(x-round(x)); return max(0,1-d/.17)*max(0,sin(ph))**.7*(1 if abs(v-.5)<.42 else 0)
    def f(u,v):
        t=v*2-1; ph=u*2*pi; k=(1-abs(t)**2.5)**.55*(1+.03*sin(5*t+h[0])); q=cut(u,v); R=r*k*(1+.02*sin(3*ph+h[1])-.10*q+.05*min(1,q*3)*(1-q)); return (t*L,R*cos(ph),max(-.30*r,R*.86*sin(ph))+.30*r)
    def c(u,v):
        q=cut(u,v); ph=u*2*pi; n=.5+.5*sin(37*u*2+h[2])*sin(29*v*4+h[3]); a=mixc('#c98338','#7f3f0f',.25+.55*max(0,sin(ph))*(.6+.4*n)); b=mixc('#f3d8a4','#dba864',1-q); k=min(1,q*1.6); w=flour*(.35+.65*n)*max(0,sin(ph))**2*(1-k)*.62; F=lin('#fff6e6'); return [a[i]*(1-k)*(1-w)+b[i]*k+F[i]*w*(1-k) for i in range(4)]
    return obj('loaf',grid('loaf',72,120,f,c),vmat('bread',.72,spec=.25,sub=.05,subc='#d9924a',bump=.5,bscale=9),loc,rot,sc)
def heap(loc,r=1,h=.5,m=None,seed=1,rough=.09,color='#ece4d6'):
    g=random.Random(seed); from mathutils import noise as N; s=g.uniform(0,50)
    def f(u,v):
        a=u*2*pi; R=r*v*(1+.12*sin(2*a+s)+.07*sin(5*a+s)); z=h*(1-v)**.9*(1-.12*v)+rough*N.noise((R*cos(a)*2.2+s,R*sin(a)*2.2,0))*(1-v**3)+.03*N.noise((R*cos(a)*9,R*sin(a)*9,s)); return (R*cos(a),R*sin(a),z if v<.97 else -.03)
    return obj('heap',grid('heap',110,50,f),m or mat('flour'+color,color,.95,spec=.05,bump=.45,bscale=22),loc)
def rosette(loc,r=1.0,h=1.5,turns=3.2,m=None,sc=1,star=7,rot=(0,0,0)):
    """a piped swirl"""
    n=int(turns*46)
    def f(u,v):
        t=v; a=t*turns*2*pi; k=(1-t)**.78; R=r*.62*k; q=r*.40*(k*.92+.05)*min(1,(1-t)/.05+.02)*min(1,t/.035)**.5; ph=u*2*pi+t*3; e=q*(1+.24*cos(star*ph)); c=(R*cos(a),R*sin(a)); return (c[0]+e*cos(ph)*cos(a),c[1]+e*cos(ph)*sin(a),r*.30+h*t**.94+e*sin(ph)*.92-r*.02)
    return obj('rosette',grid('rosette',star*14,n,f),m or buttermat(),loc,rot,sc)
def buttermat(): return mat('butter','#fbdc6e',.34,sub=.45,subc='#ffe28a',spec=.45,coat=.12,bump=.05,bscale=7)
def curl(loc,rot=(0,0,0),sc=1,turns=2.1,w=.75,seed=1):
    """a curl shaved from a cold block"""
    r=random.Random(seed); T=.035
    def f(u,v):
        s=v*2; o=1 if s<=1 else -1; t=s if s<=1 else 2-s; a=t*turns*2*pi; R=.12+.115*t*turns; R+=o*T*.5+.010*cos(u*pi*15)*o; ww=w*(.78+.22*sin(t*3)); return (R*cos(a),(u*2-1)*ww*.5+.10*t,R*sin(a))
    return obj('curl',grid('curl',36,220,f),mat('butter2','#fbdf78',.42,spec=.35,coat=.1),loc,rot,sc)
def crumbs(P,seed=1,s=.035,name='pist',cols=('#8fae3c','#b9c95e','#6f8a2c')):
    r=random.Random(seed); M=[]
    for k,c in enumerate(cols):
        me=bpy.data.meshes.get(name+str(k))
        if not me:
            b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=1,radius=1); g=random.Random(k)
            for v in b.verts: v.co*=g.uniform(.65,1.2)
            me=bpy.data.meshes.new(name+str(k)); b.to_mesh(me); b.free(); me.materials.append(mat(name+c,c,.7,sub=.1,spec=.2))
        M.append(me)
    return [obj('cr',M[r.randrange(len(M))],None,p,(r.uniform(0,6),r.uniform(0,6),0),s*r.uniform(.5,1.35),smooth=False) for p in P]
def baklava(loc,rot=0,sc=1,seed=1):
    r=random.Random(seed); e=empty(loc,(0,0,rot),sc); d=[(.62,0),(0,.40),(-.62,0),(0,-.40)]; a=mat('filo','#eec06a',.4,spec=.5,coat=.4,sub=.12,subc='#ffbe55'); t=mat('filotop','#c9781f',.25,spec=.55,coat=.85,noise=('#e6a13c',5,.3,.7)); g=mat('pistfill','#8c9d3c',.8,noise=('#b8b45a',14,.35,.65),bump=.7,bscale=22)
    z=0
    for k in range(11):
        h=.10 if k==5 else .034; m=g if k==5 else(t if k==10 else a); q=1-(0 if k!=5 else .03)+r.uniform(-.012,.012); vs=[(x*q,y*q,s*h) for s in(0,1) for x,y in d]; me=bpy.data.meshes.new('filo'); me.from_pydata(vs,[],[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]); o=obj('filo',me,m,(r.uniform(-.008,.008),r.uniform(-.008,.008),z),parent=e); x=o.modifiers.new('b','BEVEL'); x.width=.014; x.segments=3; z+=h+.003
    for o in crumbs([(r.gauss(0,.13),r.gauss(0,.085),z+.01) for _ in range(34)],seed): o.parent=e
    return e
def samosa(loc,rot=(0,0,0),sc=1,seed=1):
    P=[V((cos(a),sin(a),0)) for a in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]
    def f(c):
        a=math.atan2(c.y,c.x); q=(a-pi/2)%(2*pi/3); R=.5/max(.5,cos(q-pi/3)); R=.62*R+.12*(1-R); s=math.sqrt(max(0,1-c.z*c.z)); return (cos(a)*R*s**.62*1.15,sin(a)*R*s**.62*1.15,c.z*.27*(1-.45*s**3))
    return obj('samosa',sphere('samosa',72,40,f),mat('samosa','#dd9836',.45,noise=('#a95c14',3.2,.35,.72),spec=.4,coat=.2,sub=.08,subc='#e59a3a',bump=.6,bscale=13),loc,rot,sc)
def tomato(loc,rot=(0,0,0),sc=1):
    e=empty(loc,rot,sc); f=lambda c:(lambda a,s:(c.x*.5*(1+.045*cos(5*a)*s),c.y*.5*(1+.045*cos(5*a)*s),c.z*.40-.10*math.exp(-(s/.22)**2)*(1 if c.z>0 else 0)))(math.atan2(c.y,c.x),math.sqrt(c.x**2+c.y**2)); obj('tom',sphere('tom',64,40,f),mat('tomato','#d3230f',.16,sub=.18,subc='#ff3a16',coat=.7,noise=('#e2401a',1.6,.3,.8)),(0,0,.40),parent=e); g=mat('sepal','#5d7d2a',.6)
    for i in range(6): obj('cx',leafmesh(.30,.035,.25,name='cxl'),g,(0,0,.735),(.25,0,i*1.047),parent=e)
    return e
def lemon(loc,rot=(0,0,0),sc=1): return obj('lemon',sphere('lemon',48,32,lambda c:(c.x*.33*(1-.0*c.z),c.y*.33,c.z*(.40+.07*abs(c.z)**8))),mat('lemon','#f7ca12',.35,sub=.15,subc='#ffd83a',spec=.5,bump=.5,bscale=34),loc,rot,sc)
def ricemound(loc,r=1.5,h=.75,n=2600,seed=1,saffron=.22):
    """rice, each grain its own"""
    g=random.Random(seed); obj('rb',grid('rb',48,16,lambda u,v:(r*.97*v*cos(u*2*pi),r*.97*v*sin(u*2*pi),h*.95*(1-v*v)**.8)),mat('ricebase','#f3e6c8',.8),loc); M=[]
    for k,c in enumerate(('#fffaf0','#fdf0d0','#f6b424','#ea8a1c')):
        me=bpy.data.meshes.new(f'grain{k}'); q=sphere('g',10,8,lambda c:(c.x*.028,c.y*.028,c.z*.105)); q.materials.append(mat('rice'+c,c,.4,sub=.3,subc=c,spec=.4)); M.append(q)
    for i in range(n):
        v=math.sqrt(g.random()); a=g.uniform(0,2*pi); z=h*(1-v*v)**.8; obj('gr',M[(2 if g.random()<.6 else 3) if g.random()<saffron else g.randrange(2)],None,(loc[0]+r*v*cos(a),loc[1]+r*v*sin(a),loc[2]+z+g.uniform(-.02,.045)),(pi/2+g.gauss(0,.45),0,g.uniform(0,6.3)),g.uniform(.85,1.15))
def almond(loc,rot,sc=1): return obj('alm',bpy.data.meshes.get('alm') or sphere('alm',20,14,lambda c:(c.x*.085*(1-.35*c.z),c.y*.045,c.z*.15)),mat('almond','#c98a4a',.5,noise=('#e8c08a',6,.3,.7)),loc,rot,sc)
def raisin(loc,rot,sc=1): return obj('rai',bpy.data.meshes.get('rai') or sphere('rai',14,10,lambda c:(c.x*.075*(1+.12*sin(9*c.z)),c.y*.07*(1+.12*cos(11*c.x)),c.z*.105)),mat('raisin','#4a1d10',.35,spec=.5,coat=.3),loc,rot,sc)

# ---------- tableware and places ----------
def plate(loc,r=1.6,c='#ffffff',sc=1,lip=.16): return lathe([(0,.05)]+[(r*.62*i/8,.05) for i in range(1,9)]+[(r*(.62+.38*(i/8)),.05+lip*(i/8)**1.6) for i in range(1,9)]+[(r*1.005,.05+lip+.02),(r*1.0,.05+lip-.02)]+[(r*(.62+.38*(1-i/8)),.0+lip*(1-i/8)**1.6) for i in range(1,9)]+[(0,0)],mat('plate'+c,c,.12,spec=.6,coat=.6),loc,sc=sc)
def pan(loc,r=1.7,h=.62,turn=.5,oil=True):
    m=mat('iron','#1d1d1f',.42,spec=.5,metal=.55,bump=.12,bscale=30); e=empty(loc,(0,0,turn))
    lathe([(0,.0)]+[(r*.80*i/6,0) for i in range(1,7)]+[(r*(.80+.20*i/6),h*(i/6)**1.25) for i in range(1,7)]+[(r*1.02,h+.03),(r*.985,h+.03)]+[(r*(.80+.185*(1-i/6)),.07+(h-.05)*(1-i/6)**1.25) for i in range(1,7)]+[(0,.07)],m,parent=e,seg=96)
    q=box((2.3,.30,.12),m,(r+1.05,0,h+.12),(0,-.13,0),.05); q.parent=e
    if oil:
        k=r*.945; obj('po',grid('po',72,20,lambda u,v:(k*v*cos(u*2*pi),k*v*sin(u*2*pi),h*.66+.006*sin(26*v+3*sin(u*12)))),film(),parent=e)
    return e
def bubbles(loc,r,n=90,seed=1,z=0):
    g=random.Random(seed); m=mat('bub','#ffd66a',.05,coat=1,spec=.7,sub=.2,subc='#ffd46a')
    me=sphere('bub',16,10,lambda c:(c.x,c.y,c.z*.62)); return [obj('bu',me,m,(loc[0]+q*cos(a),loc[1]+q*sin(a),loc[2]+z),sc=g.uniform(.022,.075)) for q,a in ((r*math.sqrt(g.random()),g.uniform(0,6.28)) for _ in range(n))]
def cloud(loc,sc=1,seed=1,n=16,flat=.55,w=1.7):
    g=random.Random(seed); b=bmesh.new()
    for i in range(n):
        x=g.gauss(0,w*.42); q=max(.28,.78-abs(x)*.24)*g.uniform(.75,1.1); c=bmesh.ops.create_icosphere(b,subdivisions=3,radius=q); d=V((x,g.uniform(-.3,.3),q*.55+g.uniform(0,.35)*(1-min(1,abs(x)/w))))
        for v in c['verts']: v.co+=d
    me=bpy.data.meshes.new('cloud'); b.to_mesh(me); b.free(); o=obj('cloud',me,mat('cloud','#ffffff',1,spec=0,sub=.35,subc='#ffffff'),loc,sc=(sc,sc,sc*.92)); x=o.modifiers.new('r','REMESH'); x.mode='VOXEL'; x.voxel_size=.055; x.use_smooth_shade=True; s=o.modifiers.new('s','SMOOTH'); s.iterations=7; s.factor=.8
    t=bpy.data.textures.new('cl','CLOUDS'); t.noise_scale=.34; t.noise_depth=3; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=.17; d.mid_level=.5; o.visible_shadow=False; o.visible_diffuse=False; return o
def ribbon(pts,r=.14,m=None,taper=None): return tube(pts,r,m or golden(),'ribbon',10,taper or (lambda t:.25+.9*sin(pi*min(1,max(0,t)))**.6))
def copperpot(loc,r=1.05,h=1.1,ghee=True,turn=0):
    m=mat('copper','#c8693a',.20,metal=1,bump=.10,bscale=6); e=empty(loc,(0,0,turn)); p=lambda t:r*(.86+.20*sin(t*pi*.92)); P=[(0,0)]+[(p(0)*i/4,0) for i in(2,3,4)]+[(p(i/14),h*i/14) for i in range(1,15)]+[(p(1)+.12,h+.05),(p(1)+.12,h+.09),(p(1)-.03,h+.06)]+[(p(1-i/14)-.045,h*(1-i/14)+.04) for i in range(1,14)]+[(0,.05)]; lathe(P,m,parent=e,seg=96)
    for s in(-1,1): t=tube([(s*(p(.8)),0-.24,h*.78),(s*(p(.8)+.42),-.20,h*.86),(s*(p(.8)+.42),.20,h*.86),(s*(p(.8)),.24,h*.78)],.055,mat('brass','#d9a441',.25,metal=1),'handle'); t.parent=e
    if ghee: k=p(.86)-.05; obj('gh',grid('gh',64,12,lambda u,v:(k*v*cos(u*2*pi),k*v*sin(u*2*pi),h*.86)),mat('ghee','#f6bc2e',.10,sub=.4,subc='#ffd25a',coat=.8),parent=e)
    return e
def spoon(loc,rot=(0,0,0),sc=1,L=2.4):
    e=empty(loc,rot,sc); w=wood('#8a5a2c','#c08a4e'); obj('sp',sphere('sp',40,24,lambda c:(c.x*.30,c.y*.42,(c.z*.13+.10*(c.x**2+c.y**2)) if c.z<0 else (-c.z*.05+.10*(c.x**2+c.y**2)))),w,parent=e); t=tube([(0,.38,.07),(0,.9,.12),(0,1.6,.16),(0,L,.18)],.062,w,'spt',taper=lambda q:1.15-.35*sin(q*pi)); t.parent=e; return e
def stone(size,loc,rot=(0,0,0),c='#e6dcc4',c2='#cdbf9e'): return box(size,mat('stone'+c,c,.9,noise=(c2,2.2,.3,.72),spec=.15,bump=.8,bscale=7),loc,rot,.07,4)
def belt(z=.5,y=0,d=2.6,w=30):
    m=mat('belt','#2c5a34',.6,bump=.25,bscale=40); s=mat('steel','#c9ced2',.28,metal=1); box((w,d,.10),m,(0,y,z-.05),bev=.02); 
    for q in(-1,1): box((w,.10,.34),s,(0,y+q*(d/2+.07),z-.10),bev=.03)
    c=bpy.data.meshes.get('rol')
    for i in range(41):
        o=lathe([(0,-d/2),(.13,-d/2),(.13,d/2),(0,d/2)],s,(-w/2+i*w/40,y,z-.25),(pi/2,0,0),20,'rol')
    for x in range(-12,13,3): box((.18,.18,z+.6),s,(x+.75,y-d/2-.02,z/2-.55),bev=.02)
def crown(loc,r=1.0,h=1.0,n=15,seed=2):
    """the splash a falling drop makes"""
    g=random.Random(seed); A=[g.uniform(.65,1.25) for _ in range(n)]; J=[g.uniform(-.12,.12) for _ in range(n)]; T=.05
    def tip(u): x=u*n; i=int(x)%n; f=x-int(x)-.5+J[i]; return A[i]*math.exp(-(f/.21)**2)
    def f(u,v):
        s=v*2; q=s if s<=1 else 2-s; o=1 if s<=1 else -1; k=tip(u); R=r*(1+.28*q**1.6+.10*k*q**3)+o*T*(1-.55*q); z=h*(.42*q+.75*k*q**2.4); a=u*2*pi; return (R*cos(a),R*sin(a),z)
    cm=mat('crownoil','#ffb300',.02,spec=.6,coat=1,sub=.6,subc='#ffa000',trans=.45,ior=1.36); e=empty(loc); obj('crown',grid('crown',n*22,48,f),cm,parent=e)
    for i in range(n):
        a=(i+.5-J[i])/n*2*pi; R=r*(1.42+.10*A[i]); s=g.uniform(.055,.12); obj('cd',sphere('cd',20,14),cm,(R*cos(a),R*sin(a),h*(.45+.78*A[i])+g.uniform(.05,.35)),sc=s,parent=e)
    return e
def ripples(loc,R=3.4,n=5): return obj('rip',grid('rip',140,160,lambda u,v:(R*v*cos(u*2*pi),R*v*sin(u*2*pi),.075*cos(v*n*2*pi*1.15)*math.exp(-2.1*v)*(1 if v<.98 else 0)+.03*(1-v**6))),film(),loc)
def seedling(loc,sc=1):
    e=empty(loc,sc=sc); g=mat('stem','#8cbf4a',.4,sub=.3,subc='#a8d860',spec=.4); t=tube([(0,0,-.2),(.02,0,.5),(-.03,0,1.05),(.0,0,1.5)],.06,g,'st',taper=lambda q:1.15-.35*q); t.parent=e; L=vmat('cot',.32,sub=.3,subc='#a6d860',spec=.5,coat=.25)
    for s,a,b,ln in((1,.62,.2,1.15),(-1,.75,-.15,1.05)):
        w=.40; me=grid('cot',18,30,lambda u,v,s=s,a=a,b=b,ln=ln:(s*ln*v*cos(a*(1-v*1.35)),(u*2-1)*w*.62*sin(pi*min(1,v*.93+.05))**.62+b*v,ln*v*sin(a*(1-v*.95))*1.05+.05*abs(u*2-1)**1.6-.02+(u*2-1)*w*.80*sin(pi*min(1,v*.93+.05))**.62),lambda u,v:mixc('#c8e68a','#5fa02e',min(1,abs(u*2-1)*7*(1-.4*v)+.25))); obj('ct',me,L,(0,0,1.48),parent=e)
    me=grid('tl',8,16,lambda u,v:((u*2-1)*.12*sin(pi*min(1,v*.94+.04)),.03*v,.42*v),lambda u,v:mixc('#dcf0a0','#8cc64a',v)); obj('tl',me,L,(.03,0,1.48),(0,.2,.6),parent=e); obj('tl',me,L,(-.03,0,1.48),(0,-.25,2.2),parent=e); return e
def soil(R=9,seed=3):
    from mathutils import noise as N; m=mat('soil','#4a2c17',.95,noise=('#2c180b',5,.3,.7),bump=.9,bscale=10,spec=.1); obj('soil',grid('soil',150,150,lambda u,v:((u-.5)*R*2,(v-.5)*R*1.5,.22*N.noise(((u-.5)*R*.7,(v-.5)*R*.7,1))+.10*N.noise(((u-.5)*R*3,(v-.5)*R*3,5))+.75*math.exp(-(((u-.5)*R*2)**2+((v-.5)*R*1.5+.2)**2)/1.6)-.1)),m); g=random.Random(seed)
    for me_k in range(3): crumbs([(g.gauss(0,2.6),g.uniform(-3.6,2.5),.05+.62*0) for _ in range(150)],seed+me_k,.10,'clod',('#4a2c17','#5b3820','#331c0d'))
def shutters(c='#ffffff',z=6.4,x=-3.4,y=-4.2,bars=5): 
    """a window frame out of view, for its shadow"""
    m=mat('gobo','#ffffff',1); P=[]
    for i in range(bars): P.append(box((.22,.05,5),m,(x+i*.95,y,z),(.5,.0,.45),0))
    for i in range(3): P.append(box((5,.05,.22),m,(x+1.9,y+.5*i-.5,z-1.6+1.6*i),(.5,0,.45),0))
    for o in P: o.visible_camera=False; o.visible_glossy=False
