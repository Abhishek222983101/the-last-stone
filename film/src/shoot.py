"""Camera and pose helpers for stills."""
import sys,os,math,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import bpy; from mathutils import Vector; import world,mats
from lib import pose
S=bpy.context.scene; A=bpy.data.objects.get("Fighter_A_Rig"); B=bpy.data.objects.get("Fighter_B_Rig"); cam=bpy.data.objects["Cam"]
def bg(c):
    """Plain background colour."""
    w=S.world
    if w.node_tree is None or not w.node_tree.nodes: w.use_nodes=True
    n=next((x for x in w.node_tree.nodes if x.type=="BACKGROUND"),None)
    if n is None: w.node_tree.nodes.clear(); n=w.node_tree.nodes.new("ShaderNodeBackground"); o=w.node_tree.nodes.new("ShaderNodeOutputWorld"); w.node_tree.links.new(n.outputs[0],o.inputs[0])
    n.inputs[0].default_value=[*list(c)[:3],1]; n.inputs[1].default_value=1
def look(pos,at,mm=50,roll=0):
    cam.location=pos; q=(Vector(at)-Vector(pos)).to_track_quat("-Z","Y"); cam.rotation_euler=q.to_euler(); cam.data.lens=mm; cam.data.clip_start=.02; cam.data.clip_end=400; bpy.context.view_layer.update()
    if roll: cam.rotation_euler.rotate_axis("Z",math.radians(roll)); bpy.context.view_layer.update()
def show(**k):
    for n,v in k.items(): bpy.data.collections[n].hide_render=not v
def ink(k):
    for o in bpy.data.objects:
        m=o.modifiers.get("Ink")
        if m: b=o.get("ink0"); b=m.thickness if b is None else b; o["ink0"]=b; m.thickness=b*k
def snap(path,w=1080,h=1920,samples=None):
    S.render.resolution_x,S.render.resolution_y=w,h; S.render.filepath=os.path.abspath(path); 
    if samples: S.eevee.taa_render_samples=samples
    t=time.time(); bpy.ops.render.render(write_still=True); print("SHOT",os.path.basename(path),round(time.time()-t,1))
