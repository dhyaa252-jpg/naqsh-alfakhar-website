# Splits a set into layers so the website can move the packs: backdrop, shadow, each pack, each flower or falling drop.
# Usage: python layers.py <threads> <output folder/> <name> [name...]      writes <name>-bg.png, -shadow.png, -a0.png ... and <name>.json
import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import scenes,lib,bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as proj
packs=[];actors=[]
def tree(o): return [o]+[c for k in o.children for c in tree(k)]
_p,_s,_d=lib.packimg,lib.sunflower,lib.drop
def packimg(path,*a,**k): o=_p(path,*a,**k); packs.append((os.path.basename(path).rsplit('.',1)[0],o)); return o
def sunflower(*a,**k): e=_s(*a,**k); actors.append(('sun',e)); return e
def drop(loc,r=.2,d=4,tail=False,**k):
    o=_d(loc,r,d,tail,**k)
    if tail: actors.append(('drop',o))
    return o
scenes.packimg,scenes.sunflower,scenes.drop=packimg,sunflower,drop
def shoot(path,res,samples,threads,clear=False):
    s=bpy.context.scene; s.render.resolution_x,s.render.resolution_y=res; s.render.film_transparent=clear; s.render.image_settings.color_mode='RGBA' if clear else 'RGB'; lib.render(path,samples,threads)
def one(n,threads,out):
    packs.clear(); actors.clear(); lib.reset(); lib._m.clear(); wide=n in scenes.WS; col,f=(scenes.WS if wide else scenes.S)[n]; lib.sweep(col); lib.lights(key=900); f(); W,H=(1600,704) if wide else (960,1358)
    if wide: lib.camera((0,-17,4.3),(0,-.2,{'w-ufvo':2.0,'w-khlood':1.95}.get(n,1.75)),{'w-ufvo':53,'w-khlood':54}.get(n,57),(W,H))
    else: lib.camera((0,-14.5,4.1),(0,-.15,2.12),71,(W,H))
    sc=bpy.context.scene; cam=sc.camera; bpy.context.view_layer.update()
    at=lambda v:(lambda q:(q.x,1-q.y))(proj(sc,cam,Vector(v))); bodies=[o for o in bpy.data.objects if o.name.startswith('body')]; moving={o for _,e in actors for o in tree(e)}; info={'w':W,'h':H,'layers':[]}
    for _,o in packs: o.hide_render=True
    for o in bodies: o.hide_render=True
    for o in moving: o.visible_camera=False
    shoot(out+n+'-bg.png',(W,H),40,threads)
    if packs:
        shoot(out+n+'-s0.png',(W//2,H//2),40,threads)
        for o in bodies: o.hide_render=False
        shoot(out+n+'-s1.png',(W//2,H//2),40,threads)
    for name,o in packs:
        q=[at(o.matrix_world@v.co) for v in o.data.vertices]; x0,x1=min(a for a,_ in q),max(a for a,_ in q); y0,y1=min(b for _,b in q),max(b for _,b in q); info['layers'].append({'k':'pack','f':name,'x':x0,'y':y0,'w':x1-x0,'h':y1-y0,'d':o.location.y})
    if moving:
        for o in bpy.data.objects:
            if hasattr(o,'visible_camera'): o.visible_camera=o in moving
        shoot(out+n+'-a.png',(W,H),40,threads,True)
        for i,(k,e) in enumerate(actors):
            pts=[at(o.matrix_world@Vector(c)) for o in tree(e) if o.type=='MESH' for c in o.bound_box]; c=at(e.matrix_world.translation); nrm=(e.matrix_world.to_3x3()@Vector((0,0,1))).normalized(); see=(cam.location-e.matrix_world.translation).normalized()
            info['layers'].append({'k':k,'i':i,'x':min(a for a,_ in pts),'y':min(b for _,b in pts),'w':max(a for a,_ in pts)-min(a for a,_ in pts),'h':max(b for _,b in pts)-min(b for _,b in pts),'cx':c[0],'cy':c[1],'d':e.matrix_world.translation.y,'face':nrm.dot(see)})
    info['layers'].sort(key=lambda l:-l['d']); json.dump(info,open(out+n+'.json','w'))
if __name__=='__main__':
    th=int(sys.argv[1]); out=os.path.abspath(sys.argv[2])+'/'; os.makedirs(out,exist_ok=True)
    for n in sys.argv[3:]:
        if not os.path.exists(out+n+'.json'): one(n,th,out)
