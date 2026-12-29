"""TEST 1, 180 frames = 6 s: a flies and banks | b dives, brakes, hovers against the calm one | c dragon's face | d the calm one's face | e,f both take a hit.
FR=0-179 SCALE SPP STEP OUTF: see docs/CODE-MAP.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import film; from film import *; import life,face,air,time,traceback; air.film=film; face.film=film
from life import *
face.setup(flat); film.lids=lambda *a:None; film.fire=lambda:None; film.M_FL=__import__('mats').get()['a_flame']; sh_look=sh.look; cam_=bpy.data.objects.get(sh.cam.name) if hasattr(sh,'cam') else S.camera
PA=V(0,-.02,1.75); PB=V(0,.02,1.12)                                                # the middle of each body
def cam(pos,to,mm,roll=0.,slow=1.,fine=1.,z=0.):
    """hand-held: slow drift + tiny tremor + the jolt of a hit, all as a share of the picture"""
    x,y,r=life.hand(film.F,slow,fine); j,l,q=shake(); d=np.linalg.norm(V(*pos)-V(*to))*36/mm*.9; p=V(*pos); t=V(*to); f=(t-p)/np.linalg.norm(t-p); rt=np.cross(f,V(0,0,1)); rt/=np.linalg.norm(rt); up=np.cross(rt,f)
    sh_look(p+rt*x*.5*d*.3+V(0,0,1)*y*.3*d*.3,t+rt*(x+j*.9)*d+up*(y+l*.9)*d,mm,roll=roll+r+q)
def ez(a,b,k,e="io"): return EZ[e](min(1,max(0,(k-a)/(b-a))))
def keyed(K,f): return at(K,f,1,{})
def add(*D):
    o={}
    for d in D:
        for b,v in d.items(): q=o.get(b,(0,0,0)); o[b]=tuple(x+y for x,y in zip(q,v))
    return o
def faceat(K,f):
    """K=[(frame,name or dict,ease)]"""
    w=K[0]; 
    if f<=K[0][0]: return K[0][1]
    for p,q in zip(K,K[1:]):
        if f<=q[0]: return face.blend(p[1],q[1],EZ[q[2] if len(q)>2 else "io"]((f-p[0])/(q[0]-p[0])))
    return K[-1][1]
FA=lambda n,**q:{**face.named("A",n),**q}; FB=lambda n,**q:{**face.named("B",n),**q}
# dragon in the air ---------------------------------------------------------------------------------------------------------
FLYA={"arm.L":(-28,-20,0),"arm.R":(-28,20,0),"fore.L":(-58,0,0),"fore.R":(-58,0,0),"thigh.L":(26,-4,0),"thigh.R":(36,4,0),"shin.L":(34,0,0),"shin.R":(26,0,0),"meta.L":(26,0,0),"meta.R":(30,0,0),"tail1":(6,0,0),"tail2":(4,0,0),"jaw":(8,0,0)}
TA=2.1                                                                                                                                                                # the tail, legs and wing tips are heavy: seconds run a touch slower
def flyer(path,face_to,phase,T,gaze,extra=lambda f:{},wing=lambda f:{},base=FLYA,lift=.75,curl=lambda f:{},mx=.80,yb=0.):
    def P(f):
        v=path(f,1)*30; a=path(f,2)*900; ph=phase(f); q=wing(f); am=q.get("amp",1.)*(1-q.get("tuck",0))*(1-q.get("glide",0))*(1-q.get("flare",0)); R=steady(lambda g:attitude(path(g,1)*30,path(g,2)*900,face_to(g),mx=mx),f); com=path(f)+V(0,0,1)*life.bob(ph,T,lift*am)
        s=math.sin(ph%1*2*math.pi-.5)*am; W=flap(ph,q.get("amp",1.),q.get("glide",0),q.get("tuck",0),q.get("flare",0),q.get("bank",0))
        return dict(P=add(base,W,{"pelvis":(-5*s,0,0),"spine":(-3*s,0,0),"chest":(6*s,0,0),"clav.L":(0,-5*s,0),"clav.R":(0,5*s,0),"thigh.L":(6*s,0,0),"thigh.R":(5*s,0,0),"arm.L":(5*s,3*s,0),"arm.R":(5*s,-3*s,0),"tail1":(-7*s,0,0),"tail2":(-4*s,0,0)},extra(f)),loc=seat(R,com,PA,sh.SA),rot=R,sc=sh.SA,gaze=gaze(f),curl=curl(f))
    return P
def clawcurl(v): return {f"fing{i}.{n}":v*(1+.12*i) for i in(1,2,3) for n in "LR"}
# a -------------------------------------------------------------------------------------------------------------------------
Pa=Path([(-14,(3.2,21,8.6)),(0,(2.0,16.4,5.9)),(15,(-.75,12.6,4.0)),(30,(-1.05,9.0,4.6)),(44,(.75,6.0,6.6)),(58,(3.4,3.0,9.6))])
def ph_a(f): return .10+f/19.
def T1a():
    """It comes for us out of the storm. The camera backs away in front of it."""
    k=film.k; base(); gone(B); fl=lambda f:V(0,-1,.0)+V(*Pa(f,1))*1.2
    run(A,"A",flyer(Pa,fl,ph_a,.62,lambda f:((.9,1.6,4.4),1.,.55,80),extra=lambda f:{"jaw":(12*ss(18,26,f)+5*math.sin(f*.3),0,0)},curl=lambda f:clawcurl(-14)),k,"a0",air=True)
    p=Pa(k); face.apply("A",faceat([(0,FA("glare")),(16,FA("glare")),(26,FA("snarl"))],k),FX); z=ez(0,47,k)
    cam((.35+.25*z,4.3-2.6*z,3.5+.75*z),Pa(k-2.)*V(.90,.96,.97)+V(.02,.4,.42),42-15*z,roll=-6*ss(4,20,k)+10*ss(24,44,k),slow=1.3); paint.sky((0,.985,.2),1.2,1.1); fl_=air.weather((4,-11,5)); air.shafts(0,34,20,4,.05); key((-.35,.55,-.75),(.9,.3,.1),(-.9,.3,.1)); ice((.05,-.9,-.45),.8+2.2*fl_); pt(p+V(-2.2,1.6,1.),BL,260); pt(p+V(2.4,1.8,.6),VI,190)
    air.fire2("a0",k); air.jaw("a0",k,1.,1.)
    air.falls([(-3.5,12.5,5.6,8.5,.8,11),(4.3,15.5,7.5,10.,.9,12)]); fogs(30,-1,11,3.,.7,3,.3); fogs(16,-3.,6,2.,.5,5,.3); stones((0,17,3.),(4,6,5),26,6,.03,.16); rain(41,gl_(-.30),1.,1.)
def gl_(l): return l*(.70+.45*air.gust(film.F))                                  # gusts lean the rain
def fogs(y,z,w,h,a,sd,sc,x=0): mist((x+1.2*life.noise(film.F/60.,sd),y,z),w,h,"53688F",a,sd+film.F*.022,sc)
# b -------------------------------------------------------------------------------------------------------------------------
Pb=Path([(-12,(-3.4,19.5,14.8)),(4,(-2.5,13.4,9.7)),(14,(-1.85,9.3,5.7)),(22,(-1.32,7.6,4.55)),(31,(-1.12,7.35,4.72)),(46,(-1.14,7.35,4.80)),(64,(-1.14,7.35,4.80))])
HB0=V(1.30,6.6,4.45)
def ph_b(f): return .02 if f<20 else .02+(f-20)/19.
def posB(f):
    g=f/30; return HB0+V(.05*math.sin(g*2.1)+.26*ss(17,23,f)*math.exp(-max(0,f-23)/12)-.10*ss(30,36,f),0,.055*math.sin(g*2.7+.6)+.10*ss(28,40,f))
BH={"spine":(-3,0,6),"chest":(-4,0,8),"thigh.L":(-30,0,-4),"shin.L":(46,0,0),"foot.L":(34,0,0),"thigh.R":(8,0,3),"shin.R":(26,0,0),"foot.R":(40,0,0),"tail1":(10,0,0),"tail2":(6,0,-8),"tail3":(-6,0,-12),"head":(4,0,0)}
ARM0={"arm.L":(10,-14,0),"arm.R":(8,16,0),"fore.L":(-18,0,0),"fore.R":(-22,0,0)}
ARM1={"arm.L":(-26,-34,0),"arm.R":(-14,30,0),"fore.L":(-42,0,0),"fore.R":(-60,0,0),"hand.L":(-26,0,0),"hand.R":(-20,0,0),"clav.L":(0,-5,0)}
ARM2={"arm.L":(-84,-14,-18),"arm.R":(-40,34,0),"fore.L":(-14,0,0),"fore.R":(-64,0,0),"hand.L":(-58,0,0),"hand.R":(-34,0,0),"clav.L":(0,-3,-10),"chest":(4,0,-22),"spine":(2,0,-12)}
AK=[(-20,ARM0),(6,ARM0),(17,ARM1,"io"),(26,{**ARM1,"arm.L":(-20,-40,14),"chest":(0,0,14)},"io"),(33,ARM2,"back"),(60,{**ARM2,"arm.L":(-88,-16,-18)},"io")]
def fcurl(f,o=0):
    """fingers open one after another, never together"""
    C={}
    for s,n,l in((1,"L",0),(-1,"R",3)):
        for i in range(4): g=f-l-i*1.6; c=mixc([(0,34),(10,30),(18,52-6*i),(25,58),(34,-6+4*i),(40,6+5*i),(60,10+6*i)],g+o)+5*math.sin(g*.16+i*.9); C[f"f{i}a.{n}"]=c*.8; C[f"f{i}b.{n}"]=c*1.05
        C[f"tha.{n}"]=12+6*math.sin(f*.13)
    return C
def mixc(K,f): return at([(a,float(b)) for a,b in K],f)
def Bhover(f):
    g=f/30; p=posB(f); lean=5*math.sin(g*2.1+1.2)-15*ss(17,22,f)*math.exp(-max(0,f-22)/12)+8*ss(29,34,f); R=Euler((rad(4+lean),rad(3*math.sin(g*1.7)),rad(-80+5*math.sin(g*1.3)))).to_matrix(); br=math.sin(g*3.0)
    return dict(P=add(BH,keyed(AK,f),{"chest":(-2.2*br,0,0),"clav.L":(0,-2*br,0),"clav.R":(0,2*br,0)}),loc=seat(R,p,PB,1.),rot=R,gaze=(tuple(Pb(f-1.5)+V(.5,-.2,1.2)),.85,.8,62),curl=fcurl(f))
def T1b():
    k=film.k; base(); br=ss(13,20,k)
    wg=lambda f:dict(tuck=1-ss(11,16.5,f),flare=ss(12,17,f)*(1-ss(20,24,f)),amp=1.)
    fl=lambda f:V(.95,-.30-.62*ss(16,26,f),0); ex=lambda f:{"thigh.L":(-52*ss(13,19,f)*(1-.55*ss(24,34,f)),0,0),"thigh.R":(-40*ss(14,20,f)*(1-.5*ss(24,34,f)),0,0),"arm.L":(-20*ss(13,18,f)*(1-ss(19,27,f))+58*ss(19,28,f),-24*ss(14,20,f),0),"arm.R":(-14*ss(13,18,f)*(1-ss(20,28,f))+44*ss(20,29,f),22*ss(14,20,f),0),"fore.L":(-14*ss(20,30,f),0,0),"fore.R":(-6*ss(20,30,f),0,0),"clav.L":(4*ss(20,30,f)*math.sin(f*.2),0,0),"jaw":(26*ss(17,22,f)*(1-.6*ss(28,36,f)),0,0),"tail1":(-14*ss(14,20,f)*(1-ss(24,34,f)),0,0)}
    run(A,"A",flyer(Pb,fl,ph_b,.62,lambda f:(tuple(posB(f)+V(0,0,.8)),1.,.7,78),extra=ex,wing=wg,curl=lambda f:clawcurl(-34*ss(12,18,f)+22*ss(26,34,f)),mx=.86),k,"b0",air=True,kick=((17,(1.2,-1.2,-3.0)),)); run(B,"B",Bhover,k,"b1",air=True,kick=((19,(1.6,0,.5)),))
    face.apply("A",faceat([(0,FA("glare")),(12,FA("glare")),(19,FA("snarl")),(30,FA("snarl")),(40,FA("glare"))],k),FX); face.apply("B",faceat([(0,FB("calm",lid=.42)),(9,FB("calm",lid=.42)),(12,FB("snap"),"out"),(22,FB("snap")),(29,FB("glare"))],k),FX)
    z=ez(20,47,k); cam((-.05,-1.15-1.0*z,4.75+.25*z),(-.10,7.,5.62-.35*ss(0,20,k)+.10*z),33.5-1.5*z,roll=3-3*ss(6,22,k),slow=1.1); paint.sky((0,.985,.22),1.2,1.1); key((.15,.65,-.75),(-.9,.35,-.05),(.9,.35,-.05)); ice((.05,-.93,-.36),.7); pt((-3.6,9.4,6.4),BL,520); pt((3.6,9.2,5.6),VI,520); fogs(17,.5,8,2.4,.7,3,.3); air.weather(); air.shafts(0,30,20,4,.05); air.falls([(-3.3,10.,4.6,8.,.7,11),(3.5,10.5,4.2,8.,.8,12)]); air.fire2("b0",k); air.jaw("b0",k,.75+.5*ss(14,20,k)); air.eyes("b0",k,"A","FF3B2A","FFC2A8",.9)
    # the braking wings throw a wall of air; it bends the rain and shoves loose stones, and the raised hand takes hold of them
    h=[V(*wp(B,q)) for q in("hand.L","hand.R")]; Q=np.random.default_rng(8); X=[]
    for i in range(26):
        o=Q.random(6); a0=V(-.9+3.6*o[0],5.6+2.6*o[1],2.2+2.6*o[2]); lag=2+5*o[3]; up=ss(16+lag,30+lag,k); b=1.7+.8*o[4]; hh=h[0]*.7+h[1]*.3; an=i*2.4+k*.05; tgt=HB0+V(-.10+b*.62*math.cos(an)*.75,.8*math.sin(an),.55+1.15*(o[5]-.35)+.05*math.sin(k*.2+i)); gst=V(1.5,0,.5)*(.25+o[1])*(EZ["out"](min(1,max(0,(k-17-o[0]*4)/10)))-ss(26,38,k)); p=a0*(1-up)+tgt*up+gst*.6; r=.035+.075*o[2]
        fr=life.rot2((0,0,1),(math.sin(i+k*.07*(1+o[0])),math.cos(i*2+k*.05),math.sin(i*3+k*.04))); X.append((np.array(fr)@(sh.shard((0,0,-r),(0,0,r*1.15),r*.85,i,flat=.8)[0]).T).T+p); 
    F0=sh.shard((0,0,-1),(0,0,1),1,0)[1]; n_=len(X[0]); o=obj("HeldStones",np.concatenate(X),[tuple(v+n_*i for v in q) for i in range(len(X)) for q in F0],FX,M_["rock"],False)
    gl=ss(22,34,k); 
    if gl>.05:
        pt(h[0]+V(-.1,-.25,.0),VI,26*gl)
        for i in range(3): glow(h[0]+V(-.12-.05*i,0,.03),(.10+.05*i)*gl*(1+.15*math.sin(k*1.9+i)),"C9A0FF",.5)
    rain(42,gl_(-.22)+.35*ss(17,21,k)*(1-ss(23,34,k)),1.,1.)
M_=dict(rock=None)
# faces ---------------------------------------------------------------------------------------------------------------------
def headpt(r,q): return r.matrix_world@r.pose.bones["head"].matrix@r.data.bones["head"].matrix_local.inverted()@Vector(q)
def T1c():
    """glare .. chin tucks, breath in .. roar"""
    k=film.k; base(); gone(B); NK=[(0,{"neck1":(2,0,0),"neck2":(6,0,0),"head":(4,0,0),"jaw":(4,0,0)}),(9,{"neck1":(3,0,1),"neck2":(8,0,1),"head":(7,0,2),"jaw":(2,0,0)}),(14,{"neck1":(-9,0,0),"neck2":(4,0,0),"head":(20,0,-3),"jaw":(-5,0,0),"chest":(-8,0,0),"spine":(-5,0,0)},"io"),(17,{"neck1":(-11,0,0),"neck2":(4,0,0),"head":(23,0,-3),"jaw":(-6,0,0),"chest":(-9,0,0),"spine":(-6,0,0)}),(21,{"neck1":(20,0,0),"neck2":(20,0,0),"head":(-20,0,4),"jaw":(50,0,0),"chest":(6,0,0),"spine":(4,0,0)},"out"),(28,{"neck1":(17,0,0),"neck2":(18,0,0),"head":(-17,0,5),"jaw":(46,0,0),"chest":(4,0,0),"spine":(3,0,0)})]
    def P(f):
        q=keyed(NK,f); b=math.sin(f*.21); t=ss(20,22,f)*math.sin(f*2.9); return dict(P=add(sh.Apose["roar"],{"wing1.L":(0,8,12-20*ss(17,22,f)),"wing1.R":(0,-8,-12+20*ss(17,22,f)),"jaw":(-40,0,0),"neck1":(12,0,0),"neck2":(10,0,0),"head":(8,0,0),"chest":(14,0,0),"spine":(12,0,0)},q,{"chest":(-2*b,0,0),"head":(t*.9,0,t*.7),"jaw":(t*1.8,0,0)}),loc=(-.2,6,2.),rot=Euler((0,0,rad(58))).to_matrix(),sc=sh.SA)
    run(A,"A",P,k,"c",kick=((20,(0,-1.5,.8)),)); face.apply("A",faceat([(0,FA("glare",lid=.52)),(7,FA("glare")),(14,FA("snarl",lid=.66,low=.6)),(17,FA("snarl",lid=.72,low=.6)),(20,FA("roar"),"out"),(28,FA("roar",lid=.26))],k),FX)
    c=V(*headpt(A,(0,-.60,2.80))); z=ez(17,21,k,"out"); o0=V(-.2,6,2); m0=o0+V(.50,-.32,2.93); cam(m0+V(.62,-1.95,-.20)+V(.10,-.10,-.10)*z,m0+(c-m0)*.80+V(.02,0,.02-.07*z),52-5*z+.12*k,roll=-5+9*z,slow=.7)
    paint.sky((0,.98,.2),1.,1.); key((-.55,.60,-.58),(.9,.3,.1),(-.8,.45,.1)); ice((.05,-.9,-.4),.5); pt(c+V(-1.5,1.,.5),BL,70); pt(c+V(1.7,.9,.2),VI,60+240*0); fogs(15,2,7,2.5,.6,3,.3); air.weather(); su=ss(9,14,k)*(1-ss(17,18.5,k)); fw=ss(18,20.5,k); air.fire2("c",k,1+.35*fw-.25*su); air.jaw("c",k,1.-.45*su+.35*fw,1.,fw*(.86+.14*math.sin(k*1.7)),su,1.6); pt(c+V(.5,-.7,-.25),BL,34*fw*(.8+.3*rnd(film.F)))
    rain(43,gl_(-.25),.8,.7)
def halfface(c,side,gap):
    """one side of the face lit, the other in deep shadow, a razor of violet on the edge"""
    key((.60*side,.10,-.79),(.95,-.35,-.12),(-.95,-.30,-.02)); paint.sky(gap,.95,.80,(.80,.86,1.)); ice((.05,-.9,-.4),.35)
def T1d():
    """Eyes closed, power gathering. They open. It looks up at what is coming, and the rain stops for it."""
    k=film.k; base(); gone(A)
    def P(f):
        b=math.sin(f*.17); st=ss(15,20,f); t=st*math.sin(f*2.7); q=at([(0,{"neck":(8,0,0),"head":(13,3,2)}),(6,{"neck":(9,0,0),"head":(14,3,2)}),(9,{"neck":(6,0,0),"head":(8,2,0)},"out"),(14,{"neck":(5,0,-1),"head":(7,-2,-3)}),(18,{"neck":(6,0,-2),"head":(5,-5,-4),"chest":(3,0,0)},"out"),(28,{"neck":(7,0,-2),"head":(5,-7,-5),"chest":(4,0,0)})],f,1,{}); A_=at([(0,{"arm.R":(-40,-4,16),"fore.R":(-70,0,0),"hand.R":(-10,0,0)}),(12,{"arm.R":(-42,-4,16),"fore.R":(-71,0,0),"hand.R":(-10,0,0)}),(19,{"arm.R":(-58,-6,20),"fore.R":(-62,0,0),"hand.R":(-34,0,0)},"out")],f,1,{})
        return dict(P=add({"arm.L":(16,-14,0),"fore.L":(-26,0,0)},A_,q,{"chest":(-2*b,0,0),"head":(t*.4,0,t*.5),"hand.R":(t*1.5,0,t)}),loc=(.2,6,2+.03*b),rot=Euler((0,0,rad(-42+2*b))).to_matrix(),curl={**{f"f{i}{q_}.R":(14+7*i)*(1-st)+(26+9*i+4*t)*st for i in range(4) for q_ in "ab"}})
    run(B,"B",P,k,"d",kick=((16,(0,.5,.6)),)); st=ss(15,19,k); c=V(*headpt(B,(0,-.06,1.86))); z=ez(6,9,k,"out")*.3+ez(15,20,k,"out")*.7; c0=V(.2,6,2)+V(-.03,-.03,1.86); cp=c0+V(.40,-1.30,-.50)*(1-.13*z); cam(cp,c0+(c-c0)*.75+V(-.075,0,.020),51+5*z,roll=6-9*z,slow=.6)
    d=c-cp+V(-1.1,0,.25); d/=np.linalg.norm(d); halfface(c,1,tuple(d)); face.apply("B",faceat([(0,FB("serene")),(6,FB("serene")),(8,FB("snap",lid=.04,glow=1.),"out"),(10,FB("snap")),(14,FB("glare")),(19,FB("strain"),"out"),(28,FB("strain",lid=.54,glow=.9+.1*math.sin(k)))],k),FX)
    air.weather(); air.shafts(-2,26,14,3,.05); fogs(15,2,7,2.5,.6,3,.3); fl_=(1+.25*math.sin(k*2.3))*st; h=V(*wp(B,"hand.R")); pt(c+V(.55,.35,-.15),VI,5+17*fl_); pt(c+V(-.5,-.15,-.7),VI,7*fl_); pt(c+V(-1.6,.5,.2),BL,9)
    # what the power does to the world: drops hang, grit rises
    sp=1-.93*ss(13,18,k); Q=np.random.default_rng(3); X=[]
    for i in range(24):
        o=Q.random(6); u=max(0,k-13-4*o[3]); p=c+V(-.75+1.5*o[0],-.35+1.2*o[1],-1.05+.5*o[2]+.030*u*(.6+o[4])+.0006*u*u); r=(.006+.014*o[5]); a_=i*2.1+k*.09*(1+o[0]); X.append((np.array(life.rot2((0,0,1),(math.sin(a_),math.cos(a_*1.3),math.sin(a_*.7)+.2)))@(sh.shard((0,0,-r),(0,0,r*1.2),r*.85,i,flat=.8)[0]).T).T+p)
    if k>=13: F0=sh.shard((0,0,-1),(0,0,1),1,0)[1]; n_=len(X[0]); obj("Grit",np.concatenate(X),[tuple(v+n_*i for v in q) for i in range(len(X)) for q in F0],FX,M_["rock"],False)
    if k>=14: hung(c+V(0,.1,-.05),(.85,.7,1.),46,31,.0055,-.018*max(0,k-16),0.,.002)
    rain(44,gl_(-.25),.9*(1-.75*ss(13,18,k)),.7*(1-ss(13,17,k)))
def hitcam(c,d,mm,k,roll): cam(c+d,c,mm,roll=roll,slow=.6)
def T1e():
    """the dragon takes it on the jaw"""
    k=film.k; base(); gone(B); K=[(0,{"neck1":(2,0,-4),"neck2":(2,0,-6),"head":(0,0,-6),"jaw":(26,0,0)}),(1,{"neck1":(2,0,-4),"neck2":(2,0,-6),"head":(0,0,-6),"jaw":(26,0,0)}),(3,{"neck1":(-12,-2,-2),"neck2":(-10,-4,-3),"head":(4,-13,-3),"jaw":(-5,0,-6),"chest":(-9,0,-2)},"out"),(5,{"neck1":(-13,-2,-2),"neck2":(-11,-4,-3),"head":(3,-15,-3),"jaw":(-6,0,-7),"chest":(-10,0,-2)},"lin"),(13,{"neck1":(2,0,-2),"neck2":(6,0,-3),"head":(6,-3,-2),"jaw":(-3,0,-1),"chest":(0,0,-2)},"io")]
    f_=k if k<3 else max(3,k-1.5) if k<6 else k-1.5+1.5*ss(6,12,k)
    def P(f): return dict(P=add({b:v for b,v in sh.Apose["stand"].items() if b!="jaw"},keyed(K,f)),loc=(-.3-.10*ez(2,4,f,"out"),6,2.),rot=Euler((rad(-5*ez(2,4,f,"out")),0,rad(66+2*ez(2,4,f,"out")))).to_matrix(),sc=sh.SA)
    run(A,"A",P,f_,"e",kick=((3,(-6,1,2.5)),)); face.apply("A",faceat([(0,FA("shock")),(1,FA("shock")),(3,FA("pain"),"out"),(8,FA("pain",lid=.92)),(13,FA("glare",lid=.5))],k),FX)
    c0=V(-.3,6,2)+V(.55,-.50,2.86); c=V(*headpt(A,(0,-.60,2.75))); cam(c0+V(.55,-2.1,-.10),c0+(c-c0)*.6+V(.02,0,-.04),50,roll=-3+7*ez(2,4,k,"out"),slow=.5)
    paint.sky((0,.98,.2),1.,1.); key((-.35,.7,-.6),(.9,.3,.1),(-.8,.45,.1)); ice((.05,-.9,-.4),.5); fl=math.exp(-max(0,k-2)/2.2)*(k>=2); q=V(*headpt(A,(-.05,-1.02,2.66))); pt(c+V(1.4,.7,.2),VI,60+500*fl); pt(c+V(-1.5,.9,.5),BL,80)
    if k>=2 and k<8: j=k-2; burst(q+V(.10,.25,0),.10+.16*j,.50+.42*EZ["out"](min(1,j/4)),20,M["fx_violet"],4,.024*max(.08,1-j/5.5),(0,1,0)); glow(q+V(.05,-.1,0),(.55+.1*j)*math.exp(-j/3),'E9D8FF',.5*math.exp(-j/2),1.6); stones(q,(.3+.16*j,.3,.3+.15*j),16,5,.008,.035)
    rain(45,gl_(-.25)+.5*fl,.8,.7); air.weather(); fogs(15,2,7,2.5,.6,3,.3); air.fire2('e',f_,1.+.3*fl); air.jaw('e',f_,1.-.6*ss(2,4,k)*(1-ss(6,12,k)),1.,0.,0.,1.6)
def T1f():
    """The answer lands. Its head is thrown aside, the eyes never close, and they come back burning."""
    k=film.k; base(); gone(A); K=[(0,{"neck":(6,0,0),"head":(8,-4,-2)}),(1,{"neck":(6,0,0),"head":(8,-4,-2)}),(3,{"neck":(-3,3,4),"head":(6,9,9),"chest":(-6,0,3),"spine":(-4,0,2)},"out"),(5,{"neck":(-4,3,5),"head":(6,10,10),"chest":(-7,0,3),"spine":(-4,0,2)},"lin"),(10,{"neck":(5,0,0),"head":(6,-4,-3),"chest":(3,0,0)},"io"),(13,{"neck":(6,0,-1),"head":(6,-6,-4),"chest":(4,0,0)})]
    f_=k if k<3 else max(3,k-1.5) if k<6 else k-1.5+1.5*ss(6,12,k); ar=at([(0,{"arm.L":(-60,-20,-20),"fore.L":(-70,0,0),"hand.L":(-30,0,0)}),(2,{"arm.L":(-60,-20,-20),"fore.L":(-70,0,0),"hand.L":(-30,0,0)}),(5,{"arm.L":(-20,-54,0),"fore.L":(-50,0,0),"hand.L":(20,0,0)},"out"),(13,{"arm.L":(-34,-40,-6),"fore.L":(-76,0,0),"hand.L":(-20,0,0)})],k,1,{})
    def P(f): return dict(P=add({"arm.R":(6,18,0),"fore.R":(-30,0,0)},ar,keyed(K,f)),loc=(.25+.10*ez(2,4,f,"out"),6,2.),rot=Euler((rad(-6*ez(2,4,f,"out")+7*ss(7,12,f)),0,rad(-44+4*ez(2,4,f,"out")-5*ss(7,12,f)))).to_matrix(),curl={f"f{i}{q_}.L":16+8*i+20*math.exp(-max(0,f-3)/3.)*(f>3) for i in range(4) for q_ in "ab"})
    run(B,"B",P,f_,"f",kick=((3,(2.6,.6,1.2)),)); c0=V(.25,6,2)+V(-.03,-.03,1.86); c=V(*headpt(B,(0,-.06,1.86))); cp=c0+V(.34,-1.42,-.40); cam(cp,c0+(c-c0)*.7+V(-.03,0,.04),58,roll=-3+8*ez(2,4,k,"out")-6*ss(7,12,k),slow=.5)
    d=c-cp+V(-1.1,0,.25); d/=np.linalg.norm(d); halfface(c,1,tuple(d)); fl=math.exp(-max(0,k-2)/2.2)*(k>=2); face.apply("B",faceat([(0,FB("glare")),(1,FB("glare")),(3,FB("recoil"),"out"),(6,FB("recoil",lid=.70)),(10,FB("glare",glow=1.,lid=.52)),(13,FB("strain"))],k),FX)
    q=c+V(-.26,.02,-.03); pt(c+V(-.9,-.1,.1),BL,8+150*fl); pt(c+V(.55,.35,-.15),VI,9+10*ss(7,11,k)); air.weather(); air.shafts(-2,26,14,3,.05); fogs(15,2,7,2.5,.6,3,.3)
    if k>=2 and k<8: j=k-2; burst(q+V(-.03,.12,0),.05+.08*j,.24+.22*EZ["out"](min(1,j/4)),18,film.M_FL,6,.012*max(.08,1-j/5.5),(0,1,0)); glow(q+V(-.03,-.06,0),(.26+.05*j)*math.exp(-j/3),"D6F0FF",.7*math.exp(-j/3),1.6)
    if k>=2: E=np.random.default_rng(6); air.dots([q+V(E.normal(.25,.9),E.normal()*.5,E.normal(.3,.8))*(1-math.exp(-(k-1)*.16))*.62-V(.02,0,.0035*(k-2))*(k-2) for i in range(26)],[(.004+.006*E.random())*max(.1,1-(k-2)/13) for i in range(26)],flat("8FE0FF",None,1.,0))
    rain(46,gl_(-.25)-.5*fl,.8,.7)
J=dict(shake=[(17,.012,8)]); SEG=[("T1a",0,47,T1a,dict(alive=0)),("T1b",48,95,T1b,J),("T1c",96,123,T1c,dict(shake=[(20,.016,8)])),("T1d",124,151,T1d,dict(shake=[(18,.006,8)],dark=1.)),("T1e",152,165,T1e,dict(shake=[(2,.040,6)])),("T1f",166,179,T1f,dict(shake=[(2,.040,6)],dark=1.))]
film.SEG=SEG
if __name__=="__main__":
    M=globals().get("M") or __import__("mats").get(); M_["rock"]=next((m for n,m in (M.items() if hasattr(M,"items") else []) if "rock" in n.lower() or "stone" in n.lower()),None) or flat("3A4152"); globals()["M"]=M
    O=os.environ["OUTF"]; os.makedirs(O,exist_ok=True); W=float(os.environ.get("SCALE",.25)); SPP=int(os.environ.get("SPP",2)); FR=[]
    for q in os.environ["FR"].split(","): a,_,b=q.partition("-"); FR+=range(int(a),int(b or a)+1,int(os.environ.get("STEP",1)))
    if os.environ.get("CHECK"):
        import json; D={}; _r=bpy.ops.render.render
        class N: 
            def __call__(s,*a,**q): return None
        film.S.render.filepath=""; 
        for f in FR:
            nm,a,b,fn,spec=film.seg_of(f); film.F=f; film.k=f-a; film.n=b-a+1; film.SP={**spec}; S.render.resolution_x,S.render.resolution_y=1080,1920; fn(); mv=np.array(cam_.matrix_world); L=cam_.data.lens; H_=36 if True else 0
            for w,r in(("A",A),("B",B)):
                if r.location.y<-100: continue
                D[f"{f}{w}"]=dict(s=nm,b={q.name:[round(x,4) for x in (r.matrix_world@q.tail)] for q in r.pose.bones},l={q.name:round(math.degrees((q.parent.matrix.to_3x3().inverted()@q.matrix.to_3x3()@((q.parent.bone.matrix_local.to_3x3().inverted()@q.bone.matrix_local.to_3x3()).inverted())).to_quaternion().angle),1) for q in r.pose.bones if q.parent})
        json.dump(D,open(O+f"/check_{FR[0]}.json","w")); print("CHECKED",len(FR)); sys.exit()
    S.render.image_settings.file_format="JPEG"; S.render.image_settings.quality=92; t=time.time(); film.render(FR[0],O+f"/.w{os.getpid()}.jpg",.1,1); os.remove(O+f"/.w{os.getpid()}.jpg"); bad=0
    FR=[f for f in FR if not(os.environ.get("SKIP") and os.path.exists(f"{O}/{f:04d}.jpg"))]
    for i,f in enumerate(FR):
        try: film.render(f,f"{O}/{f:04d}.jpg",W,SPP)
        except Exception: traceback.print_exc(); bad+=1; 
        if bad>1: break
        if i%8==7: film.purge()
    print("TEST1",len(FR),"frames",round(time.time()-t,1),"s")
