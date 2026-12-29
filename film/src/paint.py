"""One painted world. Rock, floor, ledges, debris and storm sky drawn in the same language as the fighters:
flat chiselled planes, stepped shadow bands, ink on the ridges, cold haze in layers. Coloured light washes the rock in bands."""
import bpy,math,numpy as np
from mathutils import Vector
import mats
from real import img
from lib import outline,V
def _norm(g,col,lum,keep=.12):
    """Hue of the light without its strength."""
    return g.mix(keep,g.vm("SCALE",col,scale=g.m("DIVIDE",1.,g.m("MAXIMUM",lum,.004))),(1,1,1,1))
def rock(name,tex,scale,plane,wet,sh,base,hz=1.,crack=.030,bands=((.030,.20),(.105,.30),(.30,.52),(.95,.75)),spec=.55):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); g=mats.G(nt); geo=g.n("ShaderNodeNewGeometry"); pos=geo.outputs["Position"]
    wob=g.n("ShaderNodeTexNoise"); g.put(wob.inputs["Vector"],pos); wob.inputs["Scale"].default_value=plane*.9; wob.inputs["Detail"].default_value=3
    p=g.vm("ADD",g.vm("MULTIPLY",pos,(1.,1.,.52)),g.vm("SCALE",g.vm("SUBTRACT",wob.outputs[1],(.5,.5,.5)),scale=.55/plane))
    def cell(s,feat="F1"): v=g.n("ShaderNodeTexVoronoi",feature=feat); g.put(v.inputs["Vector"],p); v.inputs["Scale"].default_value=s; return v
    c1,c2=cell(plane).outputs["Color"],cell(plane*3.1).outputs["Color"]; half=(.5,.5,.5)
    nrm=g.vm("NORMALIZE",g.vm("ADD",geo.outputs["Normal"],g.vm("ADD",g.vm("SCALE",g.vm("SUBTRACT",c1,half),scale=1.05),g.vm("SCALE",g.vm("SUBTRACT",c2,half),scale=.55))))
    # photograph reduced to three flat tones: only its shapes survive
    t=g.n("ShaderNodeTexImage",projection="BOX",projection_blend=.2); t.image=img(f"{tex}_Diffuse.jpg"); g.put(t.inputs[0],g.vm("SCALE",pos,scale=scale)); bw=g.n("ShaderNodeRGBToBW"); g.put(bw.inputs[0],t.outputs[0]); tone=g.m("ADD",bw.outputs[0],g.m("MULTIPLY",g.m("SUBTRACT",g.noise(pos,plane*2.4,4),.5),.22))
    tone=g.m("ADD",.74,g.m("ADD",g.m("MULTIPLY",g.gt(tone,.20),.20),g.m("MULTIPLY",g.gt(tone,.34),.24)))
    d=g.n("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(.8,.8,.8,1); g.put(d.inputs["Normal"],nrm); r=g.n("ShaderNodeShaderToRGB"); nt.links.new(d.outputs[0],r.inputs[0]); L=r.outputs[0]; lb=g.n("ShaderNodeRGBToBW"); g.put(lb.inputs[0],L); lum=lb.outputs[0]
    lw=g.m("MULTIPLY",lum,g.m("ADD",.78,g.m("MULTIPLY",g.noise(pos,plane*5.,3),.44)))            # hand-cut band edges
    b=None
    for th,v in bands: q=g.m("MULTIPLY",g.gt(lw,th),v); b=q if b is None else g.m("ADD",b,q)
    hue=_norm(g,L,lum); col=g.vm("ADD",sh,g.vm("SCALE",g.vm("MULTIPLY",hue,base),scale=g.m("MULTIPLY",b,tone)))
    # wet stone: crisp cut-out highlights, never a soft sheen
    gl=g.n("ShaderNodeBsdfAnisotropic") if False else g.n("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value=.30; g.put(gl.inputs["Normal"],nrm); r2=g.n("ShaderNodeShaderToRGB"); nt.links.new(gl.outputs[0],r2.inputs[0]); sb=g.n("ShaderNodeRGBToBW"); g.put(sb.inputs[0],r2.outputs[0]); streak=g.gt(g.noise(g.vm("MULTIPLY",pos,(3.,3.,.35)),1.,4),.50)
    hl=g.m("MULTIPLY",g.m("MULTIPLY",g.gt(sb.outputs[0],spec),streak),wet); col=g.vm("ADD",col,g.vm("SCALE",_norm(g,r2.outputs[0],sb.outputs[0],.3),scale=g.m("MULTIPLY",hl,.30)))
    # drawn cracks, broken up so they read as a pen and not a net
    e=g.m("MULTIPLY",g.m("LESS_THAN",cell(plane,"DISTANCE_TO_EDGE").outputs["Distance"],crack),g.gt(g.noise(pos,plane*1.3,2),.53)); col=g.mix(g.m("MULTIPLY",e,.85),col,(.004,.006,.012,1))
    # air in layers, lit by the powers
    z=g.n("ShaderNodeSeparateXYZ"); g.put(z.inputs[0],pos); cam=g.n("ShaderNodeCameraData").outputs["View Distance"]; far=g.m("SUBTRACT",1.,g.m("EXPONENT",g.m("MULTIPLY",g.m("MAXIMUM",g.m("SUBTRACT",cam,13.),0.),-.0165*hz))); low=g.m("MULTIPLY",g.m("SUBTRACT",1.,g.m("EXPONENT",g.m("MULTIPLY",g.m("MAXIMUM",g.m("SUBTRACT",cam,10.),0.),-.030))),g.m("EXPONENT",g.m("MULTIPLY",g.m("ADD",z.outputs[2],4.),-.30))); f=g.m("ADD",far,g.m("MULTIPLY",low,.55),clamp=True)
    f=g.m("ADD",g.m("MULTIPLY",f,.45),g.m("MULTIPLY",g.m("DIVIDE",g.m("FLOOR",g.m("ADD",g.m("MULTIPLY",f,6.),g.m("MULTIPLY",g.noise(pos,.25/max(hz,.4),4),.9))),6.),.55),clamp=True)
    fl=g.n("ShaderNodeValue"); fl.name="Flash"; fl.outputs[0].default_value=0; air=g.n("ShaderNodeRGB"); air.name="Air"; air.outputs[0].default_value=(.022,.034,.060,1); dc=g.vm("LENGTH",g.vm("MULTIPLY",g.vm("SUBTRACT",pos,(0,2.5,1.6)),(1.,.55,.8))); gg=g.m("MULTIPLY",g.m("EXPONENT",g.m("MULTIPLY",dc,-.26)),fl.outputs[0]); side=g.m("ADD",g.m("MULTIPLY",z.outputs[0],.45),.5,clamp=True)
    col=g.mix(f,col,g.vm("ADD",air.outputs[0],g.vm("SCALE",g.mix(side,(.030,.300,.900,1),(.330,.070,.900,1)),scale=gg))); mats.finish(g,col,0.); return m
def skymat():
    """Storm drawn in flat cloud bands with one gap of light that every shot can aim."""
    w=bpy.context.scene.world; nt=w.node_tree or (setattr(w,"use_nodes",True) or w.node_tree); nt.nodes.clear(); g=mats.G(nt); tc=g.n("ShaderNodeTexCoord").outputs["Generated"]; d=g.vm("NORMALIZE",tc)
    def val(n,v): x=g.n("ShaderNodeValue"); x.name=n; x.outputs[0].default_value=v; return x.outputs[0]
    def rgb(n,v): x=g.n("ShaderNodeRGB"); x.name=n; x.outputs[0].default_value=(*v,1); return x.outputs[0]
    s=g.n("ShaderNodeSeparateXYZ"); g.put(s.inputs[0],d); el=g.m("MAXIMUM",g.m("ADD",s.outputs[2],.22),.05); uv=g.n("ShaderNodeCombineXYZ"); g.put(uv.inputs[0],g.m("DIVIDE",s.outputs[0],el)); g.put(uv.inputs[1],g.m("DIVIDE",s.outputs[1],el)); g.put(uv.inputs[2],val("Drift",0.))
    q=g.vm("ADD",g.vm("MULTIPLY",d,(2.3,2.3,4.6)),g.vm("SCALE",uv.outputs[0],scale=.05)); wv=g.n("ShaderNodeCombineXYZ"); g.put(wv.inputs[0],val("WindX",0.)); g.put(wv.inputs[1],val("Boil",0.)); g.put(wv.inputs[2],val("WindZ",0.)); q=g.vm("ADD",q,wv.outputs[0]); wq=g.n("ShaderNodeTexNoise"); g.put(wq.inputs["Vector"],q); wq.inputs["Scale"].default_value=1.; wq.inputs["Detail"].default_value=2; q=g.vm("ADD",q,g.vm("SCALE",wq.outputs[1],scale=1.5))
    def puff(sc): x=g.n("ShaderNodeTexVoronoi",feature="SMOOTH_F1"); g.put(x.inputs["Vector"],q); x.inputs["Scale"].default_value=sc; x.inputs["Smoothness"].default_value=.25; return g.m("SUBTRACT",1.,x.outputs["Distance"])
    base=g.noise(q,.9,3); n=g.m("ADD",g.m("MULTIPLY",g.m("SUBTRACT",base,.5),2.0),g.m("ADD",g.m("MULTIPLY",g.m("SUBTRACT",puff(1.7),.5),.55),g.m("MULTIPLY",g.m("SUBTRACT",puff(4.6),.5),.26))); n=g.m("ADD",n,.42)      # big mass + round billows
    c=g.n("ShaderNodeCombineXYZ"); [g.put(c.inputs[i],val("Gap"+"XYZ"[i],v)) for i,v in enumerate((0,.99,.16))]; L=g.vm("LENGTH",g.vm("MULTIPLY",g.vm("SUBTRACT",d,g.vm("NORMALIZE",c.outputs[0])),(1.,1.,1.25))); L=g.m("ADD",L,g.m("MULTIPLY",g.m("SUBTRACT",.5,n),.34)); sz=val("GapSize",1.); L=g.m("DIVIDE",L,sz); fl=val("Flash",0.); st=val("Gap",1.)
    # five flat tones, near black overhead to pale at the gap
    v=g.m("ADD",g.m("ADD",g.m("MULTIPLY",g.m("SUBTRACT",n,.40),.50),g.m("MULTIPLY",g.m("EXPONENT",g.m("MULTIPLY",g.m("MULTIPLY",L,L),-5.5)),g.m("MULTIPLY",g.m("ADD",1.,g.m("MULTIPLY",fl,.5)),st))),g.m("MULTIPLY",s.outputs[2],-.16))
    col=rgb("Tone0",(.0085,.0125,.0230))
    for i,(th,cc) in enumerate(((.10,(.0170,.0250,.0430)),(.24,(.0330,.0480,.0780)),(.46,(.0760,.1080,.1640)),(.78,(.2050,.2820,.3950)),(1.06,(.5200,.6700,.8300)))): e=g.m("DIVIDE",g.m("SUBTRACT",v,th),.022,clamp=True); col=g.mix(e,col,rgb(f"Tone{i+1}",cc))
    tint=rgb("Tint",(1,1,1)); col=g.mix(1.,col,tint,"MULTIPLY"); b=g.n("ShaderNodeBackground"); g.put(b.inputs[0],col); g.put(b.inputs[1],val("Power",1.)); o=g.n("ShaderNodeOutputWorld"); nt.links.new(b.outputs[0],o.inputs[0])
    try: w.sun_threshold=0
    except Exception: pass
def sky(gap=(0,.99,.16),st=1.,size=1.,tint=(1,1,1),power=1.,flash=0.,drift=0.,air=(.022,.034,.060)):
    n=bpy.context.scene.world.node_tree.nodes
    if "Gap" not in n: skymat(); n=bpy.context.scene.world.node_tree.nodes
    for k,v in(("GapX",gap[0]),("GapY",gap[1]),("GapZ",gap[2]),("Gap",st),("GapSize",size),("Power",power),("Drift",drift)): n[k].outputs[0].default_value=v
    n["Tint"].outputs[0].default_value=(*tint,1)
    for t in[m.node_tree for m in bpy.data.materials if m.name.startswith("Real")]: t.nodes["Air"].outputs[0].default_value=(*air,1)
def build():
    D=bpy.data
    if "Painted" in D.materials.get("RealRock",{}): return
    for n in("RealRock","RealGround","RealFar"): D.materials[n].name="Photo_"+n
    sh=(.0085,.0125,.0240)
    R=dict(RealRock=rock("RealRock","rock_face_03",.30,.55,1.,sh,(.150,.178,.235)),RealGround=rock("RealGround","dry_riverbed_rock",.34,.62,1.,(.007,.011,.021),(.120,.150,.210),spec=.50),RealFar=rock("RealFar","rock_face_03",.085,.115,.35,(.012,.018,.032),(.135,.170,.235),.85,.022))
    ink=mats.get()["ink"]
    for n,m in R.items(): m["Painted"]=1; m.use_fake_user=True
    for o in list(D.objects):
        if o.type!="MESH" or o.name.startswith("Fighter_"): continue
        for s in o.material_slots:
            if s.material and s.material.name.startswith("Photo_"): s.material=R[s.material.name[6:]]
            elif s.material and s.material.name=="Rock": s.material=R["RealRock"]
    for me in D.meshes:                                                         # stones kept only as mesh data
        for i,m in enumerate(me.materials):
            if m and m.name.startswith("Photo_"): me.materials[i]=R[m.name[6:]]
    for o in D.collections["RealSet"].objects:
        t={"Cliff_L":.034,"Cliff_R":.034,"Peaks_1":.10,"Peaks_2":.17,"Peaks_3":.26,"RealFloor":0}.get(o.name,.020)
        if t and "Ink" not in o.modifiers: outline(o,t/max(o.scale[0],.05) if o.name.startswith("Boulder") else t,ink)
    skymat(); sky()
def use():
    """Painted world on, old flat backdrop off."""
    import real
    build(); D=bpy.data.collections; D["RealSet"].hide_render=False
    for n in("Ridges","Pillar_Intact","Pillar_Shattered","Mist","Crater","Rubble","Ledges"): D[n].hide_render=True
    if "Gap" not in bpy.context.scene.world.node_tree.nodes: skymat()
    for n,e in(("Key_Grey",.42),("Blue",.22),("Violet",.22)): bpy.data.objects[n].data.energy=e
    bpy.data.objects["Floor"].hide_render=True
