"""Fighter_A_Rig: original obsidian war-dragon. Upright, plated in volcanic glass, blue fire burning in the cracks and down the spine.
Metres, faces -Y, 3.0 tall at the brow."""
from lib import *
import mats
S2=(1,-1)
BONES={"root":((0,0.1,0),(0,0.1,.3),None),"pelvis":((0,.12,1.22),(0,.06,1.5),"root"),"spine":((0,.06,1.5),(0,-.03,1.8),"pelvis"),"chest":((0,-.03,1.8),(0,-.08,2.18),"spine"),
 "neck1":((0,-.08,2.18),(0,-.17,2.42),"chest"),"neck2":((0,-.17,2.42),(0,-.33,2.68),"neck1"),"head":((0,-.33,2.68),(0,-.62,2.82),"neck2"),"jaw":((0,-.40,2.70),(0,-.88,2.62),"head"),
 "tail1":((0,.22,1.2),(0,.72,.88),"pelvis"),"tail2":((0,.72,.88),(0,1.28,.62),"tail1"),"tail3":((0,1.28,.62),(0,1.84,.52),"tail2"),"tail4":((0,1.84,.52),(0,2.38,.62),"tail3"),"tail5":((0,2.38,.62),(0,2.82,.9),"tail4")}
for s,n in((1,"L"),(-1,"R")):
    P=lambda x,y,z:(s*x,y,z)
    BONES.update({f"clav.{n}":(P(.08,-.04,2.08),P(.40,-.03,2.10),"chest"),f"arm.{n}":(P(.40,-.03,2.10),P(.66,.06,1.70),f"clav.{n}"),f"fore.{n}":(P(.66,.06,1.70),P(.74,-.26,1.40),f"arm.{n}"),f"hand.{n}":(P(.74,-.26,1.40),P(.76,-.40,1.26),f"fore.{n}"),
     f"thigh.{n}":(P(.21,.10,1.24),P(.35,-.26,.80),"pelvis"),f"shin.{n}":(P(.35,-.26,.80),P(.37,.17,.42),f"thigh.{n}"),f"meta.{n}":(P(.37,.17,.42),P(.39,-.03,.10),f"shin.{n}"),f"toe.{n}":(P(.39,-.03,.10),P(.40,-.32,.05),f"meta.{n}"),
     f"wing1.{n}":(P(.15,.20,2.16),P(.62,.52,2.80),"chest"),f"wing2.{n}":(P(.62,.52,2.80),P(1.20,.66,3.42),f"wing1.{n}")})
    for i,t in enumerate(((2.55,.98,3.62),(2.72,1.10,2.66),(2.30,1.16,1.82),(1.52,1.08,1.30))): BONES[f"web{i+1}.{n}"]=(P(1.20,.66,3.42),P(*t),f"wing2.{n}")
    for i,(a,b) in enumerate((((.70,-.40,1.28),(.63,-.55,1.10)),((.77,-.41,1.25),(.76,-.60,1.06)),((.83,-.37,1.27),(.88,-.54,1.10)))): BONES[f"fing{i+1}.{n}"]=(P(*a),P(*b),f"hand.{n}")

def body():
    b=Sculpt()
    b.ell((0,.12,1.24),(.29,.27,.24),"pelvis",.1).ell((0,.05,1.50),(.245,.225,.24),"spine",.1).ell((0,-.05,1.90),(.40,.31,.35),"chest",.12).ell((0,.04,2.10),(.33,.22,.16),"chest",.1)
    b.path([(0,-.06,2.12),(0,-.15,2.40),(0,-.33,2.68),(0,-.42,2.77)],[.215,.165,.135,.12],["neck1","neck2","head"],.1)
    b.path([(0,.18,1.22),(0,.45,1.05),(0,.72,.88),(0,1.28,.62),(0,1.84,.52),(0,2.38,.62),(0,2.82,.90)],[.25,.225,.195,.145,.10,.066,.03],["tail1","tail1","tail2","tail3","tail4","tail5"],.08)
    for s,n in((1,"L"),(-1,"R")):
        P=lambda x,y,z:(s*x,y,z)
        b.ell(P(.16,-.25,1.98),(.19,.115,.155),"chest",.035,(0,0,s*14)).ell(P(.25,.10,1.86),(.13,.17,.27),"chest",.06)               # pecs, lats
        for i in range(2): b.ell(P(.075,-.180-.010*i,1.70-.125*i),(.080,.052,.062),"spine",.030)                                         # abdomen
        b.ell(P(.20,-.06,1.52),(.07,.13,.15),"spine",.035,(0,s*12,0))                                                                    # flank
        b.ell(P(.17,.13,2.17),(.17,.13,.12),"chest",.06)                                                                               # trapezius
        b.ell(P(.42,-.02,2.09),(.20,.185,.20),f"clav.{n}",.045)                                                                      # shoulder
        b.cone(P(.43,-.02,2.05),P(.66,.06,1.70),.155,.115,f"arm.{n}",.05).ell(P(.53,-.055,1.90),(.115,.115,.165),f"arm.{n}",.025,(0,-s*32,0)).ell(P(.60,.10,1.86),(.075,.08,.15),f"arm.{n}",.025,(0,-s*32,0))
        b.cone(P(.66,.06,1.70),P(.74,-.24,1.42),.118,.074,f"fore.{n}",.04).ell(P(.70,-.03,1.62),(.12,.15,.115),f"fore.{n}",.03,(42,0,0))
        b.ell(P(.76,-.33,1.34),(.078,.09,.062),f"hand.{n}",.035,(45,0,0))
        for i,x in enumerate((.70,.77,.83)):
            h,t,_=BONES[f"fing{i+1}.{n}"]; m=tuple((V(*h)*.45+V(*t)*.55)+V(0,-.035,.02)); b.cone(P(.76+(x-.76)*.6,-.33,1.34),h,.038,.038,f"hand.{n}",.02).cone(h,m,.039,.033,f"fing{i+1}.{n}",.012).cone(m,t,.034,.022,f"fing{i+1}.{n}",.012)
        b.cone(P(.69,-.29,1.36),P(.62,-.40,1.32),.036,.026,f"hand.{n}",.02)
        b.ell(P(.24,.10,1.18),(.20,.24,.24),f"thigh.{n}",.07).cone(P(.24,.08,1.18),P(.35,-.25,.82),.225,.125,f"thigh.{n}",.07).ell(P(.35,-.11,1.05),(.12,.15,.22),f"thigh.{n}",.03,(-36,0,0)).ell(P(.27,.13,.98),(.12,.13,.20),f"thigh.{n}",.035,(-26,0,0))
        b.ell(P(.352,-.285,.80),(.085,.075,.095),f"shin.{n}",.03).cone(P(.35,-.24,.80),P(.37,.15,.44),.115,.066,f"shin.{n}",.05).ell(P(.355,-.03,.66),(.095,.135,.12),f"shin.{n}",.035,(-48,0,0))
        b.ell(P(.37,.19,.44),(.06,.065,.075),f"meta.{n}",.03).cone(P(.37,.16,.42),P(.39,-.02,.12),.068,.082,f"meta.{n}",.04)
        for i,(x,y) in enumerate(((.24,-.27),(.40,-.36),(.56,-.25))): b.cone(P(.39,-.02,.10),P(.39+(x-.39)*.6,-.02+(y+.02)*.6,.085),.075,.062,f"toe.{n}",.03).cone(P(.39+(x-.39)*.6,-.02+(y+.02)*.6,.085),P(x,y,.055),.062,.05,f"toe.{n}",.012)
        b.cone(P(.38,.03,.12),P(.37,.17,.05),.05,.036,f"meta.{n}",.03)
        b.cone(P(.12,.16,2.10),P(.30,.30,2.36),.12,.085,"chest",.06)
    return b
HO=V(0,-.47,2.80)
def head():
    h=Sculpt(); c=lambda x,y,z:tuple(HO+V(x,y,z)); B="head"
    h.ell(c(0,.03,0),(.145,.185,.135),B,.05).cone(c(0,.16,-.05),c(0,.02,-.02),.13,.13,B,.06)
    h.box(c(0,-.22,-.015),(.098,.20,.055),.035,B,.05,(4,0,0)).box(c(0,-.40,-.03),(.07,.13,.045),.032,B,.04,(5,0,0)).ell(c(0,-.505,-.022),(.066,.05,.044),B,.025).cone(c(0,-.03,.10),c(0,-.46,.012),.042,.026,B,.03)
    for s in S2:
        h.cone(c(s*.036,-.235,.052),c(s*.135,.01,.105),.026,.036,B,.016).cone(c(s*.088,-.20,-.022),c(s*.142,.05,-.012),.034,.05,B,.022).ell(c(s*.112,.07,-.075),(.055,.085,.075),B,.03)
        h.cone(c(s*.082,-.12,-.055),c(s*.056,-.49,-.058),.02,.017,B,.012).ell(c(s*.034,-.525,.004),(.024,.03,.018),B,.012)
        h.ell(c(s*.113,-.125,.030),(.030,.068,.020),B,.010,(-20,s*8,s*-20),True).cone(c(s*.070,-.205,.034),c(s*.150,-.02,.092),.020,.030,B,.010).ell(c(s*.040,-.553,.0),(.011,.018,.009),B,.006,(0,0,s*25),True)
    h.box(c(0,-.26,-.115),(.066,.31,.052),.02,B,.012,(4,0,0),True)
    j=Sculpt(); B="jaw"
    j.box(c(0,-.20,-.135),(.088,.21,.034),.026,B,.03,(3,0,0)).box(c(0,-.38,-.128),(.062,.12,.028),.022,B,.03,(-2,0,0)).cone(c(0,.02,-.135),c(0,-.14,-.15),.085,.065,B,.05).cone(c(0,-.47,-.13),c(0,-.42,-.165),.028,.022,B,.025)
    for s in S2: j.cone(c(s*.10,.04,-.10),c(s*.074,-.18,-.118),.042,.022,B,.025).cone(c(s*.074,-.18,-.112),c(s*.05,-.47,-.108),.018,.015,B,.012)
    j.box(c(0,-.24,-.098),(.054,.25,.026),.014,B,.01,(1,0,0),True)
    return h,j
def fur_free(*a): pass
def sd_poly(X,pts):
    d=np.full(len(X),9.); 
    for a,b in zip(pts[:-1],pts[1:]): a,b=V(*a),V(*b); ba=b-a; h=np.clip((X-a)@ba/(ba@ba),0,1); d=np.minimum(d,np.linalg.norm(X-a-h[:,None]*ba,axis=1))
    return d
def belly(X):
    """>0 on the segmented ash plates that run from throat to the underside of the tail."""
    x,y,z=X.T; ax=np.abs(x); f=np.full(len(X),-1.)
    neck=(z>2.15)&(z<2.72); w=np.interp(z,[1.0,1.25,1.5,1.8,2.02,2.15,2.4,2.7],[.10,.135,.125,.165,.19,.12,.085,.065]); front=np.interp(z,[1.0,1.5,2.1,2.4,2.7],[.08,.0,-.10,-.19,-.38]); t=np.where(z>.95,np.minimum(w-ax,(front-y)*1.0),-1.); f=np.maximum(f,t)
    cz=np.interp(y,[.18,.72,1.28,1.84,2.38,2.82],[1.16,.86,.60,.50,.60,.88]); rr=np.interp(y,[.18,.72,1.28,1.84,2.38,2.82],[.25,.195,.145,.10,.066,.03]); f=np.where(y>.16,np.maximum(f,np.minimum(cz-rr*.42-z,rr*.72-ax)),f)
    return f
def build(c,fx):
    arm=armature("Fighter_A_Rig",BONES,c); M=mats.get(); ink=M["ink"]; parts=[]
    def add(name,p,mat,bone,t=.008,smooth_=False,bevel=0):
        o=obj("Fighter_A_"+name,p[0],p[1],c,mat,smooth_); attr(o,"along",p[2]); rest(o)
        if bevel: m=o.modifiers.new("Bevel","BEVEL"); m.width=bevel; m.segments=2; m.limit_method="ANGLE"; m.harden_normals=False
        bind(o,arm,bone); 
        if t: outline(o,t,ink)
        parts.append(o); return o
    b=body(); X,Q=b.mesh(.0105); X=smooth(X,Q,5); X=smooth(X,Q,26,.5,(X[:,1]-.42)/.2); names,W=b.weights(X); f=belly(X)
    seg=np.where(X[:,1]>.16,(X[:,1]*7.5)%1,((X[:,2]+.35*np.abs(X[:,0]))*9.5)%1); gro=np.clip(1-np.minimum(seg,1-seg)/.10,0,1)*(f>0)*np.clip(f/.02,0,1)
    n=np.zeros_like(X); 
    for i in range(4): e=np.cross(X[Q[:,1]]-X[Q[:,0]],X[Q[:,2]]-X[Q[:,0]]); np.add.at(n,Q[:,i],e)
    n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; lift=np.clip(f/.012,0,1)*.012
    X2=X+n*(lift-gro*.016)[:,None]
    o=obj("Fighter_A_Body",X2,Q,c,M["a_skin"]); attr(o,"belly",f); attr(o,"seam",gro); attr(o,"along",np.zeros(len(X))); a=o.data.attributes.new("rest","FLOAT_VECTOR","POINT"); a.data.foreach_set("vector",X.astype(np.float32).ravel())
    crack=np.maximum.reduce([.30-np.linalg.norm((X-V(s*.17,-.25,1.98))*V(1,.6,1),axis=1) for s in S2]+[.17-np.linalg.norm(X-V(s*.42,-.02,2.05),axis=1) for s in S2]+[.24-np.linalg.norm(X-V(s*.32,-.10,1.05),axis=1) for s in S2]); attr(o,"crack",np.where(f>-.004,-1,crack)); attr(o,"mouth",np.full(len(X),-1.))
    skin(o,arm,names,W); outline(o,.011,ink); parts.append(o)
    for (sc,nm,bn) in zip(head(),("Head","Jaw"),("head","jaw")):
        X,Q=sc.mesh(.0050); X=smooth(X,Q,3); o=obj("Fighter_A_"+nm,X,Q,c,M["a_skin"]); L=X-HO
        attr(o,"belly",(-.142-L[:,2]) if nm=="Jaw" else np.full(len(X),-1.)); attr(o,"seam",np.zeros(len(X))); attr(o,"along",np.zeros(len(X))); attr(o,"crack",np.full(len(X),-1.)); rest(o)
        inw=.062-.03*np.clip((-L[:,1]-.2)/.3,0,1)-np.abs(L[:,0]); attr(o,"mouth",np.minimum(inw,(-.066-L[:,2]) if nm=="Head" else (L[:,2]+.116))); bind(o,arm,bn); outline(o,.007,ink); parts.append(o)
    c3=lambda x,y,z:tuple(HO+V(x,y,z))
    horns=[];small=[];eyes=[];tu=[];tl=[];spL=[]
    for s in S2:
        horns.append(horn([c3(s*.08,.08,.10),c3(s*.17,.30,.27),c3(s*.24,.62,.20),c3(s*.20,.80,.44)],.052,20,10,.8,.12)); horns.append(horn([c3(s*.125,.09,.02),c3(s*.25,.22,.03),c3(s*.31,.42,-.02),c3(s*.30,.56,.12)],.036,16,10,.8,.12))
        for i,(y,z,l) in enumerate(((.10,-.07,.17),(.05,-.12,.13),(-.02,-.145,.09))): small.append(shard(c3(s*.115,y,z),c3(s*(.17+.02*i),y+l,z-l*.35),.026,i+3))
        th=np.linspace(0,2*math.pi,24,endpoint=False); g=Sculpt().ell(c3(s*.0965,-.125,.029),(.026,.064,.0235),"head",.01,(-20,s*8,s*-20)); EX,EQ=g.mesh(.004); eyes.append((EX,EQ,EX@V(0,0,1)*0,s))
        for i in range(8):
            y=-.14-.052*i; x=.092-.0045*i-(.012 if i>6 else 0); L=(.07 if i in(6,) else .058 if i in(1,3) else .036)*1.0; tu.append(horn([c3(s*x,y,-.058),c3(s*(x+.004),y-.004,-.070-L*.6),c3(s*(x-.004),y+.012,-.074-L)],.0165,7,8,.8))
        for i in range(7):
            y=-.165-.05*i; x=.068-.0038*i; L=.062 if i in(5,) else .032; tl.append(horn([c3(s*x,y,-.114),c3(s*x,y-.003,-.114+L*.6),c3(s*(x-.004),y+.01,-.114+L)],.012,7,8,.8))
    add("Horns",merge(horns),M["a_glass"],"head",.007,True); add("CheekShards",merge(small),M["a_glass"],"head",.005,False,.002); add("NoseShard",shard(c3(0,-.40,.02),c3(0,-.36,.13),.028,9),M["a_glass"],"head",.005,False,.002)
    add("UpperFangs",merge(tu),M["bone"],"head",.003,True); add("LowerFangs",merge(tl),M["bone"],"jaw",.003,True)
    for EX,EQ,_,s in eyes:
        o=obj("Fighter_A_Eye."+("L" if s>0 else "R"),EX,EQ,c,M["a_eye"]); ctr=V(*c3(s*.122,-.137,.027)); d=(EX-ctr); attr(o,"iris",.0205-np.sqrt((d[:,1])**2+(d[:,2])**2)); attr(o,"slit",.0042*np.clip(1-np.abs(d[:,2])/.024,0,1)-np.abs(d[:,1])); attr(o,"glint",.0052-np.sqrt((d[:,1]+.009)**2+(d[:,2]-.009)**2)); bind(o,arm,"head"); parts.append(o)
    tg=sweep([bez([c3(0,.0,-.095),c3(0,-.2,-.075),c3(0,-.36,-.10),c3(0,-.45,-.085)],t) for t in np.linspace(0,1,12)],[.036,.038,.04,.04,.04,.039,.038,.036,.032,.026,.018,.006],12,.42); add("Tongue",tg,M["tongue"],"jaw",.003,True)
    # plated glass
    for s,n in((1,"L"),(-1,"R")):
        P=lambda x,y,z:(s*x,y,z); sh=[]
        for i,(b0,t0,w) in enumerate((((.40,.03,2.20),(.58,.20,2.72),.085),((.50,-.05,2.17),(.80,.03,2.55),.075),((.34,.09,2.19),(.36,.38,2.58),.07),((.54,-.13,2.08),(.82,-.17,2.30),.055),((.44,-.15,2.14),(.56,-.32,2.38),.05))): sh.append(shard(P(*b0),P(*t0),w,i+20*(s>0)))
        add(f"ShoulderShards.{n}",merge(sh),M["a_glass"],f"clav.{n}",.008,False,.004)
        fa=[shard(P(.70+.02*i,.07-.085*i,1.66-.07*i),P(.86+.01*i,.30-.09*i,1.70-.10*i),.046-.006*i,i+40) for i in range(3)]; add(f"ForearmBlades.{n}",merge(fa),M["a_glass"],f"fore.{n}",.006,False,.003)
        el,wr=V(*P(.66,.06,1.70)),V(*P(.74,-.26,1.40)); ax_=(wr-el)/np.linalg.norm(wr-el); out=V(s*.80,-.35,.48); out-=ax_*(out@ax_); out/=np.linalg.norm(out); sd=np.cross(ax_,out)
        fp=[]
        for k in range(4):
            t=.98-.23*k; r_=.072+.040*(1-t); c0=el+(wr-el)*t
            for a_,w_,l_ in((0,.066,.235),(-62,.050,.200),(62,.050,.200)): u_=out*math.cos(math.radians(a_))+sd*math.sin(math.radians(a_)); fp.append(shard(c0+u_*r_*.90,c0-ax_*l_+u_*(r_+.050),w_*(.82+.10*k),k*3+a_+200,u_,.34))
        add(f"ForearmPlates.{n}",merge(fp),M["a_glass"],f"fore.{n}",.006,False,.003)
        bk=V(0,-.66,.75); hp=[shard(P(.762,-.405,1.335),P(.752,-.285,1.485),.066,300,bk,.34),shard(P(.735,-.400,1.320),P(.700,-.300,1.420),.036,301,bk+V(-s*.5,0,0),.36),shard(P(.800,-.390,1.325),P(.835,-.290,1.420),.036,302,bk+V(s*.5,0,0),.36)]
        add(f"HandPlates.{n}",merge(hp),M["a_glass"],f"hand.{n}",.005,False,.0025)
        for i in range(3):
            h,t,_=BONES[f"fing{i+1}.{n}"]; h,t=V(*h),V(*t); d_=(t-h)/np.linalg.norm(t-h); b_=bk-d_*(bk@d_); b_/=np.linalg.norm(b_)
            add(f"FingerPlates{i+1}.{n}",merge([shard(h+d_*.045+b_*.030,h-d_*.055+b_*.062,.034,310+i,b_,.42),shard(h+d_*.135+b_*.022,h+d_*.040+b_*.050,.028,320+i,b_,.42)]),M["a_glass"],f"fing{i+1}.{n}",.004,False,.002)
        add(f"KneeShard.{n}",merge([shard(P(.352,-.33,.80),P(.37,-.47,.98),.055,7),shard(P(.36,-.30,.72),P(.38,-.40,.84),.04,8)]),M["a_glass"],f"shin.{n}",.006,False,.003)
        add(f"HeelShard.{n}",shard(P(.37,.22,.44),P(.38,.42,.60),.042,11),M["a_glass"],f"meta.{n}",.006,False,.003)
        for i in range(3):
            h,t,_=BONES[f"fing{i+1}.{n}"]; d=V(*t)-V(*h); d/=np.linalg.norm(d); t=V(*t); add(f"Claw{i+1}.{n}",horn([t-d*.02,t+d*.06+V(0,-.012,.01),t+d*.15+V(0,.03,-.01)],.024,10,8,.7,.15),M["bone"],f"fing{i+1}.{n}",.004,True)
        add(f"ThumbClaw.{n}",horn([P(.625,-.39,1.322),P(.58,-.46,1.31),P(.565,-.52,1.25)],.022,9,8,.7,.15),M["bone"],f"hand.{n}",.004,True)
        tc=[]
        for x,y in((.24,-.27),(.40,-.36),(.56,-.25)): d=V(x-.39,y+.02,0); d/=np.linalg.norm(d); q=V(s*x,y,.055); d[0]*=s; tc.append(horn([q-d*.02,q+d*.09+V(0,0,.035),q+d*.17+V(0,0,-.045)],.044,10,8,.75,.12))
        add(f"ToeClaws.{n}",merge(tc),M["bone"],f"toe.{n}",.005,True); add(f"SpurClaw.{n}",horn([P(.37,.16,.05),P(.37,.22,.05),P(.37,.27,.012)],.032,8,8,.8),M["bone"],f"meta.{n}",.004,True)
    # spine blades: each follows its own bone
    sp=[((0,.02,2.36),"neck1",.20),((0,-.09,2.52),"neck2",.17),((0,-.19,2.68),"neck2",.15),((0,.13,2.24),"chest",.22),((0,.25,2.08),"chest",.27),((0,.28,1.88),"chest",.28),((0,.27,1.68),"spine",.25),((0,.28,1.50),"spine",.23),((0,.36,1.36),"pelvis",.22)]
    ty=[.52,.70,.88,1.06,1.24,1.42,1.6,1.78,1.96,2.14,2.32]; cz=lambda y:np.interp(y,[.18,.72,1.28,1.84,2.38,2.82],[1.22,.88,.62,.52,.62,.90]); rr=lambda y:np.interp(y,[.18,.72,1.28,1.84,2.38,2.82],[.25,.195,.145,.10,.066,.03])
    for y in ty: sp.append(((0,y,cz(y)+rr(y)*.86),"tail1" if y<.72 else "tail2" if y<1.28 else "tail3" if y<1.84 else "tail4",.20-.045*(y-.5)))
    by={}
    for i,(q,bn,l) in enumerate(sp): by.setdefault(bn,[]).append(shard(q,(q[0],q[1]+l*(.95 if q[2]>1.3 else .75),q[2]+l*(.75 if q[2]>1.3 else 1.0)),l*.27,i+60,(1,0,0),.42))
    for bn,l in by.items(): add("SpineBlades."+bn,merge(l),M["a_glass"],bn,.007,False,.003)
    fan=[shard((0,2.74,.84),(0,2.74+math.cos(a)*L,.84+math.sin(a)*L),w,i+90,(1,0,0),.3) for i,(a,L,w) in enumerate(((.55,.62,.075),(1.15,.46,.06),(-.05,.46,.06),(1.75,.30,.045),(-.6,.28,.045)))]; add("TailBlade",merge(fan),M["a_glass"],"tail5",.008,False,.004)
    wings(arm,c,M,parts); flames(arm,fx,M)
    for n in "LR": ik(arm,f"fore.{n}",2,f"IK_hand.{n}"); ik(arm,f"shin.{n}",2,f"IK_foot.{n}")
    return arm,parts
def wings(arm,c,M,parts):
    for s,n in((1,"L"),(-1,"R")):
        P=lambda p:V(s*p[0],p[1],p[2]); A,B,C=P((.15,.20,2.16)),P((.62,.52,2.80)),P((1.20,.66,3.42))
        o=obj(f"Fighter_A_WingArm.{n}",*(lambda q:(q[0],q[1]))(merge([sweep([A,(A+B)/2+V(0,.02,.05),B],[.095,.075,.07],14),sweep([B,(B+C)/2+V(s*-.02,.0,.03),C],[.072,.055,.062],14)])),c,M["a_wingarm"]); 
        X=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get("co",X); X=X.reshape(-1,3); w=1/(1+np.exp(((X-B)@((C-B)/np.linalg.norm(C-B)))/-.03)); attr(o,"along",np.zeros(len(X))); rest(o)
        for nm,W in((f"wing1.{n}",1-w),(f"wing2.{n}",w)):
            g=o.vertex_groups.new(name=nm)
            for i,v in enumerate(W): g.add([i],float(v),"REPLACE")
        bind(o,arm); outline(o,.009,M["ink"]); parts.append(o)
        tips=[V(*BONES[f"web{i}.{n}"][1]) for i in(1,2,3,4)]; curves=[]
        for i,t in enumerate(tips):
            mid=(C+t)/2+V(s*.10*(1.2-.4*i),.02,.16-.07*i); cv=[bez([C,mid,t],u) for u in np.linspace(0,1,25)]; curves.append(np.array(cv)); q=sweep(cv,list(np.interp(np.linspace(0,1,25),[0,.35,1],[.048,.030,.010])),10)
            o=obj(f"Fighter_A_WingFinger{i+1}.{n}",q[0],q[1],c,M["a_wingarm"]); attr(o,"along",q[2]*.0); rest(o); bind(o,arm,f"web{i+1}.{n}"); outline(o,.007,M["ink"]); parts.append(o)
            d=t-cv[-4]; d/=np.linalg.norm(d); o=obj(f"Fighter_A_WingTip{i+1}.{n}",*horn([t-d*.02,t+d*.08,t+d*.17+V(0,0,-.03)],.017,8,8)[:2],c,M["bone"]); bind(o,arm,f"web{i+1}.{n}"); outline(o,.004,M["ink"]); parts.append(o)
        h=horn([C+V(0,0,.0),C+V(s*.02,-.10,.15),C+V(s*.13,-.20,.20),C+V(s*.17,-.26,.09)],.05,14,10,.8,.12); o=obj(f"Fighter_A_WingHook.{n}",h[0],h[1],c,M["a_glass"]); attr(o,"along",h[2]); rest(o); bind(o,arm,f"wing2.{n}"); outline(o,.006,M["ink"]); parts.append(o)
        low=P((.17,.34,1.52)); inner=np.array([bez([B,B*.45+low*.55+V(s*.10,.10,-.02),low],u) for u in np.linspace(0,1,25)]); curves.append(inner); starts=[f"web{i}.{n}" for i in(1,2,3,4)]+[f"wing1.{n}"]
        nu,nv=33,25; X=[];F=[];E=[];VN=[];WT=[]
        for k in range(4):
            a,b=curves[k],curves[k+1]; o0=len(X); gap=np.linalg.norm(a[-1]-b[-1])
            for i in range(nv):
                t=i/(nv-1)
                for j in range(nu):
                    u=j/(nu-1); sag=4*u*(1-u); r=t*(1-(.30 if k<3 else .22)*(sag**.62)*t**2.2)
                    pa=np.array([np.interp(r*24,range(25),a[:,q]) for q in range(3)]); pb=np.array([np.interp(r*24,range(25),b[:,q]) for q in range(3)]); X.append(pa*(1-u)+pb*u+V(0,.10*sag*t*gap,0)); E.append((1-t)); VN.append(min(u,1-u)*t*gap); WT.append((k,1-u,u))
            F+=[(o0+i*nu+j,o0+i*nu+j+1,o0+(i+1)*nu+j+1,o0+(i+1)*nu+j) for i in range(nv-1) for j in range(nu-1)]
        o=obj(f"Fighter_A_WingWeb.{n}",X,F,c,M["a_web"]); attr(o,"edge",E); attr(o,"vein",VN); rest(o); G=[o.vertex_groups.new(name=q) for q in starts]
        for i,(k,wa,wb) in enumerate(WT):
            if wa>.01: G[k].add([i],wa,"ADD")
            if wb>.01: G[k+1].add([i],wb,"ADD")
        bind(o,arm); m=o.modifiers.new("Thick","SOLIDIFY"); m.thickness=.006; m.offset=0; outline(o,.009,M["ink"]); parts.append(o)
def flames(arm,fx,M):
    R=np.random.default_rng(5); by={}
    def put(bn,b,d,L,w,sd): by.setdefault(bn,[]).append(flame(b,d,L,w,sd))
    line=[((0,.05,2.40),"neck1"),((0,-.06,2.56),"neck2"),((0,-.18,2.74),"neck2"),((0,.17,2.22),"chest"),((0,.27,2.02),"chest"),((0,.29,1.80),"chest"),((0,.29,1.58),"spine"),((0,.34,1.40),"pelvis")]
    i=0
    for q,bn in line:
        for s in(-1,0,1):
            i+=1; put(bn,(s*.05,q[1]-.07,q[2]-.05),(s*.30+R.normal(0,.08),.95,.85+R.normal(0,.12)),.62+R.random()*.30-(.16 if s else 0),.088,i)
    for y in np.arange(.42,2.72,.13):
        z=np.interp(y,[.18,.72,1.28,1.84,2.38,2.82],[1.38,1.00,.69,.56,.64,.89]); bn="tail1" if y<.72 else "tail2" if y<1.28 else "tail3" if y<1.84 else "tail4" if y<2.38 else "tail5"
        for s in(-1,1): i+=1; put(bn,(s*.02,y-.05,z-.02),(s*.25,.95,.62),.50+R.random()*.22-.08*y,.066,i)
    for a in np.linspace(-.6,1.9,12): i+=1; put("tail5",(R.normal(0,.04),2.66+.05*math.cos(a),.80),(R.normal(0,.28),math.cos(a),math.sin(a)+.35),.72+R.random()*.35,.12,i)
    for bn,l in by.items():
        m=merge(l); o=obj("Fighter_A_Flame."+bn,m[0],m[1],fx,M["a_flame"]); attr(o,"along",m[2]); rest(o); bind(o,arm,bn)
