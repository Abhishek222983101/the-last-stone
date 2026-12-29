"""Every still on the review page. SH=name,name picks some; SCALE shrinks for quick checks."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from shoot import *
from lib import *
M=mats.get(); FX=coll("ShotFX"); SC=float(os.environ.get("SCALE",1)); OUT=os.environ.get("OUTD","previews"); R=np.random.default_rng(4)
def flat(hexc,alpha=None,bw=1.,fog=.2):
    n=f"Flat_{hexc}_{alpha}_{bw}"; m=bpy.data.materials.get(n)
    if m: return m
    m,g=mats.new(n); mats.finish(g,mats.lin(hexc),fog,alpha=alpha,bw=bw); 
    if alpha: m.surface_render_method="BLENDED"
    return m
def smoke_mat():
    m=bpy.data.materials.get("Smoke")
    if m: return m
    m,g=mats.new("Smoke"); mats.finish(g,mats.cel(g,mats.lin("A9B3C0"),mats.lin("6E7886"),None,.4,.1),.35,bw=None); return m
def clear():
    if "RealSet" in bpy.data.collections: bpy.data.collections["RealSet"].hide_render=True
    for o in list(FX.objects): bpy.data.objects.remove(o)
    old=bpy.data.objects.get("Rain"); old and bpy.data.objects.remove(old)
    ink(1); mats.dial(BW=0,InkBW=0,FogMax=.94,FogStart=9,FogEnd=60,Phase=0); show(Pillar_Intact=True,Pillar_Shattered=False,Ledges=True,Ridges=True,Crater=False,Rubble=False,Rain=True,Mist=True,Fighter_A=True,Fighter_B=True,Fighter_A_FX=True,Fighter_B_FX=True)
    for o in bpy.data.objects: 
        if "PowerCoil" in o.name: o.hide_render=True
    world.lights()
    bpy.data.objects["Sky"].hide_render=False; S.eevee.taa_render_samples=48
def wp(rig,bone,end="tail"): bpy.context.view_layer.update(); b=rig.pose.bones[bone]; return rig.matrix_world@getattr(b,end)
def put(rig,bone,target,end="tail"): d=Vector(target)-wp(rig,bone,end); rig.location+=d; bpy.context.view_layer.update()
def fobj(name,p,mat,ol=0): 
    o=obj(name,p[0],p[1],FX,mat,True); attr(o,"along",p[2]); rest(o); o.visible_shadow=False
    if ol: outline(o,ol,M["ink"])
    return o
def stream(pts,w0,w1,n,mat,seed=1,L=.9,name="Stream",spread=.5,fade=False):
    """Fire stream: a solid core plus tongues peeling off along the curve."""
    Q=np.random.default_rng(seed); C=[bez(pts,t) for t in np.linspace(0,1,40)]; P=[]; u=np.linspace(0,1,40); P.append(sweep(C,[ (w0+(w1-w0)*t)*(.75+.25*math.sin(t*23+seed))*(min(1,(1-t)*2.2+.02) if fade else 1) for t in u],16)); P[0]=(P[0][0],P[0][1],P[0][2]*.35)
    for i in range(n):
        k=int(Q.random()**.9*37); d=C[k+2]-C[k]; d/=np.linalg.norm(d); w=(w0+(w1-w0)*k/39); o=Q.normal(size=3); o-=d*(o@d); o/=np.linalg.norm(o); P.append(flame(C[k]+o*w*.75,d+o*spread,L*(.6+.8*Q.random())*(.5+w),w*(.35+.25*Q.random()),i+seed*99))
    return fobj(name,merge(P),mat)
def burst(ctr,r0,r1,n,mat,seed=2,w=.06,flatten=None,name="Burst"):
    Q=np.random.default_rng(seed); P=[]
    for i in range(n):
        d=Q.normal(size=3); 
        if flatten is not None: f=V(*flatten); d-=f*(d@f)*.85
        d/=np.linalg.norm(d); L=r0+(r1-r0)*Q.random()**1.6; P.append(shard(V(*ctr)+d*r0*.25,V(*ctr)+d*L,w*(.5+Q.random()),i,flat=.5))
    return fobj(name,merge(P),mat)
def rocks(ctr,rad,n,seed,smin=.04,smax=.3,name="Debris"):
    Q=np.random.default_rng(seed); P=[]
    for i in range(n): s=smin+Q.random()**2.5*(smax-smin); q=world.column(Q,0,0,-s,s,s*.8,5); m=np.array(Euler(Q.random(3)*6.28).to_matrix()); d=Q.normal(size=3); d/=np.linalg.norm(d); P.append((q[0]@m.T+V(*ctr)+d*V(*rad)*Q.random()**.5,q[1],q[2]))
    p=merge(P); o=obj(name,p[0],p[1],FX,M["rock"],False); outline(o,.010,M["ink"]); return o
def smoke(puffs,name="Smoke",seed=1):
    """Cel smoke: clumped balls welded into one billow."""
    Q=np.random.default_rng(seed); s=Sculpt()
    for x,y,z,r in puffs:
        for i in range(16): d=Q.normal(size=3); d/=np.linalg.norm(d); k=r*(.24+.36*Q.random()); s.ell(tuple(V(x,y,z)+d*r*.62*V(1.15,.8,.8)),(k,k,k),"root",.03)
    X,F=s.mesh(max(.045,min(p[3] for p in puffs)*.07)); o=obj(name,smooth(X,F,1),F,FX,smoke_mat()); outline(o,.014,M["ink"]); return o
def cam_pt(x,y,d):
    """Point at screen x,y (-1..1) and distance d from the camera."""
    ty=cam.data.sensor_height/2/cam.data.lens; asp=S.render.resolution_x/S.render.resolution_y; return cam.matrix_world@Vector((x*ty*asp*d,y*ty*d,-d))
def speedlines(target,n=90,inner=.42,mat=None,d=.6,seed=3,w=.030,side=0):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    S.render.resolution_x,S.render.resolution_y=1080,1920; bpy.context.view_layer.update(); q=w2c(S,cam,Vector(target)); cx,cy=q.x*2-1,q.y*2-1; Q=np.random.default_rng(seed); X=[];F=[]; asp=1080/1920
    for i in range(n):
        a=6.283*(i+Q.random()*.8)/n; r=inner*(.8+.7*Q.random()); q0=Q.random()
        if side and math.cos(a)*side<0: continue
        ww=w*(.25+Q.random()**2*1.6); u=lambda rr,aa:cam_pt(cx+math.cos(aa)*rr/asp,cy+math.sin(aa)*rr,d); k=len(X); X+=[tuple(u(r,a)),tuple(u(3.6,a-ww)),tuple(u(3.6,a+ww))]; F.append((k,k+1,k+2))
    o=obj("SpeedLines",X,F,FX,mat or flat("000000",None,0.,0),False); o.visible_shadow=False; return o
def wall(ctr,normal,r,seed=1,broken=.0,hit=None):
    """Violet barrier made of hexagon panes; panes near the hit fly off."""
    x,y,z=frame(normal); Q=np.random.default_rng(seed); s=.17; X=[];F=[];E=[];ei=[]
    for i in range(-12,13):
        for j in range(-12,13):
            px=i*s*1.5; py=j*s*1.732+(i%2)*s*.866
            if math.hypot(px,py)>r*(1+.12*Q.random()): continue
            c=V(*ctr)+x*px+y*py+z*(-.18*(px*px+py*py)/max(r,.1)); k=1.; dv=V(0,0,0); rot=np.eye(3)
            if hit is not None:
                h=np.linalg.norm(c-V(*hit))
                if h<broken: d=(c-V(*hit))/max(h,.05); dv=d*(broken-h)*.9+z*-(broken-h)*(.8+Q.random())*.9; rot=np.array(Euler(Q.normal(size=3)*1.1).to_matrix()); k=.55+.4*Q.random()
            o=len(X); P=[c+dv+(rot@((x*math.cos(a)+y*math.sin(a))*s*.93*k)) for a in np.arange(6)*math.pi/3]; X+=P; F.append(tuple(range(o,o+6)))
    a=obj("WallPanes",X,F,FX,flat("9440FF",.30,0.,0),False); a.visible_shadow=False
    b=obj("WallEdges",X,F,FX,flat("E6CCFF",None,0.,0),False); w=b.modifiers.new("w","WIREFRAME"); w.thickness=.016; b.visible_shadow=False
# ------------------------------------------------------------------ poses
Apose=dict(
 stand={"spine":(10,0,0),"chest":(6,0,0),"neck1":(6,0,0),"neck2":(4,0,0),"head":(2,0,0),"jaw":(10,0,0),"arm.L":(14,-14,0),"arm.R":(6,14,0),"fore.L":(-34,0,0),"fore.R":(-30,0,0),"wing1.L":(0,14,30),"wing1.R":(0,-14,-30),"thigh.L":(-6,0,0),"thigh.R":(12,0,0),"shin.R":(8,0,0),"meta.R":(-8,0,0),"tail2":(0,0,12),"tail3":(0,0,16),"tail4":(14,0,18),"fing1.L":(-20,0,0),"fing2.L":(-10,0,0)},
 roar={"spine":(-12,0,0),"chest":(-14,0,0),"neck1":(-12,0,0),"neck2":(-10,0,0),"head":(-8,0,0),"jaw":(40,0,0),"arm.L":(30,-52,0),"arm.R":(30,52,0),"fore.L":(-60,0,0),"fore.R":(-60,0,0),"wing1.L":(0,-22,8),"wing1.R":(0,22,-8),"wing2.L":(0,-10,0),"wing2.R":(0,10,0),"thigh.L":(4,-8,0),"thigh.R":(4,8,0),"tail2":(-6,0,-10),"tail3":(-14,0,-14)},
 snarl={"spine":(8,0,0),"chest":(4,0,0),"neck1":(8,0,0),"neck2":(14,0,0),"head":(-16,0,0),"jaw":(36,0,0),"arm.L":(-20,-30,0),"arm.R":(-20,30,0),"fore.L":(-50,0,0),"fore.R":(-50,0,0),"wing1.L":(0,-10,20),"wing1.R":(0,10,-20)},
 ignite={"spine":(-4,0,0),"chest":(-8,0,0),"neck1":(8,0,0),"neck2":(16,0,0),"head":(-6,0,0),"jaw":(42,0,0),"arm.L":(16,-34,0),"arm.R":(16,34,0),"fore.L":(-56,0,-10),"fore.R":(-56,0,10),"wing1.L":(0,-30,22),"wing1.R":(0,30,-22),"wing2.L":(0,-12,0),"wing2.R":(0,12,0),"thigh.L":(-14,0,8),"thigh.R":(20,0,-8),"shin.R":(12,0,0),"tail2":(0,0,16),"tail3":(-10,0,22)},
 strike={"pelvis":(10,0,0),"spine":(16,0,14),"chest":(10,0,18),"neck1":(-6,0,-10),"neck2":(-8,0,-8),"head":(-10,0,-6),"jaw":(34,0,0),"arm.R":(-88,16,14),"fore.R":(-8,0,0),"hand.R":(-6,0,0),"fing1.R":(-26,0,8),"fing2.R":(-22,0,0),"fing3.R":(-26,0,-8),"arm.L":(44,-28,0),"fore.L":(-50,0,0),"wing1.L":(0,-18,34),"wing1.R":(0,18,-34),"thigh.L":(-34,0,0),"shin.L":(14,0,0),"thigh.R":(38,0,0),"shin.R":(26,0,0),"meta.R":(20,0,0),"tail1":(-10,0,0),"tail2":(-8,0,10),"tail3":(-6,0,14)},
 dive={"pelvis":(22,0,0),"spine":(14,0,14),"chest":(8,0,16),"neck1":(-18,0,-8),"neck2":(-18,0,-8),"head":(-14,0,-6),"jaw":(36,0,0),"arm.R":(-112,14,10),"fore.R":(-14,0,0),"hand.R":(-8,0,0),"fing1.R":(-28,0,8),"fing2.R":(-24,0,0),"fing3.R":(-28,0,-8),"arm.L":(20,-46,0),"fore.L":(-60,0,0),"wing1.L":(0,-26,62),"wing1.R":(0,40,-34),"wing2.L":(0,-10,0),"wing2.R":(0,14,0),"thigh.L":(18,0,0),"shin.L":(34,0,0),"thigh.R":(46,0,0),"shin.R":(40,0,0),"meta.L":(30,0,0),"meta.R":(30,0,0),"tail1":(-14,0,0),"tail2":(-12,0,8),"tail3":(-10,0,12)},
 breath={"pelvis":(8,0,0),"spine":(16,0,0),"chest":(10,0,0),"neck1":(18,0,0),"neck2":(10,0,0),"head":(-4,0,0),"jaw":(42,0,0),"arm.L":(34,-24,0),"arm.R":(34,24,0),"fore.L":(-50,0,0),"fore.R":(-50,0,0),"wing1.L":(0,-6,42),"wing1.R":(0,6,-42),"thigh.L":(-22,0,0),"shin.L":(10,0,0),"thigh.R":(24,0,0),"shin.R":(14,0,0),"meta.R":(4,0,0),"tail2":(-8,0,0),"tail3":(-10,0,0)},
 struck={"pelvis":(-14,0,0),"spine":(26,0,0),"chest":(24,0,0),"neck1":(-14,0,0),"neck2":(-22,0,0),"head":(-30,0,0),"jaw":(38,0,0),"arm.L":(34,-40,0),"arm.R":(-30,58,0),"fore.L":(-36,0,0),"fore.R":(-30,0,0),"wing1.L":(0,-4,58),"wing1.R":(0,-34,-20),"thigh.L":(-46,0,0),"shin.L":(30,0,0),"thigh.R":(-34,0,0),"shin.R":(24,0,0),"tail1":(24,0,0),"tail2":(22,0,0),"tail3":(20,0,0)},
 down={"pelvis":(26,0,0),"spine":(22,0,0),"chest":(14,0,0),"neck1":(16,0,0),"neck2":(14,0,0),"head":(6,0,0),"jaw":(12,0,0),"arm.L":(-34,-16,0),"arm.R":(8,34,0),"fore.L":(-8,0,0),"fore.R":(-40,0,0),"wing1.L":(0,30,64),"wing1.R":(0,-34,-60),"wing2.L":(0,26,0),"wing2.R":(0,-26,0),"thigh.L":(-52,0,0),"shin.L":(16,0,0),"meta.L":(14,0,0),"thigh.R":(24,0,0),"shin.R":(66,0,0),"meta.R":(30,0,0),"tail1":(-16,0,0),"tail2":(-4,0,-20),"tail3":(6,0,-26),"tail4":(0,0,-20)})
Bpose=dict(
 stand={"chest":(-4,0,0),"head":(8,0,0),"arm.L":(12,-8,0),"arm.R":(6,14,0),"fore.L":(-12,0,0),"fore.R":(-24,0,0),"thigh.L":(6,0,0),"shin.L":(12,0,0),"foot.L":(30,0,0),"thigh.R":(-24,0,0),"shin.R":(54,0,0),"foot.R":(26,0,0),"tail2":(0,0,-10),"tail3":(0,0,-14)},
 palm={"spine":(8,0,-16),"chest":(6,0,-18),"neck":(0,0,16),"head":(2,0,14),"clav.L":(0,0,-8),"arm.L":(-84,0,-36),"fore.L":(-6,0,4),"hand.L":(-62,0,0),"arm.R":(40,20,0),"fore.R":(-52,0,0),"thigh.L":(-34,0,0),"shin.L":(56,0,0),"foot.L":(24,0,0),"thigh.R":(26,0,0),"shin.R":(20,0,0),"foot.R":(34,0,0),"tail1":(-8,0,0),"tail2":(-10,0,8),"tail3":(-8,0,8)},
 slip={"spine":(-10,16,0),"chest":(-8,12,10),"neck":(0,-6,0),"head":(6,-8,0),"arm.L":(10,-26,0),"arm.R":(4,30,0),"fore.R":(-40,0,0)},
 cast={"spine":(-6,0,0),"chest":(-6,0,0),"head":(10,0,0),"arm.L":(-70,-40,0),"arm.R":(-20,52,0),"fore.L":(-20,0,0),"hand.L":(-50,0,0),"thigh.L":(8,0,0),"shin.L":(12,0,0),"foot.L":(30,0,0),"thigh.R":(-26,0,0),"shin.R":(60,0,0),"foot.R":(20,0,0)})
SA=1.0565   # brings the dragon to exactly 1.5x the telekinetic
def setA(p,loc,yaw=60,extra={},rx=0,ry=0): pose(A,{**Apose[p],**extra},loc,(rx,ry,yaw),SA)
def setB(p,loc,yaw=-60,extra={},rx=0,ry=0): pose(B,{**Bpose[p],**extra},loc,(rx,ry,yaw))
AWAY=(0,-900,0)
def coils(on=True):
    for o in bpy.data.objects:
        if "PowerCoil" in o.name: o.hide_render=not on
def impact():
    for o in bpy.data.collections["Fighter_B"].objects:
        m=o.modifiers.get("Ink")
        if m: o["ink0"]=o.get("ink0",m.thickness); m.thickness=o["ink0"]*2.6
    mats.dial(BW=1); show(Rain=False,Mist=False,Ridges=False); bg((1,1,1))
def normal(): bg(mats.lin("8792A1"))
def studio():
    show(Pillar_Intact=False,Ledges=False,Ridges=False,Rain=False,Mist=False); bg(mats.lin("8E99A7")); mats.dial(FogMax=0)
def camlights(az):
    """Same light on every turnaround view: key over the camera's left shoulder, rims behind."""
    a=math.radians(az); f=lambda x,y,z:(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z); world.lights(f(.55,.8,-.65),f(.9,-.55,-.1),f(-.9,-.55,-.05))
# ------------------------------------------------------------------ shots
def turn(rig,p,H,name,az,ctr,k,mm=60):
    studio(); a=math.radians(az); (setA if rig is A else setB)(p,(0,0,0),0); (B if rig is A else A).location=AWAY; d=H*k; look((math.sin(a)*d,-math.cos(a)*d,H*.62),ctr,mm); camlights(az)
T={"A_1_front34":lambda:turn(A,"stand",3.,"",38,(.28,.62,1.80),3.35),"A_2_side":lambda:turn(A,"stand",3.,"",90,(0,.80,1.76),3.2),"A_3_rear34":lambda:turn(A,"stand",3.,"",145,(-.05,.95,1.78),3.95),
   "B_1_front34":lambda:turn(B,"stand",2.,"",35,(0,.2,1.10),2.35),"B_2_side":lambda:turn(B,"stand",2.,"",90,(0,.42,1.10),2.6),"B_3_rear34":lambda:turn(B,"stand",2.,"",145,(0,.35,1.12),2.5)}
def A_4():
    turn(A,"snarl",3.,"",40,(0,0,0),2,70); h=wp(A,"head"); look(h+Vector((1.45,-2.0,.12)),h+Vector((.06,.12,.02)),62); ink(.65)
def B_4():
    turn(B,"cast",2.,"",30,(0,0,0),2,70); h=wp(B,"head","head"); look(h+Vector((.50,-1.75,.02)),h+Vector((.14,.0,.00)),60); ink(.75)
def A_5():
    turn(A,"snarl",3.,"",30,(0,0,0),2,70); h=wp(A,"hand.L","head"); look(h+Vector((.7,-.75,1.75)),h+Vector((0,-.02,-.05)),50); ink(.7)
def B_5():
    turn(B,"stand",2.,"",35,(0,0,0),2,70); h=(wp(B,"foot.L")+wp(B,"foot.R"))/2; look(h+Vector((.9,-1.7,.45)),h+Vector((0,.03,.20)),50); ink(.8)
def height():
    show(Pillar_Intact=False); setA("stand",(-.95,0,0),28); setB("stand",(1.02,-.6,0),-28,{"thigh.R":(0,0,0),"shin.R":(0,0,0),"foot.R":(0,0,0),"foot.L":(0,0,0),"shin.L":(0,0,0),"thigh.L":(0,0,0)}); show(Ledges=False)
    f=obj("Slab",*world.cluster(np.random.default_rng(2),0,.6,3.6,3.,0.02,-3,.5,.0)[:2],FX,M["rock"],False); outline(f,.012,M["ink"]); look((-.35,-11.6,1.6),(-.45,0,1.75),46); world.rain(cam,1)
def S01():
    setA("stand",(-3,0,0),60); B.location=AWAY; e=bpy.data.objects["Fighter_A_Eye.L"]; m=A.matrix_world@A.pose.bones["head"].matrix@A.data.bones["head"].matrix_local.inverted(); p=m@Vector((.125,-.60,2.83)); n=(m.to_3x3()@Vector((1,-.42,.05))).normalized(); look(p+n*.62,p+Vector((0,0,.0)),85); ink(.35); world.lights((-.8,.35,-.45),(-.1,.9,.75),None); mats.dial(FogMax=0); world.rain(cam,3,90,.25,.58); bg(mats.lin("1C222B")); show(Ridges=False,Mist=False)
def S04(after=False):
    setA("stand",(-2.15,-.4,0.05),52,{"head":(-14,0,0),"neck2":(-6,0,0)} if not after else {"head":(-10,0,0),"spine":(20,0,0),"arm.L":(-6,-16,0),"wing1.L":(0,40,50)}); setB("stand",(2.35,.9,3.35),-48,{"head":(16,0,0)}); look((.1,-11.6,1.5),(.05,1.,2.75),24*1.22); world.rain(cam,4)
def S09():
    setB("slip",(0,0,0),-20,{}); h=wp(B,"head","head"); setA("strike",(0,0,0),80); look(h+Vector((-.12,-1.95,.06)),h+Vector((-.03,.02,.10)),85); put(A,"fing2.R",h+Vector((-.215,-.200,.110))); ink(.6); world.lights((.5,.7,-.6),(.95,.2,-.1),(-.9,-.4,.0)); mats.dial(FogStart=2,FogEnd=26); show(Pillar_Intact=False); world.rain(cam,9,260,.5,5)
def S12():
    show(Pillar_Intact=False,Ledges=False); setB("cast",(1.15,.2,-.2),-70,{"arm.L":(-104,-8,-20),"hand.L":(-40,0,0),"head":(-22,0,0)}); setA("dive",(0,0,0),74); put(A,"fing2.R",(.25,-.15,2.45)); look((.1,-7.4,.7),(-.25,0,2.35),27); ct=V(.28,-.12,2.3); wall(ct+V(.12,0,-.1),(.75,-.25,-.6),1.25,3,.75,ct); impact(); world.lights((.5,.5,-.7),None,None); burst(ct+V(0,-.25,0),.1,.62,26,flat("FFFFFF",None,1.,0),5,.035,(0,1,0)); speedlines(ct,100,.50); rocks((.1,1.6,2.1),(2.6,.6,2.8),34,6,.03,.17)
def S19():
    show(Pillar_Intact=False); setA("breath",(-2.3,0,0),74); setB("palm",(1.25,-.1,.55),-82,{"hand.L":(-74,0,0)}); j=(wp(A,"jaw")+wp(A,"head"))*.5; pm=wp(B,"hand.L"); q=pm+Vector((-.22,0,0)); look((-.25,-8.3,1.9),(-.35,0,2.25),32); world.lights((.35,.8,-.7),(.95,.35,-.15),(-.9,.3,-.05))
    j=V(*j); q=V(*q); stream([j,j*.6+q*.4+V(0,0,-.05),q+V(-.25,0,-.05),q],.09,.24,60,M["a_flame"],2); stream([q+V(-.05,0,0),q+V(.02,0,.5),q+V(-.35,.1,1.5),q+V(.5,.5,2.6)],.24,.42,78,M["a_flame"],5,1.5,"Bent",.35,True); burst(q+V(.08,0,0),.12,.55,18,M["fx_violet"],3,.035,(1,0,0)); wall(q+V(.12,0,0),(-1,0,0),.62,2); world.rain(cam,19)
def S23():
    show(Pillar_Intact=False,Ledges=False); setA("struck",(-.9,0,0),90); setB("palm",(0,0,0),-90,{"hand.L":(-80,0,0)}); c=wp(A,"chest","head").lerp(wp(A,"chest"),.35)+Vector((.36,-.05,0)); put(B,"hand.L",c); look((.1,-8.6,1.75),(.1,0,1.75),34); impact(); ink(1.); bg((0,0,0)); mats.dial(InkBW=1); world.lights((-.7,.45,-.55),None,None); burst(c+Vector((0,.30,0)),.1,.8,30,flat("FFFFFF",None,1.,0),8,.035,(0,1,0)); speedlines(c,120,.46,flat("FFFFFF",None,1.,0),seed=8); rocks((-.4,1.5,1.7),(2.4,.5,2.6),30,7,.03,.15)
def crater(at,shift=0): 
    for n in("Crater_Rim",): bpy.data.objects[n].location=(at[0],at[1],-2.9)
    bpy.data.objects["Rubble"].location=(at[0],at[1]-1.6,0)
def S26():
    show(Crater=True,Rubble=True); crater((-.9,1.0)); setA("down",(-.95,.9,-3.02),44); setB("stand",(1.15,.9,1.75),-40,{"head":(26,0,0)}); look((-.1,-8.6,2.7),(.0,1.0,.12),29); world.lights((.2,.85,-.75),(.9,-.4,-.1),(-.9,-.4,-.05)); mats.dial(FogStart=10.5,FogEnd=34); show(Ledges=True)
    for o in bpy.data.collections["Fighter_A_FX"].objects: o.hide_render=o.name.endswith(("neck1","neck2","chest","spine","pelvis"))
    bpy.data.objects["Ledge_Left"].hide_render=bpy.data.objects["Ledge_Right"].hide_render=True; world.rain(cam,26,900)
def S32():
    show(Pillar_Intact=False); setA("ignite",(-.1,.4,0),20); B.location=AWAY; look((.85,-5.2,.05),(.05,.2,2.35),24); world.lights((.3,.6,-.75),(.35,-.8,.55),None); P=[]; Q=np.random.default_rng(32)
    for i in range(270):
        a=Q.random()*6.28; r=.5+Q.random()*1.25; h_=Q.random(); P.append(flame((-.1+math.cos(a)*r,.95+abs(math.sin(a))*r*.8,-3.4+h_*4.7),(math.cos(a)*.45,.12,1),1.0+Q.random()*1.7,(.11+.15*Q.random())*(1.15-.4*h_),i))
    fobj("Ignition",merge(P),M["a_flame"]); h=V(*(wp(A,"jaw")+wp(A,"head")))/2; burst((0,1.6,2.0),1.2,3.4,30,M["fx_blue"],5,.022,(0,1,0)); rocks((0,.4,1.),(2.6,1.3,2.6),50,6,.03,.2); mats.dial(FogStart=6,FogEnd=40); world.rain(cam,32,300)
def S38(bw=False):
    show(Pillar_Intact=False,Ledges=False); C=V(0,-.1,2.2); setA("strike",(0,0,0),78); setB("palm",(0,0,0),-82,{"hand.L":(-70,0,0)}); put(A,"fing2.R",C+V(-.02,0,.02)); put(B,"hand.L",C+V(.06,0,-.02)); look((-.05,-6.7,1.55),(-.12,0,2.0),29)
    if bw: impact(); world.lights((.0,.75,-.7),None,None); burst(C+V(0,.35,0),.2,1.0,40,flat("000000",None,0.,0),9,.022,(0,1,0)); speedlines(C,140,.50,seed=38,side=-1); speedlines(C,140,.50,flat("FFFFFF",None,1.,0),seed=38,side=1); obj("BlackHalf",[(C[0],6,-30),(60,6,-30),(60,6,40),(C[0],6,40)],[(0,1,2,3)],FX,flat("000000",None,0.,0),False); rocks((0,1.5,1.9),(2.4,.5,2.8),40,8,.03,.2)
    else: world.lights((.1,.7,-.7),(-.85,.5,-.05),(.85,.5,-.05)); K=C+V(0,.16,0); burst(K,.25,1.4,30,M["fx_blue"],9,.032,(0,1,0)); burst(K,.25,1.4,30,M["fx_violet"],10,.032,(0,1,0)); burst(K,.1,.5,22,flat("FFFFFF",None,1.,0),11,.03,(0,1,0)); coils(); rocks((0,.4,1.9),(2,1,2.4),46,8); bg(mats.lin("717C8B")); mats.dial(FogStart=8,FogEnd=40); world.rain(cam,38,300)
def S38r():
    """The clash in the natural canyon."""
    S38(); import real; real.use(); [o.data.materials.__setitem__(0,real.debris()) for o in FX.objects if o.name.startswith("Debris")]
def S41():
    show(Pillar_Intact=False,Pillar_Shattered=True,Crater=True,Rubble=True); crater((.35,-1.6)); S04(True); smoke([(-1.1,3.4,-2.5,.75),(-.3,3.2,-2.35,.85),(.6,3.5,-2.3,.95),(1.4,3.6,-2.5,.8),(2.1,3.2,-2.7,.6),(.2,4.0,-1.6,.75),(.9,4.3,-1.2,.62),(.45,4.6,-.45,.50),(.8,4.9,.25,.36),(.55,5.0,.85,.24)],seed=2)
def report():
    """Numbers for the page: real height ratio and how close the contact shots really are."""
    dg=lambda: bpy.context.evaluated_depsgraph_get()
    def top(names,rig):
        z=[]
        for n in names: o=bpy.data.objects[n].evaluated_get(dg()); z+= [(o.matrix_world@v.co).z for v in o.data.vertices]
        return max(z)
    zero=lambda r:(pose(r,{},(0,0,0),(0,0,0),SA if r is A else 1))
    zero(A); a=top(["Fighter_A_Head"],A); zero(B); X=bpy.data.objects["Fighter_B_Head"].evaluated_get(dg()); b=max((X.matrix_world@v.co).z for v in X.data.vertices if (X.matrix_world@v.co).y<.05)
    print("HEIGHT A",round(a,3),"B",round(b,3),"ratio",round(a/b,3)); 
    for n in("S12","S23","S38"):
        clear(); globals()[n]()
        import mathutils; f=lambda names:[(o.matrix_world@v.co) for q in names for o in [bpy.data.objects[q].evaluated_get(dg())] for v in o.data.vertices]
        P=f({"S12":["Fighter_A_Claw1.R","Fighter_A_Claw2.R","Fighter_A_Claw3.R"],"S23":["Fighter_B_Hand.L"],"S38":["Fighter_A_Claw1.R","Fighter_A_Claw2.R","Fighter_A_Claw3.R","Fighter_A_Body"]}[n]); Q=f({"S12":["WallPanes"],"S23":["Fighter_A_Body"],"S38":["Fighter_B_Hand.L"]}[n]); k=mathutils.kdtree.KDTree(len(Q)); [k.insert(v,i) for i,v in enumerate(Q)]; k.balance(); print("GAP",n,round(min(k.find(v)[2] for v in P)*100,1),"cm")
def stage(n):
    """Pose, light and frame one shot without rendering it."""
    clear(); normal(); 
    for o in bpy.data.objects:
        if o.name.startswith(("Fighter_A_Flame","Ledge_")): o.hide_render=False
    if n in T: T[n]()
    else: {"A_4_roar":A_4,"B_4_face":B_4,"A_5_arm":A_5,"B_5_legs":B_5,"height":height,"S38_flash":lambda:S38(True)}.get(n,globals().get(n))()
LIVE=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),".live")
def shot(n):
    stage(n)
    if os.path.isdir(LIVE): open(LIVE+"/now","w").write(n)      # tells the live viewer which shot is being worked on
    w,h=(1080,1350) if n[:2] in("A_","B_") else (1080,1920); snap(f"{OUT}/{n}.png",int(w*SC),int(h*SC),int(os.environ.get("SPP",48)))
ALL=[*T,"A_4_roar","B_4_face","A_5_arm","B_5_legs","height","S01","S04","S09","S12","S19","S23","S26","S32","S38","S38r","S38_flash","S41"]
if __name__=="__main__" and os.environ.get("REPORT"): report()
elif __name__=="__main__":
    for n in os.environ.get("SH",",".join(ALL)).split(","): shot(n)
