import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import bpy; t0=time.time(); only=os.environ.get("ONLY","AB")
bpy.ops.wm.read_factory_settings(use_empty=True)
import mats,world,fighter_a,fighter_b
from lib import coll
s=bpy.context.scene; s.render.engine="BLENDER_EEVEE"; s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.fps=30; s.frame_start,s.frame_end=0,1259; s.view_settings.view_transform="Standard"; s.eevee.taa_render_samples=48
mats.get(); world.build(); import real,paint; real.build(); paint.build(); print("world",round(time.time()-t0,1))
if "A" in only: a,_=fighter_a.build(coll("Fighter_A"),coll("Fighter_A_FX")); print("A",round(time.time()-t0,1))
if "B" in only: b,_=fighter_b.build(coll("Fighter_B"),coll("Fighter_B_FX")); b.location=(3.4,.8,3.35); print("B",round(time.time()-t0,1))
if "A" in only: a.location=(-3.,0,0); a.scale=(1.0565,)*3
c=bpy.data.cameras.new("Cam"); o=bpy.data.objects.new("Cam",c); s.collection.objects.link(o); s.camera=o; c.sensor_fit="VERTICAL"; c.sensor_height=36
bpy.ops.wm.save_as_mainfile(filepath=os.environ.get("OUT",os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"canyon_duel.blend")),compress=True)
print("TRIS",{o.name.split("_")[1]:0 for o in[]} or sum(len(o.data.polygons) for o in bpy.data.objects if o.type=="MESH")); print("SAVED",round(time.time()-t0,1))
