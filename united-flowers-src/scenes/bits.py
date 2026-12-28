# The little things that burst out of a scene when it is touched (popcorn, petals, olives ...), one small picture each.
# Usage: python bits.py <output folder/> [name ...]     then liveimg.py picks them up from <layers folder>/bits
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import lib,props,dishes,bpy; from props import *
out=os.path.abspath(sys.argv[1])+'/'; os.makedirs(out,exist_ok=True)
for n in sys.argv[2:] or dishes.BITS:
    lib.reset(); lib._m.clear(); lib.lights(key=700); s=bpy.context.scene; dishes.BITS[n](); lib.camera((0,-9,1.6),(0,0,0),190,(150,150)); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; lib.render(out+n+'.png',24,4)
