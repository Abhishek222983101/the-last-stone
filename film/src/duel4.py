"""The clash, what it leaves, and the last stone: S38-S41b (frames 1086-1259)."""
from duel import *
from duel1 import cairn,stackcam,stackworld,sitter,SQ
from duel2 import LIMP,DW,DUST,WL,fist
nw=lambda d:{b:v for b,v in d.items() if not b.startswith(("wing","web"))}
C_=V(0,-.1,2.2); HA=lambda f:C_+V(-.03,0,.02); HB=lambda f:C_+V(.10,0,-.02)
A1=nw({**sh.Apose["strike"],"neck1":(-34,0,-10),"neck2":(-16,0,-10),"head":(22,0,-10),"jaw":(38,0,0)})
A0=nw({**A1,"pelvis":(4,0,-10),"spine":(6,0,-24),"chest":(0,0,-28),"neck1":(2,0,16),"neck2":(4,0,16),"head":(-4,0,18),"jaw":(12,0,0),"arm.R":(48,58,-20),"fore.R":(-98,0,0),"hand.R":(24,0,0),"arm.L":(-54,-24,0),"fore.L":(-20,0,0),"thigh.L":(8,0,0),"shin.L":(36,0,0),"thigh.R":(-30,0,0),"shin.R":(20,0,0)})
AW={**A1,"jaw":(46,0,0),"spine":(14,0,14),"chest":(10,0,14),"thigh.L":(20,0,0),"thigh.R":(30,0,0)}
AK=nw({**LIMP,"spine":(28,0,0),"chest":(20,0,0),"neck1":(20,0,0),"neck2":(20,0,0),"head":(20,0,0),"jaw":(36,0,0),"arm.L":(-100,-20,0),"arm.R":(-120,10,0),"thigh.L":(-80,-6,0),"thigh.R":(-66,6,0)})
B1={**sh.Bpose["palm"],"hand.L":(-70,0,0)}
B0={**B1,"spine":(-4,0,24),"chest":(-4,0,28),"neck":(0,0,-16),"head":(6,0,-18),"arm.L":(56,-30,10),"fore.L":(-108,0,0),"hand.L":(-20,0,0),"arm.R":(-62,18,0),"fore.R":(-14,0,0),"thigh.L":(10,0,0),"shin.L":(30,0,0),"thigh.R":(-30,0,0),"shin.R":(62,0,0)}
BW_={**B1,"fore.L":(-24,0,4),"thigh.L":(-50,0,0),"thigh.R":(8,0,0),"shin.R":(44,0,0),"head":(8,0,14),"spine":(-4,0,-10),"chest":(-4,0,-12)}
BK={**B1,"spine":(26,0,0),"chest":(18,0,0),"head":(-16,0,0),"arm.L":(-86,-24,0),"fore.L":(-10,0,0),"arm.R":(-74,34,0),"fore.R":(-10,0,0),"thigh.L":(-70,0,0),"shin.L":(30,0,0),"thigh.R":(-52,0,0),"shin.R":(40,0,0),"neck":(0,0,0)}
def clashers():
    s=lambda f:cl((f+3.5)/12.5)**1.9; W=lambda f:dict(ph=.02+f/20.,amp=1.1,tuck=.55*ss(-2,3,f)*(1-ss(5,8.5,f)),flare=.85*ss(6,9.5,f)); shk=lambda f:(-1)**int(f)*.014*(f>=9)
    P=act("A",{},[(-14,A0),(3,A0),(9,A1,"in"),(13,AW,"out")],lambda f:V(-.95*(1-s(f)),1.6*(1-s(f)),-.7*(1-s(f))+.30*math.sin(math.pi*s(f)))+V(shk(f),0,-shk(f)),((0,(12,0,78)),(9,(6,0,78)),(13,(12,0,78))),wing=W); t0=fkp("A",P(9.),"fing2.R"); PA_=lambda f:(lambda o:{**o,"loc":V(*o["loc"])+HA(f)-t0})(P(f)); PA_=arm(PA_,"A","R",HA,lambda f:ss(7,9,f),bone="fing2.R",it=5)
    P2=act("B",{},[(-14,B0),(3,B0),(9,B1,"in"),(13,BW_,"out")],lambda f:V(1.15*(1-s(f)),1.5*(1-s(f)),.75*(1-s(f)))-V(shk(f),0,0),((0,(18,0,-82)),(9,(6,0,-82)),(13,(-4,0,-82)))); t1=fkp("B",P2(9.),"hand.L"); PB_=lambda f:(lambda o:{**o,"loc":V(*o["loc"])+HB(f)-t1})(P2(f)); PB_=arm(PB_,"B","L",HB,lambda f:ss(7,9,f),it=5); return PA_,PB_
FA_=[(0,FA("snarl")),(5,FA("roar")),(9,FA("roar"))]; FB_=[(0,FB("glare",glow=1.)),(6,FB("strain",glow=1.)),(9,FB("strain",glow=1.))]
# ------------------------------------------------------------------ S38: contact on 1095, silence from 1099
@shot("S38",1086,1109,bw=13,bwd=3)
def s38():
    """Everything meets in one point."""
    k=film.k; base(); PA_,PB_=clashers(); kk=min(k,12); bw=film.BWF[0]; dragon(PA_,FA_,1.5,1.,.5*ss(3,8,k),air_=True,f=kk,kick=((9,(5,0,1)),)); calm(PB_,FB_,air_=True,f=kk,kick=((9,(-5,0,1)),))
    if bw:
        q=(k-13)//3; cam((-.24+(.05,-.04,.03,0)[q%4],-6.15+.05*q,1.45),(-.26,0,2.16),28,roll=(3,-2.5,2,-1.5)[q%4],slow=0,fine=0); bw_on("w"); solid("Fighter_B","FFFFFF"); world.lights((.0,.75,-.7),None,None); X=float(C_[0]); sd=8+k//3; speedlines(tuple(C_),170,.42,flat("000000",None,0.,0),seed=sd,side=-1); speedlines(tuple(C_),170,.42,flat("FFFFFF",None,1.,0),seed=sd,side=1); o=obj("BlackHalf",[(X,6,-30),(60,6,-30),(60,6,40),(X,6,40)],[(0,1,2,3)],FX,flat("000000",None,0.,0),False); o.visible_shadow=False
        Q=np.random.default_rng(sd)
        for i in range(7):                                             # the air itself cracks from the point of contact
            a=6.283*(i+.4*Q.random())/7; p=[C_+V(0,-.35,0)]; 
            for t in range(9): a2=a+(Q.random()-.5)*1.5; p.append(p[-1]+V(math.cos(a2),0,math.sin(a2))*(.12+.10*Q.random()))
            side=math.cos(a)>0; ribbon(p[::-1],.030,flat("FFFFFF" if side else "000000",None,1. if side else 0.,0),.95)
        burst(C_+V(0,-.30,0),.03,.34,18,flat("FFFFFF",None,1.,0),sd,.030,(0,1,0)); return
    if k<9: stretch("A",["arm.R","fore.R"],{6:1.08,7:1.20,8:1.24}.get(k,1.)); stretch("B",["arm.L","fore.L"],{6:1.08,7:1.18,8:1.22}.get(k,1.))
    a,b=tipof("A","chest"),tipof("B","chest"); g=ss(0,8,k); j=k-9; e=dec(j,4)*(j>=0)
    if k<9: z=(k/9.)**1.9; cam(V(-.6,-8.0,.55)*(1-z)+V(-.24,-6.05,1.45)*z,V(-.16,0,2.05)*(1-z)+V(-.26,0,2.16)*z,28,roll=-7*(1-z),slow=.5)
    else: i=min(j,3); sx,sz,ro=((.13,-.09,2.4),(-.12,.10,-2.2),(.09,.07,1.6),(-.05,-.04,-1.))[i]; cam((-.24+sx,-5.95-.10*i,1.45+sz),(-.26+sx*.55,0,2.16+sz*.55),28,roll=ro,slow=0,fine=0)
    scene((0,.985,.13),1.25,1.05,(.1,.7,-.7),(-.9,.45,.02),(.9,.45,.02),.6); blaze(a+V(-.45,.55,-.1),(-1,.10,-.22),(2.6-1.0*e)*(.6+.4*g),.62,40,1.,.17,7,spread=.22,sq=(.7,1)); blaze(b+V(.30,.50,.05),(1,.10,.26),(2.2-.8*e)*(.6+.4*g),.42,36,1.,.11,9,mat=vflame(),spread=.2,sq=(.7,1),name="VBlaze"); glow(a+V(-.9,1.4,0),2.3,BL,.7); glow(b+V(.8,1.3,.1),2.0,VI,.75); swipe("A",["fing1.R","fing2.R","fing3.R"],2.6,.045,amt=ss(4,8,k)*(k<11)); swipe("B",["hand.L"],2.6,.060,VI,W2,amt=ss(4,8,k)*(k<11)); power(tipof("B","hand.L")+V(-.03,-.05,0),1.,.12,4,5)
    pt(V(-1.05,-.75,2.3),BL,95+260*e); pt(V(1.05,-.75,2.3),VI,95+260*e); canyon.bounce(V(-3.4,4.2,1.7),BL,1900+2600*e); canyon.bounce(V(3.4,4.2,1.7),VI,1900+2600*e); real.flash(.25+.6*e)
    if j>=0:
        K_=C_+V(0,.15,0); burst(K_,.2,1.9+.35*j,30,film.M_FL,9+j,.050*max(.2,1-j/7.),(0,1,0)); burst(K_,.2,1.9+.35*j,30,M["fx_violet"],20+j,.050*max(.2,1-j/7.),(0,1,0)); burst(K_+V(0,-.3,0),.05,.85,24,flat("FFFFFF",None,1.,0),30+j,.05,(0,1,0)); glow(K_+V(0,-.5,0),.62,"FFFFFF",1.,1.3); film.bd_ring(C_+V(-.02,1.2,0),1.2+.75*j,.06,"BFD0FF",.35,4); chunks(C_+V(0,.8,-.2),50,38,j,9.,(.02,.22),.2,1.,r0=.6); split("1A5CFF","8A35F0",float(C_[0]),2.4,rays=("0F3FE0","6A1CD8"),q=C_,sd=9+j)
    grit(C_+V(0,.8,-.4),(2.3,.8,2.3),40,5,.05,(.02,.14)); out((38,-.30,1.,1.),(700,700),push=(C_,2.4,.95*g),speed=1.3)
# ------------------------------------------------------------------ S39a, S39: the boom on 1110
def thrown(t0=0.,still=False):
    """both on real throwing curves away from the point of contact; t0 = frames already flown"""
    t=lambda f:max(0.,f+t0+1.)/30.; ex=lambda f,q:1-math.exp(-q*t(f))
    a=lambda f:V(-1.0-1.75*ex(f,2.6),.0+4.6*ex(f,.95),2.15+2.6*t(f)-3.7*t(f)**2); b=lambda f:V(.95+1.75*ex(f,2.6),.0+5.6*ex(f,.95),2.45+3.3*t(f)-3.6*t(f)**2)
    KA=[(-14,AK),(0-t0,AK),(12-t0,{**AK,"spine":(10,0,0),"chest":(6,0,0)}),(26-t0,nw(LIMP))]; PA_=act("A",{},KA,lambda f:a(f)-V(0,0,1.75*SA),lambda f:(-14-150*ex(f,.9)+10*0,-26*ex(f,1.6),78-30*ex(f,1.2)),jit=lambda f:{q:tuple(np.array(v)*ss(6,16,f+t0)) for q,v in DW(f).items()},wing=None)
    PB_=act("B",{},[(-14,BK),(0-t0,BK),(16-t0,{**BK,"spine":(8,0,0),"arm.L":(-60,-60,0),"arm.R":(-50,66,0)}),(34-t0,{**BK,"spine":(-4,0,0),"arm.L":(-30,-70,0),"arm.R":(-30,70,0),"head":(10,0,0),"thigh.L":(-40,0,0),"thigh.R":(-20,0,0)})],lambda f:b(f)-V(0,0,1.12),lambda f:(-10-60*ex(f,1.4)+44*ss(18,36,f+t0),30*ex(f,1.6)*(1-ss(18,34,f+t0)),-82+26*ex(f,1.2))); return PA_,PB_,a,b
@shot("S39a",1110,1115,shake=[(0,.110,8)])
def s39a():
    """Then the sound arrives."""
    k=film.k; base(); PA_,PB_,a,b=thrown(); dragon(PA_,FA("pain",lid=.9),1.4,.6,air_=True,kick=((.5,(-8,1,2)),)); calm(PB_,FB("recoil",lid=.6),air_=True,kick=((.5,(8,1,2)),)); z=EZ["out"](k/6.); cam((-.22+.2*z,-6.0-2.0*z,1.45-.3*z),(-.22+.2*z,.5,2.16+.4*z),28-1*z,roll=5*(1-z),slow=0); scene((0,.985,.16),1.6,1.3,(.0,.8,-.6),(.9,.4,0),(-.9,.4,0),1.4); e=math.exp(-k/3.)
    K_=C_+V(0,.4,0); glow(K_+V(0,-.2,0),4.4*(1+.1*k),"EAF2FF",1.*e,1.4); glow(K_+V(0,-.3,0),2.2,"FFFFFF",1.3*e,1.3); burst(K_,.6+.5*k,3.4+1.1*k,40,film.M_FL,9+k,.085*(.3+.7*e),(0,1,0)); burst(K_,.6+.5*k,3.4+1.1*k,40,M["fx_violet"],20+k,.085*(.3+.7*e),(0,1,0)); film.bd_ring(C_+V(0,1.4,0),1.8+1.5*k,.10,"DCE8FF",.95,4); film.bd_ring(C_+V(0,2.6,0),.9+1.1*k,.07,"B9C8FF",.8,7); chunks(C_+V(0,.8,-.2),80,38,k+1,13.,(.03,.34),.2,1.,r0=1.); veil("FAFCFF",(.90,.62,.34,.16,.07,.02)[k])
    pt(V(-1.6,-1.2,2.4),BL,700*e); pt(V(1.6,-1.2,2.4),VI,700*e); canyon.bounce(V(-3.6,4.2,1.7),BL,6500*e+900,1.4); canyon.bounce(V(3.6,4.2,1.7),VI,6500*e+900,1.4); canyon.bounce(V(0,9,3),"DCE8FF",5000*e,2.); real.flash(1.2*e); out((39,-.2,1.3,1.2),(900,900),push=(C_,4.,1.),speed=2.)
@shot("S39",1116,1159,shake=[(0,.014,3),(3,.030,7),(5,.026,12)])
def s39():
    """The shock throws them into opposite walls. The rock takes them and holds them. Above, the storm splits open."""
    k=film.k; base(); PA0_,PB0_,a,b=thrown(6.); TA,TB=3.,5.; WA=V(-2.35,3.0,2.62); WB=V(2.65,3.0,3.05); SA_,SB_=22.,25.5; dA=lambda f:-1.0*cl((f-SA_)/21.)**1.7; dB=lambda f:-1.0*cl((f-SB_)/17.5)**1.8; A0,B0=a(0.),b(0.); en=lambda f,t,q=3.:math.exp(-(f-t)/q) if f>=t else 0.
    pA=lambda f:A0+(WA-A0)*min(1.,f/TA)+V(.16*en(f,TA,2.),0,-.24*ez(TA+4,SA_+3,f,"io")+dA(f)); pB=lambda f:B0+(WB-B0)*min(1.,f/TB)+V(-.14*en(f,TB,2.),0,-.20*ez(TB+4,SB_+3,f,"io")+dB(f))
    IA=nw({**LIMP,"spine":(-20,0,0),"chest":(-16,0,0),"neck1":(-20,0,0),"neck2":(-16,0,0),"head":(-20,0,0),"jaw":(48,0,0),"arm.L":(-34,-80,0),"arm.R":(-34,80,0),"fore.L":(-20,0,0),"fore.R":(-20,0,0),"thigh.L":(-30,-16,0),"thigh.R":(-8,14,0),"shin.L":(34,0,0),"shin.R":(40,0,0)}); GA=nw({**LIMP,"spine":(14,0,-6),"chest":(12,0,-4),"neck1":(26,0,-6),"neck2":(20,0,-6),"head":(22,0,-8),"jaw":(4,0,0),"arm.L":(-10,-34,0),"arm.R":(-26,46,0),"fore.L":(-18,0,0),"fore.R":(-34,0,0),"thigh.L":(-40,-10,0),"thigh.R":(-6,10,0),"shin.L":(50,0,0),"shin.R":(26,0,0)})
    IB={**BK,"spine":(-18,0,0),"chest":(-14,0,0),"neck":(-12,0,0),"head":(-16,0,0),"arm.L":(-30,-78,0),"fore.L":(-16,0,0),"arm.R":(-30,78,0),"fore.R":(-16,0,0),"thigh.L":(-34,-8,0),"shin.L":(46,0,0),"thigh.R":(-4,8,0),"shin.R":(30,0,0)}; GB={**BK,"spine":(18,0,8),"chest":(14,0,6),"neck":(16,0,6),"head":(18,0,8),"arm.L":(-8,-24,0),"fore.L":(-22,0,0),"arm.R":(-18,40,0),"fore.R":(-40,0,0),"thigh.L":(-44,-6,0),"shin.L":(62,0,0),"thigh.R":(4,8,0),"shin.R":(22,0,0)}
    rot=lambda r0,r1,r2,t:lambda f:tuple(mix(mix(r0,r1,cl(f/t)),r2,ez(t+4,t+20,f,"io")))
    PA_=act("A",{},[(-14,AK),(0,AK),(TA-.5,AK),(TA+1,IA,"out"),(TA+5,IA),(TA+15,GA,"io"),(43,{**GA,"head":(27,0,-8)})],lambda f:pA(f)-V(0,0,1.75*SA),rot((-42,-8,71),(-8,-4,82),(6,-12,72),TA),wing=lambda f:dict(ph=.4,amp=.15,flare=.75*en(f,TA,6.),tuck=.15+.35*ez(TA+4,TA+18,f),glide=.6)); PB_=act("B",{},[(-14,BK),(0,BK),(TB-.5,BK),(TB+1,IB,"out"),(TB+5,IB),(TB+15,GB,"io"),(43,{**GB,"head":(23,0,8)})],lambda f:pB(f)-V(0,0,1.12),rot((-22,9,-75),(-8,4,-84),(6,12,-70),TB))
    fA=1. if k<TA else 0.; fB=(1.,1.,1.,.6,.3)[k] if k<TB else 0.; hA,hB=fkp("A",PA_(SA_),"hand.R"),fkp("B",PB_(SB_),"hand.L")
    PA_=arm(PA_,"A","R",lambda f:hA+V(-.10,0,.12+.42*dA(f)),lambda f:ss(SA_-1,SA_+6,f),it=7); PB_=arm(PB_,"B","L",lambda f:hB+V(.10,0,.12+.45*dB(f)),lambda f:ss(SB_-1,SB_+6,f),it=7); dragon(PA_,[(0,FA("pain",lid=.9)),(TA+6,FA("pain",lid=.8)),(TA+16,FA("tired",lid=.3))],.5+.9*fA,.5*fA,smoke=.9,air_=True,kick=((TA,(-6,0,2)),)); calm(PB_,[(0,FB("recoil",lid=.6)),(TB+6,FB("recoil",lid=.5)),(TB+16,FB("respect",lid=.35))],air_=True,kick=((TB,(6,0,2)),))
    z=ez(0,43,k,"out"); pu=ez(1,7,k,"out"); cam((.02+.1*z,-7.9-.2*z,1.10-.6*z),(0,3.0,2.56+.95*z),27+3.6*pu-1.2*z,roll=2-2*z,slow=.7); op=ez(0,40,k,"out"); scene((.04,.95,.27+.06*op),1.15+.45*op,1.05+.42*op,(.0,.75,-.66),(.9,.4,-.1),(-.9,.4,-.1),1.+.8*op); e=math.exp(-k/7.)
    # the two buttresses that stop them, the breaks in the rock, what comes off it
    for sd,(W_,t,c,co,sg) in enumerate(((WA,TA,BL,"6FD6FF",-1),(WB,TB,VI,"D8B6FF",1))):
        O=[]
        for i,(x,y,zz,sx,sy,sz,rz) in enumerate(((4.45,4.3,-.6,1.75,1.7,5.4,.3),(4.05,3.7,-3.2,1.25,1.3,2.5,1.1),(4.7,4.9,4.1,1.6,1.5,2.3,.7),(4.05,4.1,1.6,1.25,1.25,2.0,2.0))): o=real.chunk(FX,f"Butt{sd}",i*3+sd+2,1.); o.location=(sg*x,y,zz+.3*sd); o.scale=(sx,sy,sz); o.rotation_euler=(.05*sg,.06*sg,rz+sd); O.append(o)
        bpy.context.view_layer.update(); j=k-t
        if j<0: continue
        eye=V(*cam_.location); Q=np.random.default_rng(39+sd); r_=EZ["out"](min(1,(j+1)/6.))
        def on(x,zz):
            p=V(x,W_[1]+.2,zz); d=p-eye; d/=np.linalg.norm(d); best=None
            for o in O:
                mi=o.matrix_world.inverted(); ok,l,_,_=o.ray_cast(mi@Vector(tuple(eye)),(mi.to_3x3()@Vector(tuple(d))).normalized())
                if ok: l=V(*(o.matrix_world@l)); best=l if best is None or np.linalg.norm(l-eye)<np.linalg.norm(best-eye) else best
            return None if best is None else best-d*.035
        L=[]; DK=[]; LT=[]
        for i in range(9): an=6.283*(i+.7*Q.random())/9; L+=fracs(Q,W_[0]+sg*.35+.3*math.cos(an),W_[2]+.35*math.sin(an),an,1.1+1.1*Q.random(),.052*(.6+.8*Q.random()))
        gl_=.25+.75*dec(j,9.)
        for P_,w,dep in L:
            m_=max(2,int(math.ceil(len(P_)*min(1,r_*(1.2-.15*dep))))); run=[]
            for q in P_[:m_][::-1]+[None]:
                h=on(q[0],q[1]) if q is not None else None
                if h is None:
                    if len(run)>1: DK.append((run,w*1.7)); LT.append(([x-V(0,.012,0) for x in run],w*.62*gl_))
                    run=[]
                else: run.append(h)
        ribbons(DK,flat("04060C",None,0.,0),.35); ribbons(LT,flat(co,None,1.,0),.35)
        c_=W_+V(sg*.55,.45,0); chunks(c_,46,61+sd,j,9.,(.04,.24),.6,1.,r0=1.0,bias=(-.8*sg,.25,.3)); chunks(c_+V(sg*.2,-.1,1.5),7,71+sd,j-1,2.4,(.14,.36),.4,1.,r0=.5,bias=(-.4*sg,0,.2)); chunks(c_+V(0,-.2,-1.5),14,81+sd,j-6,1.6,(.05,.26),-.1,.8,r0=.7)
        for i,(dx,dz,w,h_,al) in enumerate(((.5,1.7,2.8,1.7,.8),(.6,-1.9,3.0,1.9,.8),(1.0,.1,2.6,3.2,.7),(.2,-3.1,2.4,1.8,.6))): puff(W_+V(sg*dx,.75,dz),j-i*.5,w,h_,("8FA9CF","2B2A50")[sd],al,11+i+sd*5,.012*(1 if dz>0 else -1),46,.28)
        glow(W_+V(sg*.4,.35,0),2.6,c,.9*dec(j,3.),1.4); pt(W_+V(-1.0*sg,-1.7,.5),c,260*dec(j,4.)+85); pt(W_+V(-.6*sg,-1.9,1.2),"CFE2FF",(95,60)[sd]); pt(W_+V(.2*sg,1.0,.9),c,70)
    q=C_+V(0,2.,.3); glow(q,3.6,"DCE8FF",.75*e,1.4); film.bd_ring(C_+V(0,3.,0),9.+1.2*k,.05*max(.2,1-k/20.),"BFD0F5",.7*max(0,1-k/18.),4); H=V(0,40,22); [film.bd_ring(H+V(0,2.*i,0),(5+17*op)*(1+.25*i),.075,("C9DAF2","8FA8D0")[i],.55*ss(0,8,k)*(1-.3*op),4+i) for i in(0,1)]
    for P_,t,m,w,c,fo in((pA,TA,film.M_FL,.12,BL,fA),(pB,TB,vflame(),.085,VI,fB)):
        v=P_(0)-P_(-1); s=np.linalg.norm(v); p=P_(k); pt(p+V(0,-1.4,.6),c,90*fo)
        if fo>.06: film.bd_trail([P_(min(k,t))-v/s*.55+V(0,.45,0)-v*n_*.55 for n_ in np.linspace(8*min(1,fo*1.2),0,14)],.15*fo+.01,c,"E6FAFF" if c==BL else W2); blaze(p-v/s*.85+V(0,.55,.05),-v/s,2.5*fo,.34,15,fo,w*1.35,7,mat=m,spread=.10,name="Tail"+c)
    t=(k+7)/30.; s_=V(.10+.12*t,1.2+.5*t,2.3+5.4*t-2.35*t*t); last(s_,(3*t,5*t,2*t),1.9); glow(s_+V(0,.1,0),.55,VI,.8); burst(s_+V(0,-.05,0),.05,.34+.12*math.sin(film.F*.9),8,flat("EBDDFF",None,1.,0),3,.012,(0,1,0))
    chunks(C_+V(0,1.2,-.2),70,38,k+7,11.,(.05,.42),.4,1.,r0=1.,near=0.); canyon.bounce(V(-3.6,6,1),BL,900+3000*e); canyon.bounce(V(3.6,6,1),VI,900+3000*e); canyon.bounce(V(0,10,-1),"9CC4E8",600*op,1.5,.3); real.flash(.5*e); fogs(13,-2.5,10,2.4,.55,5,.3)
    for P_,s0,sg,sd in((pA,SA_,-1,0),(pB,SB_,1,40)):                    # what the slide tears loose: pebbles and a line of dust under each body
        for i,t0 in enumerate((0,4,8,12,16)): c1=P_(s0+t0)+V(sg*.42,-.15,-.35+.3*(i%3)); chunks(c1,7+2*i,90+sd+i,k-s0-t0,1.5,(.025,.11),.1,.8,r0=.6,bias=(-.5*sg,-.3,0)); puff(c1+V(0,.4,0),k-s0-t0,1.1,1.0,("7E97BC","3A3866")[sg>0],.42,21+sd+i,.004,20,.3); out((39,-.12,1.3*(1-.85*ss(4,34,k)),.6),(600,600),push=(C_,5.,.95*e))
def s39():
    """Both are thrown. Above them the storm splits open."""
    k=film.k; base(); PA_,PB_,a,b=thrown(6.); fo=1-ss(4,30,k); dragon(PA_,[(0,FA("pain",lid=.9)),(24,FA("shut"))],.4+1.0*fo,.5*fo,smoke=.6,air_=True); calm(PB_,[(0,FB("recoil",lid=.6)),(26,FB("respect",lid=.5))],air_=True); z=ez(0,43,k,"out"); cam((.02+.1*z,-7.9-1.5*z,1.10-.9*z),(0,3.0,2.56+1.75*z),27-1.5*z,roll=2-2*z,slow=.7); op=ez(0,40,k,"out"); scene((.04,.95,.27+.06*op),1.15+.45*op,1.05+.42*op,(.0,.75,-.66),(.9,.4,-.1),(-.9,.4,-.1),1.+.8*op); e=math.exp(-k/7.)
    q=C_+V(0,2.,.3); glow(q,3.6,"DCE8FF",.75*e,1.4); film.bd_ring(C_+V(0,3.,0),9.+1.2*k,.05*max(.2,1-k/20.),"BFD0F5",.7*max(0,1-k/18.),4); H=V(0,40,22); [film.bd_ring(H+V(0,2.*i,0),(5+17*op)*(1+.25*i),.075,("C9DAF2","8FA8D0")[i],.55*ss(0,8,k)*(1-.3*op),4+i) for i in(0,1)]
    for P_,m,w,c in((a,film.M_FL,.12,BL),(b,vflame(),.085,VI)): p=P_(k)+V(0,0,0); v=P_(k)-P_(k-1); s=np.linalg.norm(v); film.bd_trail([P_(k-n_) for n_ in np.linspace(min(k+5,11),0,14)],.15*fo+.01,c,"E6FAFF" if c==BL else W2); blaze(p-v/s*.2,-v/s,min(2.6,5*s)*fo,.38,22,fo,w,7,mat=m,spread=.2,name="Tail"+c); pt(p+V(0,-1.4,.6),c,40+90*fo)
    t=(k+7)/30.; s_=V(.10+.12*t,1.2+.5*t,2.3+5.4*t-2.35*t*t); last(s_,(3*t,5*t,2*t),1.9); glow(s_+V(0,.1,0),.55,VI,.8); burst(s_+V(0,-.05,0),.05,.34+.12*math.sin(film.F*.9),8,flat("EBDDFF",None,1.,0),3,.012,(0,1,0))
    chunks(C_+V(0,1.2,-.2),70,38,k+7,11.,(.05,.42),.4,1.,r0=1.); [splash((x,y),k-t0,R_,H_,60,i,"BFD3EE",22) for i,(x,y,t0,R_,H_) in enumerate(((-1.5,2,16,.7,1.2),(1.2,3,19,.8,1.6),(-.3,1.,22,.6,1.1),(2.2,4.4,25,.8,1.4),(-2.6,4.,28,.9,1.6)))]; canyon.bounce(V(-3.6,6,1),BL,900+3000*e); canyon.bounce(V(3.6,6,1),VI,900+3000*e); canyon.bounce(V(0,10,-1),"9CC4E8",600*op,1.5,.3); real.flash(.5*e); fogs(13,-2.5,10,2.4,.55,5,.3); out((39,-.12,1.3*(1-.85*ss(4,34,k)),.6),(600,600),push=(C_,5.,.95*e))
# ------------------------------------------------------------------ S40: the catch on 1180
@shot("S40",1160,1189,shake=[(20,.012,9)])
def s40():
    """Smoke. One small stone falls out of the sky. A claw closes round it."""
    k=film.k; base(); gone(B); H=V(.02,1.0,2.10); ct=20; u=k/float(ct); give=lambda f:V(0,0,-.13*math.sin(cl((f-ct)/5.)*math.pi/1.6)*(f>=ct)); zf=lambda f:2.55*(1-(cl(f/ct))**1.35)
    ar=lambda f:ez(9,ct,f,"out"); P=act("A",nw({**sh.Apose["stand"],"arm.R":(-96,10,0),"fore.R":(-16,0,0),"hand.R":(-30,0,0),"neck1":(-4,0,0),"neck2":(-4,0,0),"head":(0,0,0),"jaw":(-24,0,0)}),[(0,{"arm.R":(40,10,0),"fore.R":(-50,0,0)}),(9,{"arm.R":(30,10,0),"fore.R":(-50,0,0)}),(ct,{},"out")],lambda f:V(-1.30,1.75,-.62)+V(-.35*(1-ar(f)),0,-.12*(1-ar(f)))+give(f)*.5,((0,(8,0,58)),(29,(10,0,60))),gaze=lambda f:(tuple(V(H[0]+.3,H[1]-.9,H[2]-.05+.30*max(0,zf(f)))),.95,.8,70),wing=lambda f:dict(ph=.42,amp=.2,tuck=.5,glide=.3),curl=lambda f:(lambda w_:{"fing1.R":-34*w_+8,"fing2.R":-34*w_+8,"fing3.R":-34*w_+8,"thumb.R":18*w_})(ss(ct-.6,ct+2.5,f)))
    P=arm(P,"A","R",lambda f:H+give(f)+V(-.62,.25,-.55)*(1-ar(f)),lambda f:1.,bone="hand.R",off=(0,-.03,-.02),it=8); P=reach(P,"A","hand.R",lambda f:H+give(f)+V(0,.03,-.02),ar); dragon(P,[(0,FA("tired",lid=.6)),(29,FA("tired",lid=.42))],.45,.25,smoke=.8); h=tipof("A","fing2.R")*.5+tipof("A","hand.R")*.5
    s_=V(H[0]+.03,H[1]-.02,H[2]+.06)+V(0,0,zf(k)) if k<ct else tipof("A","hand.R")+(V(H[0]+.03,H[1]-.02,H[2]+.06)-H); last(s_,(.30*min(k,ct)+.2,.21*min(k,ct),.12*min(k,ct)),1.15); glow(s_+V(0,.10,0),.30,VI,.62); pt(s_+V(.05,-.30,.12),VI,2.6)
    if k<ct: ribbon([s_+V(0,.03,.06+.55*t) for t in np.linspace(1,0,8)],.030,flat("BFA2F5",.5,1.,0),.6)
    z=ez(8,29,k); follow=max(0,zf(k)-.25)*.80; cam((.34-.1*z,-1.75-.15*z,1.95+follow*.75),(-.05-.12*z,1.1,2.14+follow+.05*z),36,roll=-5+6*z,slow=.5); scene((.10,.95,.30),1.5,1.35,(-.25,.55,-.80),(.9,.35,-.1),(-.9,.35,-.05),1.1); pt(h+V(-.7,-.8,.5),BL,16); pt(headA((0,-.6,2.8))+V(.4,-.6,.4),BL,14); beads(H+V(0,-.05,.05),16,3,k-ct,1.6,(.003,.009),"DCE6FF",14,5.); hit(H+V(.02,-.12,.04),k-ct,.22,"w",12,w=.010)
    for i,(x,y,z_,w,q,c,al) in enumerate(((-1.6,3.2,1.2,3.6,2.4,"34476A",.85),(1.7,3.6,2.2,3.6,2.4,"40557C",.85),(.2,5.5,.6,6.,2.4,"4C648E",.7),(-1.0,.35,1.25,1.5,.55,"3A4D72",.65*(1-.6*ss(10,20,k))),(1.1,.1,1.35,1.4,.6,"3A4D72",.55))): film.bd_mist((x+.010*k*(1 if i%2 else -1),y,z_+.006*k),w,q,c,al,i+4+film.F*.02,.45)
    Q=np.random.default_rng(40)
    for i in range(9): o=Q.random(5); y=1.8+3.5*o[0]; t=k/30.+o[1]*.4; zz=6.5*o[2]+2.2-2.0*t-3.*t*t; r=real.chunk(FX,"Fall",i,.03+.10*o[3]**2); r.location=(-1.6+3.4*o[4],y,zz); r.rotation_euler=(k*.1+i,k*.07,i)
    canyon.bounce(V(-3.4,6,3),BL,500); canyon.bounce(V(3.4,6,3),VI,500); out((40,-.05,.30,.2),(420,420))
# ------------------------------------------------------------------ S41: down on 1198
LD=V(2.05,2.45,2.62); BS=V(3.95,1.35,2.90); LOOK=V(2.75,.55,3.75); FL_=SJ["fall"][-1]
def rubble(t=lambda i:0.):
    """the four base stones between where they fell and where they belong"""
    for i in range(4):
        u=t(i); m0=Matrix.Translation(tuple(STK))@m34(FL_[i]); a,b=m0.to_quaternion(),ST[i].to_quaternion(); p=m0.translation.lerp(ST[i].translation,u)+Vector((0,-.10*math.sin(math.pi*u),.26*math.sin(math.pi*u))); stone_(i,Matrix.Translation(p)@a.slerp(b,u).to_matrix().to_4x4()); g=math.sin(math.pi*u)
        if g>.03: glow(V(*p)+V(0,.08,0),.30,VI,.6*g); pt(V(*p)+V(0,-.25,.12),VI,2.*g)
CR={**SQ,"pelvis":(8,0,0),"spine":(14,0,0),"chest":(8,0,0),"neck1":(-20,0,10),"neck2":(-14,0,10),"head":(-6,0,8),"jaw":(-24,0,0),"arm.L":(-40,-24,0),"fore.L":(-30,0,0),"arm.R":(-64,12,0),"fore.R":(-62,0,0)}
HURT={"pelvis":(8,0,0),"spine":(24,0,-6),"chest":(18,0,-6),"neck":(-16,0,0),"head":(-6,0,0),"clav.L":(0,-8,-6),"arm.R":(-66,10,-10),"fore.R":(-46,0,-6),"hand.R":(-46,0,0),"arm.L":(16,-14,0),"fore.L":(-96,0,30),"hand.L":(-10,0,0),"thigh.L":(-30,-16,0),"shin.L":(58,0,0),"foot.L":(8,0,0),"thigh.R":(-12,16,0),"shin.R":(56,0,0),"foot.R":(-4,0,0),"tail1":(6,0,0),"tail2":(10,0,16),"tail3":(8,0,20)}
BF4=lambda:V(BS[0],BS[1],ground(BS[0],BS[1]))
def heave(a=1.):
    """breath of somebody who has nothing left"""
    return lambda f:{"spine":(2.6*a*math.sin((film.F-film.k+f)*.42),0,0),"chest":(3.*a*math.sin((film.F-film.k+f)*.42-.5),0,0),"head":(-2.*a*math.sin((film.F-film.k+f)*.42-1.),0,0)}
def claw(f,o=0.):
    """the claw that carries the stone: fingers hang and pinch it"""
    return {"fing1.L":-18+10*o,"fing2.L":-18+10*o,"fing3.L":-18+10*o}
def held(): return (tipof("A","fing1.L")+tipof("A","fing2.L")+tipof("A","fing3.L"))/3.+V(.0,-.02,-.05)
@shot("S41",1190,1207,shake=[(8,.050,10)])
def s41():
    """It comes down hard, and stays down on one knee."""
    k=film.k; base(True); f_=k if k<9 else max(9,k-1.5) if k<11 else k-1.5; air0={"thigh.L":(20,-8,0),"shin.L":(30,0,0),"thigh.R":(30,8,0),"shin.R":(26,0,0),"arm.L":(-60,-50,0),"arm.R":(-70,16,0),"fore.R":(-70,0,0),"spine":(4,0,0),"neck1":(16,0,0),"neck2":(12,0,0),"head":(10,0,0),"jaw":(-6,0,0)}; dp={**CR,"spine":(36,0,0),"chest":(20,0,0),"neck1":(22,0,8),"neck2":(20,0,6),"head":(18,0,6),"pelvis":(20,0,0)}
    P=act("A",{},[(-14,air0),(4,air0),(8,{**air0,"thigh.L":(-50,-8,0),"thigh.R":(-36,8,0)}),(12,dp,"io"),(13,dp),(17,CR,"io")],((0,(0,0,0)),),((0,(8,0,18)),(8,(2,0,18)),(12,(8,0,20),"io"),(17,(6,0,20))),gaze=lambda f:(tuple(LOOK),.85*ss(12,17,f),.7,60),wing=lambda f:dict(ph=.30-.24*ss(0,7,f),amp=1.,flare=.6*ss(0,6,f)*(1-ss(8,11,f)),tuck=.6*ss(10,16,f),glide=.4),curl=lambda f:{"fing1.R":-26,"fing2.R":-26,"fing3.R":-26,"thumb.R":18,**claw(f)},over={"hand.L":(0,70,0)}); fall=lambda f:V(-.35*(1-ss(-4,8,f)),.5*(1-ss(-4,8,f)),max(0,8-f)*.40+max(0,8-f)**2*.012); P=feet(P,"A",lambda f:LD+fall(f)); P=arm(P,"A","L",lambda f:mix((2.66,1.50,3.98),(2.72,1.72,3.52),ez(7,15,f,"io"))+fall(f)*.94-V(0,0,.12*math.exp(-((f-11.)/2.6)**2)),bone="hand.L",it=9); dragon(P,[(0,FA("tired",lid=.5)),(8,FA("pain")),(12,FA("tired",lid=.7)),(17,FA("tired",lid=.5))],.40,.30,smoke=1.6,f=f_,kick=((9,(0,-.5,-4.5)),)); s_=held(); last(s_,(RS[0]+.1,RS[1]-.14,RS[2]),1.); glow(s_+V(0,.10,0),.20,VI,.35); pt(s_+V(-.1,-.35,.15),"D6E4FF",2.4)
    calm(feet(act("B",HURT,[(0,{"arm.R":(10,0,0),"spine":(4,0,0)}),(7,{"arm.R":(10,0,0),"spine":(4,0,0)}),(10,{"spine":(-9,0,-4),"arm.R":(-16,0,0),"head":(-4,0,0)},"out"),(17,{})],((0,(0,0,0)),),((0,(4,0,-52)),),jit=heave(),curl=curlB(60,20,5)),"B",lambda f:BF4()),[(0,FB("glare",lid=.6)),(9,FB("glare",lid=.8)),(17,FB("respect",lid=.6))],eye=.55); power(tipof("B","hand.R"),.30+.12*rnd(film.F),.045,3,3); rubble(); j=k-8
    z=ez(0,17,k); cam((2.62-.05*z,-4.4+.45*z,3.15),(2.90,1.6,4.22-.14*z),35+3*z,roll=-3+3*ez(6,11,k,"out"),slow=.6); scene((.02,.96,.28),1.5,1.35,(-.35,.45,-.80),(.9,.35,-.1),(-.9,.35,-.05),1.1); hit(LD+V(.1,-.55,.05),j,.8,"w",16,w=.02); chunks(LD+V(0,-.3,.05),26,9,j,4.6,(.03,.18),.9,1.,r0=.7); puff(LD+V(-.3,-.35,.15),j,2.6,.8,"6A80A6",.6,3,.012,26); puff(LD+V(.7,-.2,.1),j-1,2.2,.7,"6A80A6",.5,6,.012,26); h=headA((0,-.5,2.8)); pt(h+V(.1,-.9,.1),"BFD8FF",22*ss(9,14,k)); pt(h+V(-.8,-.6,.5),BL,40); pt(BS+V(-.3,-1.2,1.2),VI,20); fogs(9,1.,8,1.9,.5,5,.35); canyon.bounce(V(-3.,6,3),BL,420); canyon.bounce(V(5.5,6,4),VI,380); out((41,-.04,.45,.35),(420,420),emb=False)
@shot("S41m",1208,1227)
def s41m():
    """Nobody has anything left. The hand that was up comes down; the head that was up bows. The stones go back where they were."""
    k=film.k; base(True); lw=lambda f:ez(3,11,f,"io"); P=act("A",CR,[(0,{}),(5,{"spine":(3,0,0),"neck1":(3,0,0)}),(12,{"neck1":(12,0,0),"neck2":(9,0,0),"head":(12,0,0),"jaw":(-14,0,0),"spine":(6,0,0)},"io"),(19,{"neck1":(8,0,0),"neck2":(6,0,0),"head":(6,0,0),"jaw":(-14,0,0),"spine":(5,0,0)},"io")],((0,(0,0,0)),),((0,(6,0,20)),),gaze=lambda f:(tuple(LOOK),.62-.50*ez(6,12,f,"io")+.30*ez(14,19,f,"io"),.6,60),br=2.2,wing=lambda f:dict(ph=.06,tuck=.75,glide=.4,amp=1.),curl=claw,jit=lambda f:{"spine":(1.8*math.sin((film.F-film.k+f)*.36),0,0)},over={"hand.L":(0,70,0)}); P=feet(P,"A",LD)
    P=arm(P,"A","L",lambda f:mix((2.72,1.72,3.52),(2.02,1.30,4.02),ez(4,19,f,"io")),bone="hand.L",it=8); dragon(P,[(0,FA("tired",lid=.52)),(7,FA("tired",lid=.45)),(12,FA("tired",lid=.18)),(19,FA("tired",lid=.40))],.42,.22,smoke=1.8,tail=.8)
    sit=lambda f:ez(12,27,f,"io"); PB_=act("B",HURT,[(0,{}),(3,{}),(11,{"arm.R":(48,6,14),"fore.R":(10,0,0),"hand.R":(24,0,0),"spine":(5,0,0),"head":(3,0,0)},"io"),(14,{"arm.R":(54,6,16),"fore.R":(12,0,0),"hand.R":(26,0,0),"spine":(9,0,0),"neck":(12,0,0),"head":(12,0,0)},"io"),(19,{"arm.R":(58,6,16),"fore.R":(10,0,0),"hand.R":(28,0,0),"spine":(4,0,0),"neck":(8,0,0),"head":(6,0,0),"thigh.L":(-14,0,10),"shin.L":(18,0,-16),"thigh.R":(-20,0,-10),"shin.R":(24,0,16)},"io")],((0,(0,0,0)),),((0,(4,0,-52)),(19,(2,0,-46))),jit=heave(1.2),curl=curlB(44,20,5)); calm(feet(PB_,"B",lambda f:BF4()),[(0,FB("glare",lid=.62)),(6,FB("respect",lid=.6)),(13,FB("respect",lid=.16)),(19,FB("respect",lid=.45))],eye=.45); rubble(lambda i:ez(-3+3.1*i,3.8+3.1*i,k,"io")); power(tipof("B","hand.R"),.34*(1-.7*ss(12,18,k)),.04,3,2)
    s_=held(); last(s_,(RS[0]+.1,RS[1]-.14,RS[2]),1.); glow(s_+V(0,.10,0),.20,VI,.35); pt(s_+V(-.1,-.35,.15),"D6E4FF",2.4)
    z=ez(0,19,k,"lin"); cam((2.94+.04*z,-3.3+.16*z,3.58),(3.08,1.5,4.08),38.5+1.5*z,roll=1-1*z,slow=.5); scene((.02,.96,.28),1.5,1.35,(-.35,.45,-.80),(.9,.35,-.1),(-.9,.35,-.05),1.1); h=headA((0,-.5,2.8)); pt(h+V(.1,-.9,.1),"BFD8FF",26); pt(h+V(-.8,.2,.4),BL,40); pt(headB()+V(.1,-.9,.1),VI,14); fogs(9,1.,8,1.9,.5,5,.35); canyon.bounce(V(-3.,6,3),BL,420); canyon.bounce(V(5.5,6,4),VI,380); out((41,-.05,.5,.35),(420,420),emb=False)
def s41m():
    """Two tired faces, and the stones going back where they were."""
    k=film.k; base(True); P=feet(act("A",CR,[(0,{}),(13,{"spine":(2,0,0)})],((0,(0,0,0)),),((0,(6,0,20)),),gaze=lambda f:(tuple(LOOK),.85,.7,60),br=1.8,wing=lambda f:dict(ph=.06,tuck=.6,glide=.4,amp=1.),curl=lambda f:{"fing1.R":-26,"fing2.R":-26,"fing3.R":-26,"thumb.R":18},jit=lambda f:{"arm.R":(.8*math.sin(f*1.9),0,.6*math.sin(f*2.4))}),"A",LD); dragon(P,[(0,FA("tired",lid=.52)),(6,FA("tired",lid=.52)),(9,FA("tired",lid=.75)),(12,FA("tired",lid=.42))],.45,.25,smoke=1.4)
    calm(sitter(-46,[(0,{"head":(10,0,4),"arm.R":(-20,6,0),"fore.R":(-20,0,0)}),(13,{"head":(8,0,8),"arm.R":(-26,6,0),"fore.R":(-20,0,0)})],loc=lambda g:BS+V(0,0,.04*math.sin((film.F-film.k+g)*.075))),[(0,FB("respect",lid=.55)),(13,FB("respect",lid=.40))],eye=.5); rubble(lambda i:ez(-3+3.1*i,3.8+3.1*i,k,"io")); power(tipof("B","hand.R"),.45,.04,3,2)
    z=ez(0,13,k,"lin"); cam((2.94+.04*z,-3.3+.12*z,3.62),(3.10,1.5,4.22),39.5+1.5*z,roll=1-1*z,slow=.5); scene((.02,.96,.28),1.5,1.35,(-.35,.45,-.80),(.9,.35,-.1),(-.9,.35,-.05),1.1); h=headA((0,-.5,2.8)); pt(h+V(.1,-.9,.1),"BFD8FF",26); pt(h+V(-.8,.2,.4),BL,40); pt(headB()+V(.1,-.9,.1),VI,14); glow(tipof("A","hand.R")+V(0,-.10,0),.16,VI,.5); fogs(9,1.,8,1.9,.5,5,.35); canyon.bounce(V(-3.,6,3),BL,420); canyon.bounce(V(5.5,6,4),VI,380); out((41,-.05,.5,.35),(420,420),emb=False)
# ------------------------------------------------------------------ S41b: the last picture is the first picture
RL=[float(x) for x in os.environ.get("RL","13,16.5").split(",")]                          # when the middle claw swings from behind the stone to the front, once the hand has cleared it
@shot("S41b",1228,1259,loop=1)
def s41b():
    """The claw sets the last stone down with its fingertips, and lets go. The other one wakes it. And it begins again."""
    k=film.k; F=film.F; base(True); gone(B); zc=-(9/35.)*(1-math.exp(F/9.)); stackcam(zc); stackworld(); stackon(); TR=lambda f:V(.0036*math.sin(f*2.7),0,.0040*math.sin(f*3.4+1))*ss(2,6,f)*(1-ss(10,11.5,f))
    ST_=lambda f:TOP+V(-.62,.04,.46)*(1-ez(-3,7,f,"out"))+V(0,0,.105)*(1-ez(5,11,f,"io"))+TR(f)          # the stone in the claw: in from the upper left, down on to the stack at k 11
    HD=lambda f:ST_(min(f,11.))+V(*[float(x) for x in os.environ.get("HO","-.02,.02,.165").split(",")])-V(0,0,.035*ez(RL[0],RL[1],f,"io"))+V(-.01,.02,.16)*ez(13,20,f,"io")+V(-.95,.10,.42)*ez(15,26,f,"in")      # straight up first, then away
    op=lambda f:ss(11.5,15,f); FG=[float(x) for x in os.environ.get("FG","-18,-31,-18,14").split(",")]; mid=lambda o:(fkp("A",o,"fing1.L")+fkp("A",o,"fing2.L")+fkp("A",o,"fing3.L"))/3.
    fz=[float(x)*(1-ez(11,15,k,"io")) for x in os.environ.get("FZ","15,0,-13").split(",")]; FZ={f"fing{i}.L":(0,0,fz[i-1]) for i in(1,2,3)}
    P0=act("A",nw({**sh.Apose["stand"],"arm.L":(-20,-84,0),"fore.L":(-12,0,0),"hand.L":tuple(float(x) for x in os.environ.get("HR","0,90,0").split(",")),**FZ,"arm.R":(40,20,0),"jaw":(-10,0,0)}),(),((0,(1.0,1.5,.6)),),((0,(0,0,16)),),br=.3,curl=lambda f:{f"fing{i}.L":(FG[1]*(1-ez(RL[0],RL[1],f,"io"))+(-18+FG[3]*op(f)*1.3)*ez(RL[0],RL[1],f,"io")) if i==2 else FG[i-1]+FG[3]*op(f) for i in(1,2,3)},wing=lambda f:dict(ph=.06,tuck=.7,glide=.4)); P=lambda f:(lambda o:{**o,"loc":V(*o["loc"])+HD(f)-mid(o)})(P0(f))
    if k<27: dragon(P,"tired",0.,0.,smoke=0.)
    else: gone(A)
    g=ss(14,20,k); up=ez(16,33,k,"io")/ez(16,33,32,"io"); w=1.; s1=TOP+V(.010*math.sin(F*.21)*w,0,.200); s0=ST_(min(k,11.)); p=s0*(1-up)+s1*up; r1=(RS[0]+.07*math.sin(F*.17)*w,RS[1]+.06*math.sin(F*.13+1)*w,RS[2]-.36*w); r0=(RS[0]+.10*(1-ss(6,11,k)),RS[1]-.14*(1-ss(6,11,k)),RS[2]); last(p,tuple(a*(1-up)+b*up for a,b in zip(r0,r1)))
    glow(p+V(0,.10,0),.27,VI,.65*g+.0001); pt(p+V(0,-.25,.18),VI,1.95*g+.05); hung(STK+V(.05,.05,.5),(.62,.55,.55),90,3,.0070); grit(STK+V(0,.05,.42),(.42,.3,.34),14,4,.0,(.004,.012),amp=1.); pt(TOP+V(-.35,-.55,.45),"BFD8FF",1.1*(1-ss(20,27,k)))
    out((3,-.2,.9,0.),(300,420),bub=(TOP,.95),emb=False)
