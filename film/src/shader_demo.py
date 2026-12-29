"""The anime shader on Blender's own test monkey, with one grey and two coloured lights. Nothing else from the film is needed.
blender -b --factory-startup -P film/src/shader_demo.py          writes renders/shader_demo.png
Leave out -b to open it in Blender and play with the lights."""
import bpy,sys,os,math
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,os.path.join(R,"film","src")); import mats
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(); M=mats.get(); s=bpy.context.scene
for i,k in enumerate(("a_skin","b_blade","bone")):                                   # three of the film's materials
    bpy.ops.mesh.primitive_monkey_add(size=1.9,location=((i-1)*2.6,0,0)); bpy.ops.object.shade_smooth(); o=bpy.context.object; o.rotation_euler=(-.1,0,.45)
    o.modifiers.new("smooth","SUBSURF").render_levels=3; o.data.materials.clear(); o.data.materials.append(M[k])
def sun(name,colour,strength,turn):
    l=bpy.data.lights.new(name,"SUN"); l.color=colour; l.energy=strength; o=bpy.data.objects.new(name,l); o.rotation_euler=[math.radians(x) for x in turn]; s.collection.objects.link(o)
sun("Grey",(1,1,1),3,(50,0,-35))                                                     # a light without colour paints the lit side
sun("Blue",(.05,.35,1),3,(80,0,-120)); sun("Violet",(.45,.05,1),3,(80,0,120))        # a light with colour only cuts an edge
c=bpy.data.cameras.new("Camera"); c.lens=50; o=bpy.data.objects.new("Camera",c); o.location=(.1,-11.8,0); o.rotation_euler=(math.pi/2,0,0); s.collection.objects.link(o); s.camera=o
s.world.node_tree.nodes["Background"].inputs[0].default_value=(.006,.008,.02,1)
s.view_settings.view_transform="Standard"; s.render.resolution_x=1280; s.render.resolution_y=460; s.eevee.taa_render_samples=64
s.render.filepath=os.path.join(R,"renders","shader_demo.png")
if bpy.app.background: bpy.ops.render.render(write_still=True)
