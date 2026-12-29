"""One picture (or a few) of the film: finished, as plain grey clay, or as wireframe.
Used by studio.py:  LOOK=final|clay|wire  FR=1020 or 958-986  SCALE=1  SPP=48  EXT=png|jpg  OUTF=folder
Flames and trails remember the frames before them, so every shot is first run from its own first frame at thumbnail size."""
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.dont_write_bytecode=True
import bpy,duel,film
from duel import S,SEG
import duel1,duel2,duel3,duel4
film.SEG=SEG; SEG.sort(key=lambda s:s[1])
O=os.environ["OUTF"]; os.makedirs(O,exist_ok=True); W=float(os.environ.get("SCALE","1")); SPP=int(os.environ.get("SPP","48")); EXT=os.environ.get("EXT","png"); LOOK=os.environ.get("LOOK","final"); FR=[]
for q in os.environ["FR"].split(","): a,_,b=q.partition("-"); FR+=range(int(a),int(b or a)+1)
def file_type(ext): S.render.image_settings.file_format="PNG" if ext=="png" else "JPEG"; S.render.image_settings.quality=92
def bare(wire):
    """grey clay, or thin lines on black. Drawn as pure light, so no lamp in the scene matters."""
    m=bpy.data.materials.new("Bare"); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new
    out=N("ShaderNodeOutputMaterial"); g=N("ShaderNodeNewGeometry"); d=N("ShaderNodeVectorMath"); d.operation="DOT_PRODUCT"; d.inputs[1].default_value=(-.45,-.65,.62); L(g.outputs["Normal"],d.inputs[0])
    r=N("ShaderNodeMapRange"); r.inputs["From Min"].default_value=-.9; r.inputs["From Max"].default_value=1.; r.inputs["To Min"].default_value=.010 if wire else .012; r.inputs["To Max"].default_value=.075 if wire else .46; L(d.outputs["Value"],r.inputs["Value"])
    oi=N("ShaderNodeObjectInfo"); k=N("ShaderNodeMapRange"); k.inputs["From Max"].default_value=7.; k.inputs["To Min"].default_value=1. if wire else .20; k.inputs["To Max"].default_value=1. if wire else 1.75; L(oi.outputs["Object Index"],k.inputs["Value"])
    mu=N("ShaderNodeMath"); mu.operation="MULTIPLY"; L(r.outputs[0],mu.inputs[0]); L(k.outputs[0],mu.inputs[1]); c=N("ShaderNodeCombineColor"); [L(mu.outputs[0],c.inputs[i]) for i in range(3)]; e=N("ShaderNodeEmission"); col=c.outputs[0]
    if wire:
        w=N("ShaderNodeWireframe"); w.use_pixel_size=True; w.inputs[0].default_value=.8; x=N("ShaderNodeMix"); x.data_type="RGBA"; cs=[i for i in x.inputs if i.type=="RGBA"]; f=[i for i in x.inputs if i.name.startswith("Factor") and i.type=="VALUE"][0]
        L(w.outputs[0],f); L(col,cs[0]); cs[1].default_value=(.62,.70,.80,1); col=[o for o in x.outputs if o.type=="RGBA"][0]
    L(col,e.inputs[0]); tr=N("ShaderNodeBsdfTransparent"); mx=N("ShaderNodeMixShader"); L(g.outputs["Backfacing"],mx.inputs[0]); L(e.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(mx.outputs[0],out.inputs[0]); return m
def pose(f): file_type("jpg"); w=f"{O}/.w{os.getpid()}.jpg"; duel.render(f,w,.05,1); os.remove(w)       # sets body, camera, set and flames for this frame
def bare_picture(f,tmp):
    pose(f); hid=[]; off=[]
    for o in list(duel.FX.all_objects)+[o for n in("Fighter_A_FX","Fighter_B_FX","Mist","Rain") for o in bpy.data.collections[n].all_objects]:
        if not o.hide_render: o.hide_render=True; hid.append(o)
    for o in bpy.data.objects:
        for md in getattr(o,"modifiers",[]):
            if md.type=="SOLIDIFY" and md.show_render: md.show_render=False; off.append(md)                 # the ink outline
    vl=S.view_layers[0]; w0,c0=S.world,S.render.use_compositing; vl.material_override=M; S.world=WD; S.render.use_compositing=False; file_type(EXT)
    S.render.resolution_x,S.render.resolution_y=int(1080*W)//2*2,int(1920*W)//2*2; S.eevee.taa_render_samples=8; S.render.filepath=tmp; bpy.ops.render.render(write_still=True); S.render.resolution_x,S.render.resolution_y=1080,1920
    vl.material_override=None; S.world=w0; S.render.use_compositing=c0
    for o in hid: o.hide_render=False
    for md in off: md.show_render=True
if LOOK!="final":
    M=bare(LOOK=="wire"); WD=bpy.data.worlds.new("Bare"); WD.use_nodes=True; [setattr(n.inputs[0],"default_value",(.004,.005,.010,1)) for n in WD.node_tree.nodes if n.type=="BACKGROUND"]
    for n in("Fighter_A","Fighter_B"):
        for o in bpy.data.collections[n].all_objects: o.pass_index=7
last=None
for f in FR:
    a=film.seg_of(f)[1]
    for g in range(a if last is None or last<a or last>=f else last+1,f): pose(g)
    tmp=f"{O}/.p{os.getpid()}.{EXT}"
    if LOOK=="final": file_type(EXT); duel.render(f,tmp,W,SPP)
    else: bare_picture(f,tmp)
    duel.mirror(f,tmp,EXT); os.replace(tmp,f"{O}/{LOOK}_{f:04d}.{EXT}"); last=f; print("LOOK",LOOK,f,flush=True)
