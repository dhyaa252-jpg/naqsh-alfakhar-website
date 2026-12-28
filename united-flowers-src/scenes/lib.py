# Studio sets, plants and oil, modelled from code for Blender (Cycles). 1 unit = 10 cm.
import bpy, bmesh, math, random, sys, os
from mathutils import Vector, Matrix, Euler
V=Vector; R=random.Random(7); GA=math.pi*(3-math.sqrt(5))
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.view_settings.view_transform='Standard'; s.view_settings.look='None'
    s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; return s
_m={}
def mat(name,color,rough=.5,sub=0,subc=None,spec=.5,trans=0,ior=1.45,coat=0,noise=None,sheen=0,bump=0,bscale=20,metal=0):
    if name in _m and _m[name].name in bpy.data.materials: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(color); I['Roughness'].default_value=rough; I['Specular IOR Level'].default_value=spec; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat; I['Sheen Weight'].default_value=sheen; I['Metallic'].default_value=metal
    if sub: I['Subsurface Weight'].default_value=sub; I['Subsurface Radius'].default_value=lin(subc or color)[:3]; I['Subsurface Scale'].default_value=.12
    if noise:
        c2,scale,lo,hi=noise; t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=6; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=lo; r.color_ramp.elements[1].position=hi; r.color_ramp.elements[0].color=lin(color); r.color_ramp.elements[1].color=lin(c2)
        o=n.nodes.new('ShaderNodeTexCoord'); n.links.new(o.outputs['Object'],t.inputs['Vector']); n.links.new(t.outputs['Fac'],r.inputs['Fac']); n.links.new(r.outputs['Color'],I['Base Color'])
    if bump:
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bscale; t.inputs['Detail'].default_value=5; q=n.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=.02; o=n.nodes.new('ShaderNodeTexCoord'); n.links.new(o.outputs['Object'],t.inputs['Vector']); n.links.new(t.outputs['Fac'],q.inputs['Height']); n.links.new(q.outputs['Normal'],I['Normal'])
    _m[name]=m; return m
def attr(m,to='Base Color',layer='Col'):
    n=m.node_tree; a=n.nodes.new('ShaderNodeVertexColor'); a.layer_name=layer; n.links.new(a.outputs['Color'],n.nodes['Principled BSDF'].inputs[to]); return m
def obj(name,me,mt=None,loc=(0,0,0),rot=(0,0,0),sc=1,smooth=True,parent=None):
    if mt and not me.materials: me.materials.append(mt)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); o.location=loc; o.rotation_euler=rot; o.scale=(sc,)*3 if isinstance(sc,(int,float)) else sc; o.parent=parent; bpy.context.collection.objects.link(o); return o
def grid(name,nu,nv,f,col=None):
    """surface from f(u,v)->xyz with optional colour f(u,v)"""
    vs=[f(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; fs=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs)
    if col:
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=[]
        for j in range(nv+1):
            for i in range(nu+1): c+=col(i/nu,j/nv)
        a.data.foreach_set('color',c)
    return me
def mixc(a,b,t): a,b=lin(a),lin(b); t=max(0,min(1,t)); return [a[i]+(b[i]-a[i])*t for i in range(4)]
def sphere(name,seg=32,ring=20,f=None):
    me=bpy.data.meshes.new(name); b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=ring,radius=1)
    if f:
        for v in b.verts: v.co=V(f(v.co))
    b.to_mesh(me); b.free(); return me
def tube(pts,r,mt,name='tube',res=6,taper=None):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True; s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=4; s.resolution_u=12
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=taper(i/(len(pts)-1)) if taper else 1
    c.materials.append(mt); o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); return o
def empty(loc=(0,0,0),rot=(0,0,0),sc=1):
    e=bpy.data.objects.new('e',None); e.location=loc; e.rotation_euler=rot; e.scale=(sc,)*3; bpy.context.collection.objects.link(e); return e

# ---------- plants ----------
def sunflower(loc,rot,sc=1,seed=1):
    """head of radius about 1, facing +Z"""
    r=random.Random(seed); e=empty(loc,rot,sc)
    petal=mat('petal','#f7b500',.45,sub=.25,subc='#ffb000',spec=.3); 
    if not petal.get('a'): attr(petal); petal['a']=1
    leaf=mat('sepal','#5d7d2a',.6,noise=('#3f5c1c',6,.3,.7))
    P=[]
    for k in range(6):
        cv,tw,w=r.uniform(.0,.16),r.uniform(-.3,.3),r.uniform(.105,.135)
        def f(u,v,cv=cv,tw=tw,w=w):
            s=u*2-1; wd=w*max(.0,math.sin(math.pi*min(1,.12+v*.88)))**.8*(1.08-.22*v); L=.74*v; a=s*wd; groove=.010*math.cos(s*math.pi*4)*(1-v*.8)
            return (a*math.cos(tw*v),.43+L*(1-.1*v),-.03+cv*math.sin(v*2.2)-.14*v*v+.45*s*s*wd*(1-v*.5)+groove+a*math.sin(tw*v))
        P.append(grid(f'petal{k}',8,20,f,lambda u,v:mixc('#d96f00','#fbb40a',v*2.6) if v<.38 else mixc('#fbb40a','#ffd23a',(v-.38)*1.6)))
    for ring,(n,tilt,ln) in enumerate([(24,-.06,1.0),(23,.12,.97),(17,.34,.8)]):
        for i in range(n):
            a=(i+ring*.37)/n*2*math.pi+r.uniform(-.08,.08); o=obj('p',P[r.randrange(6)],petal,sc=(r.uniform(.9,1.1),ln*r.uniform(.9,1.07),1),loc=(0,0,ring*.012),parent=e); o.rotation_euler=(Matrix.Rotation(a,3,'Z')@Matrix.Rotation(tilt+r.uniform(-.12,.12),3,'X')).to_euler()
    sep=grid('sep',4,8,lambda u,v:((u*2-1)*.1*(1-v)**.7,.3+.5*v,-.08-.06*v+.1*v*v))
    for i in range(22): obj('s',sep,leaf,rot=(0,0,i/22*2*math.pi+r.uniform(-.1,.1)),parent=e)
    dome=lambda q:.12*(1-(q/.5)**2.4)-.045*math.exp(-(q/.14)**2)+.03
    base=grid('disc',48,12,lambda u,v:(.5*v*math.cos(u*2*math.pi),.5*v*math.sin(u*2*math.pi),dome(.5*v)-.03)); obj('disc',base,mat('disc','#2a1606',.9),parent=e)
    fl=[mat('fl0','#7a7a1f',.6),mat('fl1','#5a3410',.6),mat('fl2','#3a1d08',.65),mat('fl3','#c8820f',.55)]; M=[]
    for k,m in enumerate(fl):
        me=sphere(f'floret{k}',8,6,lambda c:(c.x*.0115,c.y*.0115,c.z*.036)); me.materials.append(m); M.append(me)
    N=1500
    for i in range(N):
        q=.5*math.sqrt((i+.5)/N); a=i*GA; t=q/.5; k=0 if t<.26+r.uniform(-.04,.04) else 2 if t<.62+r.uniform(-.08,.08) else 1 if t<.82+r.uniform(-.08,.08) else 3
        s=r.uniform(.85,1.15)*(1.25 if k==3 else 1); obj('f',M[k],rot=(0,0,0),loc=(q*math.cos(a),q*math.sin(a),dome(q)+(.012 if k==3 else 0)),sc=s,parent=e)
    return e
def olive(loc,rot=(0,0,0),sc=1,dark=False):
    m=mat('olive_d','#3a2435',.22,sub=.05,spec=.5,coat=.4,noise=('#5a3a40',3,.3,.8)) if dark else mat('olive','#8c9c2a',.25,sub=.12,subc='#b9c23a',spec=.5,coat=.35,noise=('#667a1a',2.6,.3,.75))
    me=bpy.data.meshes.get('olive_me') or sphere('olive_me',32,24,lambda c:(c.x*.105*(1+.05*c.z),c.y*.105*(1+.05*c.z),c.z*.145)); me=me.copy(); me.materials.clear(); o=obj('olive',me,m,loc,rot,sc)
    st=sphere('stub',8,6,lambda c:(c.x*.018,c.y*.018,c.z*.03+.15)); obj('stub',st,mat('twig','#6d5a34',.8),parent=o); return o
def leafmesh(L=.6,w=.075,bend=.12,fold=.35,name='leaf'):
    return grid(name,8,20,lambda u,v:((u*2-1)*w*math.sin(math.pi*min(1,v*.96+.02))**.75,L*v,bend*math.sin(v*math.pi)*L-abs(u*2-1)*-fold*w*math.sin(math.pi*v)-.06*v*v*L),lambda u,v:mixc('#b9c78f','#5f7a37',min(1,abs(u*2-1)*9)) )
def branch(pts,n=14,L=.62,seed=2,fruit=3,sc=1):
    r=random.Random(seed); tw=mat('twig','#6d5a34',.8,noise=('#8c7a4a',12,.3,.7)); tube(pts,.022*sc,tw,taper=lambda t:1-.6*t)
    lm=mat('oleaf','#6b8440',.45,sub=.1,spec=.4)
    if not lm.get('a'): attr(lm); lm['a']=1
    P=[V(p) for p in pts]
    def at(t):
        x=t*(len(P)-1); i=min(int(x),len(P)-2); f=x-i; return P[i].lerp(P[i+1],f),(P[i+1]-P[i]).normalized()
    ms=[leafmesh(L*sc*r.uniform(.8,1.1),.07*sc,r.uniform(.02,.2),name=f'ol{k}') for k in range(4)]
    for i in range(n):
        t=(i+1)/(n+.3); p,d=at(t); side=1 if i%2 else -1; up=V((0,0,1)); s=d.cross(up).normalized()*side; dr=(d*.75+s*.85+up*r.uniform(-.1,.5)).normalized(); q=dr.to_track_quat('Y','Z').to_euler(); q.y+=r.uniform(-.5,.5); obj('l',ms[r.randrange(4)],lm,p,q)
    for i in range(fruit):
        t=r.uniform(.2,.85); p,d=at(t); olive(p+V((r.uniform(-.12,.12),r.uniform(-.14,.02),-.19*sc)),(r.uniform(-.3,.3),r.uniform(-.3,.3),0),sc)

def corn(loc,rot,sc=1,husk=True,seed=3):
    """cob along +Y, length 2"""
    r=random.Random(seed); e=empty(loc,rot,sc); ks=[]
    for k,c in enumerate(['#f6b90f','#fcc92a','#eea908']):
        me=sphere(f'kern{k}',14,10,lambda c:((abs(c.x)**.75)*math.copysign(1,c.x)*.066,(abs(c.y)**.8)*math.copysign(1,c.y)*.043,c.z*.085)); me.materials.append(mat(f'kern{k}',c,.26,sub=.22,subc='#ffb000',spec=.45,coat=.25)); ks.append(me)
    prof=lambda t:.30*min(1,(t/.10+.45))*(1-.05*t) if t<.6 else .30*(1-.05*t)*math.sqrt(max(.02,1-((t-.6)/.44)**2.6))
    NR=16
    for ring in range(50):
        t=(ring+.5)/50; q=prof(t)
        for i in range(NR):
            a=(i+(.0 if i%2 else .0))/NR*2*math.pi+.05*t; g=q/.30; d=V((math.cos(a),0,math.sin(a))); o=obj('k',ks[r.choice([0,0,0,1,1,2])],loc=(d.x*q,t*2-.06+(.02 if i%2 else 0),d.z*q),sc=(max(.35,g)*r.uniform(.95,1.04),.98,max(.5,g)),parent=e); o.rotation_euler=(Matrix.Rotation(-a+math.pi/2,3,'Y')).to_euler()
    obj('core',grid('core',24,20,lambda u,v:(prof(v)*.94*math.cos(u*2*math.pi),v*2,prof(v)*.94*math.sin(u*2*math.pi))),mat('core','#d9940a',.6),parent=e)
    if husk:
        hm=mat('husk','#9db04a',.55,sub=.12)
        if not hm.get('a'): attr(hm); hm['a']=1
        for i in range(7):
            a=i/7*2*math.pi+r.uniform(-.2,.2); op=r.uniform(.25,.75); L=r.uniform(1.25,1.75); w=.24
            hk=grid(f'husk{i}',10,26,lambda u,v,a=a,op=op,L=L:(lambda ang,rad,y:(rad*math.cos(ang),y,rad*math.sin(ang)))(a+(u*2-1)*(.62*math.sin(math.pi*min(1,.16+v*.84))**.7)*(1-.45*v),.33*min(1,.35+v*3)+op*max(0,v-.28)**1.5*1.5+.012*math.cos(u*math.pi*9),-.12+L*v-.25*op*v*v),lambda u,v:mixc('#cdd58a','#7d9a35',.25+.75*v*(.7+.3*math.cos(u*40)))); obj('h',hk,hm,parent=e)
        st=grid('stalk',20,18,lambda u,v:(.13*min(1,v*9)*math.cos(u*2*math.pi),-.42+.36*max(0,v-.11),.13*min(1,v*9)*math.sin(u*2*math.pi))); obj('st',st,mat('stalk','#a9b765',.6),parent=e)
    return e
def palmfruit(loc,rot=(0,0,0),sc=1,cut=False):
    m=mat('palm','#c5260c',.24,spec=.5,coat=.5)
    if not m.get('a'): attr(m); m['a']=1
    if not cut:
        me=bpy.data.meshes.get('palm_me') or grid('palm_me',28,22,lambda u,v:(lambda th,ph:(.165*math.sin(ph)*(1+.06*math.cos(th*3))*(1-.12*math.cos(ph)*.8)*math.cos(th),.165*math.sin(ph)*(1+.06*math.cos(th*3))*(1-.12*math.cos(ph)*.8)*math.sin(th),-.23*math.cos(ph)+(.05*max(0,v-.9)*8)))(u*2*math.pi,v*math.pi),lambda u,v:mixc('#f0830f','#c9230a',v*2.2) if v<.45 else mixc('#c9230a','#3a0d08',(v-.5)*2.3)); return obj('palm',me,m,loc,rot,sc)
    e=empty(loc,rot,sc); th=lambda rad,z,n,c,mt,nm:obj(nm,grid(nm,40,10,lambda u,v:(rad*v*math.cos(u*2*math.pi),z+0*v,rad*1.32*v*math.sin(u*2*math.pi))),mt,parent=e)
    obj('ph',grid('palmhalf',28,14,lambda u,v:(lambda th,ph:(.165*math.sin(ph)*math.cos(th),.165*math.sin(ph)*math.sin(th) if 0 else -abs(.165*math.sin(ph)*math.sin(th))*-1,-.22*math.cos(ph)))(u*math.pi,v*math.pi),lambda u,v:mixc('#f0830f','#b51f0a',v)),m,parent=e)
    th(.163,0,0,0,mat('flesh','#f59a1c',.45,sub=.2,noise=('#e87a08',14,.3,.7)),'d1'); th(.088,-.004,0,0,mat('shell','#3b2414',.6),'d2'); th(.066,-.008,0,0,mat('kernel','#f3ead6',.5,sub=.1),'d3'); return e
def soybean(loc,rot=(0,0,0),sc=1):
    me=bpy.data.meshes.get('bean') or sphere('bean',24,16,lambda c:(c.x*.062,c.y*.07,c.z*.058)); o=obj('bean',me,mat('bean','#e6cf8f',.35,sub=.15,subc='#f0d79a',noise=('#d9bd74',5,.35,.75)),loc,rot,sc); return o
def soypod(loc,rot=(0,0,0),sc=1,n=3):
    L=.24*n+.12; f=lambda u,v:(lambda b,a:((.085*b)*math.cos(a)*.62,L*(v-.5),(.085*b)*math.sin(a)*1.35+.10*math.sin(v*math.pi)))((.66+.34*abs(math.sin(v*math.pi*n))**1.2)*math.sin(math.pi*min(1,max(0,v)))**.35,u*2*math.pi)
    me=bpy.data.meshes.get(f'pod{n}') or grid(f'pod{n}',20,48,f); m=mat('soypod','#7fa03a',.55,sub=.12,noise=('#5f8429',7,.35,.7),sheen=.4,bump=.12,bscale=60); return obj('soypod',me,m,loc,rot,sc)
def canola(loc,rot=(0,0,0),sc=1,seed=5,n=26):
    foot=-(loc[2]/sc+.12) # the stem always reaches the floor
    r=random.Random(seed); e=empty(loc,rot,sc); pm=mat('canola','#ffd90a',.5,sub=.25,subc='#ffe23a'); g=mat('cstem','#7d9c3a',.6); pt=bpy.data.meshes.get('cpet') or grid('cpet',8,10,lambda u,v:((u*2-1)*.085*math.sin(math.pi*min(1,.1+v*.72))**.8*1.15,.02+.15*v,.03*math.sin(v*2.6)-.02*(u*2-1)**2+.008*math.cos(u*25)*v)); an=bpy.data.meshes.get('anth') or sphere('anth',8,6,lambda c:(c.x*.012,c.y*.012,c.z*.022))
    t=tube([(0,0,foot),(.02,.02,foot*.5),(0,0,0),(0,0,.42)],.028,g,taper=lambda t:1-.55*t); t.parent=e
    for i in range(n):
        q=i/n; z=-.18+.62*q; a=i*GA; R0=.40*(1-q)**.8+.05; c=V((R0*math.cos(a),R0*math.sin(a),z+.1*(1-q))); s=tube([(0,0,z-.12),(c.x*.6,c.y*.6,z),tuple(c)],.009,g,res=2); s.parent=e
        if q>.86: b=sphere('bud',10,8,lambda c:(c.x*.028,c.y*.028,c.z*.05)); obj('bud',b,mat('cbud','#b9c93a',.5),c,parent=e); continue
        d=(V((c.x,c.y,.28))).normalized(); fe=empty(c,d.to_track_quat('Z','Y').to_euler(),r.uniform(.85,1.05)); fe.parent=e
        for k in range(4): obj('cp',pt,pm,rot=(r.uniform(.05,.3),0,k*math.pi/2+.78),parent=fe).rotation_euler=(Matrix.Rotation(k*math.pi/2+.78,3,'Z')@Matrix.Rotation(r.uniform(.05,.32),3,'X')).to_euler()
        for k in range(5): obj('an',an,mat('anth','#e0a800',.6),loc=(.02*math.cos(k*1.26),.02*math.sin(k*1.26),.045),parent=fe)
    return e
def wheat(loc,rot=(0,0,0),sc=1,seed=6):
    r=random.Random(seed); e=empty(loc,rot,sc); m=mat('wheat','#e2b455',.55,sub=.08,noise=('#c8933a',9,.3,.7)); t=tube([(0,0,-2.4),(.05,0,-1.2),(0,0,0),(0,0,.95)],.018,mat('straw','#d6ac58',.6)); t.parent=e
    g=bpy.data.meshes.get('grain') or sphere('grain',14,12,lambda c:(c.x*.052*(1-.25*c.z),c.y*.042*(1-.2*c.z),c.z*.105)); aw=[]
    for i in range(22):
        z=i*.045; 
        for s in(0,1,2):
            a=(i%2)*math.pi+(s-1)*.85; d=V((math.cos(a),math.sin(a),1.55)).normalized(); o=obj('g',g,m,V((.045*math.cos(a),.045*math.sin(a),z)),d.to_track_quat('Z','Y').to_euler(),1-.3*(i/22)**2,parent=e)
            if s==1 or i%3==0: q=V((.06*math.cos(a),.06*math.sin(a),z+.08)); u=tube([tuple(q),tuple(q+d*.35),tuple(q+d*.55+V((0,0,.28+r.uniform(0,.12))))],.0042,m,res=1,taper=lambda t:1-.8*t); u.parent=e
    return e
def fenugreek(loc,rot=(0,0,0),sc=1,seed=8):
    r=random.Random(seed); e=empty(loc,rot,sc); lm=mat('fenu','#4f8a35',.5,sub=.15,noise=('#6ba348',4,.3,.7)); t=tube([(0,-.7,0),(.05,-.3,.03),(0,.1,.05),(.02,.55,.03)],.018,mat('cstem','#7d9c3a',.6),taper=lambda t:1-.5*t); t.parent=e
    lf=bpy.data.meshes.get('fleaf') or grid('fleaf',10,14,lambda u,v:((u*2-1)*.125*max(0,math.sin(math.pi*v**1.35))**.55,.34*v,.035*math.sin(v*math.pi)-.05*abs(u*2-1)*v))
    for i in range(7):
        y=-.5+i*.17; s=1 if i%2 else -1; c=V((s*.2,y+.12,.06)); a=tube([(0,y,.03),tuple(c)],.008,mat('cstem','#7d9c3a',.6),res=2); a.parent=e
        for k in(-1,0,1): obj('fl',lf,lm,c,(r.uniform(-.15,.35),r.uniform(-.2,.2),-s*1.05+k*.95),.95 if k==0 else .8,parent=e)
    return e
def butter(loc,rot=(0,0,0),sc=1,slice_=True):
    e=empty(loc,rot,sc); m=mat('butter','#fbdc6e',.38,sub=.45,subc='#ffe28a',spec=.4,bump=.06,bscale=7); b=bmesh.new(); bmesh.ops.create_cube(b,size=1); me=bpy.data.meshes.new('but'); b.to_mesh(me); b.free(); o=obj('but',me,m,(0,0,.3),sc=(1.35,.72,.6),parent=e); x=o.modifiers.new('b','BEVEL'); x.width=.045; x.segments=5
    if slice_:
        for k in range(3): 
            b=bmesh.new(); bmesh.ops.create_cube(b,size=1); me=bpy.data.meshes.new('sl'); b.to_mesh(me); b.free(); o=obj('sl',me,m,(.86+k*.2,-.03*k,.3-.05*k),(0,.32+.28*k,.05*k),(.1,.7,.58),parent=e); x=o.modifiers.new('b','BEVEL'); x.width=.02; x.segments=3
    return e
def seethrough(m,tint):
    t=m.node_tree; b=t.nodes['Principled BSDF']; o=t.nodes['Material Output']; lp=t.nodes.new('ShaderNodeLightPath'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=lin(tint); mx=t.nodes.new('ShaderNodeMixShader'); t.links.new(lp.outputs['Is Shadow Ray'],mx.inputs['Fac']); t.links.new(b.outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs['Surface']); return m
def oilmat(d=1.0,c=(1.0,.80,.06)):
    n=f'oil{d}'
    if n in _m and n in bpy.data.materials: return _m[n]
    m=mat(n,'#ffffff',.0,trans=1,ior=1.36); t=m.node_tree; v=t.nodes.new('ShaderNodeVolumeAbsorption'); v.inputs['Color'].default_value=(*c,1); v.inputs['Density'].default_value=d; t.links.new(v.outputs[0],t.nodes['Material Output'].inputs['Volume']); return seethrough(m,'#ffe07a')
def golden():
    # glowing gold that does not pick up the backdrop: lit rim, deeper middle, so it still reads as oil
    if 'golden' in _m and 'golden' in bpy.data.materials: return _m['golden']
    m=mat('golden','#ffb400',.03,spec=.6,coat=1,sub=.55,subc='#ffae00'); t=m.node_tree; b=t.nodes['Principled BSDF']; f=t.nodes.new('ShaderNodeLayerWeight'); f.inputs['Blend'].default_value=.42; r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=lin('#ffd95a'); e[1].position=.85; e[1].color=lin('#e88400'); x=e.new(.42); x.color=lin('#ffb914'); t.links.new(f.outputs['Facing'],r.inputs['Fac']); t.links.new(r.outputs['Color'],b.inputs['Base Color']); t.links.new(r.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.22; _m['golden']=m; return m
def drop(loc,r=.2,d=4,tail=False,sc=1,gold=False):
    me=sphere('drop',48,36,(lambda c:(c.x*r*(1-.0*c.z),c.y*r,c.z*r)) if not tail else (lambda c:(lambda k:(c.x*r*k,c.y*r*k,(c.z*r if c.z<0 else c.z*r*2.1)))(1 if c.z<0 else (1-c.z)**.55*(1+c.z)**.5))); return obj('drop',me,golden() if gold else oilmat(d),loc,sc=sc)
def film(): return mat('honey','#f3a200',.04,spec=.6,coat=1,sub=.25,subc='#ffb400')
def sheets3d(loc,rot=0,sc=1,n=4):
    """a short stack of pastry margarine sheets"""
    e=empty(loc,(0,0,rot),sc); m=mat('butter','#fbdc6e',.38,sub=.45,subc='#ffe28a',spec=.4,bump=.06,bscale=7); r=random.Random(3)
    for k in range(n):
        b=bmesh.new(); bmesh.ops.create_cube(b,size=1); me=bpy.data.meshes.new('sh'); b.to_mesh(me); b.free(); o=obj('sh',me,m,(r.uniform(-.1,.1),r.uniform(-.06,.06),.045+k*.085),(0,0,r.uniform(-.12,.12)),(1.75,1.15,.075),parent=e); x=o.modifiers.new('b','BEVEL'); x.width=.02; x.segments=3
    return e
def puddle(loc,r=1.2,h=.07,d=7,seed=1,sq=1):
    g=random.Random(seed); ph=[g.uniform(0,6.3) for _ in range(4)]; rr=lambda a:r*(1+.13*math.sin(2*a+ph[0])+.08*math.sin(3*a+ph[1])+.045*math.sin(5*a+ph[2])); prof=lambda v:h*(1-max(0,(v-.80)/.20)**2.6)**.5
    top=grid('pud',96,30,lambda u,v:(rr(u*2*math.pi)*v*math.cos(u*2*math.pi),sq*rr(u*2*math.pi)*v*math.sin(u*2*math.pi),prof(v)))
    b=bmesh.new(); b.from_mesh(top); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5); bot=bmesh.ops.duplicate(b,geom=b.verts[:]+b.edges[:]+b.faces[:]); 
    for x in bot['geom']:
        if isinstance(x,bmesh.types.BMVert): x.co.z=.001
    bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-3); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(top); b.free(); return obj('pud',top,film(),loc)
def bowl(loc,r=.75,oil=True,sc=1):
    e=empty(loc,sc=sc); gl=_m.get('glass') if _m.get('glass') and 'glass' in bpy.data.materials else seethrough(mat('glass','#ffffff',.0,trans=1,ior=1.45),'#f4faf6'); pr=lambda t:(r*math.sin(t*1.45)**.9,r*.78*(1-math.cos(t*1.45)))
    def shell(rad_in,name,m,top=1):
        P=[pr(i/24*top) for i in range(25)]; Q=[(x*rad_in,z*rad_in+(1-rad_in)*.55*r) for x,z in reversed(P)]; A=P+Q; return obj(name,grid(name,64,len(A)-1,lambda u,v:(lambda p:(p[0]*math.cos(u*2*math.pi),p[0]*math.sin(u*2*math.pi),p[1]))(A[round(v*(len(A)-1))])),m,parent=e)
    shell(.93,'bowl',gl)
    if oil:
        k=.925; lv=.80; P=[(x*k,z*k+(1-k)*.55*r) for x,z in [pr(i/20*lv) for i in range(21)]]; P.append((0,P[-1][1])); obj('bo',grid('bo',64,len(P)-1,lambda u,v:(lambda p:(p[0]*math.cos(u*2*math.pi),p[0]*math.sin(u*2*math.pi),p[1]))(P[round(v*(len(P)-1))])),oilmat(2.6),parent=e)
    return e

# ---------- studio ----------
def packimg(path,h,loc,depth=.9,shape='box',emit=1.0,turn=0,shift=(0,0),base=.8):
    """a real pack photo, upright, unlit so its colours stay true, with a hidden body that casts its shadow"""
    im=bpy.data.images.load(path); w=h*im.size[0]/im.size[1]; me=bpy.data.meshes.new('pk'); me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); 
    for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=c
    m=bpy.data.materials.new('pk'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); t=n.nodes.new('ShaderNodeTexImage'); t.image=im; t.interpolation='Cubic'; em=n.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value=emit; tr=n.nodes.new('ShaderNodeBsdfTransparent'); mx=n.nodes.new('ShaderNodeMixShader'); o=n.nodes.new('ShaderNodeOutputMaterial')
    n.links.new(t.outputs['Color'],em.inputs['Color']); n.links.new(t.outputs['Alpha'],mx.inputs['Fac']); n.links.new(tr.outputs[0],mx.inputs[1]); n.links.new(em.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o.inputs[0])
    p=obj('pack',me,m,loc,(0,0,turn),smooth=False); p.visible_diffuse=False; p.visible_glossy=True; p.visible_shadow=False
    from PIL import Image as PI
    import numpy as np
    a=np.asarray(PI.open(path).convert('RGBA').getchannel('A'))>128; H,W=a.shape; n=56; F=[]
    for k in range(n+1):
        c=a[:,min(W-1,max(0,int(k/n*(W-1))))]; y=np.nonzero(c)[0]
        if len(y)<H*.06: continue
        F.append((k/n*w-w/2,(H-1-y[-1])/H*h,(H-1-y[0])/H*h))
    low=min(f[1] for f in F); inset=.03; F=[f for f in F if abs(f[0])<w/2-inset]; vs=[]; fs=[]
    for x,b,t in F:
        y0=.03+min(1.9,(b-low)*3.9); d=max(.25,depth-y0*.55); vs+=[(x*.985,y0,.004),(x*.985,y0,max(.05,t*.97)),(x*.985,y0+d,.004),(x*.985,y0+d,max(.05,t*.97))]
    m_=len(F)
    for k in range(m_-1):
        q=k*4; fs+=[(q,q+1,q+5,q+4),(q+2,q+6,q+7,q+3),(q+1,q+3,q+7,q+5),(q,q+4,q+6,q+2)]
    fs+=[(0,2,3,1),((m_-1)*4,(m_-1)*4+1,(m_-1)*4+3,(m_-1)*4+2)]
    b=bpy.data.meshes.new('body'); b.from_pydata(vs,[],fs); q=obj('body',b,mat('body','#cdbf9c',.7),loc,(0,0,turn),smooth=False); q.visible_camera=False; q.visible_glossy=False
    return p
def podium(loc,r,h,color,bevel=.05):
    b=bmesh.new(); bmesh.ops.create_cone(b,segments=128,radius1=r,radius2=r,depth=h,cap_ends=True); me=bpy.data.meshes.new('pod'); b.to_mesh(me); b.free(); o=obj('pod',me,mat('pod'+color,color,.55,spec=.3),(loc[0],loc[1],loc[2]+h/2)); m=o.modifiers.new('b','BEVEL'); m.width=bevel; m.segments=5; m.limit_method='ANGLE'; m.angle_limit=.8; o.modifiers.new('wn','WEIGHTED_NORMAL'); return o
def sweep(color,floor=None):
    """seamless paper backdrop"""
    prof=[(-14,0)]+[(6+3.2*math.sin(a),3.2-3.2*math.cos(a)) for a in [i/14*math.pi/2 for i in range(15)]]+[(9.2,16)]
    me=bpy.data.meshes.new('sw'); vs=[(x,y,z) for x in(-26,26) for y,z in prof]; n=len(prof); me.from_pydata(vs,[],[(i,i+n,i+n+1,i+1) for i in range(n-1)]); obj('sweep',me,mat('sw'+color,color,.85,spec=.15))
def lights(key=900,fill=1.0,warm=(1,.95,.88),amb='#ffffff',ax=-6,ay=-6.5,az=9.5,size=4):
    s=bpy.context.scene; bg=s.world.node_tree.nodes['Background']; bg.inputs[0].default_value=lin(amb); bg.inputs[1].default_value=.55*fill
    def area(p,e,sz,c=(1,1,1),to=(0,0,1.2)):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new('a',l); o.location=p; o.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(o)
    area((ax,ay,az),key*.62,size,warm); area((-5.5,5.2,9.5),key*.62,3.2,warm,(0,-.5,.3)); area((7.5,-3,5),key*.16,6,(.92,.96,1)); area((1.5,-11,5.5),key*.30,7,(1,.98,.94),(0,0,1.4)); area((3,5.5,8),key*.22,4,(1,.97,.9),(0,0,1.5))
def camera(loc,to,lens=70,res=(1200,1200),fstop=None):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(o); s.camera=o; s.render.resolution_x,s.render.resolution_y=res
    if fstop: c.dof.use_dof=True; c.dof.focus_distance=(V(to)-V(loc)).length; c.dof.aperture_fstop=fstop
def render(path,samples=96,threads=4):
    s=bpy.context.scene; s.cycles.samples=samples; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.035; s.render.threads_mode='FIXED'; s.render.threads=threads; s.cycles.max_bounces=7; s.cycles.transparent_max_bounces=12; s.cycles.caustics_reflective=False; s.cycles.sample_clamp_indirect=6; s.cycles.film_transparent_glass=True
    s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.render.image_settings.file_format='PNG'; s.render.filepath=path; bpy.ops.render.render(write_still=True)
