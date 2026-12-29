"""Anime materials for EEVEE 5.3. Every light is evaluated on its own (Light Evaluation inside Light Accumulation) and cut to a hard band,
so blue, violet and grey light each paint a separate clean edge. All colours are display-exact under the Standard view."""
import bpy
PAL=dict(a_skin="3E4148",a_skin_sh="22252B",a_skin_hi="686C73",a_plate="8E939C",a_plate_sh="545966",a_glass="2B2E36",a_glass_sh="14161B",a_glass_hi="A8B4C4",a_tip="2EA8F2",a_web="2A2F3D",a_web_sh="181B25",a_vein="2EA8F2",a_eye="E62020",
 bone="F0F4F8",bone_sh="9AA6B4",tongue="8C4A5C",tongue_sh="5A2C3C",fl_out="19A8FF",fl_mid="5FD8FF",fl_core="E0F8FF",
 b_skin="DAD8E6",b_skin_sh="A29DBE",b_dark="3B3560",b_dark_sh="241F42",b_line="9440FF",b_line_hi="E6CCFF",b_blade="6A4FC8",b_blade_sh="3A2A84",b_eye="8D3AD8",cuff="4E4E64",cuff_sh="2C2C3E",
 rock="4A4F57",rock_sh="2A2E35",rock_hi="78808C",mist="77818F",sky="8D97A5",L_blue="2EA8F2",L_violet="9440FF",L_grey="C8D2DE")
def lin(h,a=1.):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[a]
class Cel:
    """Shadow colour plus what each light adds. Painting over it (mix) also removes the light underneath."""
    def __init__(s,base,diff,spec,k,band,sband): s.base,s.diff,s.spec,s.k,s.band,s.sband=base,diff,spec,k,band,sband
class G:
    """Tiny node-writing helper."""
    def __init__(s,nt): s.t=nt; s.x=0
    def n(s,t,**k):
        o=s.t.nodes.new(t); s.x+=40; o.location=(s.x,-(s.x*7)%600)
        for a,b in k.items(): setattr(o,a,b)
        return o
    def put(s,sock,v):
        if v is None: return
        if hasattr(v,"is_output"): s.t.links.new(v,sock)
        else:
            if hasattr(v,'__len__'): v=list(v)[:len(sock.default_value)]; v+= [1.]*(len(sock.default_value)-len(v))
            sock.default_value=v
    def m(s,op,a,b=None,c=None,clamp=False):
        o=s.n("ShaderNodeMath",operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)): s.put(o.inputs[i],v) if v is not None else None
        return o.outputs[0]
    def vm(s,op,a,b=None,scale=None):
        o=s.n("ShaderNodeVectorMath",operation=op); s.put(o.inputs[0],a); s.put(o.inputs[1],b)
        if scale is not None: s.put(o.inputs["Scale"],scale)
        return o.outputs[1] if op in("DOT_PRODUCT","LENGTH","DISTANCE") else o.outputs[0]
    def mix(s,f,a,b,mode="MIX"):
        if isinstance(a,Cel): return Cel(s.mix(f,a.base,b),a.diff,a.spec,s.m("MULTIPLY",a.k,s.m("SUBTRACT",1.,f)),a.band,a.sband)
        o=s.n("ShaderNodeMix",data_type="RGBA",blend_type=mode); s.put(o.inputs[0],f); s.put(o.inputs[6],a); s.put(o.inputs[7],b); return o.outputs[2]
    def attr(s,name,vec=False): o=s.n("ShaderNodeAttribute",attribute_name=name); return o.outputs["Vector" if vec else "Fac"]
    def gt(s,a,b): return s.m("GREATER_THAN",a,b)
    def noise(s,v,scale,detail=2.,w=None):
        o=s.n("ShaderNodeTexNoise",noise_dimensions="4D" if w is not None else "3D"); s.put(o.inputs["Vector"],v); o.inputs["Scale"].default_value=scale; o.inputs["Detail"].default_value=detail
        if w is not None: s.put(o.inputs["W"],w)
        return o.outputs[0]
def controls():
    """One shared group holding the picture-wide dials: black-and-white impact, fog, flame step."""
    g=bpy.data.node_groups.get("FX_Controls")
    if g: return g
    g=bpy.data.node_groups.new("FX_Controls","ShaderNodeTree")
    for n in("BW","BWcut","InkBW","FogStart","FogEnd","FogMax","Phase"): g.interface.new_socket(n,in_out="OUTPUT",socket_type="NodeSocketFloat")
    g.interface.new_socket("FogColor",in_out="OUTPUT",socket_type="NodeSocketColor"); o=g.nodes.new("NodeGroupOutput")
    for n,v in dict(BW=0,BWcut=.12,InkBW=0,FogStart=9.,FogEnd=60.,FogMax=.94,Phase=0).items(): x=g.nodes.new("ShaderNodeValue"); x.name=n; x.outputs[0].default_value=v; g.links.new(x.outputs[0],o.inputs[n])
    x=g.nodes.new("ShaderNodeRGB"); x.name="FogColor"; x.outputs[0].default_value=lin(PAL["mist"]); g.links.new(x.outputs[0],o.inputs["FogColor"]); return g
def dial(**k):
    g=controls()
    for n,v in k.items(): g.nodes[n].outputs[0].default_value=v
def finish(g,col,fog=1.,alpha=None,bw=None,name=None):
    """Fog, then the impact-frame switch, then plain emission. bw forces black(0) or white(1) on impact frames."""
    c=g.n("ShaderNodeGroup"); c.node_tree=controls(); cam=g.n("ShaderNodeCameraData").outputs["View Distance"]
    f=g.m("MULTIPLY",g.m("MULTIPLY",g.m("DIVIDE",g.m("SUBTRACT",cam,c.outputs["FogStart"]),g.m("SUBTRACT",c.outputs["FogEnd"],c.outputs["FogStart"]),clamp=True),c.outputs["FogMax"]),fog); L=col if isinstance(col,Cel) else None; col=g.mix(f,L.base if L else col,c.outputs["FogColor"])
    def grey(v): cc=g.n("ShaderNodeCombineColor"); [g.put(cc.inputs[i],v) for i in range(3)]; return cc.outputs[0]
    if bw is None: l=g.n("ShaderNodeRGBToBW"); g.put(l.inputs[0],col); v=g.gt(l.outputs[0],c.outputs["BWcut"])
    else: v=g.m("ADD",bw,0.)
    col=g.mix(c.outputs["BW"],col,grey(v)); e=g.n("ShaderNodeEmission"); g.put(e.inputs[0],col); out=g.n("ShaderNodeOutputMaterial"); sh=e.outputs[0]
    if L:
        k=g.m("MULTIPLY",L.k,g.m("SUBTRACT",1.,f)); la=g.n("ShaderNodeLightAccumulation"); g.put(la.inputs["Diffuse Light"],g.mix(c.outputs["BW"],g.vm("SCALE",L.diff,scale=k),grey(g.m("MULTIPLY",L.band,L.k)))); la.inputs["Diffuse Color"].default_value=(1,1,1,1)
        if L.spec is not None: g.put(la.inputs["Glossy Light"],g.mix(c.outputs["BW"],g.vm("SCALE",L.spec,scale=k),grey(g.m("MULTIPLY",L.sband,L.k)))); la.inputs["Glossy Color"].default_value=(1,1,1,1)
        ad=g.n("ShaderNodeAddShader"); g.t.links.new(sh,ad.inputs[0]); g.t.links.new(la.outputs[0],ad.inputs[1]); sh=ad.outputs[0]
    if alpha is not None: t=g.n("ShaderNodeBsdfTransparent"); mx=g.n("ShaderNodeMixShader"); g.put(mx.inputs[0],alpha); g.t.links.new(t.outputs[0],mx.inputs[1]); g.t.links.new(sh,mx.inputs[2]); sh=mx.outputs[0]
    g.t.links.new(sh,out.inputs["Surface"])
def new(name):
    m=bpy.data.materials.new(name); 
    if m.node_tree is None: m.use_nodes=True
    m.node_tree.nodes.clear(); m.use_backface_culling=False; return m,G(m.node_tree)
def cel(g,lit,shade,hi=None,rough=.32,cut=.18,gcut=.62,rim=.80,normal=None,rimw=.76,rimnormal=False):
    """Shadow colour + for each light a hard step up to the lit colour + a hard glossy streak. Returns a colour."""
    ev=g.n("ShaderNodeLightEvaluation",mode="DIFFUSE"); gl=g.n("ShaderNodeLightEvaluation",mode="GLOSSY"); gl.inputs["Roughness"].default_value=rough; inf=g.n("ShaderNodeLightInfo").outputs["Color"]; sr=g.n("ShaderNodeShadowRaycast"); bw=g.n("ShaderNodeRGBToBW"); g.put(bw.inputs[0],sr.outputs[0])
    if normal is not None: g.put(ev.inputs["Normal"],normal); g.put(gl.inputs["Normal"],normal)
    sh=g.gt(bw.outputs[0],.5); vis=g.m("MULTIPLY",sh,g.gt(ev.outputs["Mask"],.06)); band=g.m("MULTIPLY",g.gt(ev.outputs["Factor"],cut),vis); spec=g.m("MULTIPLY",g.gt(gl.outputs["Factor"],gcut),vis)
    sat=g.n("ShaderNodeSeparateColor",mode="HSV"); g.put(sat.inputs[0],inf); colored=g.gt(sat.outputs[1],.35)
    lw=g.n("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5
    if normal is not None and rimnormal: g.put(lw.inputs["Normal"],normal)
    edge=g.gt(lw.outputs[1],g.m("SUBTRACT",rimw,g.m("MULTIPLY",ev.outputs["Factor"],.16))); only=g.m("MAXIMUM",g.m("SUBTRACT",1.,colored),edge); band=g.m("MULTIPLY",band,only); spec=g.m("MULTIPLY",spec,only)
    # grey key light lifts shadow -> lit colour exactly; coloured lights add their own tint instead
    step=g.vm("SUBTRACT",lit,shade); tint=g.mix(rim,(0,0,0,1),inf); tint=g.mix(.12,tint,lit,"MULTIPLY"); add=g.mix(colored,step,tint)
    top=None
    if hi is not None: top=g.vm("SCALE",g.mix(colored,g.vm("SUBTRACT",hi,lit),g.vm("SCALE",inf,scale=.75)),scale=spec)
    lum=g.n("ShaderNodeRGBToBW"); g.put(lum.inputs[0],lit); return Cel(shade,g.vm("SCALE",add,scale=band),top,1.,g.m("MULTIPLY",g.m("MULTIPLY",band,g.m("SUBTRACT",1.,colored)),g.gt(lum.outputs[0],.17)),g.m("MULTIPLY",spec,1.))
def get():
    if "A_Skin" in bpy.data.materials: return {m["key"]:m for m in bpy.data.materials if "key" in m}
    P={k:lin(v) for k,v in PAL.items()}; M={}
    # ---- ink outline
    m,g=new("Ink"); m.use_backface_culling=True; m.use_backface_culling_shadow=True; ic=g.n("ShaderNodeGroup"); ic.node_tree=controls(); finish(g,(0,0,0,1),0.55,bw=ic.outputs["InkBW"]); M["ink"]=m
    # ---- dragon skin: hide, belly plates, mouth, glowing cracks
    m,g=new("A_Skin"); rest=g.attr("rest",True); bel=g.gt(g.attr("belly"),0.); mouth=g.gt(g.attr("mouth"),.0); vor=g.n("ShaderNodeTexVoronoi",feature="DISTANCE_TO_EDGE"); vor.inputs["Scale"].default_value=17; wob=g.n("ShaderNodeTexNoise"); g.put(wob.inputs["Vector"],rest); wob.inputs["Scale"].default_value=9; g.put(vor.inputs["Vector"],g.vm("ADD",rest,g.vm("SCALE",wob.outputs[1],scale=.06)))
    big=g.n("ShaderNodeTexVoronoi",feature="DISTANCE_TO_EDGE"); big.inputs["Scale"].default_value=7.5; g.put(big.inputs["Vector"],g.vm("ADD",rest,g.vm("SCALE",wob.outputs[1],scale=.10)))
    scale=g.m("LESS_THAN",vor.outputs[0],.035); crk=g.m("SUBTRACT",g.m("MULTIPLY",g.attr("crack"),.42),big.outputs[0]); hot=g.gt(crk,0.); white=g.gt(crk,.035)
    b=g.n("ShaderNodeBump"); b.inputs["Strength"].default_value=.55; b.inputs["Distance"].default_value=.012; g.put(b.inputs["Height"],g.m("MULTIPLY",g.m("MINIMUM",vor.outputs[0],.12),g.m("SUBTRACT",1.,bel)))
    lit=g.mix(bel,g.mix(g.m("MULTIPLY",scale,.55),P["a_skin"],P["a_skin_sh"]),P["a_plate"]); sh=g.mix(bel,P["a_skin_sh"],P["a_plate_sh"]); hi=g.mix(bel,P["a_skin_hi"],lin("C4CAD2")); lit=g.mix(mouth,lit,lin("5A2433")); sh=g.mix(mouth,sh,lin("2C0F18")); hi=g.mix(mouth,hi,lin("9A5064"))
    c=cel(g,lit,sh,hi,.34,.20,.55,normal=b.outputs[0]); seam=g.m("MULTIPLY",g.gt(g.attr("seam"),.62),bel); c=g.mix(seam,c,P["a_tip"]); c=g.mix(g.m("MULTIPLY",g.gt(g.attr("seam"),.9),bel),c,P["fl_core"]); c=g.mix(hot,c,P["a_tip"]); c=g.mix(white,c,P["fl_core"]); finish(g,c); M["a_skin"]=m
    # ---- volcanic glass: near black, hard facets, tips snap to cyan
    m,g=new("A_Glass"); rest=g.attr("rest",True); al=g.m("ADD",g.attr("along"),g.m("MULTIPLY",g.m("SUBTRACT",g.noise(rest,26,1),.5),.35)); tip=g.gt(al,.60); core=g.gt(al,.86); c=cel(g,g.mix(tip,P["a_glass"],P["a_tip"]),g.mix(tip,P["a_glass_sh"],lin("1668A8")),g.mix(tip,P["a_glass_hi"],P["fl_core"]),.22,.22,.45); c=g.mix(core,c,P["fl_mid"]); finish(g,c); M["a_glass"]=m
    m,g=new("A_WingArm"); rest=g.attr("rest",True); finish(g,cel(g,P["a_skin"],P["a_skin_sh"],P["a_skin_hi"],.30,.2,.5)); M["a_wingarm"]=m
    # ---- wing skin: smoke-dark, veined, burning along the torn edge
    m,g=new("A_WingWeb"); rest=g.attr("rest",True); ed=g.attr("edge"); vn=g.attr("vein"); nz=g.noise(rest,5.5,3); v=g.n("ShaderNodeTexVoronoi",feature="DISTANCE_TO_EDGE"); v.inputs["Scale"].default_value=3.4; g.put(v.inputs["Vector"],g.vm("ADD",rest,g.vm("SCALE",g.n("ShaderNodeTexNoise").outputs[1],scale=.3))); burn=g.m("ADD",ed,g.m("MULTIPLY",g.m("SUBTRACT",nz,.5),.30)); hotv=g.m("MULTIPLY",g.m("LESS_THAN",v.outputs[0],g.m("MULTIPLY",g.m("SUBTRACT",.55,ed,clamp=True),.075)),1.)
    c=cel(g,g.mix(g.m("MULTIPLY",g.gt(nz,.56),.5),P["a_web"],lin("384055")),P["a_web_sh"],lin("56617A"),.4,.12,.6); c=g.mix(hotv,c,P["a_vein"]); c=g.mix(g.m("LESS_THAN",burn,.085),c,lin("1B6FB4")); c=g.mix(g.m("LESS_THAN",burn,.045),c,P["fl_out"]); c=g.mix(g.m("LESS_THAN",burn,.012),c,P["fl_core"]); finish(g,c); M["a_web"]=m
    def eye(nm,iris,dark,white_,glow):
        m,g=new(nm); i=g.attr("iris"); c=g.mix(g.gt(i,0.),white_,dark); c=g.mix(g.gt(i,.0022),c,iris); c=g.mix(g.gt(i,.0085),c,glow); c=g.mix(g.gt(g.attr("slit"),0.),c,(0.004,0.002,0.006,1)); c=g.mix(g.gt(g.attr("glint"),0.),c,(1,1,1,1)); finish(g,c,.3); return m
    M["a_eye"]=eye("A_Eye",P["a_eye"],lin("5E0A10"),lin("1A0709"),lin("FF6A4A")); M["b_eye"]=eye("B_Eye",P["b_eye"],lin("3A1466"),lin("F6F4FC"),lin("C07CFF"))
    def plain(k,nm,l,s,h,r=.25,gc=.5): m,g=new(nm); finish(g,cel(g,P[l],P[s],lin(h),r,.2,gc)); M[k]=m
    plain("bone","A_Bone","bone","bone_sh","FFFFFF"); plain("tongue","A_Tongue","tongue","tongue_sh","E0A0B0",.3,.6); plain("b_cuff","B_Gunmetal","cuff","cuff_sh","C8C4E0",.2,.45)
    # ---- telekinetic skin: silver, indigo zones, lines of violet light
    m,g=new("B_Skin"); d=g.gt(g.attr("dark"),0.); ln=g.attr("line"); c=cel(g,g.mix(d,P["b_skin"],P["b_dark"]),g.mix(d,P["b_skin_sh"],P["b_dark_sh"]),g.mix(d,lin("FFFFFF"),lin("8C80C4")),.20,.22,.93,.42); c=g.mix(g.gt(ln,-.0012),c,lin("4A2A8A")); c=g.mix(g.gt(ln,0.),c,P["b_line"]); c=g.mix(g.gt(ln,.0020),c,P["b_line_hi"]); finish(g,c); M["b_skin"]=m
    m,g=new("B_Blade"); a=g.attr("along"); t=g.gt(a,.72); c=cel(g,g.mix(t,P["b_blade"],P["b_line_hi"]),g.mix(t,P["b_blade_sh"],lin("B48CF0")),lin("FFFFFF"),.2,.2,.45); finish(g,c); M["b_blade"]=m
    m,g=new("B_Core"); f=g.n("ShaderNodeLayerWeight"); f.inputs[0].default_value=.5; finish(g,g.mix(g.gt(f.outputs[1],.45),P["b_line_hi"],P["b_line"]),.3,bw=1.); M["b_core"]=m
    # ---- flame: torn tongues in three flat tiers, stepped so it moves on threes
    m,g=new("A_Flame"); m.surface_render_method="DITHERED"; ph=g.n("ShaderNodeGroup"); ph.node_tree=controls(); al=g.attr("along"); rest=g.attr("rest",True); lw=g.n("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.42; face=g.m("SUBTRACT",1.,lw.outputs[1]); nz=g.noise(rest,7.5,2,ph.outputs["Phase"]); h=g.m("ADD",g.m("SUBTRACT",face,g.m("MULTIPLY",al,.75)),g.m("MULTIPLY",g.m("SUBTRACT",nz,.5),.85)); c=g.mix(g.gt(h,.22),P["fl_out"],P["fl_mid"]); c=g.mix(g.gt(h,.47),c,P["fl_core"]); c=g.mix(g.m("LESS_THAN",h,-.10),c,lin("0F6AC8")); al_=g.gt(h,-.42); finish(g,c,.35,alpha=al_,bw=1.); M["a_flame"]=m
    m,g=new("B_Aura"); m.surface_render_method="DITHERED"; ac=g.m("ABSOLUTE",g.m("SUBTRACT",g.attr("across"),.45)); nz=g.noise(g.n("ShaderNodeNewGeometry").outputs[0],9,2); h=g.m("SUBTRACT",g.m("ADD",.40,g.m("MULTIPLY",g.m("SUBTRACT",nz,.5),.7)),ac); finish(g,g.mix(g.gt(h,.22),P["b_line"],P["b_line_hi"]),.35,alpha=g.gt(h,.0),bw=1.); M["b_aura"]=m
    # ---- wet basalt: columns, flat facets, puddle shine on tops
    m,g=new("Rock"); geo=g.n("ShaderNodeNewGeometry"); pos=geo.outputs["Position"]; nz=g.noise(pos,.9,5); fine=g.noise(pos,5,3); up=g.n("ShaderNodeSeparateXYZ"); g.put(up.inputs[0],geo.outputs["Normal"]); wet=g.gt(g.m("ADD",up.outputs[2],g.m("MULTIPLY",g.m("SUBTRACT",fine,.5),.5)),.80); b=g.n("ShaderNodeBump"); b.inputs["Strength"].default_value=.6; b.inputs["Distance"].default_value=.12; g.put(b.inputs["Height"],g.m("ADD",nz,g.m("MULTIPLY",fine,.35)))
    lit=g.mix(g.gt(nz,.54),P["rock"],lin("565C66")); lit=g.mix(wet,lit,lin("6A7482")); finish(g,cel(g,lit,P["rock_sh"],P["rock_hi"],.3,.16,.5,.42,normal=b.outputs[0],rimw=.87)); M["rock"]=m
    m,g=new("Rain"); finish(g,lin("C8D4E2"),.0,alpha=.38,bw=1.); m.surface_render_method="BLENDED"; M["rain"]=m
    m,g=new("Mist"); m.surface_render_method="BLENDED"; tc=g.n("ShaderNodeTexCoord").outputs["Generated"]; nz=g.noise(g.vm("MULTIPLY",tc,(3.2,1,5.)),1.6,4); rad=g.m("SUBTRACT",1.,g.m("MULTIPLY",g.vm("LENGTH",g.vm("SUBTRACT",tc,(.5,.5,.5))),2.),clamp=True); finish(g,lin("9AA5B4"),.0,alpha=g.m("MULTIPLY",g.m("MULTIPLY",rad,g.m("SUBTRACT",nz,.28,clamp=True)),1.5,clamp=True),bw=1.); M["mist"]=m
    for k,nm,c1,c2 in(("fx_blue","FX_Blue","19A8FF","E0F8FF"),("fx_violet","FX_Violet","9440FF","E6CCFF")):
        m,g=new(nm); m.surface_render_method="DITHERED"; lw=g.n("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5; finish(g,g.mix(g.gt(g.m("ADD",lw.outputs[1],g.m("MULTIPLY",g.m("SUBTRACT",g.noise(g.n("ShaderNodeNewGeometry").outputs[0],5,2),.5),.5)),.42),lin(c2),lin(c1)),.2,bw=1.); M[k]=m
    for k in M: M[k]["key"]=k; M[k].use_fake_user=True
    return M
