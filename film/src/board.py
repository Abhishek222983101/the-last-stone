"""Storyboard drafts: all 41 shots posed, lit and framed in the painted world. SH=S01,S02 picks some."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shots import *
import paint,real
from mathutils import Matrix
BL,VI,IC="1E90FF","8A2BFF","9FD0FF"; rad=math.radians
# ------------------------------------------------------------------ tools
def pt(p,c,e,r=.4,sh=False):
    l=bpy.data.lights.new("P","POINT"); l.color=mats.lin(c)[:3]; l.energy=e; l.shadow_soft_size=r; l.use_shadow=sh; o=bpy.data.objects.new("P",l); FX.objects.link(o); o.location=p; return o
def ice(d=(.05,-.93,-.36),e=.85,c=(.50,.80,1.)):
    l=bpy.data.lights.new("Ice","SUN"); l.color=c; l.energy=e; l.angle=.03; o=bpy.data.objects.new("Ice",l); FX.objects.link(o); world.aim(o,d); return o
def card(name,p,w,h,col,alpha,seed=0,scale=1.,ring=None,soft=2.,noise=.0,strength=1.,step=0):
    """Camera-facing cloud of light. ring=(radius,width) makes a shock ring. Units are half-sizes. step>0 gives painted bands."""
    m=bpy.data.materials.new("Card"); m.use_nodes=True; m.surface_render_method="BLENDED"; nt=m.node_tree; nt.nodes.clear(); g=mats.G(nt); tc=g.vm("MULTIPLY",g.vm("SUBTRACT",g.n("ShaderNodeTexCoord").outputs["UV"],(.5,.5,0)),(2,2,0)); d=g.vm("LENGTH",tc)
    n=g.noise(g.vm("ADD",g.vm("MULTIPLY",tc,(w*scale,h*scale,1)),(seed*3.7,seed*1.9,seed)),1.,5); d2=g.m("ADD",d,g.m("MULTIPLY",g.m("SUBTRACT",n,.5),noise))
    if ring: q=g.m("DIVIDE",g.m("SUBTRACT",d2,ring[0]),ring[1]); a=g.m("EXPONENT",g.m("MULTIPLY",g.m("MULTIPLY",q,q),-1.))
    else: a=g.m("POWER",g.m("SUBTRACT",1.,d2,clamp=True),soft)
    if noise: a=g.m("MULTIPLY",a,g.m("MULTIPLY",g.m("SUBTRACT",n,.26,clamp=True),2.6),clamp=True)
    edge=g.m("MULTIPLY",g.m("SUBTRACT",1.,d),6.,clamp=True); a=g.m("MULTIPLY",a,edge)
    if step: a=g.m("ADD",g.m("MULTIPLY",a,.35),g.m("MULTIPLY",g.m("DIVIDE",g.m("FLOOR",g.m("ADD",g.m("MULTIPLY",a,step),.5)),step),.65))
    a=g.m("MULTIPLY",a,alpha,clamp=True); e=g.n("ShaderNodeEmission"); e.inputs[0].default_value=mats.lin(col); e.inputs[1].default_value=strength; t=g.n("ShaderNodeBsdfTransparent"); mx=g.n("ShaderNodeMixShader"); g.put(mx.inputs[0],a); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); o_=g.n("ShaderNodeOutputMaterial"); nt.links.new(mx.outputs[0],o_.inputs[0])
    R3=cam.matrix_world.to_3x3(); x,y=R3@Vector((1,0,0)),R3@Vector((0,1,0)); P=Vector(p); me=bpy.data.meshes.new(name); me.from_pydata([P-x*w-y*h,P+x*w-y*h,P+x*w+y*h,P-x*w+y*h],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[i],"uv",c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; me.materials.append(m); o=bpy.data.objects.new(name,me); FX.objects.link(o); o.visible_shadow=False; return o
def glow(p,r,c,a=.8,k=2.2): return card("Glow",p,r,r,c,a,soft=k)
def mist(p,w,h,c="5B6E8C",a=.5,seed=1,sc=.35): return card("Mist",p,w,h,c,a,seed,sc,soft=1.1,noise=.9,step=4)
def shockring(p,r,wd,c,a=.8,seed=2): return card("Ring",p,r*1.5,r*1.5,c,a,seed,1.2/r,ring=(.66,wd),noise=.16,step=4)
def rain(seed,lean=-.34,dens=1.,near=1.,pull=None,push=None,col=("8CA6CC","BDD2F0","D6E6FF")):
    """Three depths of wind-driven rain. pull/push=(point,radius,strength) bends the drops toward or away from it."""
    show(Rain=False); Q=np.random.default_rng(900+seed); tx=cam.data.sensor_height/2/cam.data.lens; asp=1080/1920; mw=cam.matrix_world; rt=V(*(mw.to_3x3()@Vector((1,0,0)))); up=V(*(mw.to_3x3()@Vector((0,1,0)))); wd=(mw.to_3x3().inverted()@Vector((0,0,-1))); dn=rt*wd.x+up*wd.y; dn=dn/np.linalg.norm(dn) if np.linalg.norm(dn)>.25 else -up
    for nm,n,d0,d1,L,w,hx,al in(("Far",520,9,20,.055,.00075,col[0],.30),("Mid",180,4.2,9,.12,.00115,col[1],.28),("Near",int(18*near),1.1,2.6,.34,.0032,col[2],.12)):
        X=[];F=[]
        for i in range(int(n*dens)):
            d=d0+(d1-d0)*Q.random(); u,v,g1,g2=(Q.random()*2.5-1.25)*tx*asp*d,(Q.random()*2.4-1.2)*tx*d,Q.random(),Q.normal(); p=V(*(mw@Vector((u,v,-d)))); f=rt*(lean+.05*g2)+dn; f/=np.linalg.norm(f)
            for q_,sg in((pull,-1),(push,1)):
                if q_ is None or nm=="Near": continue
                c=mw.inverted()@Vector(q_[0]); s2=np.array([u/d-c.x/-c.z,v/d-c.y/-c.z])*-c.z; r_=np.linalg.norm(s2)+1e-6; b=q_[2]*math.exp(-(r_/q_[1])**2)
                f=f*(1-min(b,1))+(rt*s2[0]+up*s2[1])/r_*sg*b*1.4; f/=np.linalg.norm(f)+1e-9
            l=L*(.6+.9*g1)*tx*d; ww=w*tx*d*(.7+.7*g1); sd=np.cross(f,V(*cam.location)-p); sd/=np.linalg.norm(sd)+1e-9; a,b_=p-f*l,p+f*l; c=len(X); X+=[a-sd*ww*.15,a+sd*ww*.15,b_+sd*ww,b_-sd*ww]; F.append((c,c+1,c+2,c+3))
        if X: o=obj("Rain"+nm,X,F,FX,flat(hx,al,1.,0),False); o.visible_shadow=False
def ribbon(P,w,mat,peak=.8,name="Ribbon"):
    """Tapered stroke along points, always facing the lens."""
    X=[];F=[];n=len(P); P=[V(*p) for p in P]
    for i,p in enumerate(P):
        d=P[min(i+1,n-1)]-P[max(i-1,0)]; e=np.cross(d,V(*cam.location)-p); e/=np.linalg.norm(e)+1e-9; t=i/(n-1); ww=w*(min(t/peak,1)**1.4 if t<peak else max(0,(1-t)/(1-peak))**.6); X+=[p-e*ww,p+e*ww]
        if i<n-1: F.append((2*i,2*i+1,2*i+3,2*i+2))
    o=obj(name,X,F,FX,mat,False); o.visible_shadow=False; return o
def trail(P,w,c,core): ribbon(P,w,flat(c,None,1.,0)); ribbon([V(*p)+(V(*cam.location)-V(*p))*.004 for p in P],w*.42,flat(core,None,1.,0))
def curve(a,b,c,n=24): return [V(*a)*(1-t)**2+V(*b)*2*t*(1-t)+V(*c)*t*t for t in np.linspace(0,1,n)]
def stones(ctr,rad,n,seed,s0=.03,s1=.25,hollow=0.,mat="RealRock"):
    Q=np.random.default_rng(seed)
    for i in range(n):
        d=Q.normal(size=3); d/=np.linalg.norm(d); o=real.chunk(FX,"Stone",i+seed,s0+(s1-s0)*Q.random()**2.4); o.location=V(*ctr)+d*V(*rad)*(hollow+(1-hollow)*Q.random()**.6); o.rotation_euler=Q.random(3)*6.28
def slab(p,s,rot,seed,edge=None):
    o=real.chunk(FX,"Slab",seed,1.); o.location=p; o.scale=s; o.rotation_euler=rot
    if edge: q=o.copy(); q.data=o.data.copy(); FX.objects.link(q); q.data.materials.clear(); q.data.materials.append(flat(edge,None,1.,0)); outline(q,.045/max(s),bpy.data.materials.get("EdgeHull_"+edge) or hull(edge)); q.modifiers["Ink"].use_rim=False; q.name="SlabEdge"; q.data.materials[0]=bpy.data.materials.get("Clear") or clearm()
    return o
def clearm():
    m=bpy.data.materials.new("Clear"); m.use_nodes=True; m.surface_render_method="BLENDED"; nt=m.node_tree; nt.nodes.clear(); t=nt.nodes.new("ShaderNodeBsdfTransparent"); o=nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(t.outputs[0],o.inputs[0]); return m
def hull(c):
    m,g=mats.new("EdgeHull_"+c); m.use_backface_culling=True; mats.finish(g,mats.lin(c),0.,bw=1.); return m
def bands(ctr,ax,r,n,c="9440FF",seed=1,brk=0.,w=.035):
    """Violet grip: tilted hoops round a body; brk opens them into flying arcs."""
    Q=np.random.default_rng(seed); x,y,z=frame(ax)
    for i in range(n):
        o=V(*ctr)+z*((i+.5)/n-.5)*r*2.4; tl=Q.normal(size=2)*.28; R_=r*(.85+.3*Q.random()); parts=3 if brk else 1
        for k in range(parts):
            a0=6.283*k/parts+Q.random(); a1=a0+(6.283/parts)*(.55 if brk else .97); mid=(a0+a1)/2; off=(x*math.cos(mid)+y*math.sin(mid))*brk*(.6+Q.random())
            P=[o+off+(x*math.cos(a)+y*math.sin(a))*R_+z*(math.cos(a)*tl[0]+math.sin(a)*tl[1])*R_ for a in np.linspace(a0,a1,30)]; ribbon(P,w,flat(c,None,1.,0),.5); ribbon([p+(V(*cam.location)-p)*.004 for p in P],w*.36,flat("F0DCFF",None,1.,0),.5)
def orb(p,r):
    glow(p,r*4.2,"6A1FE0",.75,2.4); glow(p,r*2.2,"A866FF",.9,1.6)
    me=bpy.data.meshes.new("Orb"); import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=r); bm.to_mesh(me); bm.free(); me.materials.append(flat("F4E6FF",None,1.,0)); o=bpy.data.objects.new("Orb",me); FX.objects.link(o); o.location=p; o.visible_shadow=False
def aim2(p,at,mm,roll=0): look(p,at,mm,roll=roll)
def gone(r): r.location=AWAY
def wallx(y,z,side=1):
    """x of the cliff face at height z."""
    o=bpy.data.objects["Cliff_R" if side>0 else "Cliff_L"]; h,l,n,_=o.ray_cast(Vector((0,y,z)),Vector((side,0,0))); return l.x if h else side*6.4
def flamecone(tip,tail,r,n,mat,seed,L=1.2):
    tip,tail=V(*tip),V(*tail); d=tail-tip; D=np.linalg.norm(d); d/=D; x,y,_=frame(d); Q=np.random.default_rng(seed); P=[]
    for i in range(n): t=Q.random()**.8; a=Q.random()*6.28; rr=r*(.25+.9*t); P.append(flame(tip+d*D*t+(x*math.cos(a)+y*math.sin(a))*rr,d+(x*math.cos(a)+y*math.sin(a))*.22,L*(.7+.9*Q.random()),r*(.16+.20*Q.random()),i))
    return fobj("Cone",merge(P),mat)
KEPT={}
def solid(rig,c):
    """One flat silhouette for an impact drawing. base() puts the real materials back."""
    for o in bpy.data.collections[rig].objects:
        if o.type=="MESH":
            KEPT.setdefault(o.name,[m for m in o.data.materials])
            for i,m in enumerate(o.data.materials):
                if m and m.name!="Ink": o.data.materials[i]=flat(c,None,1. if c=="FFFFFF" else 0.,0)
def base(ledges=False,crat=False):
    for n,L in KEPT.items():
        for i,m in enumerate(L): bpy.data.objects[n].data.materials[i]=m
    KEPT.clear()
    clear(); normal(); paint.use(); mats.dial(FogMax=0); paint.sky(); real.flash(0); show(Ledges=ledges,Crater=crat,Rubble=crat,Rain=False)
    for o in bpy.data.objects:
        if o.name.startswith(("Fighter_A_Flame","Ledge_")): o.hide_render=False
    world.lights((.1,.7,-.7),(-.85,.5,-.05),(.85,.5,-.05))
def key(k=None,b=None,v=None): world.lights(k or (.1,.7,-.7),b,v)
def bw_on(ground="w"):
    """Pure two-tone frame: nothing behind the bodies but paper or ink."""
    bpy.data.collections["RealSet"].hide_render=True; S.world.node_tree.nodes.clear(); impact()
    if ground=="k": ink(1.); bg((0,0,0)); mats.dial(InkBW=1)
def hand_curl(side,a,th=0): return {**{f"f{i}{j}.{side}":(-a*(1 if j=="a" else 1.15),0,0) for i in range(4) for j in "ab"},f"tha.{side}":(-th,0,0),f"thb.{side}":(-th,0,0)}
def crater_low(x,y):
    crater((x,y)); bpy.data.objects["Crater_Rim"].location.z=-5.05; bpy.data.objects["Rubble"].location.z=-2.15
# ------------------------------------------------------------------ Act I: threat
def eye(open_=0.):
    base(); setA("stand",(-3,0,0),60); gone(B); m=A.matrix_world@A.pose.bones["head"].matrix@A.data.bones["head"].matrix_local.inverted(); p=m@Vector((.125,-.60,2.83)); n=(m.to_3x3()@Vector((1,-.42,.05))).normalized(); look(p+n*(.62-.10*open_),p,85,roll=-4); ink(.35); show(RealSet=False); return p,n
def S01():
    eye(); world.lights((-.8,.35,-.45),(-.1,.9,.75),None); bg(mats.lin("0A0E16")); rain(3,-.2,.5,.6)
def S02():
    base(True); setA("stand",(-2.05,-.35,.03),50,{"toe.L":(-10,0,0)}); gone(B); f=wp(A,"toe.L"); aim2(f+Vector((.62,-1.35,.10)),f+Vector((.02,.02,.10)),50,3); ink(.7); ice(); pt(f+Vector((-.5,.3,.3)),BL,14); key((.3,.6,-.7),(-.9,.3,-.1),None)
    for k,(a,l) in enumerate(((-.3,.55),(.35,.62),(1.1,.42),(-1.1,.38))): d=V(math.sin(a),-math.cos(a),0); P=[V(*f)+d*(.05+l*t)+V(.05*math.sin(9*t+k),.03*math.cos(11*t+k),-.055-.10*t*t) for t in np.linspace(0,1,14)]; ribbon(P,.007,flat("000000",None,0.,0),.15)
    stones(f+Vector((.05,-.25,-.10)),(.42,.25,.12),20,4,.008,.040); paint.sky((.3,.9,.1),.8); rain(2)
def S03():
    base(); setB("cast",(0,0,0),-35,{"arm.L":(-74,-20,-10),"fore.L":(-34,0,0),"hand.L":(28,0,0),**hand_curl("L",16,8)}); gone(A); h=wp(B,"hand.L"); aim2(h+Vector((-.42,-1.30,.05)),h+Vector((.05,.03,.09)),70); ink(.6); paint.sky((.35,.9,.3),1.1,1.3); pt(h+Vector((0,-.05,.18)),VI,9); pt(h+Vector((1.5,2.5,.2)),VI,120); key((.2,.7,-.7),None,(.8,.4,.1)); stones(h+Vector((.03,.05,.33)),(.46,.35,.34),30,7,.010,.052); glow(h+Vector((0,.30,.10)),.62,VI,.6)
    Q=np.random.default_rng(3); P=[]
    for i in range(60): q=V(*h)+Q.normal(size=3)*V(.34,.25,.34)+V(0,0,.25); P.append(shard(q-V(0,0,.010),q+V(0,0,.016),.0045,i,flat=1.))
    fobj("HungDrops",merge(P),flat("DCEBFF",None,1.,0))
def S04(after=False):
    base(True); setA("stand",(-2.15,-.4,0.05),52,{"head":(-14,0,0),"neck2":(-6,0,0)} if not after else {"head":(-10,0,0),"spine":(20,0,0),"arm.L":(-6,-16,0),"wing1.L":(0,40,50)}); setB("stand",(2.35,.9,3.35),-48,{"head":(16,0,0)} if not after else {"head":(22,0,0),"spine":(10,0,4),"arm.R":(-24,8,0),"fore.R":(-70,0,0)}); look((.1,-10.4,1.0),(.05,1.,2.55),28); paint.sky((-.02,.985,.17),1.15,1.05); ice(); pt((-4.2,3.4,.6),BL,420); pt((4.6,4.6,4.2),VI,420); pt((-1.6,2.6,-3.4),BL,120); mist((-1,8,-2.6),7,1.8,"3E5273",.5,3); mist((2,14,.4),9,2.0,"54698C",.40,5); rain(4)
# ------------------------------------------------------------------ Act II: trades
def S05():
    base(True); setA("roar",(-.55,.2,2.7),24,{"arm.L":(40,-10,0),"arm.R":(40,10,0),"wing1.L":(0,22,-4),"wing1.R":(0,-22,4),"thigh.L":(34,0,0),"thigh.R":(46,0,0),"shin.L":(30,0,0),"shin.R":(20,0,0),"head":(-26,0,0),"tail1":(-26,0,0),"tail2":(-24,0,0),"jaw":(18,0,0)},-30); gone(B); aim2((.95,-5.0,-.9),(-.30,.3,3.35),21,9); paint.sky((-.17,.80,.62),1.25,1.); ice((.1,-.7,-.7)); pt((-1.0,-.2,.9),BL,240); pt((-3.5,2.5,2),BL,700); pt((3.4,5,2),BL,500); trail(curve((-1.5,.9,-.1),(-1.1,1.0,1.6),(-.7,.9,3.6)),.30,BL,"DDF4FF"); trail(curve((-1.0,.7,-.1),(-.7,1.0,1.4),(-.5,.9,3.4)),.16,BL,"DDF4FF")
    stones((-1.0,-.7,.5),(2.0,1.1,1.3),44,3,.04,.36); slab((-2.0,-1.3,1.3),(.34,.3,.5),(.4,1,.2),3); slab((.35,-1.6,.35),(.30,.24,.42),(1.4,.3,.6),5); mist((-1.0,-.5,.05),2.3,.8,"6C86B4",.8,2,.9); rain(5)
def S06():
    base(); setA("dive",(2.2,14.4,1.0),0,{"spine":(4,0,0),"chest":(0,0,0),"arm.R":(26,18,0),"arm.L":(26,-18,0),"fore.R":(-20,0,0),"wing1.L":(0,-12,26),"wing1.R":(0,12,-26),"neck1":(-26,0,0),"neck2":(-24,0,0),"head":(-22,0,0),"tail1":(-6,0,0)},66); gone(B); aim2((-2.7,12.0,.35),(2.2,12.6,1.45),22,-8); paint.sky((.99,-.1,.45),1.,1.2); pt((3.9,15.4,1.6),BL,500); pt((4.4,11.0,-1.5),BL,500); key((.8,-.2,-.6),(-.1,-.9,-.05),None); ice((-.7,.5,-.5)); Q=np.random.default_rng(6)
    for i in range(46): y=9.+Q.random()*8.5; z=-1.8+Q.random()*6.; x=-1.4+Q.random()*2.6; L=1.0+Q.random()*2.2; ribbon([(x,y+L*t,z) for t in np.linspace(1,0,8)],.008+.014*Q.random(),flat("AFC6E8",.34,1.,0),.5)
    for k,(z,x) in enumerate(((2.05,2.0),(1.5,1.8),(.95,2.4))): trail([(x,15.4+5*(1-t),z+.2*math.sin(4*t+k)) for t in np.linspace(0,1,20)],.10,BL,"DDF4FF")
    slab((-1.3,14.0,-.9),(.36,.75,.32),(.3,.2,.5),3); slab((-1.35,11.7,2.0),(.22,.55,.22),(.5,.2,.1),5); rain(6,1.6)
def S07():
    base(); setB("cast",(1.55,.0,2.3),158,{"head":(-12,0,0),"arm.L":(-86,-46,0),"arm.R":(-64,50,0),"hand.R":(-30,0,0)}); setA("dive",(-1.75,8.6,-1.5),26,{"spine":(4,0,0),"chest":(0,0,0),"arm.R":(-40,40,0),"arm.L":(-40,-40,0),"wing1.L":(0,-10,8),"wing1.R":(0,10,-8),"neck1":(-26,0,0),"neck2":(-20,0,0),"head":(-18,0,0)},48); aim2((1.6,-4.3,4.5),(-.15,4.0,1.0),29,4); paint.sky((-.1,.98,.10),1.,1.); ice(); pt((1.0,2.0,3.4),VI,300); pt((4.4,7.,2.6),VI,900); pt((-1.75,7.6,.6),BL,260)
    for i,(p,s,r_) in enumerate((((-1.75,4.2,2.9),(.62,.42,.85),(.3,.4,.2)),((-.35,6.4,3.35),(.85,.5,1.05),(.2,-.5,.5)),((2.75,5.2,1.0),(.62,.5,.9),(-.3,.3,.9)))): slab(p,s,r_,i+2,"B070FF"); glow(V(*p)+V(0,.6,0),1.5,VI,.45); stones(V(*p)-V(0,0,.9),(.5,.4,.8),12,i*7+2,.02,.10)
    rain(7)
def S08():
    base(); setA("strike",(-.35,.5,1.0),62,{"arm.R":(-50,40,10),"fore.R":(-70,0,0),"spine":(20,0,24),"chest":(14,0,26),"neck1":(20,0,-10),"neck2":(10,0,-10),"head":(-26,0,-14)},34,-14); gone(B); aim2((1.25,-7.2,1.0),(.75,.3,2.05),28,-8); paint.sky((.15,.98,.18),1.1); ice(); c=V(1.05,-.1,2.35); pt(c+V(-.3,-.4,.2),BL,160); pt((3.6,5,2),BL,900); burst(c,.2,2.0,34,M["fx_blue"],8,.030,(0,1,0)); burst(c,.1,.7,18,flat("FFFFFF",None,1.,0),4,.030,(0,1,0))
    Q=np.random.default_rng(2)
    for i in range(11): a=Q.random()*6.28; r_=.55+Q.random()*1.3; slab(c+V(math.cos(a)*r_*.9+.45,-.7+Q.random()*1.2,math.sin(a)*r_),V(.34,.28,.42)*(.5+.9*Q.random()),Q.random(3)*6,i)
    stones(c+V(.3,-.4,0),(1.9,1.2,1.8),80,9,.012,.12); slab((1.45,-4.2,.35),(.30,.24,.34),(1,.3,2),4); mist(c+V(.4,.9,0),2.2,1.8,"6E88B4",.6,4,.7); rain(8,.9)
def S09():
    base(); setB("slip",(0,0,0),-20,{}); h=wp(B,"head","head"); setA("strike",(0,0,0),80); look(h+Vector((-.12,-1.95,.06)),h+Vector((-.03,.02,.10)),85,roll=5); put(A,"fing2.R",h+Vector((-.215,-.200,.110))); ink(.6); key((.5,.7,-.6),(.95,.2,-.1),(-.9,-.4,.0)); paint.sky((.03,.99,.21),1.25,.9); ice(); pt(h+Vector((-.8,.6,.2)),BL,30); pt((5,5,3),VI,900); rain(9,-.5,1.,.6)
def S10():
    base(); setA("roar",(-.45,14.,11.2),0,{"arm.L":(-20,-60,0),"arm.R":(-20,60,0),"wing1.L":(0,-26,-4),"wing1.R":(0,26,4),"wing2.L":(0,-20,0),"wing2.R":(0,20,0),"thigh.L":(20,0,0),"thigh.R":(34,0,0),"shin.L":(30,0,0),"shin.R":(24,0,0),"head":(18,0,0),"neck1":(14,0,0),"neck2":(18,0,0),"tail1":(-20,0,0)},16); setB("stand",(1.15,-.6,-.5),172,{"head":(-44,0,0),"neck":(-16,0,0),"arm.L":(12,-20,0),"tail1":(20,0,20),"tail2":(20,0,24),"tail3":(10,0,24)}); aim2((.55,-4.6,-.75),(.15,3.4,2.9),28); d=V(-.45,14,12.8)-V(*cam.location); d/=np.linalg.norm(d); paint.sky(tuple(d),1.35,.62); ice((.0,-.75,-.65)); pt((-.45,15.4,12.5),BL,700); key(None,(-.6,.4,-.6),(.85,.5,-.05)); pt((1.6,.6,1.),VI,40); rain(10)
def S11():
    base(True); setB("cast",(2.3,.8,3.3),-20,{"head":(-34,0,0),"neck":(-10,0,0),"arm.L":(-140,-22,0),"hand.L":(-44,0,0)}); gone(A); h=wp(B,"hand.L"); aim2((1.15,-3.9,7.7),(2.2,.6,4.75),30,-6); wall(h+Vector((-.25,-.15,.62)),(-.15,-.35,.90),1.25,3); pt(h+Vector((0,-.2,.2)),VI,90); pt((4.2,3.5,1.),VI,500); pt((1,3,-3),VI,700); glow(h+Vector((0,-.2,.2)),.9,"B78CFF",.6); paint.sky((.2,.9,-.3),1.); ice((-.1,-.6,-.8)); rain(11,-.2)
def S12():
    base(); setB("cast",(1.15,.2,-.2),-70,{"arm.L":(-104,-8,-20),"hand.L":(-40,0,0),"head":(-22,0,0)}); setA("dive",(0,0,0),74); put(A,"fing2.R",(.25,-.15,2.45)); look((.15,-6.7,.8),(-.05,0,2.25),27,roll=-4); ct=V(.28,-.12,2.3); wall(ct+V(.12,0,-.1),(.75,-.25,-.6),1.25,3,.75,ct); bw_on(); world.lights((.5,.5,-.7),None,None); burst(ct+V(0,-.25,0),.1,.62,26,flat("FFFFFF",None,1.,0),5,.035,(0,1,0)); speedlines(ct,120,.50); rocks((.1,1.6,2.1),(2.6,.6,2.8),34,6,.03,.17)
def S13():
    base(); c=V(-.5,9.,1.6); setA("dive",(-1.6,9.,1.0),74,{"arm.R":(-60,20,10)}); setB("slip",(3.5,8.6,2.1),-60,{"spine":(24,0,0),"arm.L":(-60,-30,0),"arm.R":(-70,30,0),"thigh.L":(-60,0,0),"thigh.R":(-40,0,0),"head":(24,0,0)},-30,24); aim2((.2,-7.2,.2),(.3,9.,2.3),25,5); paint.sky((-.03,.985,.17),1.35,1.15); ice(); shockring(c,3.0,.10,"9DB4DA",.95,4); shockring(c+V(0,.3,0),1.7,.09,"B78CFF",.8,2); pt(c,VI,1500); pt((4.6,9,2.),VI,1300); pt((-4.,8,1.),BL,700); real.flash(.5); mist(c+V(0,.6,-1.2),4.5,1.6,"6C80AA",.75,3,.5)
    Q=np.random.default_rng(13); P=[]
    for i in range(80): a=Q.random()*6.28; r_=.6+Q.random()*3.; q=c+V(math.cos(a)*r_,-1+Q.random()*2,math.sin(a)*r_*.9); P.append(shard(q,q+V(math.cos(a),0,math.sin(a))*(.12+.3*Q.random()),.05,i))
    fobj("GlassRain",merge(P),flat("C79BFF",None,1.,0)); trail([(-.2+3.3*t,8.8,1.7+.9*t+.15*math.sin(5*t)) for t in np.linspace(0,1,20)],.13,VI,"F0DCFF"); stones(c,(3,1.5,2.6),40,3,.03,.22,.4); rain(13,-.3)
def S14():
    base(); y,z=9.2,1.1; wx=wallx(y,z+.8); setB("slip",(wx-.75,y,z),-78,{"spine":(14,0,0),"thigh.L":(-70,-10,0),"shin.L":(80,0,0),"thigh.R":(-30,14,0),"shin.R":(70,0,0),"arm.L":(-30,-60,0),"arm.R":(20,60,0),"head":(14,0,0),"tail1":(30,0,0),"tail2":(30,0,24),"tail3":(20,0,30)}); gone(A); aim2((wx-4.4,y-.9,z+.75),(wx-.6,y+.55,z+1.25),32,-9); paint.sky((.9,-.3,.4),1.); key((.6,.3,-.7),None,(-.3,.9,-.1)); pt((wx-1.1,y+.8,z+1.2),VI,120); pt((wx-1.8,y+3.4,z+1.8),VI,260); ice((.5,-.7,-.5))
    P=[(wallx(yy,z+1.0+.13*(yy-y))-.10,yy,z+1.0+.13*(yy-y)+.05*math.sin(yy*5)) for yy in np.linspace(y+6,y+.15,60)]; ribbon(P,.13,flat("05060C",None,0.,0),.93); ribbon([p+V(-.03,0,0) for p in map(lambda q:V(*q),P)],.045,flat("C79BFF",None,1.,0),.95)
    e=V(*P[-1]); burst(e+V(-.1,0,0),.1,.9,26,M["fx_violet"],5,.022); stones(e+V(-.4,.9,-.1),(.5,1.5,.7),60,5,.012,.13); mist(e+V(-.3,1.6,0),1.8,.9,"6B74A4",.6,5,.9); rain(14,.7)
def S15():
    base(); setA("struck",(.35,4.4,.55),30,{"wing1.L":(0,10,40),"wing1.R":(0,-20,-30)}); setB("palm",(0,0,0),180,{"hand.L":(-6,0,0),"fore.L":(-14,0,0),**hand_curl("L",66,44)}); put(B,"hand.L",(-.22,-1.1,1.30)); h=V(*wp(B,"hand.L")); aim2(h+V(-.36,-.98,.26),h+V(.20,1.5,.42),31,4); paint.sky((.16,.97,.17),1.1,1.); ice(); c=V(*wp(A,"chest")); bands(c+V(0,-.1,-.1),(0,.15,1),1.05,5,seed=3,w=.05); pt(c+V(0,-1.6,0),VI,200); pt((4.4,7,2),VI,1100); pt((-4.4,7,1),VI,900); pt(h+V(-.2,-.1,.3),VI,6); glow(c+V(0,.8,0),2.6,VI,.6); glow(h+V(.05,.25,.02),.42,VI,.55); ink(.7); rain(15)
def S16():
    base(); setA("struck",(-.1,1.2,.35),74,{"arm.L":(-60,-50,0),"thigh.L":(-60,0,0),"wing1.R":(0,-20,-10)},-16,8); gone(B); aim2((.45,-5.7,.9),(.0,1.2,2.0),29,8); c=V(*wp(A,"chest")); paint.sky((.17,.97,.17),1.35,1.25); ice(); bands(c,(.1,.1,1),1.0,4,seed=6,w=.045); pt(c+V(.2,-1.3,.3),VI,200); pt((4.6,5,2),VI,1300); pt((-4.6,5,1),BL,500); Q=np.random.default_rng(16)
    for i in range(12): a=Q.random()*6.28; r_=1.0+Q.random()*1.2; slab((-1.0+math.cos(a)*r_*.8,2.3+Q.random()*.8,2.0+math.sin(a)*r_*1.5),V(.30,.28,.42)*(.5+.8*Q.random()),Q.random(3)*6,i)
    slab((-1.15,2.9,-3.0),(.75,.7,3.3),(0,0,.4),2); slab((-.75,3.2,6.6),(.72,.7,2.5),(.10,.22,.9),5); stones((-.9,1.4,2.),(1.8,1.,2.2),80,8,.012,.13); mist((-1.1,2.6,2.),1.9,2.,"8E9DC4",.75,6,.7); trail([(-3.6+3.3*t,1.2,2.5-.2*t) for t in np.linspace(0,1,16)],.10,VI,"F0DCFF"); rain(16,-.8)
def S17():
    base(); setA("roar",(-.1,.6,.4),14,{"head":(-4,0,0)}); gone(B); aim2((.75,-4.4,1.0),(.0,.3,2.55),25,-5); c=V(*wp(A,"chest")); paint.sky((.0,.985,.17),.9,1.); P=[]; Q=np.random.default_rng(17)
    for i in range(170): a=Q.random()*6.28; r_=.35+Q.random()*.9; d=V(math.cos(a),.35,math.sin(a)+.35); P.append(flame(c+d*r_*V(1,.6,1)+V(0,.45,0),d,.8+Q.random()*1.3,.10+.14*Q.random(),i))
    fobj("Flare",merge(P),M["a_flame"]); bands(c,(0,.1,1),1.0,5,seed=9,brk=1.0,w=.05); glow(c+V(0,1.2,0),3.2,BL,.8); pt(c+V(0,-1.5,.6),BL,260); pt((-4.4,4,1),BL,1600); pt((4.6,5,1),BL,1600); pt((0,3,-4),BL,900); real.flash(.4); rain(17,-.2,1.,1.,None,(c,2.4,.9))
def S18():
    base(); setA("snarl",(0,0,0),0,{"head":(-6,0,0),"neck1":(4,0,0),"neck2":(8,0,0),"jaw":(30,0,0)}); gone(B); h=(wp(A,"head")+wp(A,"jaw"))/2; aim2(h+Vector((.12,-1.02,-.02)),h+Vector((0,.2,.05)),34,4); ink(.6); paint.sky((0,.98,.2),.8); key((.2,.6,-.75),(.6,.7,.2),(-.6,.7,.2)); m=wp(A,"head","head").lerp(h,.40)+Vector((0,-.02,-.06)); glow(m,.34,"0B5CFF",.95,1.5); glow(m+Vector((0,-.02,0)),.20,"8FE0FF",1.,1.3); glow(m+Vector((0,-.03,0)),.10,"FFFFFF",1.,1.); pt(m+Vector((0,-.25,0)),BL,9); pt((-4,4,2),BL,500); pt((4,4,2),BL,500)
    Q=np.random.default_rng(18); P=[]
    for i in range(70): d=Q.normal(size=3); d[1]=-abs(d[1])*.6; d/=np.linalg.norm(d); q=V(*m)+d*(.22+.5*Q.random()); P.append(shard(q,q-d*(.02+.045*Q.random()),.0035,i,flat=1.))
    fobj("Embers",merge(P),flat("9FE4FF",None,1.,0)); rain(18,-.2,.7,.5,(m,.8,.8))
def S19():
    base(); setA("breath",(-2.3,0,0),74); setB("palm",(1.25,-.1,.55),-82,{"hand.L":(-74,0,0)}); j=(wp(A,"jaw")+wp(A,"head"))*.5; pm=wp(B,"hand.L"); q=pm+Vector((-.22,0,0)); look((-.25,-7.9,1.5),(-.35,0,2.35),32,roll=-3); key((.35,.8,-.7),(.95,.35,-.15),(-.9,.3,-.05)); paint.sky((.02,.985,.15),.8,.9); ice()
    j=V(*j); q=V(*q); stream([j,j*.6+q*.4+V(0,0,-.05),q+V(-.25,0,-.05),q],.09,.24,60,M["a_flame"],2); stream([q+V(-.05,0,0),q+V(.02,0,.5),q+V(-.35,.1,1.5),q+V(.5,.5,2.6)],.24,.42,78,M["a_flame"],5,1.5,"Bent",.35,True); burst(q+V(.08,0,0),.12,.55,18,M["fx_violet"],3,.035,(1,0,0)); wall(q+V(.12,0,0),(-1,0,0),.62,2); pt((-1.6,1.4,3),BL,260); pt((-4.6,4.5,1),BL,1900); pt((1.2,3.2,5.2),BL,900); pt((4.7,5,1),VI,1500); pt((0,2,-3.8),BL,600); real.flash(.45); rain(19)
def S20():
    """New: it walks up the fire. We are the dragon."""
    base(); y=15.; setB("palm",(1.0,y,.75),-88,{"arm.L":(-88,0,-30),"hand.L":(-66,0,0),"spine":(20,0,-10),"head":(-8,0,6)},16); gone(A); h=V(*wp(B,"hand.L")); aim2((-2.6,y-.42,2.15),(1.0,y+.05,1.95),31,-5); paint.sky((.99,0,.3),1.); key((.6,.3,-.7),(.5,.8,.1),(.5,-.8,.1)); Q=np.random.default_rng(20); P=[]
    for i in range(170):
        a=Q.random()*6.283; s=Q.random(); r0=.50+1.0*s+.35*Q.random(); p=h+V(-.15+1.9*s,math.cos(a)*r0,math.sin(a)*r0*1.25); d=V(.55,math.cos(a)*1.,math.sin(a)*1.1); P.append(flame(p,d,.8+Q.random()*1.2,.06+.11*s,i))
    fobj("SplitFire",merge(P),M["a_flame"]); stream([V(-2.35,y-.20,1.35),V(-1.7,y-.10,1.55),h+V(-.8,-.02,-.10),h+V(-.10,0,0)],.03,.12,26,M["a_flame"],4,.34,"In",.7); burst(h+V(-.08,0,0),.10,.62,26,flat("FFFFFF",None,1.,0),4,.014,(1,0,0)); burst(h+V(-.05,0,0),.12,.95,24,M["fx_violet"],7,.020,(1,0,0)); pt(h+V(-.5,0,.2),BL,30); pt((2.5,y+1.6,2),BL,500); pt((2.5,y-1.6,2),BL,500); pt((3.4,y,4),VI,300); rain(20,-.1,.6)
def S20b():
    """New: the palm shuts the jaw."""
    base(); setA("breath",(0,0,0),70,{"jaw":(3,0,0),"head":(-12,0,0),"neck1":(6,0,0),"neck2":(2,0,0)}); m=wp(A,"head"); setB("palm",(0,0,0),-96,{"hand.L":(-40,0,0),"arm.L":(-60,0,-34),"head":(6,0,10)}); put(B,"hand.L",m+Vector((.03,-.06,-.12))); aim2(m+Vector((.15,-2.5,.0)),m+Vector((.22,0,.02)),44,-6); ink(.75); key((.3,.7,-.7),(.9,.4,-.05),(-.9,.3,0)); paint.sky((.05,.99,.25),1.2,.9); ice(); pt(m+Vector((-.3,-.6,-.1)),BL,14); pt((4.6,5,3),VI,1100); pt((-4.6,5,2),BL,900); k=V(*m)+V(.02,-.10,-.05)
    P=[]; Q=np.random.default_rng(21)
    for i in range(46): a=Q.random()*6.28; d=V(-.25+.5*math.cos(a),-.45,math.sin(a)); P.append(flame(k+V(-.30*Q.random(),0,0)+d*.03,d,.10+.22*Q.random(),.014+.02*Q.random(),i))
    fobj("Leak",merge(P),M["a_flame"]); burst(V(*m)+V(.05,-.1,-.10),.06,.5,20,M["fx_violet"],3,.014,(0,1,0)); rain(21,-.3)
def S21():
    """New: hooked by the tail and dragged into the sky, seen from straight above."""
    base(); setA("dive",(-.25,9.3,6.4),20,{"pelvis":(0,0,0),"spine":(-6,0,0),"chest":(-6,0,0),"neck1":(-22,0,0),"neck2":(-22,0,0),"head":(-24,0,0),"arm.R":(60,24,0),"arm.L":(60,-24,0),"fore.R":(-20,0,0),"fore.L":(-20,0,0),"jaw":(26,0,0),"wing1.L":(0,22,30),"wing1.R":(0,-22,-30),"thigh.L":(40,0,0),"thigh.R":(50,0,0),"tail1":(-20,0,0),"tail2":(-14,0,16),"tail3":(-10,0,24),"tail4":(0,0,30)},-12); aim2((.35,5.6,13.2),(.05,8.7,6.7),27,14); t=V(*wp(A,"tail4")); setB("slip",(0,0,0),-140,{"arm.L":(-150,-20,0),"arm.R":(-120,40,0),"thigh.L":(10,0,0),"head":(-30,0,0)},24,30); put(B,"shin.L",t+V(.05,-.05,0)); paint.sky((0,.9,-.2),1.); key((-.2,.4,-.85),(-.8,.2,.1),(.8,.2,.1)); ice((-.3,.5,-.8)); pt((-3.5,9.5,2.),BL,900); pt((3.2,9.,1.5),VI,900); pt((0,9,-3.4),BL,700)
    trail([(-.6+.3*math.sin(3*t_),9.8,-4+9.6*t_) for t_ in np.linspace(0,1,24)],.24,BL,"DDF4FF"); trail([(.9+.3*math.cos(3*t_),9.4,-4+7.8*t_) for t_ in np.linspace(0,1,24)],.14,VI,"F0DCFF"); stones((0,9,2.),(2.2,2.,4.),40,4,.03,.2); mist((0,9,-3.),4,3,"4E6796",.6,3,.4); rain(22,.0,.9)
def S22():
    base(); setA("struck",(-.75,0,12.),84,{"pelvis":(-6,0,0),"spine":(4,0,0),"chest":(2,0,0),"neck1":(18,0,0),"neck2":(30,0,0),"head":(24,0,0),"jaw":(20,0,0),"wing1.L":(0,-30,10),"wing1.R":(0,30,-10),"arm.R":(-40,56,0),"arm.L":(-40,-56,0)}); setB("palm",(.42,-.12,12.55),-92,{"arm.L":(34,-46,20),"fore.L":(-96,0,0),"hand.L":(-60,0,0),"arm.R":(-50,24,0),"fore.R":(-40,0,0),"spine":(4,0,26),"chest":(0,0,24),"head":(-14,0,-30)}); aim2((.35,-4.9,13.7),(.02,0,14.05),44,4); h=V(*wp(B,"hand.L")); paint.sky((.02,.985,.05),1.2,1.1); ice(); orbp=h+V(-.05,-.06,.05); glow(orbp,.75,VI,.85); glow(orbp+V(0,-.02,0),.28,"F0DCFF",.95,1.4); pt(orbp+V(0,-.2,0),VI,60); burst(orbp,.10,.55,18,M["fx_violet"],4,.012,(0,1,0)); mist((0,6,12.2),6,1.6,"53688F",.6,3); mist((1,10,15.8),8,1.6,"6C82A8",.4,8); rain(23)
def S23():
    base(); setA("struck",(-.9,0,0),90); setB("palm",(0,0,0),-90,{"hand.L":(-80,0,0)}); c=wp(A,"chest","head").lerp(wp(A,"chest"),.35)+Vector((.36,-.05,0)); put(B,"hand.L",c); look((.1,-7.9,1.75),(.1,0,1.75),34,roll=3); bw_on("k"); solid("Fighter_B","FFFFFF"); world.lights((-.7,.45,-.55),None,None); burst(c+Vector((0,.30,0)),.1,.8,30,flat("FFFFFF",None,1.,0),8,.035,(0,1,0)); speedlines(c,140,.46,flat("FFFFFF",None,1.,0),seed=8); rocks((-.4,1.5,1.7),(2.4,.5,2.6),30,7,.03,.15)
def S24():
    base(); setA("struck",(.35,0,12.),86,{"spine":(36,0,0),"chest":(34,0,0),"neck1":(-20,0,0),"neck2":(-30,0,0),"head":(-36,0,0),"arm.L":(-70,-30,0),"arm.R":(-76,34,0),"fore.L":(-10,0,0),"fore.R":(-10,0,0),"thigh.L":(-76,0,0),"thigh.R":(-66,0,0)},-18); gone(B); c=V(*wp(A,"chest")); aim2((-.1,-5.2,13.6),(-.35,0,13.75),34,-9); paint.sky((-.12,.98,.06),1.1,1.1); ice(); b=c+V(-.55,.1,0)
    for k,(r_,a) in enumerate(((.55,1.),(1.05,.9),(1.7,.7))): P=[b+V(-.35-.65*k,math.cos(q)*r_*.35,math.sin(q)*r_) for q in np.linspace(0,6.283,60)]; ribbon(P,.075-.015*k,flat("9440FF",None,1.,0),.5); ribbon([p+V(0,-.03,0) for p in P],.030,flat("F0DCFF",None,1.,0),.5)
    Q=np.random.default_rng(24); P=[]
    for i in range(60): a=Q.random()*6.28; d=V(-1.4,math.cos(a)*.35,math.sin(a)*.55); d/=np.linalg.norm(d); q=b+d*(.1+.5*Q.random()); P.append(shard(q,q+d*(.6+2.2*Q.random()**2),.04,i))
    fobj("Exit",merge(P),M["fx_violet"]); glow(b+V(-.6,.8,0),2.4,VI,.85); pt(b+V(-.6,-.6,.2),VI,300); stones(b+V(-1.,0,0),(1.4,.8,1.4),30,5,.015,.09); rain(24,1.2)
def S25():
    base(); setA("roar",(-.1,5.,1.9),72,{"wing1.L":(0,-6,52),"wing1.R":(0,6,-52),"wing2.L":(0,-8,0),"wing2.R":(0,8,0),"arm.L":(-100,-24,0),"arm.R":(-116,24,0),"fore.L":(-20,0,0),"fore.R":(-14,0,0),"thigh.L":(-50,0,0),"thigh.R":(-34,0,0),"tail1":(24,0,0),"tail2":(20,0,0),"tail3":(20,0,0),"head":(-24,0,0)},-78,8); setB("stand",(1.15,5.,8.6),-40,{"head":(30,0,0)}); aim2((.1,-6.2,3.0),(.1,5.,3.55),25); paint.sky((.03,.98,.24),.8,1.); ice((.05,-.93,-.36),.6); Q=np.random.default_rng(25)
    for i in range(26): x=-.9+Q.random()*1.3; z=3.2+Q.random()*3; L=2+Q.random()*4; ribbon([(x,5.2+Q.random(),z+L*(1-t)) for t in np.linspace(0,1,8)],.012+.018*Q.random(),flat("AFC6E8",.45,1.,0),.6)
    trail([(-.2,5.4,9.4-5.6*t) for t in np.linspace(0,1,16)],.07,VI,"F0DCFF"); mist((-.4,9.6,-4.2),3.4,1.3,"5C6C8A",.7,3,.5); stones((-.1,5.,4.6),(1.0,.8,3.),24,6,.03,.14); pt((1.2,6,9.6),VI,90); pt((-.2,6.4,2.6),BL,220); rain(25,-.05)
# ------------------------------------------------------------------ Act III: hush, answer, clash
def S26():
    base(False,True); crater_low(-.95,3.6); setA("down",(-.95,3.5,-5.08),44); setB("stand",(1.15,2.2,2.6),-40,{"head":(26,0,0)}); look((-.1,-7.8,3.2),(.0,3.0,-.55),27); key((.2,.85,-.75),(.9,-.4,-.1),(-.9,-.4,-.05)); paint.sky((.0,.985,.17),.62,1.2,(.92,.98,1.05)); ice((.05,-.93,-.36),.5)
    for o in bpy.data.collections["Fighter_A_FX"].objects: o.hide_render=o.name.endswith(("neck1","neck2","chest","spine","pelvis"))
    mist((-1,8,-3.6),7,1.4,"46566F",.55,3); rain(26,-.06,1.5,1.4)
def S27():
    base(); arm={"arm.L":(-38,10,-16),"arm.R":(-38,-10,16),"fore.L":(-58,0,-18),"fore.R":(-58,0,18),"hand.L":(-6,0,-20),"hand.R":(-6,0,20),**hand_curl("L",18,4),**hand_curl("R",18,4)}; setB("cast",(0,0,2.),8,{**arm,"head":(20,0,0),"spine":(6,0,0),"chest":(8,0,0)}); gone(A); c=(V(*wp(B,"hand.L"))+V(*wp(B,"hand.R")))/2+V(0,-.05,.10); aim2(c+V(.16,-2.15,.30),c+V(0,.3,.22),38,-3); ink(.75); orb(c,.085); pt(c+V(0,-.12,0),VI,22); pt(c+V(0,.2,.1),VI,14); key((.1,.6,.55),None,(.85,.5,-.05)); paint.sky((0,.98,.35),.75,.8,(.95,.82,1.15)); pt((-5,6,3),VI,1500); pt((5,6,3),VI,1500); stones(c,(.8,.6,.8),30,5,.010,.05,.45); Q=np.random.default_rng(27); P=[]
    for i in range(110): d=Q.normal(size=3); d/=np.linalg.norm(d); q=c+d*(.24+1.0*Q.random()); P.append(shard(q,q-d*(.05+.11*Q.random()),.0034,i,flat=1.))
    fobj("Pulled",merge(P),flat("CFA8FF",None,1.,0)); rain(27,-.1,.8,.5,(c,1.1,.95))
def S28():
    base(False,True); crater_low(-.6,8.); setA("down",(-.6,7.9,-5.08),30); setB("cast",(1.35,-.2,4.9),165,{"arm.L":(-60,-60,0),"arm.R":(-84,40,0),"head":(22,0,0)}); aim2((.35,-4.7,8.6),(-.05,5.2,.1),29,-7); paint.sky((0,.98,.1),.6,1.,(.95,.85,1.12)); ice((.05,-.93,-.36),.5); T_=V(-.6,7.7,-4.4); Q=np.random.default_rng(28); P=[]
    for i in range(46):
        a=V(1.05,.4,6.4)+Q.normal(size=3)*V(1.5,.4,.8); e=T_+Q.normal(size=3)*V(1.2,1.2,.2); t=Q.random()**.8*.92; p=a+(e-a)*t; d=(e-a)/np.linalg.norm(e-a); L=.7+.5*Q.random(); P.append(shard(p-d*L*.5,p+d*L*.5,.030,i,flat=1.)); 
        if i%2: ribbon([p-d*(L*.5+2.2*(1-s)) for s in np.linspace(0,1,7)],.020,flat("8A2BFF",.55,1.,0),.9)
    fobj("Needles",merge(P),flat("EAD2FF",None,1.,0)); 
    for i in range(9): e=T_+Q.normal(size=3)*V(1.3,1.,.1); burst(e,.08,.75,14,M["fx_violet"],i,.030); glow(e,.8,"B070FF",.8)
    pt(T_+V(0,-1,1.2),VI,900); pt((4.5,8,0),VI,1200); pt((-4.5,8,0),VI,1200); stones(T_+V(0,0,.9),(1.7,1.4,1.),40,5,.03,.2); mist(T_+V(0,.8,.6),2.8,1.2,"7A68B0",.7,3,.6); rain(28,-.1)
def S29():
    base(); setB("stand",(.8,8,6.5),-40); gone(A); aim2((.6,-30,10.5),(0,12,3.2),25); paint.sky((.0,.985,.06),.9,.85); ice((.05,-.93,-.36),.8); T_=V(-.5,8,-4.2); Q=np.random.default_rng(29)
    for i in range(7): e=T_+Q.normal(size=3)*V(1.4,1.,.25); glow(e,3.0,"A866FF",1.,1.5); burst(e,.1,2.4,14,flat("F0DCFF",None,1.,0),i,.05)
    glow((.8,7.6,7.6),1.5,VI,.95); pt(T_+V(0,-.5,1.5),VI,2600); pt((0,14,-2),VI,2600); ribbon([(.75,8,7.4-11*t) for t in np.linspace(0,1,10)],.10,flat("B78CFF",.8,1.,0),.6); mist((0,20,-2),14,2.5,"3E4F70",.55,3,.2); mist((-4,36,3),24,3.5,"50658A",.45,7,.12); rain(29,-.08,1.3,.5)
def S30():
    p,n=eye(1.); world.lights((-.8,.35,-.45),(-.1,.9,.75),None); bg(mats.lin("06122A")); q=V(*p); glow(q+V(*n)*.05,.16,"FF1E1E",.13,2.2); pt(q+V(*n)*.35+V(0,0,-.25),BL,.10); pt(q+V(*n)*.2+V(0,0,.3),BL,.07); P=[]; Q=np.random.default_rng(30); r3=cam.matrix_world.to_3x3(); x,y=V(*(r3@Vector((1,0,0)))),V(*(r3@Vector((0,1,0))))
    for i in range(26): b=q+x*(-.13+.26*Q.random())-y*(.30-.05*Q.random())+V(*n)*(.05+.1*Q.random()); P.append(flame(b,y+x*.2,.10+.12*Q.random(),.014+.014*Q.random(),i))
    fobj("Rise",merge(P),M["a_flame"]); rain(30,-.1,.4,.5)
def S31():
    base(False,True); crater_low(-.95,3.6); setA("down",(0,2.6,-5.08),18); gone(B); h=V(*wp(A,"hand.L")); z=h[2]-.06; hx=h; aim2(hx+V(.50,-1.75,.48),hx+V(-.02,.05,.10),38,-6); ink(.8); paint.sky((0,.985,.17),.7); key((.2,.7,-.7),(-.9,.3,-.1),None); ice(); o=real.chunk(FX,"Floor",3,1.); o.scale=(1.9,1.6,.5); o.location=hx+V(0,.1,-.47); Q=np.random.default_rng(31)
    for k in range(11):
        a=6.283*k/11+Q.random()*.4; L=.5+.6*Q.random(); P=[]; p=V(hx[0],hx[1],0)
        for t in np.linspace(0,1,16):
            a2=a+(.20 if int(t*15)%5<2 else -.16)*(.4+.6*Q.random())*min(1,t*3); q=p+V(math.cos(a2),math.sin(a2),0)*(.10+L*t); hit,l,_,_=o.ray_cast(o.matrix_world.inverted()@Vector((q[0],q[1],hx[2]+1)) if False else Vector(((q[0]-o.location.x)/o.scale.x,(q[1]-o.location.y)/o.scale.y,3)),Vector((0,0,-1))); P.append(V(q[0],q[1],(l.z*o.scale.z+o.location.z if hit else hx[2]-.1)+.012))
        P=P[::-1]; ribbon(P,.022,flat("1E9BFF",None,1.,0),.9); ribbon([q+V(0,-.004,.006) for q in P],.008,flat("E6FAFF",None,1.,0),.9)
    glow(hx+V(0,.3,-.05),.9,BL,.6); pt(hx+V(0,-.3,.12),BL,14); pt(hx+V(0,.5,.3),BL,30); stones(hx+V(0,0,.28),(.8,.5,.30),34,5,.010,.055); rain(31)
def S32():
    base(); setA("ignite",(-.1,.4,-1.4),20); gone(B); look((.85,-5.0,-1.45),(.05,.2,.95),24,roll=6); key((.3,.6,-.75),(.35,-.8,.55),None); P=[]; Q=np.random.default_rng(32); paint.sky((.02,.95,.35),1.1,1.,(.62,.92,1.35))
    for i in range(270): a=Q.random()*6.28; r=.5+Q.random()*1.25; h_=Q.random(); P.append(flame((-.1+math.cos(a)*r,.95+abs(math.sin(a))*r*.8,-4.8+h_*4.7),(math.cos(a)*.45,.12,1),1.0+Q.random()*1.7,(.11+.15*Q.random())*(1.15-.4*h_),i))
    fobj("Ignition",merge(P),M["a_flame"]); burst((0,1.6,.6),1.2,3.4,30,M["fx_blue"],5,.022,(0,1,0)); stones((0,.4,-.4),(2.6,1.3,2.6),60,6,.03,.24); pt((-4.4,4,0),BL,2600); pt((4.6,5,0),BL,2600); pt((0,3,-4),BL,1300); glow((0,2.6,.4),4.5,BL,.55); real.flash(.8); rain(32,-.2,1.,1.,None,((0,.4,.6),2.6,.9))
def S33():
    base(); setA("ignite",(-2.35,1.5,-.5),52,{"wing1.L":(0,-34,10),"wing1.R":(0,34,-10)}); setB("cast",(2.15,1.5,1.7),-46,{"arm.R":(-50,70,0),"arm.L":(-60,-60,0)}); aim2((-.05,-9.9,.2),(-.05,1.5,2.0),28); paint.sky((0,.985,.17),1.25,.8); ice(); P=[]; Q=np.random.default_rng(33)
    for i in range(120): a=Q.random()*6.28; r=.4+Q.random()*.95; h_=Q.random(); P.append(flame((-2.4+math.cos(a)*r,2.1+abs(math.sin(a))*r*.7,-2.+h_*4.),(math.cos(a)*.4,.1,1),1.0+Q.random()*1.5,.09+.12*Q.random(),i))
    fobj("Ig2",merge(P),M["a_flame"]); c=V(*wp(B,"chest")); bands(c,(0,.1,1),1.15,4,seed=4,w=.04); burst(c+V(0,.7,0),.8,2.6,34,M["fx_violet"],5,.026,(0,1,0)); glow(c+V(0,.9,0),2.8,VI,.8); glow((-2.4,2.6,1.6),3.2,BL,.7); pt((-4.8,5,1),BL,3000); pt((4.9,6,2),VI,3000); pt((-2,3,-4),BL,1000); pt((2.2,3,-4),VI,1000); real.flash(1.); stones((0,1.5,1.5),(3.,1.2,3.4),46,4,.03,.2); coils(); rain(33,-.05,1.2,.8,None,((-2.3,1.5,1.6),2.4,1.)); 
def S34():
    """New: the comet skims the water straight at the lens."""
    base(); setA("strike",(-.35,2.4,-4.6),4,{"arm.R":(-150,10,0),"fore.R":(-6,0,0),"pelvis":(0,0,0),"spine":(4,0,6),"chest":(0,0,8),"neck1":(-34,0,0),"neck2":(-26,0,0),"head":(-22,0,0),"wing1.L":(0,-12,20),"wing1.R":(0,12,-20),"thigh.L":(20,0,0),"thigh.R":(38,0,0)},70); gone(B); aim2((.35,-3.6,-4.15),(-.25,2.,-3.55),24,9); paint.sky((0,.985,.17),1.2,1.,(.7,.95,1.25)); key((.1,.6,-.7),(.7,.6,.1),(-.7,.6,.1)); P=[]; flamecone((-.3,.9,-3.9),(-.35,9.,-3.4),1.15,150,M["a_flame"],34,1.5); pt((-.3,.2,-3.4),BL,60); pt((-3.8,4.5,-2),BL,1900); pt((4.2,4.5,-2),BL,1900); pt((0,8,-2.5),BL,2000); real.flash(.9); Q=np.random.default_rng(34)
    for s in(-1,1):
        P=[]
        for i in range(40): y=.4+Q.random()*7; b=V(-.35+s*(.8+.12*y),y,-5.05); P.append(shard(b,b+V(s*(.5+.6*Q.random()),.7,.5+1.1*Q.random()),.05,i))
        fobj("Wake",merge(P),flat("BFE6FF",None,1.,0))
    speedlines((-.3,2.4,-3.6),70,.62,flat("9FD8FF",None,1.,0),seed=5,w=.010); rain(34,-.1,.5)
def S35():
    """New: over its shoulder, the blue star is coming."""
    base(); setB("palm",(.35,.6,.35),170,{"arm.L":(-140,-6,-10),"hand.L":(-20,0,0),"spine":(6,0,0),"chest":(4,0,0),"head":(-34,0,0),"arm.R":(50,24,0),"fore.R":(-20,0,0),"thigh.L":(20,0,0),"thigh.R":(36,0,0),"tail1":(-20,0,10),"tail2":(-14,0,10)},58); gone(A); aim2((1.35,-3.2,2.75),(.0,4.6,.95),27,-10); paint.sky((0,.985,.13),1.1,.9,(.95,.86,1.18)); ice(); h=V(*wp(B,"hand.L")); orb(h+V(0,.10,.05),.075); pt(h+V(0,-.3,.4),VI,50); pt((4.6,5,1),VI,2200); pt((3,3,-4),VI,900); st=V(-.75,24,-1.2); glow(st,5.,BL,1.,2.2); glow(st+V(0,-.4,0),1.7,"E6FAFF",1.,1.4); burst(st+V(0,-.6,0),.4,5.,22,M["fx_blue"],3,.10,(0,1,0)); pt((-3.5,18,-1),BL,5000); pt((-4.5,7,-1),BL,1100); real.flash(.8)
    for n_ in("foot.L","foot.R","hand.R","tail5"): e=V(*wp(B,n_)); trail([e+V(.12*(1-t),-2.4*(1-t),.55*(1-t)) for t in np.linspace(0,1,14)],.045,VI,"F0DCFF")
    speedlines(tuple(st),70,.55,flat("CDA6FF",None,1.,0),seed=8,w=.009); rain(35,-.1,.5)
def S36(o=1.):
    base(); setA("strike",(0,0,0),0,{"spine":(6,0,0),"chest":(4,0,0),"neck1":(0,0,0),"neck2":(0,0,0),"head":(0,0,0),"arm.R":(-92,6,0),"fore.R":(-4,0,0),"hand.R":(-52+0*o,0,0),"fing1.R":(-6-34*(1-o),0,16*o),"fing2.R":(-4-34*(1-o),0,0),"fing3.R":(-6-34*(1-o),0,-16*o)}); gone(B); h=V(*wp(A,"hand.R")); aim2(h+V(.10,-1.25+.18*(o-1),.02),h+V(.0,.2,.08),34,-14+10*o); ink(.7); show(RealSet=False); bg(mats.lin("04163A")); key((.1,.7,-.6),(.7,.6,.1),(-.7,.6,.1)); flamecone(h+V(0,.25,0),h+V(0,3.,0),.65,90,M["a_flame"],36,.8); glow(h+V(0,1.6,0),2.6,BL,.9); pt(h+V(.2,-.5,.3),BL,10); speedlines(tuple(h),90,.50,flat("7FC8FF",None,1.,0),seed=3,w=.012)
def S37(o=1.):
    base(); setB("palm",(0,0,0),0,{"spine":(4,0,0),"chest":(2,0,0),"arm.L":(-88,0,0),"fore.L":(-2,0,0),"hand.L":(-74,0,0),"head":(0,0,0),"neck":(0,0,0),**hand_curl("L",4+58*(1-o),2)}); gone(A); h=V(*wp(B,"hand.L")); aim2(h+V(-.05,-.92-.12*(1-o),.03),h+V(0,.2,.03),44,-24-6*(1-o)); ink(.6); show(RealSet=False); bg(mats.lin("1A0838")); key((.1,.7,-.6),(.7,.6,.1),(-.7,.6,.1)); glow(h+V(0,.7,0),1.7,VI,.95); glow(h+V(0,.35,0),.5,"D9B8FF",.8); pt(h+V(.1,-.35,.2),VI,5); flamecone(h+V(0,.2,0),h+V(0,2.4,0),.42,50,M["fx_violet"],37,.6); speedlines(tuple(h),90,.46,flat("C79BFF",None,1.,0),seed=9,w=.012)
def S38():
    base(); C=V(0,-.1,2.2); setA("strike",(0,0,0),78,{"neck1":(-70,0,-12),"neck2":(-30,0,-12),"head":(50,0,-12)}); setB("palm",(0,0,0),-82,{"hand.L":(-70,0,0)}); put(A,"fing2.R",C+V(-.02,0,.02)); put(B,"hand.L",C+V(.06,0,-.02)); look((.02,-6.0,1.30),(-.02,0,2.04),29,roll=2); paint.sky((0,.99,.13),1.3,.8,flash=1.); ice(); K=C+V(0,.18,0); burst(K,.25,1.5,28,M["fx_blue"],9,.030,(0,1,0)); burst(K,.25,1.5,28,M["fx_violet"],10,.030,(0,1,0)); burst(K,.1,.55,22,flat("FFFFFF",None,1.,0),11,.03,(0,1,0)); coils(); glow(K+V(0,.4,0),1.3,"BFD8FF",.8); shockring(C+V(-.02,1.2,0),1.55,.09,"8FA8FF",.8,4)
    for sd,c in((-1,BL),(1,VI)): pt((1.05*sd,.75,2.25),c,95); pt((3.3*sd,4.2,1.7),c,2600); pt((1.7*sd,1.6,-2.9),c,480)
    real.flash(1.); stones(C+V(0,.9,0),(2.2,.8,2.4),70,5,.012,.2,.35); rain(38,-.34,1.,1.,None,(C,1.6,.8))
def S39():
    base(); gone(A); gone(B); aim2((.3,-19,5.2),(0,12,8.2),24,-2); H=V(0,60,33); d=H-V(.3,-19,5.2); d/=np.linalg.norm(d); paint.sky(tuple(d),2.3,.60,(1,1,1),1.1); ice((.05,-.88,-.48),1.6); C=V(0,9,2.2); shockring(H,19,.075,"D5E3FA",.95,4); shockring(H+V(0,2,0),25,.06,"8FA8D0",.8,7); shockring(C,6.0,.07,"9DB4DA",.75,3); glow(C,3.6,"DDE8FF",.95); pt((-5,9,3),BL,5000); pt((5,9,3),VI,5000); real.flash(.7)
    for k,(a,b,c) in enumerate((((-.6,8,2.2),(-3.2,8,2.6),(-5.0,8,.6)),((.6,8,2.4),(3.2,8,3.6),(5.2,8,2.6)))): trail(curve(a,b,c),.26,(BL,VI)[k],("E6FAFF","F0DCFF")[k])
    m=flat("BFD4F2",.09,1.,0)
    for x in(-2.0,0,2.2): o=obj("Shaft",[(x*3-1.0,52,38),(x*3+1.0,52,38),(x*1.1+2.6,18,-6),(x*1.1-2.6,18,-6)],[(0,1,2,3)],FX,m,False); o.visible_shadow=False
    stones((0,9,3.),(6,3,6),70,5,.08,.5,.35); mist((0,14,-3.),12,2.2,"6D83AB",.75,3,.2); rain(39,-.2,.4,.3)
def S40():
    base(); setA("stand",(-2.0,6.,-1.6),52,{"head":(-6,0,0),"spine":(18,0,0),"wing1.L":(0,34,46),"wing1.R":(0,-34,-46)}); setB("stand",(1.9,6.4,.6),-48,{"head":(20,0,0)}); aim2((0,-6.5,.6),(0,6,1.2),29); paint.sky((0,.97,.24),1.2,1.,(1.,1.,1.02)); ice(); a=V(*wp(A,"chest")); b=V(*wp(B,"chest")); glow(a+V(0,-1.2,0),1.7,BL,.55); glow(b+V(0,-1.2,0),1.5,VI,.6); pt(a+V(0,1,0),BL,400); pt(b+V(0,1,0),VI,400)
    for i,(x,y,z,w,h,c,al) in enumerate(((-1.7,4.2,-.2,4.2,3.4,"3E4C66",1.),(1.9,4.0,1.2,4.0,3.4,"4A5A76",1.),(-1.2,2.6,.6,3.6,2.4,"53658A",.9),(1.3,2.4,-.6,3.8,2.4,"3A4860",1.),(0,1.0,-2.6,5.,2.6,"2E3A50",1.),(0,8.5,3.5,7.,3.6,"8296B6",.85))): card("Smoke",(x,y,z),w,h,c,al,i+3,.42,soft=.55,noise=.5,step=5)
    glow((a[0]*.55,.6,a[2]*.8+.15),1.25,BL,.62,1.7); glow((b[0]*.55,.6,b[2]*.8+.15),1.15,VI,.66,1.7); stones((0,1.5,1.6),(2.4,1.2,3.),34,8,.04,.28); rain(40,-.05,.25,.3)
def S41():
    S04(True); show(Crater=True,Rubble=True); crater_low(.2,4.); paint.sky((0,.975,.22),1.7,.85); mist((.2,5.5,-3.1),5.5,1.7,"6F84A8",.85,3,.45); mist((.1,8,-1.),5.,1.6,"8FA5C8",.6,8,.4)
    for o in list(FX.objects):
        if o.name.startswith("Rain"): bpy.data.objects.remove(o)
    rain(41,-.04,.35,.3)
ALLB=[f"S{i:02d}" for i in range(1,21)]+["S20b"]+[f"S{i:02d}" for i in range(21,42)]
if __name__=="__main__":
    W=float(os.environ.get("SCALE",.5)); O=os.environ["OUTD"]; os.makedirs(O,exist_ok=True); S.eevee.shadow_resolution_scale=.5; paint.build(); import traceback
    S.render.resolution_x,S.render.resolution_y=135,240; S.eevee.taa_render_samples=1; S04(); S.render.filepath=O+f"/.warm{os.getpid()}.png"; bpy.ops.render.render(write_still=True); os.remove(S.render.filepath)
    for n in os.environ.get("SH",",".join(ALLB)).split(","):
        S.render.resolution_x,S.render.resolution_y=1080,1920
        try: globals()[n]()
        except Exception: print("FAIL",n); traceback.print_exc(); continue
        S.render.resolution_x,S.render.resolution_y=int(1080*W),int(1920*W); S.eevee.taa_render_samples=int(os.environ.get("SPP",10)); S.render.filepath=f"{O}/{n}.png"; bpy.ops.render.render(write_still=True); print("BOARD",n)
