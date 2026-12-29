"""Rain, the stone, the needles, the ignition, the launch: S26-S37 (frames 690-1085)."""
from duel import *
from duel2 import WL,ripples,LIMP,DUST,PALM_,fist
STONE=V(.42,-1.55,WZ+.13)                                                           # where the last stone lies in the water
CUP={"arm.L":(-38,10,-16),"arm.R":(-38,-10,16),"fore.L":(-58,0,-18),"fore.R":(-58,0,18),"hand.L":(-6,0,-20),"hand.R":(-6,0,20)}
def brace(D0=V(-.45,1.35,0)):
    """the wet rock it holds on to: gives the point on top of it"""
    o=real.chunk(FX,"Brace",4,1.); o.location=(D0[0]+1.16,D0[1]-1.02,WZ+.02); o.scale=(.40,.34,.42); o.rotation_euler=(0,0,.6); bpy.context.view_layer.update(); mi=o.matrix_world.inverted(); p=mi@Vector((o.location.x-.06,o.location.y+.02,WZ+3)); d=(mi.to_3x3()@Vector((0,0,-1))).normalized(); ok_,l_,_,_=o.ray_cast(p,d); w=o.matrix_world@l_ if ok_ else Vector((o.location.x,o.location.y,WZ+.4)); return V(*w)
def slump(P,q):
    """head low, one claw hooked over the rock, slipping a little and holding again"""
    return arm(lambda f:(lambda o:{**o,"curl":{**(o["curl"] or {}),"fing1.L":-34,"fing2.L":-38,"fing3.L":-34}})(P(f)),"A","L",lambda f:q+V(-.03,.03-.03*ss(24,28,(film.F-film.k+f)-690),.055),bone="hand.L",it=10)
def down(D0=V(-.45,1.35,0),lean=84,yaw=14,z=.40,K=(),rise=lambda f:0.):
    """the dragon lying where it fell: chest on the stones, head toward us, one arm thrown forward"""
    o={**LIMP,"spine":(-6,0,4),"chest":(-8,0,4),"neck1":(-6,0,4),"neck2":(-2,0,6),"head":(6,16,12),"jaw":(2,0,0),"arm.L":(-128,-26,0),"fore.L":(-34,0,0),"hand.L":(38,0,0),"arm.R":(-40,64,0),"fore.R":(-40,0,0),"thigh.L":(-14,-16,0),"shin.L":(34,0,0),"thigh.R":(-4,18,0),"shin.R":(18,0,0),"tail1":(8,0,10),"tail2":(4,0,16),"tail3":(2,0,18)}
    return act("A",o,K,lambda f:(D0[0],D0[1],WZ+z-1.75*SA+rise(f)+.02*math.sin((film.F-film.k+f)*.16)),((0,(lean,0,yaw)),),br=1.6,wing=lambda f:dict(ph=.40,amp=.15,tuck=.18,glide=.7))
# ------------------------------------------------------------------ S26
@shot("S26",690,749)
def s26():
    """Only rain. One of them is down. The other one comes down after it."""
    k=film.k; base(); wreck((-.45,1.5),17,2.0); dragon(slump(down(),brace()),"shut",.34,.12,smoke=.9,tail=.4); z=ez(0,59,k,"lin"); zc=lambda f:2.35-2.95*ez(4,72,f,"io")
    calm(act("B","stand",[(0,{"arm.L":(-24,-26,0),"arm.R":(-22,26,0),"thigh.L":(-26,0,0),"shin.L":(34,0,0),"shin.R":(16,0,0),"foot.L":(30,0,0),"foot.R":(34,0,0),"head":(22,0,0)}),(59,{"arm.L":(-14,-16,0),"arm.R":(-12,16,0),"thigh.L":(-16,0,0),"shin.L":(24,0,0),"shin.R":(10,0,0),"foot.L":(34,0,0),"foot.R":(36,0,0),"head":(26,0,0)})],lambda f:(.42+.05*math.sin(f*.07),4.3,zc(f)-1.12),((0,(4,0,-26)),(59,(2,0,-20))),curl=curlB(18,20)),FB("calm",glow=1.),eye=.5,air_=True)
    st_=STONE+V(float(os.environ.get("S26X",".18")),.95,.22); h=real.chunk(FX,"Bed",3,1.); h.location=(st_[0]+.06,st_[1]+.05,WZ-.05); h.scale=(.34,.30,.29); last(st_,(.35,.25,.6),1.)
    cam((.22-.10*z,-3.75+.35*z,-4.30+.06*z),(-.02,3.,-2.62-.42*z),29.5,roll=-1.5+1.5*z,slow=.45); scene((.02,.985,.20),1.35,1.15,(-.1,.85,-.6),(.9,.35,-.1),(-.9,.35,-.05),.9); c=V(.42,4.3,zc(k)); pt(c+V(-.5,-.7,.6),VI,45); glow(c+V(0,.8,.1),1.5,VI,.30); pt(V(-.9,.1,-3.9),BL,14); pt(st_+V(-.25,-.35,.35),VI,1.6); canyon.bounce(V(3.2,6,-1),VI,420); canyon.bounce(V(-3.4,6,-1),BL,320)
    ripples((-.45,.9),1.6,3); fogs(12,-2,8,1.8,.55,5,.3); a=.42*(1-ss(0,16,k))
    for i,(x,y,z_,w,q) in enumerate(((-.4,3.,-3.6,6.,3.2),(1.8,1.0,-3.8,4.,2.4),(-1.8,.4,-3.9,4.,2.4),(.6,-1.0,-3.9,3.8,2.2),(-.5,-2.3,-4.0,3.0,2.0))): 
        if a>.02: s_=-1 if i%2 else 1; film.bd_mist((x+s_*.05*k,y,z_+.012*k),w*(1+.02*k),q*(1+.012*k),("46567A","3B4A6B","4E608A")[i%3],a,i+2+k*.02,.5)
    wipe(1.0+(k+.4)/7.5); out((26,-.05,1.5,1.2),(330,330),emb=False)
# ------------------------------------------------------------------ S26b
@shot("S26b",750,779)
def s26b():
    """The stone wakes, and leaves the water."""
    k=film.k; base(); wreck((-.45,1.5),17,2.0); dragon(slump(down(),brace()),"shut",.34,.12,smoke=.5,tail=.4); S0=STONE; up=lambda f:.62*ez(7,29,f,"io")+.012*ss(2,6,f)*abs(math.sin(f*2.2))*(f<9); p=S0+V(.0,.0,up(k)); h=real.chunk(FX,"Bed",3,1.); h.location=(S0[0]+.05,S0[1]+.05,WZ-.09); h.scale=(.42,.30,.15); g=ss(1,9,k)
    last(p,(.35+.5*ez(7,29,k),.25-.3*ez(7,29,k),.6+.9*ez(7,29,k))); glow(p+V(0,.10,0),.30,VI,.75*g); pt(p+V(-.05,-.28,.14),VI,2.6*g+.4); pt(p+V(.2,.2,-.1),VI,3*g)
    calm(act("B","stand",[(0,{"arm.L":(-30,-16,0),"fore.L":(-20,0,0),"hand.L":(-50,0,0),"head":(20,0,0)}),(9,{"arm.L":(-58,-14,0),"fore.L":(-26,0,0),"hand.L":(-20,0,0),"head":(16,0,0)}),(29,{"arm.L":(-84,-12,0),"fore.L":(-22,0,0),"hand.L":(10,0,0),"head":(8,0,0),"foot.L":(20,0,0),"foot.R":(24,0,0)})],lambda f:(.80,2.0,WL+.22+.03*math.sin(f*.1)),((0,(2,0,-12)),),curl=curlB(10,20)),FB("calm",glow=1.),eye=.6,air_=True); q=tipof("B","hand.L"); power(q,.6*g,.05,2,3)
    z=ez(4,29,k); cam(S0+V(-.42,-1.75-.1*z,.16+.10*z),S0+V(-.06+.03*z,.4,.26+.40*z),40-4*z,roll=2-2*z,slow=.4,fine=.5); scene((-.08,.985,.17),1.2,1.1,(-.1,.85,-.6),(.9,.35,-.1),(-.9,.35,-.05),.9); wring((S0[0],S0[1]),(k-4)%14,.55,.6*(k>=4),14); wring((S0[0],S0[1]),k-9,1.2,.9,20)
    if k>=8: 
        Q=np.random.default_rng(9); L=[]
        for i in range(22): o=Q.random(4); t0=8+o[0]*12; t=(k-t0)/30.; b=S0+V((o[1]-.5)*.22,(o[2]-.5)*.16,up(t0)-.05); zz=b[2]-4.9*t*t if t>0 else None; (L.append(sh.shard((b[0],b[1],zz-.02),(b[0],b[1],zz+.03+.2*t),.007,i,flat=1.)) if t>0 and zz>WZ else None)
        if L: fobj("Drip",merge(L),flat("DCE8FF",None,1.,0))
    canyon.bounce(V(3.2,6,-1),VI,420); fogs(12,-2,8,1.8,.5,5,.3); out((26,-.05,1.2,.5),(330,330),bub=(p,.30) if k>9 else None,emb=False)
# ------------------------------------------------------------------ S26c
@shot("S26c",780,809,dark=.85)
def s26c():
    """It looks at the stone. Then at the one who broke the silence."""
    k=film.k; base(); gone(A); t=ss(13,18,k); P=act("B",{"spine":(15,0,12),"chest":(13,0,14),"clav.L":(0,-10,-8),"clav.R":(0,12,8),"arm.L":(-58,-2,22),"fore.L":(-100,0,14),"hand.L":(-16,0,0),"arm.R":(46,14,0),"fore.R":(-104,0,0),"hand.R":(-24,0,0)},[(0,{"neck":(-8,0,-4),"head":(0,0,-6)}),(12,{"neck":(-8,0,-4),"head":(1,0,-6)}),(18,{"neck":(-6,0,16),"head":(-2,0,20)},"io"),(22,{"spine":(4,0,3),"arm.R":(8,4,0),"fore.R":(-8,0,0)},"io"),(29,{"neck":(-6,0,17),"head":(-1,0,20),"spine":(6,0,4),"arm.R":(11,4,0),"fore.R":(-10,0,0)})],((0,(.2,6,2)),),((0,(0,0,-44)),),curl=lambda f:{**{f"f{i}{q}.L":14+7*i+2.5*math.sin(f*.5+i) for i in range(4) for q in "ab"},**{f"f{i}{q}.R":34+6*i+14*ss(17,22,f) for i in range(4) for q in "ab"}}); calm(P,[(0,FB("calm",lid=.42)),(12,FB("calm",lid=.46)),(16,FB("glare",lid=.75)),(20,FB("glare",glow=1.),"out"),(29,FB("glare",glow=1.,lid=.36))])
    c=headB(); c0=V(.05+.12*ez(11,24,k,"io"),5.72,3.80); cp=c0+V(.34,-1.80,-.50)*(1-.10*ez(0,29,k)); cam(cp,c0+V(-.05,0,-.17),39+4*ez(12,29,k),roll=5-7*ez(10,20,k),slow=.5,fine=.6); halfface(c,1,(-.4,.9,.2)); s_=tipof("B","hand.R")*.5+tipof("B","f1a.R")*.5+V(0,-.02,.16+.012*math.sin(film.F*.16)); last(s_,(.6+film.F*.012,.3,1.+film.F*.02),.62); glow(s_+V(0,.05,0),.19,VI,.6); pt(s_+V(.06,-.10,.06),VI,1.1); pt(s_+V(.16,.16,.02),VI,3.2); pt(c+V(.6,.35,-.1),VI,10)
    air.weather(); fogs(15,2,7,2.5,.6,3,.3); canyon.bounce(V(3,11,3),VI,420); hung(s_,(.35,.25,.35),24,9,.0045); out((9,-.12,1.,.4),(320,420),bub=(c+V(-.1,0,0),.62),emb=False)
# ------------------------------------------------------------------ S27
@shot("S27",810,839,shake=[(22,.012,12)],dark=.45)
def s27():
    """It stops being patient."""
    k=film.k; base(); gone(A); g=ez(0,26,k,"io"); P=act("B",{**sh.Bpose["stand"],**CUP,"head":(16,0,0),"thigh.L":(-70,-8,0),"shin.L":(82,0,0),"thigh.R":(4,10,0),"shin.R":(58,0,0),"foot.L":(20,0,0),"foot.R":(34,0,0),"spine":(16,0,14),"chest":(12,0,14),"neck":(-8,0,10),"head":(-2,0,16)},[(0,{"arm.L":(14,-6,6),"arm.R":(22,10,-6),"spine":(-6,0,-4)}),(12,{}),(26,{"arm.L":(-6,-6,10),"arm.R":(-2,6,-10),"spine":(10,0,6),"head":(-4,0,0)}),(29,{"arm.L":(0,0,0),"spine":(-8,0,-6)},"in")],lambda f:(0,2.,1.+.35*ez(0,29,f)),((0,(4,0,-46)),(29,(10,0,-38))),jit=lambda f:{"arm.L":(.8*math.sin(f*2.6)*ss(10,24,f),0,0),"arm.R":(.8*math.sin(f*2.9)*ss(10,24,f),0,0)},curl=lambda f:{f"f{i}{q}.{s_}":16+4*i+2*math.sin(f*1.8+i) for i in range(4) for q in "ab" for s_ in "LR"}); calm(P,[(0,FB("glare",glow=1.)),(14,FB("glare",glow=1.,lid=.42)),(24,FB("strain",glow=1.))],eye=.8*g,air_=True)
    c=(tipof("B","hand.L")+tipof("B","hand.R"))/2+V(0,-.12,-.16); z=ez(0,29,k); cam(c+V(.70-.25*z,-2.45+.45*z,-.66),c+V(.12,.3,.16-.04*z),38+4*z,roll=-7+9*z,slow=.6); scene((0,.98,.30),1.05,.95,(.80,.34,-.42) if not os.environ.get("K27") else eval(os.environ["K27"]),(-.9,.3,.05),None,.10,tint=(.90,.80,1.10)); r=.03+.075*g; power(c,g,r,5,8); pt(c+V(0,-.35,.1),VI,20*g); pt(c+V(0,.9,.4),VI,60*g); s_=c+V(.62,.25,.85+.03*math.sin(film.F*.15)); last(s_,(.6+film.F*.012,.3,1.+film.F*.02),.7); glow(s_+V(0,.05,0),.2,VI,.45)
    Q=np.random.default_rng(27); L=[]
    for i in range(130): d=Q.normal(size=3); d/=np.linalg.norm(d); t=1-((k*.065+rnd(i))%1.); p=c+d*(.12+1.5*t); L.append(sh.shard(p,p+d*(.05+.16*t),.0050*(1-.4*t)*g+.0006,i,flat=1.))
    fobj("Pulled",merge(L),flat("CFA8FF",None,1.,0)); grit(c+V(0,1.7,-.2),(1.7,.6,1.4),46,5,.04,(.015,.10),spin=.12); burst(c+V(0,.7,0),.9,2.0*g,26,M["fx_violet"],3+film.F//3%4,.010*g,(0,1,0))
    for x in(-3.4,3.4): canyon.bounce(V(x,6,c[2]+.5),VI,300+1500*g)
    fogs(14,1.5,8,2.4,.5,5,.4); out((27,-.1,.9,.6),(100,600+900*g),pull=(c,1.4,.95*g))
# ------------------------------------------------------------------ S28: volleys on 843, 852, 861
def G28():
    """where the two hands go in the guard: forward, to its left, up, measured from the chest"""
    return [[float(x) for x in q.split(",")] for q in os.environ.get("G28","1.0,-.30,-.28;1.12,.30,-.34").split(";")]
@shot("S28",840,869,shake=[(3,.034,6),(12,.044,6),(21,.056,8)])
def s28():
    """Splinters of light, three handfuls. The dragon gets its wings up."""
    k=film.k; base(); C0=V(-.42,1.35,WL); wreck((C0[0],C0[1]+.2),15,1.9); V_=(3,12,21); st=lambda f:sum(ez(v-1,v+4,f,"io")*(.8+.25*i) for i,v in enumerate(V_)); fk=lambda f:sum(math.exp(-max(0,f-v-1)/2.8)*ss(v-1.4,v+1.1,f) for v in V_)
    lo={"pelvis":(6,0,0),"spine":(4,0,0),"chest":(4,0,0),"thigh.L":(-62,-18,0),"shin.L":(72,0,0),"meta.L":(-20,0,0),"thigh.R":(-40,18,0),"shin.R":(72,0,0),"meta.R":(-28,0,0),"arm.L":(-70,-10,0),"fore.L":(-70,0,0),"arm.R":(-70,10,0),"fore.R":(-70,0,0),"neck1":(16,0,0),"neck2":(12,0,0),"head":(8,0,0),"tail1":(-10,0,0)}
    P=feet(act("A",lo,[(0,{"spine":(16,0,0),"arm.L":(50,0,0),"arm.R":(54,0,0)}),(3,{})]+[(v+1.5,{"spine":(12,0,0),"neck1":(10,0,0)},"out") for v in V_]+[(v+7,{"spine":(1,0,0)}) for v in V_] if 0 else [(0,{"spine":(16,0,0),"arm.L":(50,0,0),"arm.R":(54,0,0)}),(3,{},"out")],((0,(0,0,0)),),((0,(6,0,34)),(29,(10,0,34))),gaze=lambda f:((1.0,-4.6,-3.7),.85*ss(1,6,f),.7,60),curl=lambda f:{f"fing{i}.{n}":float(os.environ.get("CG","-102"))+5*math.sin(f*.7+i) for i in(1,2,3) for n in "LR"},jit=lambda f:{"spine":(4*st(f)+6*fk(f),0,0),"chest":(1.5*st(f)+3*fk(f),0,0),"neck1":(1.5*st(f)+2*fk(f),0,0),"head":(-2*st(f)+4*fk(f),0,4*fk(f)),"thigh.L":(-6*st(f)-5*fk(f),0,0),"thigh.R":(-6*st(f)-5*fk(f),0,0),"shin.L":(9*st(f)+7*fk(f),0,0),"shin.R":(9*st(f)+7*fk(f),0,0)},wing=lambda f:dict(ph=.02,amp=1.25,flare=.86*ss(-3,3,f)-.10*fk(f))),"A",lambda f:C0+V(-.10,.13,0)*st(f)); P1=P; g0=G28(); f1=V(.56,-.83,0); l1=V(.83,.56,0)
    for s_,q in(("L",g0[0]),("R",g0[1])): P=arm(P,"A",s_,lambda f,q=q:fkp("A",P1(f),"chest")+f1*q[0]+l1*q[1]+V(0,0,q[2]+float(os.environ.get("RZ",".02"))*st(f)),lambda f:ez(-8,1,f,"io"),it=9)
    dragon(P,[(0,FA("glare")),(3,FA("pain"),"out"),(9,FA("snarl")),(12,FA("pain"),"out"),(18,FA("snarl")),(21,FA("pain"),"out"),(28,FA("snarl",lid=.35))],.7,.35,eye=.35+.65*ss(18,21,k),kick=tuple((v+.5,(-1.,.8,-3.)) for v in V_))
    for x_ in(-.128,.128): e_=headA((x_,-.615,2.83)); glow(e_+V(.10,-.42,-.28)*.25,.13,"FF2A1E",.25+.65*ss(18,21,k))
    H=lambda f:V(1.76,5.0,2.86+.05*math.sin(f*.2)); sw=[(-14,{})]
    for i,v in enumerate(V_): a,b=("L","R") if i%2==0 else ("R","L"); sg=1 if a=="L" else -1; sw+=[(v-4,{f"arm.{a}":(-190,-20*sg,0),f"fore.{a}":(-40,0,0),"spine":(-8,0,14*sg)}),(v-.5,{f"arm.{a}":(-50,-10*sg,0),f"fore.{a}":(0,0,0),"spine":(14,0,-14*sg)},"in"),(v+3,{f"arm.{a}":(-34,-10*sg,0),"spine":(14,0,-14*sg)})]
    calm(act("B","stand",sw,lambda f:tuple(H(f)-V(0,0,1.12)),((0,(12,0,-24)),),over={"thigh.L":(-40,0,0),"shin.L":(50,0,0),"shin.R":(24,0,0),"foot.L":(24,0,0),"foot.R":(30,0,0),"head":(18,0,0)}),FB("glare",glow=1.),eye=1.,air_=True); hb=headB(); glow(H(k)+V(0,.6,0),1.6,VI,.55); pt(H(k)+V(-.4,-.8,.3),VI,90)
    cam((.38,-4.35,-4.15),(.02,1.9,-2.45),27.5,roll=-5+3*ez(0,29,k),slow=.7); scene((.10,.985,.24),1.2,1.1,(-.35,.6,-.75),(.9,.3,-.1),(-.9,.3,-.3),.55); top=(tipof("A","chest")+headA())/2+V(.1,-.25,.45); L=[]; T_=[]; Q=np.random.default_rng(28)
    for i,v in enumerate(V_):
        n=9+5*i
        for m in range(n):
            o=Q.random(6); e=(top+V((o[0]-.45)*2.6,.1+(o[1]-.6)*.5,(o[2]-.30)*2.0)) if m%2 else V(C0[0]+(o[0]-.5)*4.2,C0[1]-.4+(o[1]-.6)*2.6,WZ); j=k-v-1.6*o[3]+.4; s0=H(v)+V((o[4]-.5)*2.2,.2,(o[5]-.2)*1.4); d=e-s0; dl=np.linalg.norm(d); d/=dl
            if -3.2<j<=0: t=1+j/3.2; p=s0+(e-s0)*t; L.append(sh.shard(p-d*.55,p+d*.25,.034,m,flat=1.)); T_.append(air.tongue([p-d*(.3+1.7*u) for u in np.linspace(0,1,7)],.030,m,film.F))
            elif -6<j<=-3.2: L.append(sh.shard(s0-d*.22,s0+d*.22,.024*(j+6.2)/3.,m,flat=1.)); 
            elif 0<j<6 and m%2: hit(e,j,.55 if m%4==1 else .34,"v",10,m,.026)
            elif 0<j<14 and m%4==0: splash((e[0],e[1]),j,.35,1.5+.7*o[2],22,m,"D3C6FF",14)
        chunks(V(C0[0],C0[1]-.5,WZ+.1),7+4*i,60+i,k-v,5.,(.03,.16),1.2,1.); e_=dec(k-v,2.5)*(k>=v); pt(top+V(.4,-.8,.5),VI,150*e_*(1+.4*i)); canyon.bounce(V(3.2,4.5,-1.5),VI,1500*e_,1.2,.05); canyon.bounce(V(-3.4,4.5,-1.5),VI,900*e_,1.2,.05)
    if L: fobj("Needles",merge(L),flat("F3E6FF",None,1.,0)).visible_shadow=False
    if T_: fobj("NeedleTail",merge(T_),M["fx_violet"]).visible_shadow=False
    puff((C0[0],C0[1]+.9,WZ+.7),k-3,3.4,1.5,"5E5A94",.5,3,.02,40); pt(tipof("A","chest")+V(-1.0,-1.1,.4),BL,30); ripples(C0,1.5); canyon.bounce(V(-3.4,5,-1),BL,300); fogs(14,-1,8,2.4,.5,5,.4); out((28,-.2,1.,.8),(380,520))
# ------------------------------------------------------------------ S29
@shot("S29",870,909,shake=[(9,.020,9),(16,.016,8),(23,.024,9)])
def s29():
    """From far away: four flashes, then nothing."""
    k=film.k; base(); X=V(-.55,3.4,0); wreck((X[0],X[1]),13,2.); Bz=V(1.05,4.3,.55); P=act("A",LIMP,[(0,{"spine":(20,0,0)})],lambda f:(X[0],X[1],WZ+.75-1.75*SA),((0,(58,0,20)),),wing=lambda f:dict(ph=.38,amp=.2,tuck=.2,glide=.6)); dragon(P,"pain",.6*(1-ss(4,20,k))+.1,.1,smoke=.4)
    calm(act("B","stand",[(0,{"arm.L":(-150,-24,0)}),(7,{"arm.L":(-160,-24,0)}),(9,{"arm.L":(-50,-10,0)},"in"),(30,{"arm.L":(-20,-14,0)})],lambda f:tuple(Bz-V(0,0,1.12)),((0,(8,0,-20)),)),"glare",eye=.8,air_=True); z=ez(0,39,k,"lin"); cam((.62-.2*z,-4.55+.55*z,-3.95+.25*z),(.12,3.8,-1.85+.10*z),33.5+1.5*z,roll=3.5-3.5*z,slow=.6); scene((.0,.985,.16),1.25,1.1,(-.1,.8,-.6),None,None,.9); glow(Bz+V(0,.5,.1),1.2,VI,.55); pt(Bz+V(-.3,-.8,.3),VI,46); pt(V(X[0]-.9,X[1]-1.5,-3.2),BL,34); pt(V(X[0]+.8,X[1]-1.3,-3.6),"BFD8FF",12)
    for i,(t0,dx,dy,H_) in enumerate(((8,-1.5,.5,2.6),(14,1.35,-.4,2.2),(20,-1.0,1.3,2.8),(27,.25,.9,4.2))):
        j=k-t0; q=V(X[0]+dx,X[1]+dy,WZ+.5); big=.80 if i==3 else .50
        if 0<=j<26: e=dec(j,4.); glow(q+V(0,-.4,.6),2.4*big*(1+.05*j),VI,1.*e,1.5); glow(q+V(0,-.5,.4),.9*big,"D2A6FF",1.0*dec(j,1.6),1.6); burst(q+V(0,-.3,.3),.2,2.6*big*EZ["out"](min(1,(j+1)/4)),18,M["fx_violet"],i,.07*max(.05,1-j/7.),(0,1,0)) if j<7 else None; splash((q[0],q[1]),j,1.3*big,H_*.75,90,i+3,"CDBBFF",26); puff(q+V(0,.5,.5),j,4.4*big,2.6*big,"5B5688",.6,i,.045,34); chunks(q,22,70+i,j,8.*big,(.06,.40),1.3,1.); canyon.bounce(V(-4.2,9+dy,-1),VI,3400*e*big,1.6,.05); canyon.bounce(V(4.2,9+dy,-.5),VI,3400*e*big,1.6,.05); real.flash(.25*e*big)
        if i<4 and -3<j<=0: t=1+j/3.; p=Bz+(q-Bz)*t; ribbon([p+(Bz-p)*u*.35 for u in np.linspace(1,0,8)],.06,flat("EBDDFF",None,1.,0),.9)
    for i,(x,y,t0) in enumerate(((-4.3,10,10),(4.2,8,17),(-4.0,13,24),(4.4,12,30))): chunks((x*.86,y-4.,2.6+i*.4),9,90+i,k-t0,1.2,(.08,.42),-.2,.7,bias=(-.4*np.sign(x),0,0)); splash((x*.76,y-4.6),k-t0-9,.9,1.4,40,i,"9FB8DC",16)
    film.bd_mist((-.2,8,-2.6),9,2.,"4A4A7C",.55*ss(6,24,k),3+film.F*.01,.3); fogs(17,-1,10,2.4,.5,5,.3); out((29,-.06,1.4,.8),(520,520),wy=7)
# ------------------------------------------------------------------ S30
@shot("S30",910,927,flip=1,dark=.5,shake=[(5,.006,10)])
def s30():
    """Not finished. Not even close."""
    k=film.k; base(); gone(B); o=[(0,FA("shut")),(3,FA("shut")),(5.5,FA("glare",lid=.18,pup=.7),"out"),(10,FA("pride",lid=.42,pup=.36)),(17,FA("pride",lid=.34,pup=.30))]; g=ss(4,17,k)
    P=act("A","stand",[(0,{"head":(20,8,8),"neck2":(12,0,0),"jaw":(-20,0,0)}),(4,{"head":(20,8,8),"neck2":(12,0,0),"jaw":(-20,0,0)}),(9,{"head":(6,2,4),"jaw":(-16,0,0)},"io"),(17,{"head":(-2,0,0),"jaw":(-6,0,0)})],((0,(0,6,4)),),((0,(0,0,-46)),),br=1.2,jit=lambda f:{"head":(.6*g*math.sin(f*2.1),0,.4*g*math.sin(f*2.7))}); dragon(P,o,.25+1.0*g,.15+.9*g,near=1.4,smoke=1.2); p=headA((.128,-.607,2.80)); n=headA((.128+.62,-.607-.95,2.70))-p; cp=p+n*(1.22-.12*ez(0,17,k)); cam(cp,p+V(.0,-.02,-.10),44+5*ez(0,17,k),roll=-6+5*ez(3,14,k),slow=.35,fine=.6)
    paint.sky((.6,.75,.3),1.,.8,(.8,.9,1.)); key((-.55,.35,-.75),(-.9,.3,.05),(.7,.6,.1)); ice((.05,-.9,-.4),.25); air.weather(); pt(p+V(.3,-.3,-.55),BL,.6+7*g); pt(p+V(-.8,.2,.3),BL,3+14*g); glow(p+n*.05,.085,"FF2A1E",.30*ss(4,7,k)); Q=np.random.default_rng(30); L=[]
    for i in range(34): o_=Q.random(4); t=((k*.05*(.6+o_[3])+o_[0])%1.); q=p+V((o_[1]-.5)*1.1,-.1-.5*o_[2],-.55+1.2*t); L.append(q)
    air.dots(L,[(.003+.004*rnd(i))*g+.0003 for i in range(34)],flat("7FE0FF",None,1.,0)); out((30,-.12,.8,.3),(150+700*g,100),emb=False)
# ------------------------------------------------------------------ S31: the claw comes down on 937
UP31=[float(x) for x in os.environ.get("UP31","-.70,.75,1.45").split(",")]
@shot("S31",928,957,shake=[(9,.055,9),(24,.018,8)])
def s31():
    """One claw. The river bed answers."""
    k=film.k; base(); gone(B); C0=V(-.40,.55,WL); hx=V(.20,-1.60,WZ+.30); o=real.chunk(FX,"Floor",3,1.); o.location=(hx[0]+.05,hx[1]+.12,WZ-.12); o.scale=(1.25,.80,.34); bpy.context.view_layer.update(); ok_,l_,_,_=o.ray_cast(Vector(((hx[0]-o.location.x)/1.25,(hx[1]-o.location.y)/.80,3)),Vector((0,0,-1))); hx=V(hx[0],hx[1],(l_.z*.34+o.location.z if ok_ else WZ+.3)+.05); wreck((C0[0],C0[1]+.4),13,2.1); u=lambda f:ez(3,9,f,"in"); gl=ss(9,22,k)
    lo={"pelvis":(20,0,0),"spine":(30,0,0),"chest":(18,0,0),"thigh.L":(-80,-16,0),"shin.L":(96,0,0),"meta.L":(-20,0,0),"thigh.R":(-60,16,0),"shin.R":(96,0,0),"meta.R":(-28,0,0),"arm.L":(-60,-30,0),"fore.L":(-20,0,0),"arm.R":(-110,16,0),"fore.R":(-20,0,0),"neck1":(-34,0,0),"neck2":(-26,0,0),"head":(-10,0,0),"jaw":(0,0,0),"tail1":(-20,0,0)}
    P=feet(act("A",lo,[(0,{"spine":(-8,0,0),"neck1":(26,0,0),"head":(26,0,0)}),(4,{"spine":(-14,0,-8),"neck1":(20,0,0),"head":(20,0,0)}),(9,{"spine":(6,0,0),"neck1":(12,0,0),"head":(10,0,0)},"in"),(16,{}),(29,{"spine":(-6,0,0),"neck1":(-4,0,0),"head":(0,0,0),"jaw":(8,0,0)})],((0,(0,0,0)),),((0,(26,0,14)),),wing=lambda f:dict(ph=.42-.30*ez(12,29,f),amp=.9,tuck=.55*(1-ss(10,26,f)),glide=.2),curl=lambda f:{**{f"fing{i}.R":-(float(os.environ.get("CR","88"))+5*i)*(1-ss(6.2,8.6,f)) for i in(1,2,3)},"thumb.R":40*(1-ss(6.2,8.6,f))},jit=lambda f:{"hand.R":(float(os.environ.get("HW","-16"))*(1-ss(5.5,8.6,f)),0,0)}),"A",C0); P=arm(P,"A","R",lambda f:hx+V(*UP31)*(1-u(f))+V(-.02,.20,.24)*u(f),bone="hand.R",it=9); P=reach(P,"A","fing2.R",lambda f:hx,lambda f:ez(4,9,f,"in")); dragon(P,[(0,FA("pain",lid=.8)),(6,FA("snarl",lid=.6)),(9,FA("snarl"),"out"),(18,FA("glare")),(29,FA("snarl"))],.4+.9*gl,.4+.6*gl,curl_kick(k) if 0 else 0.,kick=((9.5,(0,0,-3)),)); swipe("A",["fing1.R","fing2.R","fing3.R"],2.2,.040,amt=ss(6,8,k)*(1-ss(10,12,k)))
    z=ez(0,29,k); cam((.78-.12*z,-3.75+.12*z,-3.78),(-.02,-.6,-3.72+.14*z),29,roll=6-6*ez(6,14,k),slow=.6); scene((-.05,.985,.22),1.15,1.05,(.2,.7,-.7),(.9,.3,-.1),(-.9,.3,-.1),.6); j=k-9; hit(hx+V(0,.25,.06),j,.95,"b",22); splash((hx[0]-.3,hx[1]+1.5),j,1.5,1.2,80,3,"BFE6FF",16); chunks(hx+V(0,.3,0),18,12,j,5.,(.02,.10),1.2,1.,bias=(0,.5,0)); puff(hx+V(0,.5,.2),j,2.6,1.1,"5C7AA6",.5,3,.02,24)
    if j>=0:
        Q=np.random.default_rng(311); r_=EZ["out"](min(1,(j+1)/7.)); mi=o.matrix_world.inverted(); dn_=(mi.to_3x3()@Vector((0,0,-1))).normalized()
        def on(x,y):
            ok2,l2,_,_=o.ray_cast(mi@Vector((x,y,WZ+4)),dn_); return max(WZ+.02,(o.matrix_world@l2).z+.006) if ok2 else WZ+.02
        L0=[];L1=[];L2=[]
        def lay(L):
            for P_,w,dep in L:
                m_=max(2,int(math.ceil(len(P_)*min(1,r_*(1.25-.18*dep))))); S_=[]
                for u_,v_ in zip(P_[:m_],P_[1:m_]): S_+=[u_+(v_-u_)*t_ for t_ in(0.,.34,.67)]
                S_.append(P_[m_-1]); (L0,L1,L2)[dep].append(([V(q[0],q[1],on(q[0],q[1])) for q in S_][::-1],w))
        for a,ln in((.10,.95),(.95,.55),(1.75,.80),(2.75,1.05),(3.75,.75),(4.45,.95),(5.45,.85)): lay(fracs(Q,hx[0]+.03*math.cos(a),hx[1]+.03*math.sin(a),a+.5*(Q.random()-.5),ln,.021*(.6+.9*Q.random())))
        for i in range(7):                                             # loose fractures that join nothing: broken plates between the big ones
            a=6.283*(i+Q.random())/7; r2=.32+.55*Q.random(); lay(fracs(Q,hx[0]+math.cos(a)*r2,hx[1]+math.sin(a)*r2*.9,a+1.2+.8*Q.random(),.26+.22*Q.random(),.011,1))
        lit=.35+.65*gl; fl_=.85+.3*rnd(film.F//2)
        ALL=[(S_,w,b_) for LL,b_ in((L0,1.),(L1,.8),(L2,.6)) for S_,w in LL]
        ribbons([([q+V(0,.004,-.002) for q in S_],w*1.9) for S_,w,_b in ALL],flat("05070D",None,0.,0),.35); ribbons([([q+V(0,-.002,.006) for q in S_],w*.95*lit*fl_) for S_,w,_b in ALL],flat("1E9BFF",None,1.,0),.35); ribbons([([q+V(0,-.005,.012) for q in S_],w*.34*lit*fl_) for S_,w,b_ in ALL if b_>.7],flat("DDF6FF",None,1.,0),.30)
        for i in range(15):                                            # plates of the bed that have been heaved up along the cracks
            q_=Q.random(7); a=6.283*(i+.6*q_[0])/15; rr=.26+.80*q_[1]; x,y=hx[0]+math.cos(a)*rr,hx[1]+math.sin(a)*rr*.85; s_=.07+.15*q_[2]**1.5; up_=(.03+.10*q_[3])*min(1,(j+1)/3.)*(1.+.25*math.sin(j*.5+i)*math.exp(-j/6.)); h=real.chunk(FX,"Plate",i+40,1.); h.location=(x,y,on(x,y)+up_-.02); h.scale=(s_*1.25,s_,s_*.42); h.rotation_euler=(.55*math.sin(a)*(.6+q_[4]),-.60*math.cos(a)*(.6+q_[5]),q_[6]*6.28)
        chunks(hx+V(0,.05,.02),46,57,j,3.6,(.012,.075),1.5,1.05,r0=.7,bias=(0,-.1,.3)); chunks(hx+V(0,.1,.02),16,83,j-3,2.4,(.02,.09),1.8,.9,r0=.9)
    g=.25*(j>=0)+.75*gl; pt(hx+V(0,-.35,.25),BL,26*g); pt(hx+V(-.2,.8,.4),BL,70*g); pt(V(-.5,-.6,-3.0),BL,10+12*g); glow(hx+V(0,.4,-.02),1.1,BL,.45*g); f_=ss(20,29,k); blaze(hx+V(-.1,.5,-.1),(0,.1,1),1.7*f_,1.2,26,f_,.07,3,sq=(1,.5)); canyon.bounce(V(-3.4,4,-2),BL,300+1300*g,1.,.05); canyon.bounce(V(3.4,4,-2),BL,300+1100*g,1.,.05); grit(hx+V(0,.0,.36),(1.0,.6,.40),46*(j>3),5,.034,(.012,.070),t0=12); out((31,-.12,1.1,.8),(420+600*g,300),push=(hx,1.4,.8*dec(j,5)*(j>=0)))
# ------------------------------------------------------------------ S32: ignition 968
@shot("S32",958,997,shake=[(10,.070,14),(26,.018,14)],dark=0.)
def s32():
    """Everything it has left, all at once."""
    k=film.k; base(); gone(B); C0=V(-.10,1.8,WL); wreck((C0[0],C0[1]),17,2.2); ig=EZ["out"](cl((k-9)/5.)); g=ig*(.86+.14*math.sin(film.F*1.3))*(1+.35*dec(k-10,4)*(k>=10)); hov=lambda f:.35*ez(26,39,f,"io")
    dn={"pelvis":(18,0,0),"spine":(30,0,0),"chest":(18,0,0),"thigh.L":(-74,-12,0),"shin.L":(80,0,0),"meta.L":(-20,0,0),"thigh.R":(-56,12,0),"shin.R":(84,0,0),"meta.R":(-28,0,0),"arm.L":(-50,-30,0),"arm.R":(-50,30,0),"fore.L":(-40,0,0),"fore.R":(-40,0,0),"neck1":(20,0,0),"neck2":(16,0,0),"head":(16,0,0),"jaw":(-2,0,0)}; ro={"pelvis":(6,0,0),"spine":(8,0,-6),"chest":(2,0,-10),**dict(zip(("neck1","neck2","head","jaw"),((x,0,0) for x in map(float,os.environ.get("NK","46,26,8,38").split(","))))),"arm.L":(-50,-20,0),"arm.R":(30,60,0),"fore.L":(-30,0,0),"fore.R":(-40,0,0),"thigh.L":(-40,-24,0),"thigh.R":(-6,24,0),"shin.L":(44,0,0),"shin.R":(30,0,0),"meta.L":(-6,0,0)}
    P=feet(act("A",{},[(0,dn),(7,{**dn,"spine":(36,0,0),"head":(22,0,0)}),(11.4,{**ro,"spine":(-6,0,-4),"chest":(-8,0,-6),"head":(-8,0,0)},"io"),(15,ro,"io"),(26,{**ro,"jaw":(46,0,0)}),(33,{**ro,"head":(10,0,0),"neck1":(30,0,-2),"neck2":(22,0,-2),"jaw":(8,0,0)},"io"),(39,{**ro,"head":(12,0,0),"neck1":(32,0,-2),"neck2":(22,0,-2),"jaw":(4,0,0)})],((0,(0,0,0)),),((0,(4,0,24)),(8,(6,0,24)),(12,(4,0,40),"out")),gaze=lambda f:((1.3,-5.2,-3.9),.9*ss(9,13,f),.75,70),curl=lambda f:{**{f"fing{i}.L":-22 for i in(1,2,3)},**{f"fing{i}.R":-30 for i in(1,2,3)}},wing=lambda f:dict(ph=.36-.34*ez(7,12,f,"out") if f<16 else .02+(f-16)/26.,amp=1.15,tuck=.7*(1-ss(6,11,f))),jit=lambda f:{"head":(1.6*math.sin(f*2.6)*(9<f<30),0,1.2*math.sin(f*2.1)*(9<f<30))}),"A",lambda f:C0+V(0,0,hov(f))); P1=P; f1=V(.64,-.77,0); l1=V(.77,.64,0); g0=[[float(x) for x in q.split(",")] for q in os.environ.get("G32",".85,.55,-.62;-.50,-.95,.70").split(";")]
    for s_,q in(("L",g0[0]),("R",g0[1])): P=arm(P,"A",s_,lambda f,q=q:fkp("A",P1(f),"chest")+f1*q[0]+l1*q[1]+V(0,0,q[2]+.03*math.sin(f*.5)),lambda f:ez(7.5,12.5,f,"io"),it=9)
    dragon(P,[(0,FA("snarl",lid=.6)),(8,FA("snarl",lid=.7)),(11,FA("roar"),"out"),(28,FA("roar")),(34,FA("glare")),(39,FA("glare"))],.9+.9*ig,1.,.35*ig*(1-ss(28,33,k)),kick=((10.5,(0,-2,6)),),eye=.9*ss(9,12,k))
    for x_ in(-.128,.128): glow(headA((x_,-.615,2.83))+V(.06,-.20,-.10),.15,"FF2A1E",.85*ss(9,12,k))
    z=EZ["out"](cl((k-9)/8.)); cam((.80-.2*z,-3.6-1.3*z,-4.30),(-.08,1.8,-3.15+1.05*z+.35*ez(16,39,k)),27+9*ez(27,39,k),roll=8-7*z,slow=.7); scene((.0,.96,.30),1.1,1.,(.2,.6,-.78),(.35,-.8,.5),None,.4,tint=(.75,.93,1.2)); c=C0+V(0,.55,0)
    q=.35*ss(0,8,k)*(k<10); blaze(c+V(0,0,.1),(0,.05,1),1.3,1.4,30,q,.07,5,sq=(1,.6))
    if ig>.05: blaze(c+V(0,1.0,0),(0,.05,1),8.2*g,1.15,64,min(1.2,g),.34,7,spread=.22,curl_=1.6,sq=(1,.6)); blaze(c+V(0,.95,-.1),(0,.10,1),.75*g,1.9,18,min(1.,g),.07,8,spread=.5,sq=(1,.45),name="Skirt"); glow(c+V(0,1.6,2.2),4.6,BL,.62*g); glow(c+V(0,1.2,.6),2.6,"8FE6FF",.45*g)
    j=k-10; hit(c+V(0,-.4,1.6),j,3.4,"b",40,w=.045,gl=.15); veil("0A4CFF",.36*(j==0)+.18*(j==1)); splash((C0[0],C0[1]),j,3.0,2.3,200,4,"C8ECFF",22); chunks(C0+V(0,0,.1),46,21,j,9.,(.04,.34),1.1,1.,r0=1.2,near=2.4); e=.25*ss(0,9,k)+g; pt(c+V(-.5,-2.2,1.3),BL,170*e); pt(c+V(.9,-1.8,2.6),BL,90*e); canyon.bounce(V(-3.6,4.5,-1.5),BL,2400*e,1.2,.05); canyon.bounce(V(3.6,4.5,-1.5),BL,2200*e,1.2,.05); canyon.bounce(V(0,6,1.5),BL,1200*e,1.4,.05); real.flash(.35*g)
    wring((C0[0],C0[1]),(film.F*.9)%16,3.4,.8*ig,16); grit(C0+V(0,-.2,2.),(2.4,1.3,2.2),54*(j>2),6,.06,(.02,.14),t0=12); out((32,-.1,1.,1.),(500+1000*e,300),push=(c+V(0,0,1.5),3.,.95*ig))
# ------------------------------------------------------------------ S33: thunder on 998
def poweredA(K,loc,rot,wing,jit=None): return act("A",{b:v for b,v in sh.Apose["ignite"].items() if not b.startswith(("wing","web"))},K,loc,rot,wing=wing,jit=jit)
@shot("S33",998,1039,shake=[(0,.030,10),(20,.012,22)],wet=.38)
def s33():
    """Blue on one side. Violet on the other. Nobody left to stop it."""
    k=film.k; base(); wd=ss(28,36,k); LA_=lambda f:V(-1.30-.22*ez(29,39,f),1.5,-4.05+.06*math.sin(f*.15)-.35*ez(29,38,f)); LB_=lambda f:V(1.28+.20*ez(30,40,f),1.35,-2.95+.05*math.sin(f*.17+1)+.10*ez(30,40,f))
    cr={"spine":(26,0,0),"chest":(10,0,0),"neck1":(-14,0,0),"head":(-10,0,0),"thigh.L":(-50,0,0),"shin.L":(56,0,0),"thigh.R":(-34,0,0),"shin.R":(56,0,0),"arm.R":(60,30,0),"arm.L":(-60,0,0),"jaw":(16,0,0)}; dragon(poweredA([(0,{"head":(4,0,0)}),(12,{"jaw":(8,0,0)}),(28,{"jaw":(12,0,0)}),(38,cr,"io"),(41,cr)],lambda f:tuple(LA_(f)),[(0,(4,0,66)),(28,(6,0,70)),(38,(22,0,76))],lambda f:dict(ph=.55+f/15.*(1-0*wd),amp=1.05*(1-.0*wd)),jit=lambda f:{"head":(.7*math.sin(f*2.3),0,.6*math.sin(f*1.9))}),[(0,FA("glare")),(18,FA("snarl")),(41,FA("snarl"))],1.7,1.2,.25,air_=True,eye=.8)
    KB=[(0,{"arm.L":(-24,-44,0),"arm.R":(-24,44,0),"fore.L":(-30,0,0),"fore.R":(-30,0,0),"thigh.L":(-26,0,0),"shin.L":(36,0,0),"shin.R":(18,0,0),"foot.L":(26,0,0),"foot.R":(30,0,0),"head":(12,0,0)}),(26,{"arm.L":(-20,-54,0),"arm.R":(-20,54,0),"fore.L":(-34,0,0),"fore.R":(-34,0,0),"thigh.L":(-30,0,0),"shin.L":(40,0,0),"shin.R":(20,0,0),"foot.L":(26,0,0),"foot.R":(30,0,0),"head":(12,0,0)}),(38,{"arm.L":(50,-30,10),"fore.L":(-100,0,0),"arm.R":(-62,18,0),"fore.R":(-14,0,0),"spine":(4,0,22),"chest":(2,0,22),"head":(6,0,-24),"thigh.L":(-50,0,0),"shin.L":(70,0,0),"thigh.R":(10,0,0),"shin.R":(40,0,0),"foot.L":(26,0,0),"foot.R":(30,0,0)},"io")]
    calm(act("B","stand",KB,lambda f:tuple(LB_(f)),[(0,(2,0,-66)),(28,(4,0,-70)),(38,(14,0,-80))],curl=curlB(20,24)),[(0,FB("glare",glow=1.)),(41,FB("glare",glow=1.,lid=.42))],eye=1.,air_=True)
    z=ez(0,41,k,"io"); cam((-.02,-5.9+.6*z,-4.10),(0,1.5,-2.05-.10*z),27.5,roll=2.5-2.5*z,slow=.7); scene((0,.985,.20),1.2,1.1,(0,.75,-.66),(.9,.35,.05),(-.9,.35,.05),.6,(0,-12,9)); a=V(*LA_(k))+V(0,0,1.9); b=V(*LB_(k))+V(0,0,1.12); s=1+.12*math.sin(film.F*1.4); u=1+.4*wd
    blaze(a+V(-.1,.95,-1.5),(-.05,.05,1),5.4*s,1.05,44,1.,.24,7,spread=.25,curl_=1.4,sq=(1,.6)); glow(a+V(0,1.7,.4),2.8,BL,.62*s); blaze(b+V(.05,.85,-1.1),(.05,.05,1),4.4*s,.95,30,.95,.15,9,mat=vflame(),r0=.7,spread=.18,curl_=2.4,sq=(1,.6),name="VBlaze"); glow(b+V(0,1.4,.3),2.2,VI,.75*s)
    for i in range(4): t=((film.F*.045+i*.25)%1.); r=(.75-.25*t); ribbon([b+V(math.cos(q)*r,math.sin(q)*r*.9,-1.3+2.9*t+.05*math.sin(q*3+i)) for q in np.linspace(0,6.283,60)],.030*math.sin(math.pi*t),flat("C79BFF",None,1.,0),.5)
    s_=b+V(.42,-.1,1.15+.03*math.sin(film.F*.15)); last(s_,(.6+film.F*.012,.3,1.+film.F*.02),.8); glow(s_+V(0,.05,0),.24,VI,.4); power(tipof("B","hand.L"),.5+.6*wd,.07,3,4); power(tipof("B","hand.R"),.5,.05,4,3)
    pt(a+V(.7,-1.6,.3),BL,110*s); pt(b+V(-.4,-1.3,.3),VI,70*s); canyon.bounce(V(-3.5,5,-1.),BL,2400*s,1.2,.05); canyon.bounce(V(3.5,5,-1.),VI,2200*s,1.2,.05); canyon.bounce(V(-1.3,3.2,-3.6),BL,520*s,1.,.25); canyon.bounce(V(1.3,3.2,-3.4),VI,380*s,1.,.22); real.flash(.25*s)
    grit(a+V(0,.2,0),(1.4,.8,1.8),30,5,.05,(.02,.12)); grit(b+V(0,.2,0),(1.0,.8,1.5),30,8,.04,(.02,.10)); [wring((a[0],1.5),(film.F*.9+i*8)%16,2.3,.7,16) for i in(0,1)]; wring((b[0],1.4),(film.F*.9+4)%16,1.6,.6,16); fogs(15,-.5,8,2.4,.45,5,.4); out((33,-.05,1.1,.8),(1200,1200),push=(a,2.,.8))
# ------------------------------------------------------------------ S34
@shot("S34",1040,1054,shake=[(0,.030,20)],wet=.22)
def s34():
    """The dragon goes first, flat over the river."""
    k=film.k; base(); gone(B); t=lambda f:cl((f+3)/17.5)**1.35; lo=lambda f:V(-1.0,17.,-2.0)*(1-t(f))+V(-.10,.10,-3.35)*t(f); 
    o={**sh.Apose["strike"],"arm.R":(-120,24,0),"fore.R":(-20,0,0),"arm.L":(-60,-40,0),"fore.L":(-50,0,0),"pelvis":(0,0,0),"spine":(2,0,0),"chest":(0,0,0),"neck1":(-34,0,0),"neck2":(-24,0,0),"head":(-22,0,0),"thigh.L":(24,-8,0),"thigh.R":(34,8,0),"shin.L":(20,0,0),"shin.R":(14,0,0),"jaw":(30,0,0)}; o={b:v for b,v in o.items() if not b.startswith(("wing","web"))}
    P=act("A",o,[(0,{"jaw":(0,0,0)}),(9,{"jaw":(8,0,0),"arm.R":(-20,0,0)}),(14,{"jaw":(16,0,0),"arm.R":(-44,-6,0)})],lambda f:tuple(lo(f)-V(0,0,1.75*SA)),lambda f:(74,-10*math.sin(f*.35),4),wing=lambda f:dict(ph=.10+f/13.,amp=1.1)); dragon(P,[(0,FA("snarl")),(6,FA("snarl")),(11,FA("roar"))],1.6,1.,.7*ss(8,12,k),air_=True,eye=.6); c=lo(k)
    cam((.52,-3.5,-4.22),(.05,3.0,-3.25),25,roll=11-14*ez(0,14,k),slow=.9); scene((.02,.985,.20),1.2,1.05,(.1,.6,-.78),(.7,.6,.1),(-.7,.6,.1),.5,tint=(.78,.95,1.2)); blaze(c+V(0,1.0,.1),(-.05,1,.06),4.2,.75,44,1.,.15,7,spread=.22,sq=(1.2,.8)); glow(c+V(0,2.6,.2),2.6,BL,.75); pt(c+V(.2,-1.1,.4),BL,80); pt(c+V(0,1.6,-.6),BL,240); canyon.bounce(V(-3.6,c[1]+3,-2),BL,2200,1.2,.05); canyon.bounce(V(3.6,c[1]+3,-2),BL,2000,1.2,.05); canyon.bounce(V(0,c[1]+1.,-3.4),BL,700,1.,.3); L=[]; Q=np.random.default_rng(34)
    for s in(-1,1):                                                    # the air it pushes tears two rows of water off the river
        for i in range(230):
            o_=Q.random(6); y=9*o_[0]**1.25; u_=o_[1]; h_=1.25*math.exp(-y*.16)*(.35+.65*noise(y*1.6+film.F*.5+s*7,34)+.15)*1.2; z_=h_*(4*u_*(1-u_))*(.5+.7*o_[2]); L.append((V(c[0]+s*(.50+.15*y+(.85*u_+.12*o_[3])*(.4+h_)),c[1]-.15+y+.5*u_,WZ+z_+.01),V(s*1.4,1.6,3.2*(1-2*u_)),.010+.030*o_[4]**2.4))
        for i in range(4): y=.5+2.1*i; film.bd_mist((c[0]+s*(.95+.16*y),c[1]+y,WZ+.24),.85+.14*y,.30+.03*y,"86A9CC",.34,i+3*s+9+film.F*.09,.5)
    drops(L,"Wake"); speedlines(tuple(c),64,.60,flat("9FD8FF",None,1.,0),seed=5+film.F//2,w=.008); real.flash(.25); out((34,-.1,.9,1.),(900,900),push=(c,2.,.9),speed=2.)
# ------------------------------------------------------------------ S35
@shot("S35",1055,1067,wet=.03,shake=[(4,.036,9)])
def s35():
    """The calm one goes to meet it."""
    k=film.k; base(); gone(A); u=lambda f:EZ["in"](cl((f-3.)/11.)); lo=lambda f:V(.42,-.35,-.30-.12*ss(-2,3,f))+V(-.62,9.5,.9)*u(f); K=[(-14,{}),(0,{"arm.L":(50,-20,10),"fore.L":(-100,0,0),"thigh.L":(-70,0,0),"shin.L":(80,0,0),"spine":(16,0,16),"head":(-14,0,0)}),(3,{"arm.L":(58,-20,10),"fore.L":(-110,0,0),"thigh.L":(-80,0,0),"shin.L":(90,0,0),"spine":(20,0,20),"head":(-14,0,0)}),(6,{"arm.L":(-140,-6,-10),"fore.L":(-4,0,0),"hand.L":(-20,0,0),"arm.R":(40,24,0),"thigh.L":(-16,-16,0),"thigh.R":(4,14,0),"shin.L":(24,0,0),"shin.R":(14,0,0),"foot.L":(40,0,0),"foot.R":(44,0,0),"head":(-30,0,0)},"out"),(12,{"arm.L":(-150,-6,-10),"fore.L":(-2,0,0),"hand.L":(-20,0,0),"arm.R":(46,20,0),"thigh.L":(-16,-18,0),"thigh.R":(6,15,0),"shin.L":(26,0,0),"shin.R":(14,0,0),"foot.L":(44,0,0),"foot.R":(46,0,0),"head":(-30,0,0)})]
    calm(act("B","stand",K,lambda f:tuple(lo(f)),[(0,(14,0,170)),(3,(20,0,170)),(7,(48,0,172),"out"),(12,(50,0,172))]),"glare",air_=True,kick=((4,(0,-5,-2)),)); c=V(*lo(k))+V(0,0,1.12); cam((1.10,-3.55,1.55-.1*u(k)),(-.05,4.6,.65+.3*u(k)),27,roll=-10+7*ez(2,12,k),slow=.7); scene((0,.985,.12),1.15,.95,(-.1,-.6,-.78),(.9,.35,.05),(-.9,.35,.05),.5,tint=(.95,.88,1.12)); h=tipof("B","hand.L"); power(h,.6+.6*ss(3,7,k),.11,4,5)
    g=.35+.85*ez(0,12,k,"in"); st=V(-.55,24-7*g,-.3+.8*g); glow(st,5.*g,BL,1.,2.2); glow(st+V(0,-.4,0),1.9*g,"E6FAFF",1.,1.4); burst(st+V(0,-.6,0),.4*g,5.5*g,24,film.M_FL,3+film.F%3,.12*g,(0,1,0)); canyon.bounce(V(-3.6,16,-.5),BL,5200*g,1.5,.05); canyon.bounce(V(3.6,16,-.5),BL,4200*g,1.5,.05); pt((-3.,6,0),BL,700*g); pt(c+V(.7,-.9,.5),VI,70); canyon.bounce(V(0,16,-3.),BL,1500*g,1.5,.03)
    if k>=4: hit(V(.42,-.2,.55),k-4,1.7,"v",26); ribbon([V(.42,-.1,.85)+V(math.cos(q),.0,math.sin(q))*(.35+.32*(k-4)) for q in np.linspace(0,6.283,70)],.05*max(.05,1-(k-4)/8.),flat("DCC2FF",None,1.,0),.5); [blaze(tipof("B",f"foot.{s_}")+V(0,-.06,-.16),(.10,-.60,-1.),min(.85,.35+.2*(k-3)),.035,5,1.,.024,5+n_,mat=vflame(),spread=.04,name="VTrail") for n_,s_ in enumerate("LR")]; 
    speedlines(tuple(st),60,.55,flat("CDA6FF",None,1.,0),seed=8+film.F//2,w=.008) if k>3 else None; real.flash(.2*g); out((35,-.1,.8,.8),(200,1100),push=(c,1.5,.8),speed=2.)
# ------------------------------------------------------------------ S36, S37
@shot("S36",1068,1078,flip=1,shake=[(6,.022,8)])
def s36():
    """A claw opens."""
    k=film.k; base(); gone(B); u=EZ["out"](cl((k-2)/5.)); z=ez(0,10,k,"in"); show(RealSet=False); bg(mats.lin("04163A"))
    P=act("A",{**{b:v for b,v in sh.Apose["strike"].items()},"spine":(6,0,0),"chest":(4,0,0),"neck1":(0,0,0),"neck2":(0,0,0),"head":(0,0,0),"arm.R":(-92,6,0),"fore.R":(-4,0,0),"hand.R":(-52,0,0)},[(0,{"fore.R":(-34,0,0),"hand.R":(24,0,0)}),(6,{},"out"),(10,{"hand.R":(-4,0,0)})],((0,(0,0,0)),),((0,(0,0,0)),),curl=lambda f:(lambda w_:{"fing1.R":(-6-46*(1-w_)),"fing2.R":(-4-46*(1-w_)),"fing3.R":(-6-46*(1-w_))})(EZ["out"](cl((f-2)/5.)))); dragon(P,"snarl",1.3,.6,air_=True); h=tipof("A","hand.R"); cam(h+V(.14,-1.62+.42*z,.0),h+V(.02,.2,.03),33,roll=-14+12*z,slow=1.); key((.1,.7,-.6),(.7,.6,.1),(-.7,.6,.1)); ice((.05,-.9,-.4),.5)
    blaze(h+V(0,.55,0),(0,.16,.02),2.4,.30,44,1.,.16,36,spread=2.4); blaze(h+V(0,.05,-.05),(.1,-.25,1),.7*u,.22,14,.8*u,.05,37,name="ClawFire"); glow(h+V(0,1.7,0),2.6,BL,.9); pt(h+V(.25,-.6,.35),BL,11); pt(h+V(-.4,-.3,-.3),BL,8); speedlines(tuple(h),90,.50,flat("7FC8FF",None,1.,0),seed=3+film.F//2,w=.011)
@shot("S37",1079,1085,flip=1,shake=[(2,.020,8)])
def s37():
    """A hand opens."""
    k=film.k; base(); gone(A); z=ez(0,6,k,"in"); show(RealSet=False); bg(mats.lin("1A0838")); u=lambda f:EZ["out"](cl((f+.5)/3.5))
    P=act("B",{**sh.Bpose["palm"],"spine":(4,0,0),"chest":(2,0,0),"arm.L":(-88,0,0),"fore.L":(-2,0,0),"hand.L":(-74,0,0),"head":(0,0,0),"neck":(0,0,0)},[(0,{"fore.L":(-24,0,0),"hand.L":(20,0,0)}),(4,{},"out")],((0,(0,0,0)),),((0,(0,0,0)),),curl=lambda f:{**{f"f{i}{q}.L":4+62*(1-u(f-.4*i)) for i in range(4) for q in "ab"},"tha.L":2+30*(1-u(f))}); calm(P,"glare"); h=tipof("B","hand.L"); cam(h+V(-.08,-1.12+.28*z,.02),h+V(0,.2,.03),42,roll=-24+20*z,slow=1.); key((.1,.7,-.6),(.7,.6,.1),(-.7,.6,.1)); ice((.05,-.9,-.4),.4); g=u(k)
    glow(h+V(0,.8,0),1.8,VI,.95); glow(h+V(0,.4,0),.5,"D9B8FF",.8*g); pt(h+V(.12,-.40,.22),VI,5); blaze(h+V(0,.40,0),(0,.16,.02),1.6,.20,40,1.,.10,37,mat=vflame(),spread=2.4,name="VBack"); [ribbon([h+V(math.cos(q)*r,.10,math.sin(q)*r) for q in np.linspace(0,6.283,60)],.012*g,flat("DCC2FF",None,1.,0),.5) for r in(.16+.05*k,.30+.07*k)]; speedlines(tuple(h),90,.46,flat("C79BFF",None,1.,0),seed=9+film.F//2,w=.011)
