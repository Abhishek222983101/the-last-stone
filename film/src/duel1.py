"""ACT I and the first exchange: S01-S13 (frames 0-294)."""
from duel import *
def cairn(dy=0.,mm=52): return (CX-.16,CY-1.62+dy,CZ+.47),(CX+.055,CY,CZ+.335),mm
def stackcam(z=0.,sl=.30): p,t,m=cairn(.10-.22*z); cam(p,t,m+2*z,slow=sl,fine=.5)
def stackworld(b=0.):
    fl=scene((.05,.985,.17),1.15,1.05,(.35,.7,-.7),(.9,.3,-.1),(-.8,.4,-.1),.55); return fl
def sitter(yaw=-14,K=(),lift=0.,gaze=None,loc=None):
    """legs crossed, floating a hand above the stone"""
    return act("B",LOTUS,K,loc or (lambda g:SEAT+V(0,0,.05*math.sin((film.F-film.k+g)*.075)+lift)),((0,(0,0,yaw)),),gaze=gaze,curl=curlB(24,22,6))
# ------------------------------------------------------------------ S01
@shot("S01",0,35)
def s01():
    """The last stone comes down with nobody touching it."""
    k=film.k; base(True); gone(A); gone(B); stackcam(ez(0,35,k,"lin")); stackworld(); stackon()
    z=at([(0,.200),(25,.004,"io"),(27,.010,"out"),(30,0.,"in")],k); w=1-ss(27,34,k); wob=ss(24,27,k)*math.exp(-max(0,k-26)/4.)*math.sin((k-26)*1.7)
    last(TOP+V(.010*math.sin(film.F*.21)*w,0,z),(RS[0]+.07*math.sin(film.F*.17)*w+.07*wob,RS[1]+.06*math.sin(film.F*.13+1)*w+.09*wob,RS[2]+.012*(k-30)*w)); g=.55*w+.10
    c=TOP+V(0,0,z); glow(c+V(0,.10,0),.27,VI,g); pt(c+V(0,-.25,.18),VI,1.7*w+.25); hung(STK+V(.05,.05,.5),(.62,.55,.55),90,3,.0070); grit(STK+V(0,.05,.42),(.42,.3,.34),14,4,.0,(.004,.012),amp=w)
    if 25<=k<34: beads(TOP-V(0,0,.05),12,5,k-25,.5,(.002,.004),"C9D6EE",9,2.)
    out((3,-.2,.9,0.),(300,420),bub=(TOP,.95),emb=False)
# ------------------------------------------------------------------ S02
@shot("S02",36,74)
def s02():
    """Stillness: one calm figure in the middle of a storm."""
    k=film.k; base(True); gone(A); z=ez(0,38,k); calm(sitter(-16),"serene"); cam((1.45+.35*z,-5.0+.75*z,3.10+.12*z),(2.78,1.1,3.62),36+1.5*z,roll=-1.5+1.5*z,slow=.7); scene((-.10,.98,.19),1.2,1.1,(-.15,.6,-.78),(.9,.3,.05),(-.9,.25,-.05),.75); stackon(); last(TOP,RS)
    c=SEAT+V(-.35,-.15,1.0); hung(c,(1.45,.95,1.3),130,7,.011); pt(c+V(-.5,-1.,.5),VI,30); glow(c+V(.5,1.6,.1),1.7,VI,.26); fs.calm(k,tuple(c)); grit(c-V(0,0,.55),(1.,.6,.25),26,9,.004,(.008,.025)); fogs(9,.6,6,1.8,.5,5,.45)
    # rain breaking on the edge of the quiet
    R=np.array(cam_.matrix_world.to_3x3()); Q=np.random.default_rng(5); L=[]
    for i in range(46):
        a=math.pi*(-.05+1.1*Q.random()); u=(film.F*(.10+.05*Q.random())+Q.random()*9)%1.; p=c+(R[:,0]*math.cos(a)+R[:,1]*math.sin(a))*1.66; d=R[:,0]*math.cos(a)*1.2-R[:,1]*.4+R[:,1]*math.sin(a)*.8; q=p+d*u*.22-R[:,1]*.10*u*u; L.append(sh.shard(q-d*.02,q+d*.03,.006*(1-u),i,flat=1.))
    fobj("Dome",merge(L),flat("BFD6F5",None,1.,0)); canyon.bounce(c+V(1.5,2.,-.5),VI,260); out((4,-.42,1.4,1.),(420,300),bub=(c,1.62))
# ------------------------------------------------------------------ S03
def facecam(c0,c,d=(.40,-1.30,-.50),mm=52,roll=2.,z=0.,sl=.5): cp=V(*c0)+V(*d)*(1-.12*z); cam(cp,V(*c0)+(V(*c)-V(*c0))*.7+V(-.06,0,.03),mm+4*z,roll=roll,slow=sl); return cp
def halflit(c,cp,side=1,gx=-1.1): d=V(*c)-V(*cp)+V(gx,0,.25); d/=np.linalg.norm(d); halfface(c,side,tuple(d))
@shot("S03",75,89,dark=1.)
def s03():
    """Eyes closed. The drops begin to shiver. Something is coming."""
    k=film.k; base(); gone(A); fear=ss(5,11,k)
    P=act("B",{"arm.L":(-14,-26,0),"arm.R":(-14,26,0)},[(0,{"neck":(7,0,0),"head":(12,3,3)}),(8,{"neck":(7,0,0),"head":(12,3,3)}),(14,{"neck":(5,0,-1),"head":(9,1,-1)})],((0,(.2,6,2)),),((0,(0,0,-38)),)); calm(P,[(0,FB("serene")),(7,FB("serene")),(13,FB("serene",brow=.6,slant=.6,lid=.97))])
    c0=V(.17,5.97,3.86); c=headB(); cp=facecam(c0,c,roll=4,z=ez(0,14,k)); halflit(c,cp); f_=fear*(.55+.45*math.sin(film.F*2.4)); pt(c+V(-1.1,-.3,.35),BL,2+26*f_); pt(c+V(.55,.35,-.15),VI,7); air.weather(); fogs(15,2,7,2.5,.6,3,.3)
    hung(c+V(0,-.30,.0),(.55,.25,.65),70,9,.0050,0,0,.0052*fear); canyon.bounce(V(-3,11,3),BL,200+900*f_); out((9,-.3,.8,0.),(420+500*f_,420),bub=(c+V(0,0,.1),.55),emb=False)
# ------------------------------------------------------------------ S04
@shot("S04",90,104,shake=[(5,.010,8)])
def s04():
    """Inside the storm, the other eye opens."""
    k=film.k; base(); gone(B); o=[(0,FA("shut")),(3,FA("shut")),(6,FA("glare",lid=.18,pup=.95),"out"),(9,FA("glare",lid=.30,pup=.55)),(14,FA("glare",lid=.50,low=.42,pup=.32))]
    P=act("A","stand",[(0,{"head":(12,0,0),"neck2":(8,0,0),"jaw":(-6,0,0)}),(4,{"head":(12,0,0),"neck2":(8,0,0),"jaw":(-6,0,0)}),(8,{"head":(4,0,-3),"jaw":(0,0,0)},"out"),(14,{"head":(0,0,-5),"jaw":(6,0,0)})],((0,(0,6,4)),),((0,(0,0,50)),),br=.6,jit=lambda f:{"head":(.6*math.sin(f*2.1),0,.4*math.sin(f*2.7))}); dragon(P,o,1.,.45+.6*ss(5,9,k),near=1.6); [bpy.data.objects.remove(x) for x in list(FX.objects) if x.name.startswith("Embers")]
    p=headA((-.128,-.607,2.827)); z=ez(0,14,k); q0=headA((-.128-.62*.95,-.607-.80*.95,2.83)); cam(q0+(p-q0)*.12*z,p+V(.03,-.03,-.075),58+6*z,roll=5-4*ez(4,14,k),slow=.35)
    b=[0,0,0,0,0,1.,.35,.9,.6,.4,.3,.25,.2,.2,.2][min(k,14)]; paint.sky((-.6,.75,.3),1.,.8,(.8,.9,1.)); key((.55,.35,-.75),(.9,.3,.05),(-.7,.6,.1)); ice((.05,-.9,-.4),.15+1.9*b); air.weather((5,-14,9)); pt(p+V(-.7,-.1,.5),BL,3+26*b); pt(p+V(.9,-.1,-.3),BL,3); glow(p+(q0-p)*.06,.10,"FF2A1E",.34*ss(5,8,k)); out((3,-.95,1.4,0.),(200+900*b,120),speed=1.6,emb=False)
# ------------------------------------------------------------------ S05
SQ={"pelvis":(16,0,0),"spine":(24,0,0),"chest":(12,0,0),"neck1":(-16,0,0),"neck2":(-16,0,0),"head":(-10,0,0),"thigh.L":(-74,-10,0),"shin.L":(74,0,0),"meta.L":(-22,0,0),"thigh.R":(-58,10,0),"shin.R":(82,0,0),"meta.R":(-30,0,0),"arm.L":(-34,-22,0),"arm.R":(-52,18,0),"fore.L":(-26,0,0),"fore.R":(-14,0,0),"tail1":(-16,0,0),"tail2":(-6,0,6)}
@shot("S05",105,127,shake=[(10,.058,12)])
def s05():
    """It drops out of the cloud and breaks the other ledge."""
    k=film.k; base(True); f_=k if k<11 else max(11,k-1.5) if k<13 else k-1.5+1.5*ss(13,18,k)
    air0={"thigh.L":(26,-6,0),"shin.L":(34,0,0),"thigh.R":(36,6,0),"shin.R":(30,0,0),"arm.L":(-50,-40,0),"arm.R":(-50,40,0),"spine":(-8,0,0),"tail1":(20,0,0),"tail2":(16,0,0)}; rdy={"thigh.L":(-46,-8,0),"shin.L":(26,0,0),"thigh.R":(-34,8,0),"shin.R":(24,0,0),"arm.L":(-20,-50,0),"arm.R":(-20,50,0),"spine":(-6,0,0),"tail1":(14,0,0)}
    up={"spine":(-20,0,0),"chest":(-16,0,0),"neck1":(-2,0,0),"neck2":(-4,0,0),"head":(-4,0,0),"jaw":(44,0,0),"arm.L":(20,-44,0),"arm.R":(20,44,0),"fore.L":(-46,0,0),"fore.R":(-46,0,0),"thigh.L":(-10,-8,0),"thigh.R":(8,8,0)}
    W=lambda f:dict(ph=.02,tuck=1-ss(1,6,f),flare=ss(3,7,f)*(1-ss(10,14,f)),glide=.6*ss(11,15,f)*(1-ss(15,21,f)),amp=1.) if f<14 else dict(ph=.34-.30*ss(14,21,f),amp=1.,glide=.25*ss(16,22,f))
    P=act("A",{"head":(2,0,0),"jaw":(12,0,0)},[(-14,air0),(4,air0),(9,rdy),(11,SQ,"out"),(13,SQ),(20,up,"io"),(22,{**up,"jaw":(50,0,0)})],((0,(0,0,0)),),[(0,(14,0,50)),(10,(4,0,50)),(12,(8,0,50),"out"),(20,(-2,0,54))],wing=W)
    P=feet(P,"A",lambda f:LAND+V(-.5*(1-ss(-6,10,f)),1.6*(1-ss(-4,10,f)),max(0,10-f)*.44+max(0,10-f)**2*.012)); dragon(P,[(0,FA("glare")),(9,FA("snarl")),(12,FA("snarl",lid=.6)),(19,FA("roar"))],1.1,1.,ss(17,20,k)*.9,f=f_,kick=((11,(0,-1,-4.)),))
    sj=dec(k-10,3.)*(k>=10); calm(sitter(-26,[(0,{}),(10,{}),(13,{"head":(-7,0,-6),"spine":(-3,0,0)},"out"),(22,{"head":(2,0,-4)})],lift=.05*sj),[(0,FB("serene")),(22,FB("serene",brow=.45,slant=.55))])
    z=ez(12,22,k); cam((-5.0+.25*z,-4.6+.35*z,1.0+.1*z),(-.62,1.4,2.35+1.6*(1-ez(0,10,k,"in"))),29.5,roll=-5+4*ez(2,10,k)); scene((-.02,.985,.18),1.2,1.15,bolt=(3,-13,4)); stackon(); last(TOP+V(.004*(-1)**k*sj,0,.006*sj),RS); g=LAND
    e=1.6*dec(k-10,3.5)*(k>=10)+.35; pt((-4.2,3.4,1.2),BL,700*e); pt((-2.2,-1.4,.6),BL,70*e); canyon.bounce(V(-4.,4,-1),BL,900*e)
    if k>=10:
        j=k-10; hit(g+V(.1,-.5,.10),j,1.1,"b",18); chunks(g+V(0,-.3,.05),34,3,j,6.5,(.04,.26),.9,1.,r0=.8); chunks((-1.2,-.9,-.3),16,31,j,2.6,(.08,.40),.1,.7,r0=.9); puff(g+V(-.6,-.2,.0),j,2.6,1.0,"6F86AC",.62,2,.02,24); puff(g+V(1.,-.3,-.5),j-1,2.4,1.1,"5C6F94",.5,5,-.02,22)
        for i in range(8):
            a=-2.75+i*.70; jj=grow(j+1,.5); L=[g+V(math.cos(a)*u*1.7,-.35-.25*u,0)+V(.09*math.sin(u*9+i),0,-.03-.75*u*u*(.25+.75*abs(math.cos(a)))) for u in np.linspace(1,0,10)*jj]; ribbon(L,.034,flat("05070D",None,0.,0),.95); ribbon([p+V(0,-.02,0) for p in L],.013*max(0,1-j/11),flat("7FD0FF",None,1.,0),.95)
    c=SEAT+V(-.35,-.15,1.0); hung(c,(1.3,.85,1.2),70,7,.011,0,0,.03 if k>=10 else .004); glow(c+V(.4,1.4,0),1.2,VI,.22); pt(c+V(-.4,-1.,.4),VI,18); fogs(9,-1.2,7,2.2,.6,5,.4)
    out((5,-.34,1.2,1.),(500,420),bub=(c,1.45),push=(g+V(0,0,1),2.8,.9*dec(k-10,8)*(k>=10)))
# ------------------------------------------------------------------ S06
@shot("S06",128,144,shake=[(0,.030,8),(10,.008,5)])
def s06():
    """The stack falls, and every drop of rain falls with it."""
    k=film.k; base(True); gone(A); gone(B); z=ez(0,16,k); p,t,m=cairn(-.12); cam(V(*p)+V(-.04,-.12,.04)*z,V(*t)+V(-.03,-.06,-.12)*z,46-1.5*z,roll=2.5*z,slow=.35,fine=1.); stackworld(); u=1.*k if k<9 else 9+(k-9)*1.6; q=SJ["fall"]; i0=int(u); [stone_(i,Matrix.Translation(tuple(STK))@m34(q[min(i0,37)][i]).lerp(m34(q[min(i0+1,37)][i]),u-i0)) for i in range(5)]
    pt(STK+V(-1.2,-.8,.7),BL,70*math.exp(-k*.22)+2); g=max(0,1-k/5.); v=V(*m34(q[min(i0,37)][4]).translation)+STK; glow(v+V(0,.08,0),.24,VI,.6*g*(.5+.5*(film.F%2))); hung(STK+V(.05,0,.55),(.62,.5,.55),90,3,.007,.030*max(0,k-2)**1.75,0,.006 if k<3 else 0)
    beads(STK+V(.0,-.05,.06),20,8,k-3,1.1,(.003,.007),"C9D6EE",12,6.,bias=(0,0,.8)); puff(STK+V(0,.35,.08),k-3,.9,.32,"8090B0",.5,2,.004,16); out((6,-.3,1.5*min(1,k/5),.5),(700*math.exp(-k*.2)+300,320),emb=False)
# ------------------------------------------------------------------ S07
@shot("S07",145,157,dark=1.,shake=[(4,.010,7)])
def s07():
    """It opens its eyes."""
    k=film.k; base(); gone(A); st=ss(3,6,k)
    P=act("B",{"arm.L":(-14,-26,0),"arm.R":(-14,26,0)},[(0,{"neck":(9,0,0),"head":(15,3,2)}),(3,{"neck":(10,0,0),"head":(17,3,2)}),(6,{"neck":(6,0,0),"head":(6,-2,-3),"chest":(2,0,0)},"out"),(12,{"neck":(6,0,-1),"head":(4,-5,-5),"chest":(3,0,0)})],((0,(.2,6,2)),),((0,(0,0,-40)),),jit=lambda f:{"head":(.35*st*math.sin(f*2.7),0,.4*st*math.sin(f*2.1))}); calm(P,[(0,FB("serene",brow=.5)),(3,FB("serene",brow=.6)),(5,FB("snap",lid=.02,glow=1.),"out"),(8,FB("snap",glow=1.)),(12,FB("glare",glow=1.))],kick=((4,(0,.6,.8)),))
    c0=V(.17,5.97,3.86); c=headB(); cp=facecam(c0,c,(.36,-1.22,-.46),54,6-9*ez(3,8,k,"out"),ez(3,7,k,"out")*1.4+.3*ez(7,12,k)); halflit(c,cp); f_=dec(k-4,3.)*(k>=4); pt(c+V(.5,.3,-.1),VI,6+60*f_+14*st); pt(c+V(-.2,-.9,-.3),VI,14*f_+3*st); pt(c+V(-1.3,-.2,.4),BL,12)
    for s in(-1,1): q=V(*headpt(B,(s*.0445,-.112,1.850))); glow(q+V(-.01,-.05,0),.066,"A866FF",.52*f_+.10*st)
    air.weather(); fogs(15,2,7,2.5,.6,3,.3); hung(c+V(0,-.30,0),(.55,.25,.65),70,9,.0050,.02*max(0,k-1),.34*max(0,k-3)); canyon.bounce(V(3.,11,3),VI,250+1600*f_); out((9,-.3,1.1,.3),(420,420+900*f_),push=(c,.6,.9*f_))
# ------------------------------------------------------------------ S08
@shot("S08",158,187,shake=[(12,.012,16)])
def s08():
    """Two sides of the canyon."""
    k=film.k; base(True); rr=ss(9,13,k)*(1-.25*ss(22,28,k))
    low={"spine":(16,0,0),"chest":(10,0,0),"neck1":(8,0,0),"neck2":(6,0,0),"head":(8,0,0),"jaw":(-4,0,0),"thigh.L":(-26,-8,0),"shin.L":(26,0,0),"thigh.R":(-6,8,0),"shin.R":(30,0,0),"arm.L":(-10,-26,0),"arm.R":(-10,26,0)}; ro={"spine":(-16,0,0),"chest":(-14,0,0),"neck1":(6,0,0),"neck2":(8,0,0),"head":(-14,0,0),"jaw":(46,0,0),"arm.L":(16,-50,0),"arm.R":(16,50,0),"fore.L":(-50,0,0),"fore.R":(-50,0,0),"thigh.L":(-14,-10,0),"thigh.R":(8,10,0)}
    W=lambda f:dict(ph=.02+.06*math.sin(f*.12),amp=.55+.45*ss(7,13,f),glide=.35,tuck=.45*(1-ss(6,12,f))+.35*ss(23,29,f))
    P=feet(act("A",{},[(0,{**low}),(8,{**low,"spine":(22,0,0),"head":(14,0,0)}),(13,ro,"out"),(22,{**ro,"jaw":(42,0,0)}),(29,{**low,"jaw":(24,0,0),"spine":(24,0,0),"neck1":(-6,0,0),"neck2":(-8,0,0),"head":(-8,0,0)})],((0,(0,0,0)),),((0,(0,0,82)),),wing=W,jit=lambda f:{"head":(1.6*rr*math.sin(f*2.6),0,1.2*rr*math.sin(f*2.1)),"jaw":(2*rr*math.sin(f*3.1),0,0)}),"A",LAND+V(-.05,0,0)); dragon(P,[(0,FA("snarl")),(8,FA("snarl",lid=.6)),(12,FA("roar")),(23,FA("roar")),(29,FA("glare"))],1.+.4*rr,1.,rr)
    u=lambda f:EZ["io"](cl((f-2)/14)); LEG={b:v for b,v in LOTUS.items()}; FB0={**sh.Bpose["stand"],"arm.L":(-22,-34,0),"arm.R":(-22,34,0),"fore.L":(-26,0,0),"fore.R":(-26,0,0),"hand.L":(-22,0,0),"hand.R":(-22,0,0)}
    def PB_(f): q=u(f); return act("B",film.mix(LEG,FB0,q),(),lambda g:SEAT+V(-.15*q,0,.05*math.sin((film.F-film.k+g)*.075)+.42*q),lambda g:(0,0,-20-44*q),gaze=lambda g:(tuple(LAND+V(.8,0,3.1)),.8*q,.8,60),curl=curlB(30-20*q,30-20*q))(f)
    calm(PB_,[(0,FB("glare")),(29,FB("glare",glow=1.))]); z=ez(0,29,k,"lin"); cam((6.35-.25*z,.05-.1*z,4.55+.30*z),(-.6,1.42,3.05+.25*z),28.5+1.5*z,roll=-2+2*z,slow=.9); scene((-.75,.60,.34),1.15,1.2,(.55,.45,-.75),(.6,.75,-.1),(-.35,.9,-.1),.5); fl=air.weather((11,-40,6)); real.flash(.5*fl); stackfall(37)
    e=.35+1.5*rr; pt((-3.2,3.0,2.8),BL,420*e); pt((-2.6,-1.6,2.4),BL,90*e); canyon.bounce(V(-4.6,1.8,2.2),BL,900*e,1.4); canyon.bounce(V(-4.4,-.2,.2),BL,500*e,1.4); q=SEAT+V(-.15,0,1.3); pt(q+V(.5,1.,.3),VI,60+60*u(k)); glow(q+V(.2,1.2,.0),1.1,VI,.22*u(k)); 
    for s_ in "LR": power(tipof("B",f"hand.{s_}")+V(0,0,-.05),.75*ss(14,24,k),.08,3 if s_=="L" else 8,3)
    grit(SEAT+V(-.1,-.1,-.1),(.9,.7,.1),26,6,.034,(.012,.05),t0=8); mist((-3.8,1.6,.6),5.,2.2,"2C5F8C",.45,5,.4); fogs(9,-1.2,7,2.2,.6,5,.4); out((8,-.3,1.1,1.),(520+300*rr,460),push=(LAND+V(.6,0,2.8),2.2,.8*rr))
# ------------------------------------------------------------------ S09
@shot("S09",188,202,shake=[(3,.050,9)])
def s09():
    """It crouches until the stone groans, then it is in the air."""
    k=film.k; base(True); gone(B); f_=k if k<3 else k-.6*(1-ss(3,6,k)); cr={**SQ,"arm.L":(40,-36,0),"arm.R":(40,36,0),"fore.L":(-60,0,0),"fore.R":(-60,0,0),"jaw":(14,0,0),"neck1":(-22,0,0),"neck2":(-20,0,0)}; ex={"pelvis":(-2,0,0),"spine":(-6,0,0),"chest":(-6,0,0),"neck1":(-14,0,0),"neck2":(-14,0,0),"head":(-16,0,0),"thigh.L":(44,0,0),"shin.L":(12,0,0),"meta.L":(24,0,0),"thigh.R":(56,0,0),"shin.R":(8,0,0),"meta.R":(28,0,0),"arm.L":(46,-22,0),"arm.R":(46,22,0),"fore.L":(-24,0,0),"fore.R":(-24,0,0),"jaw":(34,0,0),"tail1":(-10,0,0)}
    W=lambda f:dict(ph=.985+(max(0,f-2.2))/13.,amp=1.18)
    P=act("A",{},[(-14,{**cr,"spine":(14,0,0),"thigh.L":(-40,-8,0),"shin.L":(40,0,0)}),(0,{**cr,"pelvis":(10,0,0)}),(2.6,{**cr,"pelvis":(22,0,0),"spine":(32,0,0)}),(5,ex,"out"),(14,{**ex,"thigh.L":(34,0,0),"shin.L":(40,0,0)})],((0,(0,0,0)),),[(0,(6,0,58)),(3,(12,0,58)),(7,(14,0,40),"io"),(14,(16,0,16))],wing=W); u=lambda f:max(0,f-3)/11.
    P=feet(P,"A",lambda f:LAND+V(.2,-.1,0)+V(2.5*u(f)**1.1,-3.6*u(f)**1.35,6.6*u(f)**1.12)); dragon(P,[(0,FA("snarl")),(3,FA("roar"))],1.2,1.,.7*ss(3,6,k),f=f_,kick=((3.5,(0,0,-5.)),))
    z=ez(3,14,k,"io"); c=V(*P(f_)["loc"])+V(0,0,1.9); cam((1.35,-6.4,-.30),V(-1.15,.6,1.55)*(1-z)+(c*.74+V(-1.0,.6,1.75)*.26)*z,34-8.5*z,roll=-6+14*z,slow=.6); scene((.0,.95,.32),1.25,1.2); g=LAND+V(.2,-.1,0); e=2.*dec(k-3,4)*(k>=3)+.3+.4*z; pt((-3.8,3.6,1.2),BL,700*e); canyon.bounce(V(-4.,4,-1),BL,800*e)
    if k>=3: j=k-3; hit(g+V(0,-.5,.1),j,1.0,"b",18); chunks(g+V(0,-.3,-.1),44,13,j,6.,(.05,.34),.7,1.,r0=1.1); chunks((-1.1,-1.1,-.6),18,41,j,2.6,(.10,.55),-.1,.8,r0=1.2); puff(g+V(0,-.4,-.1),j,3.2,1.2,"6F86AC",.7,2,.02,20); puff(g+V(-.4,.3,.5),j-1,2.2,1.4,"54688C",.5,7,.03,18)
    fogs(9,-1.2,7,2.2,.6,5,.4); out((8,-.3,1.1,1.),(520,420),push=(g+V(0,0,.6),2.8,.9*dec(k-3,7)*(k>=3)))
# ------------------------------------------------------------------ S10
PALM={**sh.Bpose["palm"]}
@shot("S10",203,211,shake=[(2,.018,6)])
def s10():
    """One sweep of the arm and half the cliff comes off behind it."""
    k=film.k; base(); gone(A); K=[(-14,{"arm.L":(-20,-84,34),"fore.L":(-34,0,0),"spine":(0,0,26),"chest":(0,0,28),"neck":(0,0,-14),"head":(2,0,-22)}),(1,{"arm.L":(-22,-90,40),"fore.L":(-30,0,0),"spine":(0,0,32),"chest":(0,0,32),"neck":(0,0,-16),"head":(2,0,-26)}),(5,{"arm.L":(-84,-10,-10),"fore.L":(-10,0,0),"hand.L":(-46,0,0),"spine":(6,0,-8),"chest":(5,0,-10),"head":(4,0,8)},"out"),(8,{"arm.L":(-88,18,-26),"fore.L":(-12,0,0),"hand.L":(-52,0,0),"spine":(8,0,-16),"chest":(6,0,-18),"head":(4,0,14)})]
    calm(act("B","stand",K,((0,(1.35,1.9,2.05)),(8,(1.28,1.8,2.03))),((0,(4,0,-46)),(8,(9,0,-52))),curl=curlB(8,30)),[(0,FB("glare")),(3,FB("strain")),(8,FB("glare",glow=1.))]); swipe("B",["hand.L"],3.2,.060,VI,W2,amt=ss(1,3,k)*(1-ss(7,9,k))); power(tipof("B","hand.L"),1.,.10,3,4)
    cam((-.35,-2.9,2.75),(.95,1.9,3.20),30,roll=5-9*ez(1,7,k),slow=.6); scene((.10,.985,.20),1.2,1.1,(-.35,.35,-.85))
    for i,(a,b,c,s_,r) in enumerate((((5.6,5.4,3.6),(1.0,4.2,4.9),(-3.2,-.6,4.3),(.60,.52,.92),(.3,.5,.2)),((5.4,4.2,1.6),(1.6,3.3,1.7),(-2.6,.2,1.9),(.46,.42,.70),(1.,.2,.7)),((5.6,7.6,5.6),(2.2,6.2,6.2),(-2.6,2.4,5.8),(.44,.40,.62),(.2,1.1,.4)))):
        q=EZ["in"](cl((k-i*.6+1.)/8.6)); p=curve(a,b,c,41)[int(q*40)]; slab(tuple(p),s_,tuple(V(*r)+V(.10,.14,.07)*k),i+1,"9440FF"); chunks(V(*a)+V(-.3,-.2,0),12,60+i,k-i,4.,(.04,.24),.1,.8,bias=(-.9,-.3,.1)); puff(V(*a)+V(-.4,-.3,0),k-i,2.,1.7,"5C6F94",.6,i+3,0,16)
    pt((3.0,3.6,3.4),VI,200); canyon.bounce(V(4.2,4.,3),VI,1100); canyon.bounce(V(-3,11,2.),BL,500); fogs(16,1.,8,2.4,.5,5,.4); out((10,-.55,1.,.8),(420,600))
@shot("S10b",212,222,shake=[(3,.060,8)])
def s10b():
    """The dragon goes straight through it."""
    k=film.k; base(); gone(B); f_=k if k<4 else max(4,k-1.) if k<5.5 else k-1.+1.*ss(5,9,k); hx=V(.50,1.25,2.45)
    path=Path([(-14,(-6.6,14.,.6)),(0,(-1.75,4.4,1.75)),(3,(-.72,2.55,2.05)),(6,(.15,1.05,2.45)),(10,(1.75,-1.7,3.35)),(14,(3.6,-4.6,4.4))]); sm=[(-14,{"arm.R":(40,40,0),"fore.R":(-60,0,0)}),(0,{"arm.R":(52,46,-10),"fore.R":(-80,0,0),"spine":(0,0,-14),"chest":(0,0,-16)}),(3.4,{"arm.R":(-92,10,10),"fore.R":(-10,0,0),"spine":(6,0,16),"chest":(4,0,18),"head":(10,0,0)},"in"),(7,{"arm.R":(-60,-34,20),"fore.R":(-20,0,0),"spine":(4,0,22),"chest":(4,0,20)},"out"),(10,{"arm.R":(-20,-10,0),"fore.R":(-40,0,0)})]
    P=flyer(path,lambda f:V(.62,-1.,.05),lambda f:.30+f/12.,.5,lambda f:((5.,-1.5,3.6),.8,.6,60),extra=lambda f:{**keyed(sm,f),"jaw":(30,0,0)},wing=lambda f:dict(amp=1.,tuck=.55*(1-ss(4,8,f))),curl=lambda f:clawcurl(-24)); dragon(P,[(0,FA("snarl",lid=.66)),(3,FA("snarl",lid=.66)),(6,FA("roar"))],1.3,1.,.6*ss(4,7,k),air_=True,f=f_,kick=((4,(-2,0,1.)),)); swipe("A",["fing1.R","fing2.R","fing3.R"],2.4,.045,f=f_,amt=ss(1,3,k)*(1-ss(6,8,k)))
    z=ez(4,10,k); cam((.45,-4.9,1.75),(-.02+.45*z,1.8,2.35+.45*z),27.5,roll=-6+9*ez(0,5,k),slow=.6); scene((-.10,.985,.18),1.25,1.2); e=.5+1.6*dec(k-3,3)*(k>=3); pt((-2.4,3.4,2.4),BL,150*e+90); pt((-.4,-.4,1.2),BL,40*e+16); canyon.bounce(V(-3.6,6,1),BL,900*e+500); canyon.bounce(V(3.4,6,2),VI,600)
    if k<3: slab(tuple(hx+V(.34*(3-k),-.05*(3-k),.10*(3-k))),(.70,.56,1.05),(.3+.1*k,.5+.14*k,.2),1,"9440FF")
    else:
        j=k-3; hit(hx+V(-.1,-.4,0),j,1.5,"w",26); chunks(hx,46,71,j,8.5,(.05,.40),.15,1.,g=7.,bias=(.35,-.55,.1),r0=.8); puff(hx+V(.2,.5,0),j,2.8,2.2,"7488AE",.75,4,.01,18); beads(hx,40,5,j,6.,(.006,.018),"C9A0FF",12)
        for i in range(12): a=i*.524; g=grow(j+.5,.3); slab(tuple(hx+V(math.cos(a)*(.4+1.7*g*(.7+.5*rnd(i)))+.9*g,-.3-1.2*g*rnd(i+5),math.sin(a)*(.4+1.6*g)-.002*j*j)),tuple(V(.24,.20,.32)*(.5+.8*rnd(i+2))),(a+j*.2,i+j*.15,j*.1),i%7)
    fogs(14,.5,8,2.4,.5,5,.4); out((10,-.6,1.,.9),(420,500),push=(hx,1.8,.9*dec(k-3,5)*(k>=3)))
# ------------------------------------------------------------------ S11
@shot("S11",223,239,shake=[(6,.014,8)])
def s11():
    """The calm one opens its hand, and the air turns to glass."""
    k=film.k; base(); gone(A); K=[(-14,{"arm.L":(70,20,10),"fore.L":(-80,0,0),"spine":(4,0,16),"chest":(2,0,18),"head":(8,0,-10)}),(1,{"arm.L":(74,20,10),"fore.L":(-86,0,0),"spine":(4,0,20),"chest":(2,0,22),"head":(8,0,-12)}),(6,{"hand.L":(-6,0,0)},"back"),(16,{"spine":(5,0,0),"arm.L":(3,0,0)})]
    P=act("B",PALM,K,[(0,(1.45,1.2,2.0)),(5,(1.40,1.2,2.0)),(16,(1.52,1.2,2.03))],[(0,(0,0,-66)),(6,(6,0,-74),"out"),(16,(3,0,-74))],gaze=lambda f:((-3.4,3.6,6.6),.9,.8,60),curl=lambda f:{**{f"f{i}{q}.L":60*(1-ss(2,6,f))+4*i for i in range(4) for q in "ab"},"tha.L":10}); calm(P,[(0,FB("glare")),(6,FB("strain")),(16,FB("glare",glow=1.))],eye=.0)
    h=tipof("B","hand.L"); z=ez(0,16,k); cam((-.15,-3.6+.3*z,2.65-.1*z),(.80,1.4,3.22+.04*z),31.5,roll=5-5*z,slow=.7); scene((-.16,.97,.20),1.2,1.1); q=h+V(-.58,.12,.02); a=[0,0,0,0,.22,.55,.85,1.08,1.14,1.08,1.02,1.,1.,1.,1.,1.,1.][min(k,16)]
    if a>0: sh.wall(tuple(q),(-1,-.30,.16),max(.2,1.40*a),1); glow(q,.9,VI,.5*a); 
    power(h+V(-.12,-.03,.02),ss(1,5,k),.11,3,5); wv=(k-4)*.30
    if 4<=k<12: bd_ring_=film.bd_ring(q+V(-.05,.1,0),.4+wv,.06,"B985FF",.35*max(0,1-(k-4)/8.),4)
    pt(q+V(.5,.8,.2),VI,150*a+10); canyon.bounce(V(3.2,5,2.5),VI,900*a+200); canyon.bounce(V(-3.6,7,4),BL,250+900*ss(6,16,k)); grit(V(1.2,1.0,1.7),(1.1,.6,.2),26,6,.045,(.012,.05),t0=2); fogs(14,2.5,8,2.4,.5,5,.4); out((11,-.35,1.,.8),(420+500*ss(6,16,k),520),push=(q,2.,.8*a))
# ------------------------------------------------------------------ S12: contact on frame 253
@shot("S12",240,259,bw=14,bwd=3,shake=[(13,.060,7)])
def s12():
    """The dive lands on the wall."""
    k=film.k; base(); hx=V(-.10,.10,2.55); kk=min(k,14)
    path=lambda f:V(-1.25,2.2,4.4)*(1-EZ["in"](cl((f+5)/18.))**.7)
    KA=[(-14,{**sh.Apose["dive"],"arm.R":(30,40,-10),"fore.R":(-90,0,0),"spine":(0,0,-20),"chest":(0,0,-22)}),(6,{**sh.Apose["dive"],"arm.R":(52,46,-14),"fore.R":(-96,0,0),"spine":(-6,0,-26),"chest":(-4,0,-28)}),(12.6,{**sh.Apose["strike"],"spine":(18,0,18),"chest":(12,0,20)},"in"),(19,{**sh.Apose["strike"],"spine":(22,0,20),"chest":(12,0,22),"jaw":(44,0,0)})]
    for i,(f,d,*e) in enumerate(KA): KA[i]=(f,{b:v for b,v in d.items() if not b.startswith(("wing","web"))},*e)
    W=lambda f:dict(ph=.08+f/22.,tuck=.8*(1-ss(6,12,f)),flare=.75*ss(9,13,f))
    P=act("A",{},KA,path,[(0,(38,0,74)),(8,(34,0,74)),(13,(8,0,76),"in")],wing=W); t0=fkp("A",P(13.),"fing2.R"); P0=P; P=lambda f:(lambda o:{**o,"loc":V(*o["loc"])+hx+V(-.12,0,0)-t0})(P0(f)); dragon(P,[(0,FA("glare")),(8,FA("snarl")),(13,FA("roar"))],1.3,1.,.5*ss(10,13,k),air_=True,kick=((13.5,(3,0,-1)),),f=min(kk,14.)); 
    if k<13: stretch("A",["arm.R","fore.R"],{11:1.10,12:1.22}.get(k,1.))
    KB=[(0,{}),(12,{"spine":(3,0,0)}),(14,{"spine":(-8,0,2),"chest":(-6,0,0),"fore.L":(-18,0,0),"thigh.L":(-14,0,0),"head":(-4,0,0)},"out")]; PB_=arm(act("B",PALM,KB,[(0,(1.15,.10,1.12)),(12,(1.10,.10,1.12)),(15,(1.24,.10,1.06),"out")],((0,(4,0,-88)),),gaze=lambda f:((-1.6,0,4.),.7,.8,50)),"B","L",hx+V(.30,-.02,-.05)); calm(PB_,[(0,FB("glare",glow=1.)),(13,FB("strain"))],f=min(kk,14.))
    if film.BWF[0]: 
        cam((-.02,-6.25+.25*(k-14)/5,1.7),(-.17,.1,2.42),29.5,roll=(3,-2)[(k-14)//3%2],slow=0,fine=0); bw_on("k"); solid("Fighter_B","FFFFFF"); world.lights((-.65,.5,-.55),None,None); burst(hx+V(0,.3,0),.12,.95,34,flat("FFFFFF",None,1.,0),8+k//3,.034,(0,1,0)); speedlines(hx,150,.46,flat("FFFFFF",None,1.,0),seed=8+k//3); return
    swipe("A",["fing1.R","fing2.R","fing3.R"],2.6,.05,amt=ss(8,11,k)); z=ez(0,12,k,"in"); cam((-.35+.15*z,-7.4+1.35*z,1.25+.45*z),(-.55+.18*z,.1,3.25-.80*z),28.5+1.5*z,roll=-8+10*z,slow=.5); scene((-.03,.985,.19),1.2,1.1); w=hx+V(.12,.05,.05); e=dec(k-13,3)*(k>=13)
    sh.wall(tuple(w),(-1,-.10,.12),1.55,1,.28*(k>=13),tuple(hx)) if k>=13 else sh.wall(tuple(w),(-1,-.10,.12),1.55,1); hit(hx+V(-.05,-.2,0),k-13,2.,"w",30); pt(w+V(.6,.8,.3),VI,150+500*e); pt(hx+V(-1.2,-1.,.4),BL,50+260*ss(6,13,k)+300*e); canyon.bounce(V(3.4,5,2),VI,800); canyon.bounce(V(-3.8,5,2.5),BL,400+900*ss(4,13,k)); glow(w,1.0,VI,.45); real.flash(.5*e)
    power(tipof("B","hand.L")+V(-.08,-.03,0),1.,.10,3,4); fogs(14,.5,8,2.4,.5,5,.4); out((12,-.5,1.,.8),(520,520),push=(w,1.8,.8))
# ------------------------------------------------------------------ S13
@shot("S13",260,294,web=.12,shake=[(0,.045,11)])
def s13():
    """The wall breaks. Both are thrown apart."""
    k=film.k; base(); c=V(.1,1.6,2.5); pa=Path([(-3,(-.7,1.6,3.3)),(0,(-1.0,1.7,3.45)),(8,(-1.75,2.3,4.15)),(18,(-1.95,2.8,4.0)),(34,(-1.90,2.9,3.55)),(44,(-1.9,2.9,3.4))]); pb=Path([(-3,(.9,1.6,2.4)),(0,(1.25,1.7,2.45)),(8,(1.95,2.2,2.75)),(18,(2.15,3.0,2.45)),(34,(2.6,5.4,1.9)),(44,(3.0,8,1.6))])
    W=lambda f:dict(amp=1.,flare=.95*ss(1,6,f)*(1-ss(14,22,f)),glide=0.); tu=[(-14,{"spine":(20,0,0),"chest":(16,0,0),"head":(-20,0,0),"arm.L":(-60,-20,0),"arm.R":(-66,30,0),"thigh.L":(-60,0,0),"thigh.R":(-50,0,0)}),(1,{"spine":(26,0,0),"chest":(18,0,0),"head":(-24,0,0),"arm.L":(-70,-30,0),"arm.R":(-76,30,0),"thigh.L":(-70,0,0),"thigh.R":(-60,0,0)}),(12,{"spine":(-6,0,0),"arm.L":(24,-20,0),"arm.R":(24,20,0),"thigh.L":(-20,0,0),"jaw":(10,0,0)}),(24,{"jaw":(24,0,0)})]
    P=flyer(pa,lambda f:V(1,-.15,0),lambda f:.05+max(0,f-12)/18.,.6,lambda f:(tuple(pb(f)),.9,.7,76),extra=lambda f:keyed(tu,f),wing=W,curl=lambda f:clawcurl(-20+30*math.exp(-max(0,f)/6))); dragon(P,[(0,FA("pain")),(6,FA("pain")),(15,FA("glare")),(26,FA("snarl"))],1.2,1.,air_=True,kick=((.5,(-3,0,2)),))
    tb=[(-14,{"arm.L":(-70,-30,0),"arm.R":(-60,40,0),"spine":(14,0,0),"chest":(12,0,0)}),(1,{"arm.L":(-84,-34,0),"arm.R":(-70,44,0),"spine":(22,0,0),"chest":(16,0,0),"head":(-16,0,0),"thigh.L":(-60,0,0),"thigh.R":(-50,0,0)}),(12,{"arm.L":(-60,-60,0),"arm.R":(-40,66,0),"spine":(10,0,0),"thigh.L":(-46,0,0),"shin.L":(40,0,0)}),(24,{"arm.L":(-20,-76,0),"arm.R":(-20,60,0),"spine":(6,0,8),"thigh.L":(-60,0,0),"shin.L":(66,0,0)})]
    calm(glider(pb,lambda f:V(-1,-.35,0),tb,mx=.35,gaze=lambda f:(tuple(pa(f)),.8,.8,60),curl=curlB(24,24),roll=lambda f:-26*math.exp(-max(0,f)/9.)*(f>0)),[(0,FB("shock")),(9,FB("shock",lid=.2)),(17,FB("recoil",lid=.5)),(26,FB("glare",glow=1.))],air_=True,kick=((.5,(4,1,1)),))
    z=ez(0,34,k,"out"); cam((.05,-4.7-1.2*z,2.45-.1*z),(.05,2.,2.95-.1*z),28-1.5*z,roll=5-6*z,slow=.9); scene((0,.985,.19),1.25,1.2); e=dec(k,6.); real.flash(.8*dec(k,2.)); hit(c+V(0,-.4,0),k,2.6,"w",34); pt(c+V(0,-.6,.2),VI,320*e+4); canyon.bounce(V(-3.6,5,2),BL,500+1200*e); canyon.bounce(V(3.8,5,2),VI,600+2000*e)
    film.bd_ring(c+V(0,.4,0),.5+5.2*(1-math.exp(-(k+1)*.13)),.07,"8A5CFF",.62*math.exp(-k*.13),3) if k<26 else None
    Q=np.random.default_rng(13); X=[];Y=[]; t=k/30.
    for i in range(130):
        o=Q.random(8); a=o[0]*6.283; d=V(math.cos(a),-.9+1.5*o[1],math.sin(a)); v=(2.+6.5*o[2]**1.5); p=c+d*V(.5,.3,.7)*(.3+o[3])+d*v*(1-math.exp(-2.2*t))/2.2-V(0,0,1.7*t*t); r=(.05+.13*o[4]**2); R=np.array(Euler((o[5]*6+k*.16*(o[6]+.3),o[6]*6+k*.12,o[7]*6)).to_matrix()); b=len(X); m=3+int(o[7]*3); X+=[p+R@V(math.cos(j/m*6.283)*r,0,math.sin(j/m*6.283)*r*(.6+.6*o[5])) for j in range(m)]; Y.append(tuple(range(b,b+m)))
    o=obj("Glass",X,Y,FX,flat("8A46FF",.45,0.,0),False); o.visible_shadow=False; q=obj("GlassEdge",X,Y,FX,flat("EAD6FF",None,0.,0),False); w=q.modifiers.new("w","WIREFRAME"); w.thickness=.011; q.visible_shadow=False
    chunks(c,18,9,k,4.5,(.03,.18),.2,1.,g=5.); beads(c,50,5,k,7.,(.006,.02),"D9B8FF",26,1.5); fogs(12,.5,8,2.4,.5,5,.4); out((13,-.3,1.,.8),(520,620),push=(c,2.+.12*k,.95*e))
