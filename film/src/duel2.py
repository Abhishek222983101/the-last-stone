"""The fight turns: S14-S25 (frames 295-689)."""
from duel import *
WL=WZ-.03                                                                           # the soles stand just under the surface
fist=lambda v:{**{f"f{i}{q}.L":v+4*i for i in range(4) for q in "ab"},"tha.L":v*.5}
def ripples(c,w=1.,n=3):
    """slow rings round anything that stands in the river"""
    for i in range(n): j=(film.F*.55+i*7)%20; wring(c,j,1.1*w,.5,20)
# ------------------------------------------------------------------ S14
@shot("S14",295,327,flip=1,dark=.8,shake=[(16,.020,8)])
def s14():
    """It digs its tail into the cliff and tears to a stop."""
    k=film.k; base(); gone(A); z0=1.75; Y=lambda f:6.1-3.7*(1-ez(-3,17,f,"out")); wx=lambda y,z:wallx(y,z)
    X=lambda y:min(wallx(y,z0+a) for a in(.3,.9,1.5))-.62
    K=[(-14,{"arm.L":(-60,-30,0),"arm.R":(-50,50,0),"spine":(16,0,0),"thigh.L":(-60,-6,0),"shin.L":(60,0,0),"thigh.R":(-34,10,0),"shin.R":(66,0,0),"tail1":(46,0,0),"tail2":(26,0,0)}),(4,{"arm.L":(-50,-40,0),"arm.R":(-46,60,0),"spine":(20,0,0),"thigh.L":(-72,-6,0),"shin.L":(70,0,0),"thigh.R":(-44,10,0),"shin.R":(76,0,0),"tail1":(50,0,0),"tail2":(28,0,0)}),(17,{"arm.L":(-34,-30,0),"arm.R":(-20,50,0),"spine":(24,0,0),"chest":(12,0,0),"head":(18,0,0),"thigh.L":(-80,-6,0),"shin.L":(92,0,0),"thigh.R":(-50,10,0),"shin.R":(92,0,0),"tail1":(46,0,0),"tail2":(24,0,0)}),(24,{"arm.L":(-30,-40,0),"arm.R":(-24,46,0),"fore.L":(-34,0,0),"fore.R":(-40,0,0),"spine":(8,0,0),"chest":(2,0,0),"head":(-6,0,0),"thigh.L":(-62,-6,0),"shin.L":(74,0,0),"thigh.R":(-30,10,0),"shin.R":(74,0,0),"tail1":(40,0,0),"tail2":(20,0,0)})]
    P=act("B","slip",K,lambda f:(X(Y(f)),Y(f),z0+.10*ss(0,16,f)),[(0,(-10,-10,-24)),(16,(-14,-4,-24)),(23,(2,0,-34)),(32,(3,0,-36))],gaze=lambda f:((1.0,-6,3.6),.75*ss(17,24,f),.8,60),curl=curlB(34,34)); calm(P,[(0,FB("recoil")),(14,FB("recoil",lid=.8)),(18,FB("recoil",lid=.9)),(23,FB("snap",glow=1.),"out"),(28,FB("glare",glow=1.))],kick=((17,(0,4,1)),))
    y=Y(k); c=V(X(y),y,z0+1.35); z=ez(17,30,k); cp=V(X(6.1)-2.45,y*.75+.1-.7*(1-ez(0,17,k)),z0+.95)*(1-z)+V(X(6.1)-1.25,6.1-2.25,z0+1.35)*z; cam(cp,c+V(-.05,0,.10+.36*z),30+12*z,roll=9-11*ez(8,20,k),slow=.6); scene((-.12,.97,.25),1.1,1.,(.55,.45,-.75),(.95,-.35,-.12),(-.75,.6,-.05),.45); tl=tipof("B","tail5"); tz=tl[2]
    L=[]
    for t in np.linspace(0,1,40): yy=tl[1]-(tl[1]-Y(-5)+3.4)*(1-t); L.append(V(wallx(yy,tz-.55+.55*t)-.035,yy,tz-.55+.55*t+.05*math.sin(yy*5)))
    ribbon(L,.085,flat("05060C",None,0.,0),.95); ribbon([p+V(-.02,-.005,0) for p in L],.030,flat("C79BFF",None,1.,0),.97); e=L[-1]; sp=1-ez(8,18,k); pt(c+V(-.9,-1.,.5),BL,9); pt(c+V(-.3,.7,.6),VI,30+30*z); pt(e+V(-.3,-.2,.1),VI,20*sp+1); canyon.bounce(e+V(-1.,0,.3),VI,240*sp+80); canyon.bounce(c+V(-1.6,1.4,.5),VI,260)
    if sp>.05:
        beads(e,46,int(film.F),1.+2*rnd(k),7.*sp,(.004,.014),"E0C6FF",6,5.,bias=(-.6,1.1,.3)); burst(e,.04,.55*sp,18,M["fx_violet"],k,.012)
        for i in range(5): j=(k-i*3.4)%17; yy=Y(k-j); chunks(L[-1]+V(-.1,yy-y,0),6,90+i,j,2.4*sp+.4,(.02,.11),.2,.8,bias=(-.8,.4,0)); puff(V(wallx(yy,tz)-.35,yy,tz),j,.9,.7,"6B74A4",.6*sp,i,0,17)
    if k>=18:
        f_=ss(18,22,k); hung(c+V(-.5,-.5,.3),(.8,.7,.9),50,8,.006,0,.25*max(0,k-20)*.2)
        for s in(-1,1): q=V(*headpt(B,(s*.0445,-.112,1.850))); glow(q+(cp-q)*.03,.042,"A866FF",.30*f_)
    fogs(13,1.5,8,2.4,.5,5,.4); out((14,.35*(1-ss(12,20,k))-.2,1.,.7),(420,200))
# ------------------------------------------------------------------ S15
@shot("S15",328,349,shake=[(8,.016,8)])
def s15():
    """A hand closes, and the dragon stops in mid-air."""
    k=film.k; base(); g=ss(6,9,k); g_=lambda f:ss(6,9,f); tr=lambda f:g_(f)*(1-.4*ss(10,20,f)); W=lambda f:dict(ph=.10+min(f,8)/13.+.02*math.sin(f*1.9)*g_(f),amp=1.,flare=.5*ss(7,10,f)*(1-ss(12,20,f)),tuck=.30*ss(12,20,f))
    K=[(-14,{"arm.R":(-60,20,0),"arm.L":(-50,-30,0),"thigh.L":(30,0,0),"thigh.R":(40,0,0),"shin.L":(30,0,0),"jaw":(30,0,0)}),(7,{"arm.R":(-84,14,0),"arm.L":(-60,-30,0),"thigh.L":(30,0,0),"thigh.R":(40,0,0),"shin.L":(30,0,0),"jaw":(36,0,0)}),(10,{"arm.R":(-20,8,0),"arm.L":(-10,-8,0),"spine":(-12,0,0),"chest":(-14,0,0),"neck1":(-16,0,0),"head":(-16,0,0),"thigh.L":(-30,0,0),"thigh.R":(-12,0,0),"shin.L":(40,0,0),"shin.R":(30,0,0),"jaw":(44,0,0)},"out"),(21,{"arm.R":(6,2,0),"arm.L":(4,-2,0),"fore.L":(-60,0,0),"fore.R":(-60,0,0),"spine":(-16,0,0),"chest":(-12,0,0),"neck1":(-18,0,0),"head":(-20,0,0),"thigh.L":(-10,0,0),"thigh.R":(6,0,0),"shin.L":(30,0,0),"shin.R":(20,0,0),"jaw":(40,0,0)})]
    lo=lambda f:V(-1.55,8.6,2.9)*(1-ez(-4,8,f,"lin"))+V(-.80,4.35,2.05)*ez(-4,8,f,"lin")+V(.14,0,0)*0+V((-1)**int(f)*.018,0,(-1)**int(f//2)*.012)*tr(f)+V(0,.10,.06)*ss(8,11,f)
    dragon(act("A",{},K,lo,[(0,(38,0,28)),(7,(34,0,28)),(10,(-6,0,30),"out"),(21,(-8,0,30))],wing=W,jit=lambda f:{"head":(2.6*tr(f)*math.sin(f*2.7),0,2.2*tr(f)*math.sin(f*2.2)),"arm.L":(2*tr(f)*math.sin(f*3.1),0,0),"arm.R":(2*tr(f)*math.sin(f*2.8),0,0)}),[(0,FA("snarl")),(7,FA("snarl")),(9,FA("shock"),"out"),(14,FA("pain",lid=.5)),(21,FA("snarl"))],1.2,1.-.5*g,air_=True,kick=((8,(0,-5,2)),))
    KB=[(-14,{"hand.L":(-8,0,0),"spine":(-3,0,10),"chest":(0,0,12)}),(4,{"hand.L":(-10,0,0),"spine":(-3,0,12),"chest":(0,0,14)}),(8,{"hand.L":(38,0,0),"fore.L":(-16,0,0),"spine":(4,0,-4),"chest":(3,0,-4)},"back"),(21,{"hand.L":(44,0,0),"fore.L":(-26,0,0),"spine":(5,0,-6),"chest":(4,0,-6),"head":(4,0,0)})]
    P=act("B",PALM_,KB,((0,(1.02,.20,1.32)),(21,(1.06,.2,1.32))),((0,(4,0,-104)),),jit=lambda f:{"arm.L":(1.2*tr(f)*math.sin(f*2.9),0,1.2*tr(f)*math.sin(f*2.3))},curl=lambda f:{**{f"f{i}{q}.L":2+3*i+ss(4.5+i*.7,8+i*.7,f)*(66+3*math.sin(f*1.3+i)) for i in range(4) for q in "ab"},"tha.L":4+34*ss(6,9,f)}); calm(P,[(0,FB("glare")),(5,FB("glare")),(9,FB("strain"),"out"),(21,FB("strain",glow=1.))])
    h=tipof("B","hand.L"); z=ez(0,21,k,"lin"); cam((.12+.05*z,-3.1+.2*z,2.75),(.24,1.4,2.86),32.5,roll=4-3*z,slow=.6); scene((-.06,.985,.20),1.15,1.1,(-.3,.5,-.8)); c=(tipof("A","chest")+tipof("A","spine"))/2
    if k>=7: j=k-7; q=1+1.2*(1-EZ["out"](min(1,j/4))); grip(c+V(0,0,-.2),(.1,.1,1),.80*q,6,min(1,(j+1)/3),0.,3,.040); hit(c+V(0,-.9,.2),j,1.3,"v",20); glow(c+V(0,.8,0),2.0,VI,.45*min(1,j/3))
    power(h+V(-.03,-.05,.02),.45+.55*g,.09,3,5); pt(c+V(.2,-1.5,.3),VI,150*g); pt(c+V(-1.5,-1.,1.),BL,60); canyon.bounce(V(-3.6,8,3),BL,500); canyon.bounce(V(2.8,8,3),VI,300+900*g); grit(V(.2,1.6,1.4),(1.2,1.,.3),24,6,.05,(.012,.05),t0=7); fogs(14,.5,8,2.4,.5,5,.4); out((15,-.3,1.*(1-.5*g)+.2,.7),(520,420+500*g),pull=(c,1.8,.5*g))
PALM_={**sh.Bpose["palm"],"hand.L":(0,0,0)}
# ------------------------------------------------------------------ S16
@shot("S16",350,357,shake=[(4,.014,6)])
def s16():
    """The arm goes across."""
    k=film.k; base(); u=EZ["in"](cl((k-1.5)/5.)); K=[(-14,{"arm.L":(0,-6,4),"fore.L":(-26,0,0),"hand.L":(40,0,0),"spine":(4,0,4),"chest":(4,0,4)}),(2,{"arm.L":(4,-38,44),"fore.L":(-40,0,0),"hand.L":(40,0,0),"spine":(2,0,24),"chest":(2,0,24),"head":(2,0,-16)}),(6,{"arm.L":(-4,30,-34),"fore.L":(0,0,0),"hand.L":(20,0,0),"spine":(10,0,-24),"chest":(8,0,-26),"head":(2,0,20)},"in"),(9,{"arm.L":(-2,36,-44),"fore.L":(0,0,0),"hand.L":(20,0,0),"spine":(12,0,-30),"chest":(8,0,-30),"head":(2,0,24)},"out")]
    calm(act("B",PALM_,K,((0,(1.05,.2,1.32)),(7,(.80,.1,1.30))),((0,(4,0,-84)),(7,(12,0,-100))),curl=lambda f:fist(66)),[(0,FB("strain")),(8,FB("recoil",lid=.5,glow=1.))]); 
    lo=lambda f:V(-.80,4.35,2.1)+V(1.2,-.3,.4)*ez(-2,2,f)+V(-6.2,-1.,-1.2)*EZ["in"](cl((f-2.)/5.5)); dragon(act("A","struck",[(0,{})],lo,[(0,(-6,0,30)),(2,(-4,20,30)),(7,(-10,-50,40))]),"pain",1.3,.6,air_=True); swipe("B",["hand.L"],3.4,.075,VI,W2,amt=ss(2,4,k))
    c=(tipof("A","chest")+tipof("A","spine"))/2; grip(c+V(0,0,-.2),(.1,.1,1),.80,6,1.,0.,3,.040); h=tipof("B","hand.L"); power(h+V(-.03,-.05,.02),1.,.10,3,5); cam((.17-.35*u,-3.0,2.72),(.24-.45*u,1.4,2.86),32,roll=3-13*u,slow=.6); scene((-.06,.985,.20),1.15,1.1,(-.3,.5,-.8)); pt(c+V(.2,-1.5,.3),VI,150); canyon.bounce(V(2.8,8,3),VI,1100); canyon.bounce(V(-3.4,7,3),BL,600); fogs(14,.5,8,2.4,.5,5,.4); out((15,-.3-1.2*u,1.,.7),(520,900))
@shot("S16b",358,389,shake=[(12,.065,11),(28,.02,7)])
def s16b():
    """It is thrown through a pillar of rock."""
    k=film.k; base(); gone(B); f_=k if k<13 else max(13,k-2.) if k<15.5 else k-2+2*ss(15.5,24,k); hz=.9; px,py=-1.35,3.75
    lo=lambda f:V(3.1,1.9,1.1)*(1-ez(-4,12.4,f,"in"))+V(-.42,2.55,-.75)*ez(-4,12.4,f,"in")+(V(-1.0*(1-math.exp(-(f-12.4)*.16)),.1,-.5*9.8*((f-12.4)/30.)**2-.6*(f-12.4)/30.) if f>12.4 else V(0,0,0))
    K=[(-14,{}),(12.4,{"arm.L":(-60,-10,0),"arm.R":(-20,20,0),"head":(14,0,0),"spine":(6,0,0)}),(15,{"spine":(-44,0,0),"chest":(-36,0,0),"neck1":(-20,0,0),"head":(-10,0,0),"arm.L":(-70,-30,0),"arm.R":(-40,20,0),"thigh.L":(20,0,0),"thigh.R":(16,0,0)},"out"),(24,{"spine":(6,0,0),"chest":(4,0,0),"neck1":(20,0,0),"neck2":(20,0,0),"head":(20,0,0),"arm.L":(-90,-20,0),"arm.R":(-70,20,0),"jaw":(-20,0,0)}),(31,{"spine":(12,0,0),"neck1":(24,0,0),"neck2":(24,0,0),"head":(24,0,0),"arm.L":(-90,-20,0),"arm.R":(-70,20,0),"jaw":(-24,0,0)})]; K=[(f,{**d,**({"tail1":(74,0,0),"tail2":(44,0,0),"tail3":(30,0,0)} if f<14 else {})},*e) for f,d,*e in K]
    dragon(act("A",{b:v for b,v in sh.Apose["struck"].items() if not b.startswith(("wing","web"))},K,lo,[(-14,(6,0,74)),(12,(-2,0,74)),(16,(-6,0,70),"out"),(31,(14,-14,58))],wing=lambda f:dict(ph=.45,amp=.3,tuck=.75*(1-ss(13,17,f)),glide=.3)),[(0,FA("pain")),(12,FA("shock")),(14,FA("pain"),"out"),(31,FA("pain",lid=.95))],1.1,.7,air_=True,f=f_,kick=((13,(-7,0,1)),))
    z=ez(0,12,k,"in"); w=ez(16,31,k); cam((.55-.25*z,-4.5,-1.05-1.1*w),(.75-1.15*z,2.5,.85-.25*z-1.55*w),29,roll=8-9*z,slow=.7); scene((.04,.985,.20),1.15,1.1); j=k-12; pillar(px,py,WZ-.6,8.2,.62,j,hz,-1.,3); pillar(px-1.05,py+.9,WZ-.6,5.6,.50,j-3,hz-.6,-1.,9); pillar(px+.1,py+1.3,WZ-.6,2.8,.46,-1,0,-1.,14)
    q=V(px+.3,py-.75,hz); hit(q,j,2.0,"w",26); chunks(q,60,21,j,8.,(.05,.46),.35,1.,r0=.9,bias=(-.45,.35,0)); puff(q+V(0,.5,0),j,3.2,2.8,"8E9DC4",.8,6,.0,26); puff(q+V(-.6,.3,-1.2),j-2,3.,2.,"5F7196",.6,9,-.03,26); c=(tipof("A","chest")+tipof("A","spine"))/2
    if k<14: grip(c+V(0,0,-.2),(.4,.1,1),.95,5,1.,0.,6,.05); film.bd_trail([c+V(.5+3.4*t,.25,.35*t) for t in np.linspace(1,0,16)],.10,VI,W2)
    elif k<22: grip(c+V(0,0,-.2),(.4,.1,1),.95,5,1-(k-14)/8.,.25*(k-13),6,.045)
    e=dec(j,4); pt(c+V(.6,-1.6,.6),VI,110); pt(c+V(-1.2,-1.2,-.4),BL,60); pt(q+V(.3,-1.2,.3),"DDE8FF",260*e); canyon.bounce(V(3.4,5,1.5),VI,900); canyon.bounce(V(-3.6,6,0),BL,700+900*e)
    for i,(x,y,t0) in enumerate(((-2.2,2.0,22),(-.9,1.5,25),(-1.8,.7,27),(-.3,2.4,28),(-2.6,1.2,29))): splash((x,y),k-t0,.55,.9,26,i,"BFDDF5",16)
    fogs(14,.5,8,2.4,.5,5,.4); out((16,-.8+.5*ss(12,18,k),1.,.8),(520,620))
# ------------------------------------------------------------------ S17
@shot("S17",390,407,shake=[(6,.050,11)])
def s17():
    """Down in the river, held. Then it burns the grip off."""
    k=film.k; base(); gone(B); fl=ss(5,7,k); C0=V(-.15,1.7,WL)
    lo={**SQ_,"arm.L":(-60,14,0),"arm.R":(-60,-14,0),"fore.L":(-30,0,0),"fore.R":(-30,0,0),"neck1":(24,0,0),"neck2":(20,0,0),"head":(16,0,0),"jaw":(4,0,0)}; ro={"spine":(-18,0,0),"chest":(-16,0,0),"neck1":(-10,0,0),"neck2":(-6,0,0),"head":(-16,0,0),"jaw":(52,0,0),"arm.L":(24,-62,0),"arm.R":(24,62,0),"fore.L":(-46,0,0),"fore.R":(-46,0,0),"thigh.L":(-18,-14,0),"thigh.R":(-4,14,0),"shin.L":(16,0,0),"shin.R":(20,0,0)}
    P=feet(act("A",{},[(-14,lo),(4,{**lo,"spine":(30,0,0),"head":(20,0,0)}),(8.6,{**ro,"spine":(-24,0,0),"head":(-20,0,0)},"io"),(12,ro,"io"),(17,{**ro,"jaw":(48,0,0)})],((0,(0,0,0)),),((0,(0,0,16)),),wing=lambda f:dict(ph=.04,amp=1.1,tuck=.85*(1-ss(4.5,7.5,f)),glide=.2),jit=lambda f:{"head":(1.8*math.sin(f*2.6),0,1.4*math.sin(f*2.1)),"spine":(.8*math.sin(f*3.)*(f<6),0,0)}),"A",C0)
    dragon(P,[(0,FA("pain")),(4,FA("snarl",lid=.7)),(7,FA("roar"),"out")],.5+1.2*fl,.3+.9*fl,fl,kick=((6,(0,-2,3)),)); z=ez(5,9,k,"out"); cam((.55,-3.7-1.1*z,-4.25),(-.10,1.7,-3.85+.75*z),27.5,roll=-6+5*z,slow=.7); scene((-.02,.985,.22),1.1,1.1,(-.2,.5,-.85)); c=(tipof("A","chest")+tipof("A","spine"))/2; e=.25+1.5*fl*(.65+.6*dec(k-6,4))
    if k<6: grip(c,(0,.1,1),1.0,6,1.,0.,9,.05); pt(c+V(.2,-1.4,.3),VI,120)
    else: j=k-6; grip(c,(0,.1,1),1.0,6,max(0,1-j/7.),.30*(j+1),9,.045); hit(c+V(0,-.5,.1),j,1.8,"b",26); splash(C0+V(0,-.1,0),j,1.7,2.1,130,3,"BFE6FF",22); beads(c,46,5,j,8.,(.008,.024),"BFA0FF",12); chunks(C0+V(0,0,.1),18,8,j,5.,(.03,.15),1.,1.)
    if fl>.05:                                                       # fire bursts off the whole back
        L=[]; Q=np.random.default_rng(17); g=fl*(.75+.35*dec(k-6,3))
        for i in range(34): o=Q.random(6); a=-math.pi*.08+o[0]*math.pi*1.16; d=V(math.cos(a),.35,math.sin(a)); ln=(1.+1.3*o[1])*g*(.75+.4*noise(film.F*.3+i*3,74)); b=c+V(math.cos(a)*.45,.42,math.sin(a)*.7); pts=[b+d*ln*s_+V(noise(s_*3-film.F*.4+i*5,75),0,noise(s_*3-film.F*.4+i*5,76))*.26*s_*ln+V(-.25*s_*s_,0,.5*s_*s_)*ln for s_ in np.linspace(0,1,10)]; L.append(air.tongue(pts,(.10+.09*o[2])*g,i*3.,film.F))
        fobj("BackFire",merge(L),film.M_FL).visible_shadow=False; glow(c+V(0,1.3,.3),2.6,BL,.62*fl)
    pt(c+V(-.2,-1.5,.8),BL,120*e); pt((-3.6,4,-1.),BL,900*e); pt((3.6,4,-1.),BL,800*e); canyon.bounce(V(-3.,4.,-2),BL,1500*e,.6,.05); canyon.bounce(V(3.,4.,-2),BL,1300*e,.6,.05); canyon.bounce(V(0,2.6,-2),BL,300*e,.6,.3); ripples(C0); fogs(14,-1,8,2.4,.5,5,.4); out((17,-.2,1.,.8),(500*e+300,420),push=(c,2.6,.9*fl))
SQ_={"pelvis":(14,0,0),"spine":(24,0,0),"chest":(14,0,0),"thigh.L":(-70,-10,0),"shin.L":(72,0,0),"meta.L":(-20,0,0),"thigh.R":(-52,10,0),"shin.R":(80,0,0),"meta.R":(-28,0,0),"tail1":(-14,0,0)}
# ------------------------------------------------------------------ S18
@shot("S18",408,422,shake=[(12,.012,7)])
def s18():
    """Breath in. The light gathers behind its teeth."""
    k=film.k; base(); gone(B); su=ss(0,5,k)*(1-ss(12,14,k)); gl=ss(3,14,k); K=[(-14,{"neck1":(4,0,0),"neck2":(6,0,0),"head":(-8,0,0),"jaw":(30,0,0)}),(3,{"neck1":(-6,0,0),"neck2":(0,0,0),"head":(0,0,0),"jaw":(20,0,0),"chest":(-6,0,0)}),(11,{"neck1":(-16,0,0),"neck2":(-6,0,0),"head":(12,0,0),"jaw":(24,0,0),"chest":(-12,0,0),"spine":(-8,0,0)}),(14,{"neck1":(8,0,0),"neck2":(10,0,0),"head":(-8,0,0),"jaw":(44,0,0),"chest":(0,0,0)},"in")]
    P=act("A",{b:v for b,v in sh.Apose["stand"].items() if b!="jaw"},K,((0,(-.2,6,2)),),((0,(0,0,34)),),jit=lambda f:{"head":(1.2*gl*math.sin(f*2.6),0,.9*gl*math.sin(f*2.1)),"jaw":(1.6*gl*math.sin(f*3.),0,0)}); dragon(P,[(0,FA("roar",lid=.4)),(5,FA("snarl",lid=.5)),(12,FA("snarl",lid=.6,low=.6)),(14,FA("roar"))],1.+.5*gl,.7*(1-gl)+.3,0.,su,1.6)
    c=headA((0,-.62,2.76)); c0=V(-.2,6,2)+V(.36,-.56,2.86); m=headA((0,-.50,2.665)); z=ez(0,14,k); cam(c0+V(.62,-1.72,-.42),c0+(c-c0)*.75+V(.0,0,-.04),46+6*z,roll=-4+5*z,slow=.5); paint.sky((0,.98,.2),1.,.9,(.8,.88,1.)); key((-.5,.55,-.62),(.9,.3,.1),(-.8,.45,.1)); ice((.05,-.9,-.4),.4); g=gl*(.85+.2*math.sin(k*2.1)); cp=V(*cam_.location); tw=lambda q,d:q+(cp-q)*d
    glow(tw(m,.05),.34*g+.02,"0B5CFF",.85*g,1.6); glow(tw(m,.07),.17*g+.01,"8FE0FF",.95*g,1.4); glow(tw(m,.09),.075*g+.005,"FFFFFF",g,1.1); pt(m+V(.05,-.35,-.05),BL,16*g); pt(c+V(-1.5,1.,.5),BL,50+70*g); pt(c+V(1.6,.9,.1),BL,20+60*g)
    Q=np.random.default_rng(18); L=[]
    for i in range(80): o=Q.normal(size=3); o/=np.linalg.norm(o); o[1]=-abs(o[1])*.9; t=1-((k*.085+rnd(i))%1.); q=m+o*(.10+.85*t); L.append(sh.shard(q,q+o*(.02+.06*t),.0032*(1-t*.5),i,flat=1.))
    if k>1: fobj("Drawn",merge(L),flat("9FE4FF",None,1.,0))
    air.weather(); fogs(15,2,7,2.5,.6,3,.3); canyon.bounce(V(-3,11,3),BL,400+700*g); out((18,-.2,.7,.5),(420+500*g,300),pull=(m,.9,.8*gl))
# ------------------------------------------------------------------ S19: fire on the river
AF_=V(-1.75,1.5,WL); BF_=V(1.45,1.35,WL)
def firepose(K=(),rz=78,sp=None): return feet(act("A",{b:v for b,v in sh.Apose["breath"].items()},K,((0,(0,0,0)),),((0,(6,0,rz)),),jit=lambda f:{"head":(1.*math.sin(f*2.7),0,.8*math.sin(f*2.2)),"jaw":(1.5*math.sin(f*3.1),0,0)}),"A",AF_ if sp is None else sp)
def mouth(): return headA((0,-.72,2.665))
def firelight(J,q,a=1.,wall_=1.):
    g=a*(.85+.25*rnd(film.F)); m=(J+q)/2; pt(J+V(.5,-1.1,.6),BL,90*g); pt(q+V(-.7,-1.1,.5),BL,95*g); pt(m+V(0,1.4,.4),BL,160*g); canyon.bounce(m+V(0,2.4,.3),BL,1100*g,1.2,.34); canyon.bounce(V(-3.6,5,-1.),BL,1700*g*wall_,1.2,.0); canyon.bounce(V(3.8,5,-.5),BL,900*g*wall_,1.2,.0); canyon.bounce(V(3.5,3.5,.6),VI,500); real.flash(.22*g)
def shield(q,r=.62,a=1.): 
    if a>.05: sh.wall(tuple(q+V(.12,0,0)),(-1,-.12,.05),r*a,2); glow(q+V(.1,-.1,0),.62*a,VI,.7*a); burst(q+V(.05,0,0),.10,.52*a,16,M["fx_violet"],3+film.F//2%5,.022,(1,0,0)); pt(q+V(.55,-.5,.25),VI,60*a)
@shot("S19",423,454,shake=[(4,.036,12)],wet=.22)
def s19():
    """All of its fire. One open hand."""
    k=film.k; base(); amt=ez(1,5,k,"out"); push=ss(5,9,k)-.35*ss(12,22,k); P=firepose([(-14,{"neck1":(-34,0,0),"neck2":(-14,0,0),"head":(14,0,0),"spine":(-16,0,0),"jaw":(-14,0,0)}),(0,{"neck1":(-34,0,0),"neck2":(-14,0,0),"head":(14,0,0),"spine":(-16,0,0),"jaw":(-14,0,0)}),(4,{},"out"),(31,{"spine":(4,0,0)})]); dragon(P,[(0,FA("snarl")),(3,FA("roar"))],1.3,.5,0.,kick=((3,(-2,0,0)),))
    KB=[(-14,{"arm.L":(50,0,20),"fore.L":(-70,0,0),"spine":(0,0,14)}),(1,{"arm.L":(50,0,20),"fore.L":(-70,0,0),"spine":(0,0,14)}),(4,{},"back"),(9,{"spine":(-8,0,0),"chest":(-6,0,0),"fore.L":(-14,0,0),"thigh.R":(8,0,0)},"out"),(31,{"spine":(3,0,0)})]
    PB_=feet(act("B",PALM_B,KB,((0,(0,0,0)),),((0,(8,0,-86)),(9,(-4,0,-86)),(31,(6,0,-86))),jit=lambda f:{"arm.L":(1.3*math.sin(f*2.8),0,1.1*math.sin(f*2.3)),"spine":(.6*math.sin(f*3.1),0,0)}),"B",lambda f:BF_+V(.34*(ss(5,9,f)-.45*ss(12,26,f)),0,0)); calm(PB_,[(0,FB("glare")),(5,FB("strain"),"out"),(31,FB("strain"))],kick=((5,(3,0,0)),))
    J=mouth(); q=tipof("B","hand.L")+V(-.14,0,.02); z=ez(0,31,k); cam((.05+.1*z,-5.5+.35*z,-4.25+.05*z),(.05,1.4,-3.05),26.5,roll=-3+3*z,slow=.8); scene((0,.985,.19),1.1,1.05,(-.2,.5,-.85)); beam(J,q,amt,.07,.20,.62*ss(4,7,k),14,24,1,1.,.9,.8,(.35,2.8)); shield(q,.66,ss(2,5,k)); firelight(J,q,amt); 
    if k<8: splash(BF_+V(.3,0,0),k-5,.6,.7,40,2,"BFE6FF",16)
    ripples(AF_,1.3); ripples(BF_,.9); wring((q[0]-.6,1.2),(film.F*1.1)%18,1.6,.5*amt,18); mist((.6,3.2,-3.9),4.,1.2,"5FA0D8",.35*amt,4,.5); fogs(14,-1,8,2.4,.5,5,.4); out((19,-.25,1.,.8),(500,520),push=(q,1.5,.7*amt),emb=True)
PALM_B={**sh.Bpose["palm"],"hand.L":(-70,0,0),"thigh.L":(-30,-6,0),"shin.L":(34,0,0),"foot.L":(-6,0,0),"thigh.R":(20,6,0),"shin.R":(10,0,0),"foot.R":(0,0,0)}
@shot("S19b",455,482)
def s19b():
    """Close on the one who will not step back."""
    k=film.k; base(); gone(A); PB_=feet(act("B",PALM_B,[(0,{"spine":(3,0,0)}),(14,{"spine":(-2,0,0),"chest":(-2,0,0)}),(20,{"spine":(6,0,0),"chest":(4,0,0),"head":(4,0,0)}),(27,{"spine":(9,0,0),"chest":(5,0,0),"head":(3,0,0)})],((0,(0,0,0)),),((0,(6,0,-76)),),jit=lambda f:{"arm.L":(1.3*math.sin(f*2.8),0,1.1*math.sin(f*2.3)),"head":(.5*math.sin(f*2.6),0,.4*math.sin(f*2.1))},curl=lambda f:{f"f{i}{q}.L":4+4*i+3*math.sin(f*2.+i) for i in range(4) for q in "ab"}),"B",BF_); calm(PB_,[(0,FB("strain")),(12,FB("strain",lid=.68,low=.6)),(20,FB("glare",glow=1.)),(27,FB("glare",glow=1.,lid=.42))])
    h=headB(); q=tipof("B","hand.L")+V(-.14,0,.02); J=q+V(-3.6,.25,-.05); z=ez(0,27,k); c=(h*.55+q*.45); cam(V(BF_[0]-.95,BF_[1]-2.75+.3*z,h[2]-.40),V(BF_[0]-.33,BF_[1],WL+1.70),37+3*z,roll=5-6*z,slow=.6); scene((-.10,.985,.2),1.05,1.,(-.3,.35,-.85),(.95,-.35,-.12),(-.9,.2,.05),.35); beam(J,q,1.,.13,.13,.60,15,20,1,.8,.8,.75,(.9,2.9)); beam(q+V(-.02,0,0),q+V(-.01,0,0),1.,.01,.01,.55,1,12,5,1.,-.5,.75,(3.6,5.6)); shield(q,.52); g=.85+.3*rnd(film.F); pt(q+V(-.35,-.7,.25),BL,34*g); pt(h+V(.45,.45,.0),VI,16); canyon.bounce(V(-1.,4.5,-2.4),BL,1000*g,1.2,.3); canyon.bounce(V(3.4,4.5,-1),VI,600); real.flash(.12*g)
    ripples(BF_); fogs(14,-1,8,2.4,.5,5,.4); out((19,-.25,.8,.4),(900,520),push=(q,.8,.8),emb=False)
# ------------------------------------------------------------------ S20: contacts on 487 and 507
@shot("S20",483,527,flip=1,shake=[(4,.034,9),(24,.050,10)])
def s20():
    """It walks up the fire, straight at us."""
    k=film.k; base(); gone(A); st=lambda f:ez(-6,4,f,"in") if f<4 else 1+ez(12,24,f,"in") if f<24 else 2+.55*ez(34,45,f,"in"); Y=lambda f:4.35-1.05*st(f)
    LG=lambda a,b,c,d:{"thigh.L":(a,-3,0),"shin.L":(b,0,0),"thigh.R":(c,3,0),"shin.R":(d,0,0),"foot.L":(-10,0,0),"foot.R":(-6,0,0)}
    K=[(-14,LG(10,8,-10,18)),(-5,LG(10,8,-10,18)),(0,{**LG(-46,54,20,12)}),(4,{**LG(-26,10,26,18),"spine":(6,0,0)},"in"),(8,{**LG(-22,26,24,26),"spine":(10,0,0)},"out"),(13,LG(-8,12,14,20)),(19,LG(16,10,-52,64)),(24,{**LG(26,18,-30,10),"spine":(6,0,0)},"in"),(28,{**LG(24,28,-26,30),"spine":(12,0,0)},"out"),(35,LG(12,20,-14,16)),(41,LG(-40,50,14,10)),(45,{**LG(-44,30,24,14),"spine":(12,0,0),"arm.L":(-8,0,0)})]
    base_={b:v for b,v in sh.Bpose["palm"].items() if not b.startswith(("thigh","shin","foot"))}; base_["hand.L"]=(-70,0,0); base_["arm.L"]=tuple(np.array(base_["arm.L"])+(-16,0,10)); hop=lambda f:.16*math.sin(math.pi*cl((f+5)/9.))*(f<4)+.18*math.sin(math.pi*cl((f-13)/11.))*(4<=f<24)+.16*math.sin(math.pi*cl((f-35)/14.))
    P=feet(act("B",base_,K,lambda f:(.10,Y(f),0),((0,(6,0,6)),),jit=lambda f:{"arm.L":(1.1*math.sin(f*2.8),0,1.*math.sin(f*2.3)),"head":(.5*math.sin(f*2.6),0,.5*math.sin(f*2.1))},curl=lambda f:{f"f{i}{q}.L":2+3*i for i in range(4) for q in "ab"}),"B",lambda f:(0,0,WL+.35*hop(f)),xy=0.); calm(P,[(0,FB("strain")),(22,FB("glare",glow=1.)),(45,FB("glare",glow=1.,lid=.42))])
    h=headB(); q=tipof("B","hand.L")+V(0,-.16,.0); J=V(1.75,-1.75,-4.75); cam((-.38,-1.75,-3.05),(.06,3.2,-3.46+.12*ss(20,44,k)),35,roll=-4+3*ez(0,30,k),slow=.7); scene((.02,.985,.24),1.15,1.15,(.0,.3,-.9),(.95,-.25,-.1),(-.95,-.25,-.05),.5); F=film.F; g=.85+.3*rnd(F)
    # fire comes from under the lens, meets the palm and opens like a flower
    G_=.60+.16*ss(20,44,k); beam(J,q,1.,.075,.060,.01,10,3,2,.55,0.,1.,(2.4,3.4)); beam(q,q+V(0,.02,0),1.,.01,.01,G_,1,17,8,.6,.25,1.1,(1.45,3.75)); beam(q,q+V(0,.02,0),1.,.01,.01,.26,1,4,9,.5,.30,1.0,(.55,1.35)); beam(q,q+V(0,.02,0),1.,.01,.01,.20,1,3,12,.5,-.30,1.0,(4.1,4.7)); a_=1.; sh.wall(tuple(q+V(0,.06,0)),(0,-1,0),.27,2); glow(q+V(0,.25,0),.75,VI,.75); burst(q+V(0,.05,0),.08,.50,20,flat("FFFFFF",None,1.,0),4+F//2%5,.010,(0,1,0)); burst(q+V(0,.08,0),.10,.80,18,M["fx_violet"],7+F//2%5,.018,(0,1,0))
    pt(q+V(-.3,-.8,-.2),BL,30*g); pt(V(-.10,Y(k)-1.35,-3.15),"CFE4FF",34*g); pt(V(-.75,Y(k)+.55,-3.2),VI,46); pt(q+V(0,.7,.4),VI,34); pt((-1.8,Y(k)+1.4,-3),BL,130*g); pt((1.9,Y(k)+1.4,-3),BL,130*g); canyon.bounce(V(-2.6,5.5,-2),BL,1500*g,1.2,.04); canyon.bounce(V(2.6,5.5,-2),BL,1300*g,1.2,.04); real.flash(.2*g)
    for t0,x,yy in((4,-.02,Y(4)-.1),(24,.22,Y(24)-.1)): splash((x,yy),k-t0,.75,.85,70,t0,"BFE6FF",18); chunks((x,yy,WL),8,t0,k-t0,3.2,(.02,.09),1.2,.9)
    fogs(14,-1,8,2.4,.5,5,.4); out((20,-.15,.7,.3),(700,700),push=(q,1.,.9),emb=True)
# ------------------------------------------------------------------ S20b: the palm lands on 531
def duo(A_=(-1.05,1.5),B_=(.95,1.4)): return V(A_[0],A_[1],WL),V(B_[0],B_[1],WL)
CHIN=(0,-.60,2.60)
def jawshut(f,k0=3): return ez(k0-1,k0+1,f,"in")
def necked(f,k0=3):
    """the mouth is slammed shut and the whole head goes down with it, springs once, stays low"""
    u=jawshut(f,k0); r=ez(k0-.4,k0+3.2,f,"out")*(1-.34*ez(k0+3.2,k0+8,f,"io")+.12*ez(k0+8,k0+12,f,"io"))*(1-ez(k0+13,k0+23,f,"io")); return {"jaw":(-44*u,0,0),"head":(6-9*r,0,-5*r),"neck1":(14+21*r,0,0),"neck2":(8+7*r,0,0),"spine":(8+12*r,0,0),"chest":(4*r,0,0),"pelvis":(3*r,0,0)}
@shot("S20b",528,554,shake=[(3,.085,9)])
def s20b():
    """And shuts its mouth."""
    k=film.k; base(); PA0=firepose([(0,{})],78,V(-1.45,1.55,WL)); PA_=lambda f:(lambda o:{**o,"P":add(o["P"],necked(f))})(PA0(f)); T=lambda f:(lambda o:V(*(life.world(o)[0]@life.fk(A,o,"A")[0]["head"]@A.data.bones["head"].matrix_local.inverted()@Vector(CHIN))))(PA_(f)); t3=T(3.)
    dragon(PA_,[(0,FA("roar")),(2,FA("roar")),(5,FA("shock"),"out"),(12,FA("shock",lid=.1)),(20,FA("glare")),(26,FA("snarl"))],1.1,.9*(1-ss(2,4,k))+.25+.5*ss(4,6,k)*(1-ss(9,15,k)),1.1*(1-ss(2,3.5,k)),kick=((3,(-2,0,4)),))
    PB0=feet(act("B",PALM_B,[(-14,{"spine":(8,0,6)}),(3,{"spine":(6,0,-10),"chest":(4,0,-10)},"in"),(6.5,{"spine":(24,0,-12),"chest":(12,0,-10),"head":(-10,0,0),"thigh.L":(-14,0,0),"shin.L":(16,0,0)},"out"),(13,{"spine":(17,0,-9),"chest":(8,0,-8),"head":(-6,0,0),"thigh.L":(-8,0,0),"shin.L":(9,0,0)},"io"),(26,{"spine":(6,0,-6)},"io")],((0,(0,0,0)),),((0,(10,0,-84)),(3,(6,0,-84)))),"B",lambda f:V(t3[0]+.98+.55*(1-ez(-6,3,f,"in")),1.38,WL+.10)); PB_=arm(PB0,"B","L",lambda f:T(f)+V(.02,-.03,-.10) if f>=3 else T(3.)+V(.10,-.03,-.34)*(1-ez(-3,3,f,"in"))+V(.02,-.03,-.10)*ez(-3,3,f,"in"),lambda f:ss(-6,1,f)); calm(PB_,[(0,FB("strain")),(4,FB("strain")),(12,FB("glare",glow=1.)),(26,FB("glare",glow=.9))])
    m=headA((0,-.62,2.70)); q=tipof("B","hand.L"); c0=(t3+V(.34,0,.22)); z=ez(6,26,k); wh=1-ez(-1,3,k,"in"); pu=ez(2.6,5.5,k,"out"); dn=ez(3,6.5,k,"out")*(1-ez(16,26,k,"io")); cam(c0+V(.62-.12*z+.75*wh,-2.62+.40*pu+.10*z-.2*wh,-.74-.06*dn),c0+V(-.55*wh-.02-.24*dn,0,-.02-.24*dn),31+7*pu+1.*z,roll=-12*wh+7*dn-2*z,slow=.7); scene((.05,.985,.22),1.1,1.,(-.2,.5,-.85)); fl=1-ss(2,6,k)*.85; j=k-3
    hit(m+V(.03,-.12,-.14),j,.34,"v",14,w=.018); spray(m+V(.03,-.12,-.10),j,(.25,-.35,-1.),.62,54,6,"D6E9FC",13); beads(m,46,6,j,4.,(.004,.013),"8FE0FF",18,3.,bias=(.3,-.5,-.3)); wring((float(t3[0])+.1,float(t3[1])-.1),j-3,1.5,.9,20)
    if k<4: beam(m+V(.02,0,-.02),m+V(1.4,-.2,-.5),1.-.3*k/4,.10,.26,0.,12,0,5,.8)
    if 4<=k<17:                                                      # it has nowhere to go: out between the teeth
        L=[]; Q=np.random.default_rng(21); g=(1-(k-4)/13.)
        for i in range(26): o=Q.random(5); s_=1 if i%2 else -1; b=headA((s_*.07,-.50-.42*o[0],2.665)); d=V(.35*(o[1]-.3),-1. if i%2==0 else .4,.75*(o[2]-.35)); ln=(.34+.50*o[3])*g; L.append(air.tongue([b+d*ln*t+V(noise(t*3-film.F*.5+i*4,75),0,noise(t*3-film.F*.5+i*4,76)+.5*t)*.05*t for t in np.linspace(0,1,8)],.044*g,i*2.,film.F))
        fobj("Leak",merge(L),film.M_FL).visible_shadow=False
    e=dec(j,5); pt(m+V(.3,-.9,-.1),BL,30*fl+36*e); pt(m+V(-.8,-.6,.6),BL,14); pt(q+V(.35,-.5,-.1),VI,15+16*e); power(q+V(.02,-.02,-.02),.8,.07,4,4); canyon.bounce(V(-3.4,5,-1),BL,1300*fl+300,1.2,.3); canyon.bounce(V(3.4,5,-1),VI,700); fogs(14,-1,8,2.4,.5,5,.4); puff(m+V(.1,.4,.1),j-1,1.3,.9,"7F9CC4",.5,3,.03,22); out((21,-.3,.8,.4),(520,520),push=(m,.8,.8*e))
# ------------------------------------------------------------------ S21: claw closes on 563, launch on 575
@shot("S21",555,584,shake=[(8,.022,7),(20,.060,9)])
def s21():
    """It takes the wrist that is holding it, and goes up."""
    k=film.k; base(); up=lambda f:EZ["in"](cl((f-19.)/11.)); rise=lambda f:9.5*up(f)**.85*(f>19); lk=lambda f:.55*rise(f)
    cr=lambda f:ss(10,18,f)*(1-ss(19,21.5,f)); ex=lambda f:ss(19,22,f)
    PA0=feet(act("A",{b:v for b,v in sh.Apose["breath"].items() if not b.startswith(("wing","web"))},[(0,{"jaw":(-44,0,0),"head":(6,0,0),"neck1":(12,0,0),"neck2":(8,0,0),"spine":(8,0,0)}),(9,{"jaw":(-38,0,0),"head":(8,0,0),"neck1":(12,0,0),"spine":(10,0,0)}),(18,{"jaw":(-34,0,0),"spine":(22,0,0),"chest":(6,0,0),"pelvis":(12,0,0),"thigh.L":(-38,0,0),"shin.L":(48,0,0),"thigh.R":(-40,0,0),"shin.R":(54,0,0),"neck1":(-6,0,0),"head":(0,0,0)}),(22,{"jaw":(4,0,0),"spine":(-18,0,0),"chest":(-14,0,0),"pelvis":(-8,0,0),"thigh.L":(58,0,0),"shin.L":(16,0,0),"thigh.R":(26,0,0),"shin.R":(10,0,0),"meta.L":(30,0,0),"meta.R":(26,0,0),"neck1":(-30,0,0),"neck2":(-20,0,0),"head":(-18,0,0)},"io")],((0,(0,0,0)),),[(0,(6,0,76)),(18,(12,0,76)),(24,(-2,0,64))],wing=lambda f:dict(ph=.0 if f<19 else (f-19)/12.,amp=1.15,tuck=.55*(1-ss(8,16,f)))),"A",lambda f:V(-1.45,1.55,WL+rise(f)))
    wr=lambda f:fkp("B",PB1(f),"fore.L",end=.82)
    KB=[(-14,{}),(7,{}),(10,{"spine":(-6,0,4),"chest":(-4,0,0),"head":(-6,0,0)},"out"),(19,{"spine":(6,0,0),"thigh.R":(14,0,0)}),(23,{"spine":(20,0,0),"chest":(14,0,0),"arm.L":(-64,-6,0),"fore.L":(4,0,0),"hand.L":(60,0,0),"arm.R":(20,40,0),"thigh.L":(40,0,0),"shin.L":(20,0,0),"thigh.R":(20,0,0),"shin.R":(40,0,0),"head":(-30,0,0)},"io")]
    T=lambda f:(lambda o:V(*(life.world(o)[0]@life.fk(A,o,"A")[0]["head"]@A.data.bones["head"].matrix_local.inverted()@Vector(CHIN))))(PA0(f)); BX=T(0.)[0]+.98; PB1=feet(act("B",{**PALM_B,"arm.L":(-104,-6,-26)},KB,((0,(0,0,0)),),[(0,(6,0,-84)),(18,(8,0,-84)),(24,(-6,6,-84))]),"B",lambda f:V(BX,1.38,WL+.10+max(0,rise(f-1.4)-.0))); PB1=arm(PB1,"B","L",lambda f:T(min(f,9.))+V(.02,-.03,-.10),lambda f:1-ss(8,13,f))
    PA_=arm(PA0,"A","R",wr,lambda f:ss(2,8,f),bone="fing2.R",off=(0,-.10,0),it=7)
    dragon(PA_,[(0,FA("glare")),(8,FA("snarl")),(19,FA("snarl")),(23,FA("roar"))],1.1+.3*ex(k),.5+.7*ex(k),air_=k>19,kick=((20,(0,0,-6)),)); calm(PB1,[(0,FB("glare",glow=.9)),(7,FB("glare",glow=.9)),(10,FB("shock"),"out"),(18,FB("strain")),(24,FB("recoil"))],kick=((8,(-1.5,0,0)),(20,(0,0,-5))))
    c=V(-.55,1.5,WL+1.9+min(rise(k),9.)*.92+.35*ex(k)); z=ez(18,29,k,"io"); cam((-.40,-3.75-1.2*z,-3.25+.30*lk(k)),c+V(.42,0,.42)*(1-ss(9,19,k)),30-3*z+9*(1-ss(10,19,k)),roll=1-7*ss(8,11,k)*(1-z)+8*z,slow=.7); scene((.0,.96,.28),1.15,1.1,(-.2,.5,-.85)); w=wr(k); spray(w+V(0,-.12,-.02),k-8,(.55,-.35,.35),.50,46,12,"D2E6FA",12); spray(w+V(-.05,-.10,-.05),k-8,(-.3,-.3,-.9),.42,26,15,"8FB4DC",11,mist_=0.); chunks(w+V(0,-.10,0),9,31,k-8,2.6,(.008,.030),.4,1.); wring((float(w[0]),float(w[1])),k-10,1.4,.9,18); glow(w+V(0,-.20,0),.34,"BFE0FF",.55*dec(k-8,1.6))
    e=.6+.9*dec(k-20,5); a=tipof("A","chest"); pt(a+V(.6,-1.5,.2),BL,80*e); pt(a+V(1.8,-1.,.3),VI,60); canyon.bounce(V(-3.2,5,-1.5+lk(k)),BL,900*e+300,1.2,.3); canyon.bounce(V(3.4,5,-1+lk(k)),VI,700)
    if k>=20: j=k-20; splash((-1.0,1.6),j,2.4,2.6,170,3,"BFE0F8",22); puff((-1.,1.9,WL+.6),j,5.,2.4,"6F8FB8",.6,2,.02,18); puff((-.8,.6,WL+.4),j,4.,1.6,"6F8FB8",.4,6,.02,16); chunks((-1.,1.5,WL),24,9,j,6.,(.03,.16),1.1,1.)
    else: ripples((-1.45,1.5)); ripples((BX,1.4),.8)
    fogs(14,-1,8,2.4,.5,5,.4); out((22,-.25,1.,.7),(620,520),push=((-1.,1.5,WL+.5),2.5,.9*dec(k-20,6)*(k>=20)))
# ------------------------------------------------------------------ S22: the sky
H22=lambda f:3.2+.36*f                                               # they climb the whole height of the canyon
@shot("S22",585,614,shake=[(20,.008,16)])
def s22():
    """Up out of the canyon, face to face. Its other hand is already full of light."""
    k=film.k; base(); sp=lambda f:.05*math.sin(f*.5); PA0=act("A",{"arm.L":(-30,-30,0),"fore.L":(-60,0,0),"thigh.L":(24,-6,0),"shin.L":(34,0,0),"meta.L":(24,0,0),"thigh.R":(34,6,0),"shin.R":(28,0,0),"meta.R":(28,0,0),"spine":(-4,0,0),"chest":(-6,0,0),"neck1":(-10,0,0),"neck2":(0,0,0),"head":(6,0,0),"jaw":(30,0,0)},[(0,{"neck1":(-14,0,0),"head":(-10,0,0)}),(9,{"neck1":(6,0,0),"neck2":(6,0,0),"jaw":(12,0,0)},"io"),(20,{"neck1":(4,0,0),"jaw":(8,0,0)}),(29,{"neck1":(0,0,0),"jaw":(-10,0,0),"head":(4,0,0)})],lambda f:(-1.02+sp(f),2.2,H22(f)-1.6),[(0,(4,0,80)),(29,(8,0,80))],wing=lambda f:dict(ph=.62+f/13.,amp=1.05),jit=lambda f:{"head":(1.2*math.sin(f*2.5)*(f<18),0,1.*math.sin(f*2.1)*(f<18))})
    KB=[(-14,{"arm.R":(30,20,0),"fore.R":(-70,0,0),"spine":(10,0,0)}),(4,{"arm.R":(44,26,0),"fore.R":(-92,0,0),"spine":(6,0,14),"chest":(4,0,14)}),(18,{"arm.R":(58,30,0),"fore.R":(-104,0,0),"spine":(2,0,22),"chest":(2,0,20),"head":(6,0,-10)}),(29,{"arm.R":(64,30,0),"fore.R":(-110,0,0),"spine":(0,0,28),"chest":(0,0,24),"head":(8,0,-14)})]
    PB1=act("B",{**sh.Bpose["palm"],"arm.L":(-104,-8,-30),"hand.L":(20,0,0),"head":(6,0,14)},KB,lambda f:(.62-.13*ez(1,16,f,"io")+.20*ez(24,30,f,"in")+sp(f),2.05,H22(f)-.42-.06*ez(1,16,f,"io")+.02*math.sin(f*.4)),[(0,(8,0,-88)),(16,(17,0,-90)),(24,(15,0,-92)),(29,(0,0,-96))],curl=lambda f:{**fist(40),**{f"f{i}{q}.R":16+6*i+3*math.sin(f*1.7+i) for i in range(4) for q in "ab"}}); wr=lambda f:fkp("B",PB1(f),"fore.L",end=.82); TN=lambda f:.016*math.sin(f*2.9)*ss(2,10,f)*(1-ss(24,27,f)); PL=lambda f:ez(1,16,f,"io"); M_=lambda f:V(-.02-.15*PL(f)+TN(f)+.05*math.sin(f*.5),1.93,H22(f)+.74-.13*PL(f)+.7*TN(f)); PA0_=PA0; PA_=arm(lambda f:(lambda o:{**o,"curl":{f"fing{i}.R":-58+44*ss(24,27,f) for i in(1,2,3)}})(PA0_(f)),"A","R",lambda f:M_(f)+V(-.02,.05,.02),bone="hand.R",off=(0,.05,0),it=8); PB1=arm(PB1,"B","L",M_,lambda f:1-.9*ez(24,28,f,"in"),bone="fore.L",it=8)
    dragon(PA_,[(0,FA("roar")),(10,FA("snarl")),(20,FA("snarl")),(27,FA("shock",lid=.0))],1.3,1.,.5*(1-ss(8,14,k)),air_=True); calm(PB1,[(0,FB("recoil")),(8,FB("strain")),(20,FB("glare",glow=1.)),(29,FB("glare",glow=1.,lid=.4))],air_=True)
    q=tipof("B","hand.R"); ch=ss(3,24,k); z=ez(0,29,k); c=V(-.10,2.1,H22(k)+.55-.10*z); cam(c+V(.55-.35*z,-3.75+.45*z,-.62),c+V(.10,0,-.06),34+3.5*z,roll=-9+8*z,slow=.9); scene((.0,.98,.12),1.2,1.15,(-.2,.5,-.85)); g=ch*(.9+.15*math.sin(k*1.8)); power(q+V(.02,-.05,-.03),g,.10+.09*ch,4,7); pt(q+V(-.2,-.35,.2),VI,40*g); pt(q+V(-.5,.6,.2),VI,60*g); a=tipof("A","chest"); pt(a+V(-.6,-1.4,.6),BL,50)
    Q=np.random.default_rng(5); L=[]                                  # light drawn into the hand
    for i in range(50): o=Q.normal(size=3); o/=np.linalg.norm(o); t=1-((k*.075+rnd(i))%1.); p=q+o*(.12+.75*t); L.append(sh.shard(p,p+o*(.03+.08*t),.0045*(1-.5*t)*ch+.0004,i,flat=1.))
    fobj("DrawnV",merge(L),flat("CFA8FF",None,1.,0)); canyon.bounce(V(-3.4,6,H22(k)),BL,800,1.2,0); canyon.bounce(V(3.4,6,H22(k)),VI,500+500*g,1.2,0); fogs(12,2+H22(k)*.7,8,2.2,.6,5,.35); film.bd_mist((-.8,5.,9.6),6,1.1,"53688F",.55,3,.35); film.bd_mist((1.,6.,12.2),7,1.3,"6C82A8",.45,8,.35)
    out((23,-.25,1.,.8,),(420,420),wz=H22(k)-3,speed=1.8,splash=False)
# ------------------------------------------------------------------ S23: contact on 630
H3=14.4
@shot("S23",615,640,bw=17,bwd=3,shake=[(15,.065,8)])
def s23():
    """For a moment neither of them weighs anything. Then the palm lands."""
    k=film.k; base(); kk=min(k,18); bw=film.BWF[0]; ap=lambda f:-.5*9.8*((f-9)/30.)**2*.8; ht=lambda f:ss(14.6,17.5,f)
    KA=[(-14,{"spine":(-30,0,0),"chest":(-24,0,0),"head":(14,0,0),"neck1":(8,0,0)}),(12,{"spine":(-26,0,0),"chest":(-18,0,0),"head":(6,0,0),"neck1":(2,0,0),"arm.L":(-20,10,0)}),(14.8,{"spine":(-20,0,0),"chest":(-14,0,0)}),(17.5,{"spine":(20,0,0),"chest":(18,0,0),"head":(-10,0,0),"neck1":(-6,0,0),"arm.L":(-50,0,0),"arm.R":(-40,-10,0),"thigh.L":(-20,0,0),"thigh.R":(-24,0,0)},"out")]
    PA_=act("A",{b:v for b,v in sh.Apose["struck"].items() if not b.startswith(("wing","web"))},KA,lambda f:(-.98-.26*ht(f),2.2,H3-1.75+ap(f)+.10*ht(f)),[(0,(6,0,84)),(14.8,(4,0,84)),(18,(-12,0,84),"out")],wing=lambda f:dict(ph=.42+f/40.,amp=.7,flare=.6*ht(f))); tc=lambda f:fkp("A",PA_(f),"chest",off=(0,-.30,.05),end=.35)
    KB=[(-14,{"arm.L":(70,-14,30),"fore.L":(-84,0,0),"spine":(0,0,26),"chest":(0,0,24)}),(4,{"arm.L":(80,-14,36),"fore.L":(-92,0,0),"spine":(-2,0,32),"chest":(0,0,28),"head":(4,0,-20)}),(11,{"arm.L":(88,-14,40),"fore.L":(-100,0,0),"spine":(-4,0,38),"chest":(-2,0,32),"head":(4,0,-26)}),(14.6,{"spine":(8,0,-6),"chest":(6,0,-8)},"in"),(18,{"spine":(12,0,-14),"chest":(8,0,-14),"thigh.R":(14,0,0)},"out")]
    PB_=act("B",{**sh.Bpose["palm"],"hand.L":(-66,0,0)},KB,lambda f:(1.22-.24*ez(9,14.6,f,"in"),2.05,H3-.98+ap(f)),[(0,(-4,0,-90)),(11,(-10,0,-90)),(15,(14,0,-90),"in")]); PB_=arm(PB_,"B","L",lambda f:tc(max(f,14.6))+V(.05,-.10,0),lambda f:ss(12.6,14.6,f)); fA=min(kk,17.)
    dragon(PA_,[(0,FA("glare",lid=.3)),(9,FA("shock")),(15,FA("pain"),"out")],1.1,.7,air_=True,f=fA,kick=((15,(-6,0,1)),)); calm(PB_,[(0,FB("glare",glow=1.)),(12,FB("strain")),(18,FB("strain",lid=.62))],air_=True,f=fA,kick=((15,(-2,0,0)),)); q=tc(max(15,fA))+V(.10,-.12,0) if k>=15 else tipof("B","hand.L")
    if k in(13,14): stretch("B",["arm.L","fore.L"],{13:1.14,14:1.22}[k])
    z=ez(3,14,k,"in"); cz=H3+.62+ap(min(k,18)); cam((.30-.02*z,-4.1+.75*z,cz-.45),(.16-.06*z,2.1,cz-.10),32,roll=-6+8*z if not bw else (3,-2,2)[(k-17)//3%3],slow=.5 if not bw else 0,fine=1. if not bw else 0)
    if bw: bw_on("k"); solid("Fighter_B","FFFFFF"); world.lights((-.70,.45,-.55),None,None); burst(q+V(0,.35,0),.1,.8,32,flat("FFFFFF",None,1.,0),8+k//3,.030,(0,1,0)); speedlines(tuple(q),150,.44,flat("FFFFFF",None,1.,0),seed=8+k//3); return
    swipe("B",["hand.L"],2.4,.075,VI,W2,amt=ss(12.4,14,k)); scene((0,.985,.06),1.25,1.2,(-.2,.5,-.85)); e=dec(k-15,3); 
    if k<15: power(q+V(.02,-.06,0),1.,.17,4,7)
    hit(q,k-15,1.9,"v",34,gl=.2); split("8A35F0",y=5.,rays=("6A1CD8",),q=q,sd=5+k) if k>=15 else None; pt(q+V(.2,-.7,.2),VI,45+300*e); pt(V(-1.6,1.,H3+.9),BL,40); film.bd_mist((-.8,5.,11.4),6,1.1,"53688F",.55,3,.35); film.bd_mist((1.,7.,13.),7,1.3,"6C82A8",.5,8,.35); film.bd_mist((-.6,9,15.6),8,1.2,"53688F",.4,12,.3)
    hung((0,1.6,H3+.6),(1.7,1.2,1.9),90,9,.008,0,.10*max(0,k-14)); out((24,-.15,.7,.5,),None,speed=.35,splash=False,rib=False,push=(q,1.4,.9*e))
# ------------------------------------------------------------------ S24
@shot("S24",641,655,shake=[(0,.060,9)])
def s24():
    """It goes in through the chest and out through the back."""
    k=film.k; base(); gone(B); lo=lambda f:(-.05-1.1*ez(0,14,f,"out")*.8,2.2,H3-1.75-.10-.5*9.8*(f/30.)**2-.3*f/30.)
    K=[(-14,{"spine":(10,0,0),"chest":(16,0,0)}),(0,{"spine":(18,0,0),"chest":(22,0,0),"arm.L":(-90,-10,0),"arm.R":(-60,-14,0)}),(5,{"spine":(24,0,0),"chest":(22,0,0),"head":(-10,0,0),"arm.L":(-110,-10,0),"arm.R":(-80,-14,0),"thigh.L":(-30,0,0),"thigh.R":(-34,0,0)},"out"),(14,{"spine":(4,0,0),"chest":(2,0,0),"head":(-14,0,0),"neck1":(-14,0,0),"arm.L":(-120,-20,0),"arm.R":(-100,-10,0),"thigh.L":(-10,0,0),"thigh.R":(-14,0,0)})]
    dragon(act("A",{b:v for b,v in sh.Apose["struck"].items() if not b.startswith(("wing","web"))},K,lo,[(0,(-14,0,78)),(14,(-40,0,72))],wing=lambda f:dict(ph=.42,amp=.6,flare=.7*(1-ss(4,12,f)),glide=.3)),[(0,FA("pain")),(14,FA("pain",lid=.9))],1.2*(1-.5*ss(5,14,k)),.8*(1-.7*ss(4,14,k)),air_=True,kick=((.5,(-9,0,2)),)); c=(tipof("A","chest")*.6+tipof("A","spine")*.4)
    b=c+V(-.45,.1,.05); e=dec(k,6.); z=ez(0,14,k,"out"); cam((-1.35+.35*z,-3.3-.6*z,H3+.0-.2*z),(-.55-.35*z,2.2,H3+.70-.75*z),31,roll=-10+7*z,slow=.7); scene((-.08,.985,.06),1.25,1.2,(-.2,.5,-.85))
    L=[]; Q=np.random.default_rng(24)
    for i in range(60): o=Q.random(5); a=o[0]*6.283; d=V(-1.5,math.cos(a)*.45,math.sin(a)*.65); d/=np.linalg.norm(d); t=((k*.10+o[1])%1.); p=b+d*(.1+3.4*t); L.append(sh.shard(p-d*.4*(1-t),p+d*(.5+.9*o[2]),(.05+.03*o[3])*(1-t)*e**.5+.001,i,flat=.8))
    fobj("Exit",merge(L),M["fx_violet"]); film.bd_trail([b+V(-3.6*t,.1,.12*math.sin(t*5)) for t in np.linspace(0,1,14)],.22*e,VI,W2); glow(b+V(-.3,.5,0),1.9,VI,.85*e); hit(b,k,1.5,"w",20); beads(b,60,7,k,10.,(.008,.024),"D9B8FF",18,2.,bias=(-1.6,0,.1))
    for i,(r,a) in enumerate(((.5,1.),(.95,.9),(1.45,.7))): u=1+.10*k; ribbon([b+V(-.3-.55*i-.09*k,math.cos(q)*r*.35*u,math.sin(q)*r*u) for q in np.linspace(0,6.283,60)],(.05-.010*i)*e,flat("C79BFF",None,1.,0),.5)
    pt(b+V(-.5,-.9,.3),VI,260*e+8); pt(c+V(1.1,-1.3,.4),BL,40); film.bd_mist((-.8,5.,11.4),6,1.1,"53688F",.55,3,.35); film.bd_mist((1.,7.,13.),7,1.3,"6C82A8",.5,8,.35); out((25,-.15-.9*e,1.,.6),None,speed=1.,splash=False,rib=False,push=(b,1.6,.9*e))
# ------------------------------------------------------------------ S25: the fall. Ground on 676, dust shuts the picture by 689
DUST="34435F"
LIMP={"spine":(-8,0,0),"chest":(-10,0,0),"neck1":(-24,0,0),"neck2":(-26,0,0),"head":(-24,0,0),"jaw":(12,0,0),"arm.L":(-104,-34,0),"arm.R":(-112,38,0),"fore.L":(-18,0,0),"fore.R":(-12,0,0),"thigh.L":(-52,-8,0),"shin.L":(26,0,0),"thigh.R":(-36,8,0),"shin.R":(34,0,0),"meta.L":(16,0,0),"meta.R":(20,0,0),"tail1":(30,0,0),"tail2":(22,0,0),"tail3":(18,0,0)}
DW=lambda f:{**{f"wing1.{n}":(0,s*(-58+5*math.sin(f*.9+s)),s*(20+6*math.sin(f*.7))) for s,n in((1,"L"),(-1,"R"))},**{f"wing2.{n}":(0,s*(-14+6*math.sin(f*1.1+1)),0) for s,n in((1,"L"),(-1,"R"))}}
@shot("S25",656,667,wet=.05)
def s25():
    """It hangs for a breath. Then there is nothing under it."""
    k=film.k; base(); d=lambda f:-max(0,f-3.5)**1.75*.105-.02*f; lo=lambda f:(-.25,3.6-.02*f,H3-4.1+d(f)); dragon(act("A",LIMP,[(0,{"arm.L":(20,10,0),"arm.R":(26,-10,0),"thigh.L":(20,0,0)}),(5,{}),(11,{"spine":(-6,0,0)})],lo,[(0,(-78,8,30)),(11,(-96,14,40))],jit=DW),[(0,FA("tired",lid=.45)),(5,FA("tired",lid=.7)),(11,FA("shut"))],.45,.18,smoke=.8,air_=True,stiff=.8)
    calm(act("B","stand",[(0,{"arm.L":(-60,-20,0),"hand.L":(-20,0,0),"head":(30,0,0)}),(11,{"arm.L":(-20,-14,0),"head":(34,0,0)})],((0,(.98,3.35,H3-3.2)),(11,(.96,3.3,H3-3.3))),((0,(14,0,-60)),),curl=curlB(24,30)),[(0,FB("glare",glow=.5)),(11,FB("respect",lid=.45))]); a=V(*lo(k))
    cam((.42,.9,H3+1.25),(.0,3.5,H3-4.4+.55*d(k)),24.5,roll=-8+9*ez(0,11,k),slow=.8); scene((0,.985,.17),1.1,1.1,(-.3,.35,-.88),(.8,.3,.4),(-.8,.3,.4),.4)
    b=tipof("A","chest"); L=[]; Q=np.random.default_rng(25)            # drops that fall as fast as it does seem to stand still
    for i in range(110): o=Q.random(6); p=V(-1.9+3.8*o[0],1.6+4.*o[1],H3-9+10*o[2]+.75*d(k)); l=.05+.10*o[3]; L.append(sh.shard(p-V(0,0,l),p+V(0,0,l*1.6),.007+.006*o[4],i,flat=1.))
    fobj("FallRain",merge(L),flat("BFD6F5",None,1.,0)); film.bd_trail([b+V(0,.05,.4+max(0,k-3)*.42*t) for t in np.linspace(1,.05,14)],.05,VI,W2) if k>4 else None; pt(b+V(.5,-.8,1.6),VI,60); pt(b+V(-1.6,-.4,1.),BL,70); canyon.bounce(V(-3.4,5,4),BL,900,1.2,0.); canyon.bounce(V(3.4,5,4),VI,700,1.2,0.); film.bd_mist((-.5,5.5,1.2),5,2.,"3E5C86",.5,3,.35); out(None,(700,700),wy=5,wz=1.,splash=False)
@shot("S25b",668,689,shake=[(8,.075,13)])
def s25b():
    """The river takes the hit."""
    k=film.k; base(); gone(B); f_=k if k<9 else max(9,k-2.) if k<11.5 else k-2.; X=V(-.30,2.7,0); com=WZ+.78; zz=lambda f:com+max(0,8.4-f)*1.28 if f<8.4 else com-.26*math.sin(cl((f-8.4)/3.)*math.pi)+.42*math.sin(cl((f-11)/7.)*math.pi)
    K=[(-14,{}),(8.,{}),(10,{"spine":(-34,0,0),"chest":(-24,0,0),"neck1":(20,0,0),"neck2":(20,0,0),"head":(24,0,0),"arm.L":(30,-40,0),"arm.R":(36,40,0),"thigh.L":(20,0,0),"thigh.R":(24,0,0)},"out"),(15,{"spine":(4,0,0),"arm.L":(-30,-20,0),"arm.R":(-26,20,0),"thigh.L":(-30,0,0)}),(20,{"spine":(-16,0,0),"arm.L":(40,-46,0),"arm.R":(44,50,0),"thigh.L":(16,0,0),"head":(16,0,0)})]
    lo=lambda f:(X[0],X[1],zz(f)-1.75*SA); dragon(act("A",LIMP,K,lo,[(0,(-84,10,58)),(9,(-80,4,60)),(20,(-84,-4,62))],jit=lambda f:{q:tuple(np.array(v)*(1-ss(8,12,f))+np.array((0,(1 if q.endswith("L") else -1)*(22 if "wing1" in q else 8),0))*ss(8,12,f)) for q,v in DW(f).items()}),[(0,FA("shut")),(8,FA("shut")),(10,FA("pain"),"out"),(19,FA("shut"))],.45,.15,air_=True,f=f_,kick=((9,(0,0,-9)),)); j=k-8
    z=ez(0,8,k,"in"); cam((.35,-4.6-.35*z,-4.35),(-.10,2.6,-1.2-2.0*z+.35*ez(9,16,k)),26.5,roll=-7+8*z,slow=.8); scene((0,.985,.19),1.1,1.1); e=dec(j,4); b=tipof("A","chest"); pt(b+V(-1.,-1.2,.8),BL,50); pt(b+V(1.4,-1.,1.2),VI,30); canyon.bounce(V(-3,4,-2.5),BL,700+1300*e,1.2,.05); canyon.bounce(V(3,4,-2.5),VI,600+900*e,1.2,.05); real.flash(.5*e)
    if k<9: film.bd_trail([b+V(0,.1,.5+6.*t) for t in np.linspace(1,.03,14)],.07,VI,W2)
    q=(X[0],X[1]); hit(V(X[0],X[1]-.5,WZ+.5),j,2.6,"w",26); splash(q,j,2.6,4.2,230,4,"C9E2F8",24); splash((X[0]+.3,X[1]-.6),j-2,1.7,2.4,110,8,"A9CBEA",22); chunks((X[0],X[1],WZ+.1),54,17,j,8.5,(.05,.42),1.2,1.,r0=.9); chunks((X[0],X[1]-.6,WZ),20,37,j,6.,(.10,.5),.9,1.,bias=(0,-1.,.1),r0=.6)
    # the wall of dust and spray rolls over the lens
    for i,(x,y,z_,w,h,t0) in enumerate(((-.4,2.2,-3.7,5.,2.6,0),(.8,1.2,-3.9,4.2,2.2,2),(-1.2,.2,-3.9,4.2,2.4,4),(.6,-.9,-3.9,3.8,2.4,6),(-.4,-1.9,-4.0,3.2,2.6,8),(.3,-2.8,-4.1,2.6,2.6,9.5))):
        if j>=t0: a=1-math.exp(-(j-t0+1)*.22); film.bd_mist((x,y-.03*j,z_+.055*(j-t0)),w*(.3+1.*a),h*(.3+1.15*a),("3E5478","2F4467","4A628A")[i%3],min(.55,.25+.05*(j-t0)),i+2+j*.02,.5)
    wipe((k-13.4)/8.); fogs(14,.5,8,2.4,.5,5,.4); out((26,-.06,1.2,.6),(520,520),push=((X[0],X[1],WZ+1.),3.,.9*e))
