# Renders each world in layers, so the website can move the parts: backdrop, pack shadow, and sheets holding the moving things.
# Usage: python layers.py <width> <samples> <threads> <output folder/> <name> [name...]     writes <name>-bg.png, -s0, -s1, -a0.png ... and <name>.json
# Close-ups (names starting b- or c-) have nothing that moves: they come out as one finished picture, <name>.png
import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import lib,props,worlds,bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as proj
packs=[]; _p=lib.packimg
def packimg(path,*a,**k): o=_p(path,*a,**k); packs.append((os.path.basename(path).rsplit('.',1)[0],o)); return o
lib.packimg=packimg
def shoot(path,res,samples,threads,clear=False):
    s=bpy.context.scene; s.render.resolution_x,s.render.resolution_y=res; s.render.film_transparent=clear; s.render.image_settings.color_mode='RGBA' if clear else 'RGB'; lib.render(path,samples,threads)
def corners(o):
    if o.instance_collection: return [o.matrix_world@q.matrix_world@Vector(c) for q in o.instance_collection.objects if q.type in('MESH','CURVE') for c in q.bound_box]
    return [o.matrix_world@Vector(c) for c in o.bound_box] if o.type in('MESH','CURVE') else []
def one(n,width,samples,threads,out):
    packs.clear(); worlds.build(n); W,H=worlds.size(n); W,H=width,round(H*width/W)
    if n in worlds.WS: W,H=round(width*1.34),round(width*1.34*704/1600)
    if n in worlds.CLOSE: worlds.cam(n,worlds.size(n)); lib.render(out+n+'.png',samples,threads); return
    worlds.cam(n,(W,H)); sc=bpy.context.scene; cam=sc.camera; bpy.context.view_layer.update()
    at=lambda v:(lambda q:(q.x,1-q.y))(proj(sc,cam,Vector(v))); bodies=[o for o in bpy.data.objects if o.name.startswith('body')]; A=[]; info={'w':W,'h':H,'layers':[]}
    for k,(kind,objs) in enumerate(props.actors):
        pts=[at(c) for o in objs for c in corners(o)]; x0,x1=max(0,min(p[0] for p in pts)),min(1,max(p[0] for p in pts)); y0,y1=max(0,min(p[1] for p in pts)),min(1,max(p[1] for p in pts))
        if x1-x0<.004 or y1-y0<.004: continue
        solid=[o for o in objs if o.type!='EMPTY' or o.instance_collection]; w=[o.matrix_world.translation for o in solid]; c=sum(w,Vector())/len(w); near=min(p.y for o in solid for p in corners(o)) if kind=='fg' else c.y
        A.append({'k':kind,'objs':set(objs),'x':x0,'y':y0,'w':x1-x0,'h':y1-y0,'cx':at(c)[0],'cy':at(c)[1],'d':near})
    sheets=[]; m=8/W
    for a in A:       # things that overlap go on different sheets, so each can be cut out cleanly
        for i,s in enumerate(sheets):
            if all(a['x']>b['x']+b['w']+m or b['x']>a['x']+a['w']+m or a['y']>b['y']+b['h']+m or b['y']>a['y']+a['h']+m for b in s): s.append(a); a['s']=i; break
        else: sheets.append([a]); a['s']=len(sheets)-1
    moving={o for a in A for o in a['objs']}; stage=[o for o in bpy.data.objects if hasattr(o,'visible_camera')]; was={o:o.visible_camera for o in stage}
    for _,o in packs: o.hide_render=True
    for o in bodies: o.hide_render=True
    for o in moving: o.visible_camera=False
    shoot(out+n+'-bg.png',(W,H),samples,threads)
    if packs:
        shoot(out+n+'-s0.png',(W//2,H//2),16,threads)
        for o in bodies: o.hide_render=False
        shoot(out+n+'-s1.png',(W//2,H//2),16,threads)
    for name,o in packs:
        q=[at(o.matrix_world@v.co) for v in o.data.vertices]; x0,x1=min(a for a,_ in q),max(a for a,_ in q); y0,y1=min(b for _,b in q),max(b for _,b in q); info['layers'].append({'k':'pack','f':name,'x':x0,'y':y0,'w':x1-x0,'h':y1-y0,'d':o.location.y})
    for o in stage:       # floors, tables and grass cut off whatever is sunk into them
        if o not in moving and o not in bodies and was[o]: o.is_holdout=True
    for i,s in enumerate(sheets):
        show=set().union(*(a['objs'] for a in s))
        for o in moving:
            if hasattr(o,'visible_camera'): o.visible_camera=was[o] and o in show
        shoot(out+n+f'-a{i}.png',(W,H),samples,threads,True)
    info['layers']+=[{k:v for k,v in a.items() if k!='objs'}|{'i':i} for i,a in enumerate(A)]; info['layers'].sort(key=lambda l:-l['d']); json.dump(info,open(out+n+'.json','w'))
if __name__=='__main__':
    wd,sm,th=map(int,sys.argv[1:4]); out=os.path.abspath(sys.argv[4])+'/'; os.makedirs(out,exist_ok=True)
    for n in sys.argv[5:]:
        if not os.path.exists(out+n+('.png' if n in worlds.CLOSE else '.json')): one(n,wd,sm,th,out)
