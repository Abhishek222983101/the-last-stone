"""Natural storm canyon: sculpted cliffs with photographed rock, a real overcast sky, wet ground, layered haze. The fighters keep their anime shading."""
import bpy,math,os,numpy as np
from mathutils import noise,Vector
from lib import coll,V
import mats
T=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"textures")
def img(n,data=False):
    i=bpy.data.images.load(f"{T}/{n}",check_existing=True)
    if data: i.colorspace_settings.name="Non-Color"
    return i
def rockmat(name,tex,scale,dark,wet,moss=0.):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); g=mats.G(nt); geo=g.n("ShaderNodeNewGeometry"); pos=geo.outputs["Position"]; v=g.vm("SCALE",pos,scale=scale)
    def t(k,d,vec=v): x=g.n("ShaderNodeTexImage",projection="BOX",projection_blend=.35); x.image=img(f"{tex}_{k}.jpg",d); g.put(x.inputs[0],vec); return x.outputs[0]
    v2=g.vm("ADD",g.vm("SCALE",pos,scale=scale*.23),(3.1,1.7,.4)); col=g.mix(.45,t("Diffuse",False),t("Diffuse",False,v2)); h=g.n("ShaderNodeHueSaturation"); h.inputs["Saturation"].default_value=.22; h.inputs["Value"].default_value=dark; g.put(h.inputs["Color"],col); col=h.outputs[0]
    big=g.noise(pos,.35,6); col=g.mix(g.m("MULTIPLY",big,.55),col,(.012,.015,.020,1)); col=g.mix(.35,col,(.30,.36,.46,1),"MULTIPLY") if False else col
    up=g.n("ShaderNodeSeparateXYZ"); g.put(up.inputs[0],geo.outputs["Normal"]); streak=g.noise(g.vm("MULTIPLY",pos,(2.2,2.2,.10)),1.,4); w=g.m("ADD",g.m("MULTIPLY",g.m("SUBTRACT",streak,.45,clamp=True),wet*2.2),g.m("MULTIPLY",g.m("SUBTRACT",up.outputs[2],.55,clamp=True),wet*1.6),clamp=True)
    col=g.mix(g.m("MULTIPLY",w,.55),col,(.008,.010,.013,1)); rough=g.m("SUBTRACT",g.m("ADD",g.m("MULTIPLY",t("Rough",True),.35),.50),g.m("MULTIPLY",w,.52),clamp=True); rough=g.m("MAXIMUM",rough,.34)
    hgt=g.m("ADD",t("Displacement",True),g.m("MULTIPLY",t("Displacement",True,v2),1.6)); b=g.n("ShaderNodeBump"); b.inputs["Strength"].default_value=.85; b.inputs["Distance"].default_value=.16/scale*.35; g.put(b.inputs["Height"],hgt)
    p=g.n("ShaderNodeBsdfPrincipled"); g.put(p.inputs["Base Color"],col); g.put(p.inputs["Roughness"],rough); g.put(p.inputs["Normal"],b.outputs[0]); p.inputs["Specular IOR Level"].default_value=.65; g.put(p.inputs["Coat Weight"],g.m("MULTIPLY",w,.35)); p.inputs["Coat Roughness"].default_value=.30
    # air: farther and lower means hazier
    cam=g.n("ShaderNodeCameraData").outputs["View Distance"]; z=g.n("ShaderNodeSeparateXYZ"); g.put(z.inputs[0],pos); air=g.m("SUBTRACT",1.,g.m("EXPONENT",g.m("MULTIPLY",g.m("SUBTRACT",cam,9.),-.0165))); low=g.m("MULTIPLY",g.m("SUBTRACT",1.,g.m("EXPONENT",g.m("MULTIPLY",g.m("SUBTRACT",cam,6.),-.030))),g.m("EXPONENT",g.m("MULTIPLY",g.m("ADD",z.outputs[2],4.),-.30))); f=g.m("MAXIMUM",g.m("ADD",air,g.m("MULTIPLY",low,.75),clamp=True),0.)
    e=g.n("ShaderNodeEmission"); e.name="Air"; fl=g.n("ShaderNodeValue"); fl.name="Flash"; fl.outputs[0].default_value=0; dc=g.vm("LENGTH",g.vm("MULTIPLY",g.vm("SUBTRACT",pos,(0,2.5,1.6)),(1.,.55,.8))); gl=g.m("MULTIPLY",g.m("EXPONENT",g.m("MULTIPLY",dc,-.26)),fl.outputs[0]); side=g.m("ADD",g.m("MULTIPLY",z.outputs[0],.45),.5,clamp=True)
    g.put(e.inputs[0],g.vm("ADD",(.0165,.0245,.0400),g.vm("SCALE",g.mix(side,(.030,.300,.900,1),(.330,.070,.900,1)),scale=gl))); mx=g.n("ShaderNodeMixShader"); g.put(mx.inputs[0],f); nt.links.new(p.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); o=g.n("ShaderNodeOutputMaterial"); nt.links.new(mx.outputs[0],o.inputs[0]); return m
def grid(name,nu,nv,fn,c,mat):
    X=[fn(i/(nu-1),j/(nv-1)) for i in range(nu) for j in range(nv)]; F=[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]
    me=bpy.data.meshes.new(name); me.from_pydata(X,[],F); me.materials.append(mat); me.polygons.foreach_set("use_smooth",[True]*len(F)); me.update(); o=bpy.data.objects.new(name,me); c.objects.link(o); return o
def crag(p,s=1.):
    """Broken cliff relief: big buttresses, vertical fractures, ledges, small breakup."""
    q=Vector(p)*s; a=noise.ridged_multi_fractal(q*.16,.9,2.1,5,1.,2.)*.9; w=noise.noise_vector(q*.35)*.8; r=Vector(((q.x+w.x)*.9,(q.y+w.y)*.9,(q.z+w.z)*.20)); d,_=noise.voronoi(r*.62); fr=min(.45,(d[1]-d[0])); k=noise.cell(r*.62)
    st=(q.z+w.z*.9)*.55; led=(st-math.floor(st))**3; return a*1.5+fr*1.5+k*.9-led*.55+noise.fractal(q*1.7,.8,2.,4)*.16
def build():
    c=coll("RealSet"); near=rockmat("RealRock","rock_face_03",.30,.62,1.); gr=rockmat("RealGround","dry_riverbed_rock",.34,.50,1.35); far=rockmat("RealFar","rock_face_03",.085,.70,.6)
    def wall(side,y0,y1,x0,flare,top):
        def fn(u,v):
            y=y0+(y1-y0)*u; z=-7+(top+7)*v; p=(side*x0,y,z); d=crag(p); x=x0+flare*max(0,(z+2))/10+(y-y0)*.035-d*1.1; tz=z+(noise.fractal(Vector((y*.22,side*3,0)),1.,2.,4)*3.4)*v*v; return (side*x,y+noise.noise(Vector((y*.5,z*.5,side)))*.4,tz)
        return fn
    grid("Cliff_L",230,190,wall(-1,1.5,34,6.6,2.4,13),c,near); grid("Cliff_R",230,190,wall(1,3.0,36,6.4,2.0,10.5),c,near)
    def peaks(y,h,seed,w):
        def fn(u,v):
            x=(u-.5)*w; r=noise.ridged_multi_fractal(Vector((x*.030+seed,seed*2.,0)),.9,2.1,6,1.,2.); q=h*(.30+.42*r)*(.50+.70*min(1.,abs(x)/(w*.22))); z=-8+(q+8)*v; d=crag((x,y,z*1.2),.45)*1.6; return (x,y-d*1.5+v*h*.45,z+noise.fractal(Vector((x*.3,seed,v*3)),1.,2.,4)*.6*v)
        return fn
    grid("Peaks_1",300,80,peaks(48,15,3.3,90),c,far); grid("Peaks_2",300,70,peaks(82,27,8.1,150),c,far); grid("Peaks_3",240,50,peaks(130,42,14.7,240),c,far)
    def floor(u,v):
        x=(u-.5)*40; y=-9+v*70; p=Vector((x,y,0)); z=-5.6+noise.ridged_multi_fractal(p*.18,.9,2.1,5,1.,2.)*.55+noise.fractal(p*.9,.8,2.,4)*.14+max(0,abs(x)-4.5)**1.3*.30; return (x,y,max(z,-5.05))
    grid("RealFloor",210,300,floor,c,gr)
    R=np.random.default_rng(5); import bmesh
    for i in range(46):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1); s=.18+R.random()**2.6*1.5; o_=Vector(R.random(3)*50)
        for q in bm.verts:
            d,_=noise.voronoi(q.co*.9+o_); q.co*=.72+.55*min(.8,d[1]-d[0]+.25*d[0])+noise.fractal(q.co*2.+o_,.9,2.,4)*.10; q.co.z*=.72
        me=bpy.data.meshes.new("Boulder"); bm.to_mesh(me); bm.free(); me.materials.append(near); me.polygons.foreach_set("use_smooth",[True]*len(me.polygons)); o=bpy.data.objects.new(f"Boulder{i:02d}",me); c.objects.link(o); x=(R.random()*2-1); x=math.copysign(1.6+abs(x)*4.4,x); o.location=(x,1.+R.random()**1.4*20,-5.0+s*.15); o.scale=(s,s,s); o.rotation_euler=(R.random()*.6,R.random()*.6,R.random()*6.3)
    c.hide_render=True; return c
def chunk(c,name,seed,s):
    """One natural broken stone."""
    import bmesh; k=seed%7; me=bpy.data.meshes.get(f"Chunk{k}")
    if me is None:
        o_=Vector((k*7.3,k*3.1,k*5.7)); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
        P=[Vector(np.random.default_rng(k*50+i).normal(size=3)).normalized() for i in range(11)]
        for q in bm.verts:                                              # cut by random flat planes, then roughened: fractured faces, not potatoes
            d=q.co.normalized(); r=min([1.25]+[(.62+.3*((i*37+k*11)%10)/10)/max(d@n,.02) for i,n in enumerate(P)]); q.co=d*(r+noise.fractal(d*2.6+o_,.9,2.,5)*.055)
        me=bpy.data.meshes.new(f"Chunk{k}"); bm.to_mesh(me); bm.free(); me.materials.append(bpy.data.materials["RealRock"]); me.polygons.foreach_set("use_smooth",[True]*len(me.polygons))
        try: me.set_sharp_from_angle(angle=.6)
        except Exception: pass
    o=bpy.data.objects.new(name,me); c.objects.link(o); o.scale=(s,s*.8,s*.72); return o
def debris():
    """Broken rock for flying debris, same photographed stone."""
    return bpy.data.materials["RealRock"]
def sky(on=True,turn=205,power=.075):
    w=bpy.context.scene.world; nt=w.node_tree; g=mats.G(nt)
    if not on: return
    nt.nodes.clear(); e=g.n("ShaderNodeTexEnvironment"); e.image=img("sky.hdr"); mp=g.n("ShaderNodeMapping"); mp.inputs["Rotation"].default_value=(0,0,math.radians(turn)); tc=g.n("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Generated"],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); hs=g.n("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value=.75; nt.links.new(e.outputs[0],hs.inputs["Color"])
    co=g.mix(1.,hs.outputs[0],(.62,.82,1.22,1),"MULTIPLY"); lum=g.n("ShaderNodeRGBToBW"); g.put(lum.inputs[0],hs.outputs[0]); d=g.vm("NORMALIZE",tc.outputs["Generated"]); q=g.vm("MULTIPLY",g.vm("SUBTRACT",d,(.0,.988,.155)),(1.,1.,1.5)); L=g.vm("LENGTH",q); L=g.m("ADD",L,g.m("MULTIPLY",g.m("SUBTRACT",g.noise(d,5.5,6),.5),.20))
    core=g.m("EXPONENT",g.m("MULTIPLY",g.m("MULTIPLY",L,L),-34.)); halo=g.m("EXPONENT",g.m("MULTIPLY",g.m("MULTIPLY",L,L),-7.)); fl=g.n("ShaderNodeValue"); fl.name="Flash"; fl.outputs[0].default_value=0
    gap=g.m("MULTIPLY",g.m("ADD",g.m("MULTIPLY",core,9.5),g.m("MULTIPLY",halo,1.25)),g.m("ADD",g.m("MULTIPLY",g.m("MINIMUM",lum.outputs[0],1.4),.75),.25)); gap=g.m("MULTIPLY",gap,g.m("ADD",1.,g.m("MULTIPLY",fl.outputs[0],.9))); co=g.vm("ADD",co,g.vm("SCALE",(.60,.80,1.08),scale=gap)); b=g.n("ShaderNodeBackground"); g.put(b.inputs[0],co); b.inputs[1].default_value=power; o=g.n("ShaderNodeOutputWorld"); nt.links.new(b.outputs[0],o.inputs[0])
    try: w.sun_threshold=0
    except Exception: pass
def use(on=True):
    d=bpy.data.collections; d["RealSet"].hide_render=not on
    if on:
        for n in("Ridges","Ledges","Pillar_Intact","Pillar_Shattered"): d[n].hide_render=True
        sky()
        for o in bpy.data.objects:
            if o.type=="LIGHT" and o.name in("Key_Grey","Blue","Violet"): o.data.energy={"Key_Grey":.42,"Blue":.22,"Violet":.22}[o.name]
def flash(v):
    """How strongly the clash lights up haze and cloud, 0 to 1."""
    for t in [m.node_tree for m in bpy.data.materials if m.name.startswith("Real")]+[bpy.context.scene.world.node_tree]:
        n=t.nodes.get("Flash")
        if n: n.outputs[0].default_value=v
