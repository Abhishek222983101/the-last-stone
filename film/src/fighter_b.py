"""Fighter_B_Rig: original telekinetic. Tall, mask-faced, three-lobed swept crest, long tapered hands, ribbon tail with a blade fin,
violet light running in lines under silver-lavender skin. Metres, faces -Y, 2.0 tall at the brow."""
from lib import *
import mats
S2=(1,-1)
BONES={"root":((0,.05,0),(0,.05,.25),None),"pelvis":((0,.02,1.02),(0,.02,1.20),"root"),"spine":((0,.02,1.20),(0,.03,1.38),"pelvis"),"chest":((0,.03,1.38),(0,.02,1.60),"spine"),"neck":((0,.02,1.60),(0,-.01,1.72),"chest"),"head":((0,-.01,1.72),(0,-.03,2.0),"neck"),
 "crest1":((0,.08,1.95),(0,.30,2.10),"head"),"crest2":((0,.30,2.10),(0,.62,2.12),"crest1"),
 "tail1":((0,.09,1.02),(0,.36,.84),"pelvis"),"tail2":((0,.36,.84),(0,.70,.72),"tail1"),"tail3":((0,.70,.72),(0,1.04,.78),"tail2"),"tail4":((0,1.04,.78),(0,1.32,1.00),"tail3"),"tail5":((0,1.32,1.00),(0,1.46,1.30),"tail4")}
for s,n in((1,"L"),(-1,"R")):
    P=lambda x,y,z:(s*x,y,z)
    BONES.update({f"clav.{n}":(P(.04,.01,1.55),P(.185,.02,1.545),"chest"),f"arm.{n}":(P(.185,.02,1.545),P(.33,.04,1.29),f"clav.{n}"),f"fore.{n}":(P(.33,.04,1.29),P(.465,-.03,1.06),f"arm.{n}"),f"hand.{n}":(P(.465,-.03,1.06),P(.515,-.06,.965),f"fore.{n}"),
     f"thigh.{n}":(P(.085,.02,1.00),P(.115,-.045,.57),"pelvis"),f"shin.{n}":(P(.115,-.045,.57),P(.12,.06,.17),f"thigh.{n}"),f"foot.{n}":(P(.12,.06,.17),P(.125,-.05,.035),f"shin.{n}"),f"toe.{n}":(P(.125,-.05,.035),P(.128,-.16,.015),f"foot.{n}")})
    d=V(.05,-.03,-.095); d/=np.linalg.norm(d); w=V(.45,.85,-.03); w/=np.linalg.norm(w)
    K=V(.515,-.06,.965)
    for i,(o,l) in enumerate(((-.030,.105),(-.010,.128),(.011,.122),(.031,.098))):
        a=K+w*o*-1; f=d+w*-o*3.2; f/=np.linalg.norm(f); m=a+f*l*.48; e=m+(f+V(-.12,-.10,0))/np.linalg.norm(f+V(-.12,-.10,0))*l*.62; BONES[f"f{i}a.{n}"]=(P(*a),P(*m),f"hand.{n}"); BONES[f"f{i}b.{n}"]=(P(*m),P(*e),f"f{i}a.{n}")
    BONES[f"tha.{n}"]=(P(.470,-.065,1.02),P(.452,-.118,.965),f"hand.{n}"); BONES[f"thb.{n}"]=(P(.452,-.118,.965),P(.448,-.150,.900),f"tha.{n}")
def body():
    b=Sculpt()
    b.ell((0,.02,1.03),(.118,.098,.10),"pelvis",.05).ell((0,.02,1.19),(.082,.066,.12),"spine",.05).ell((0,.015,1.43),(.158,.112,.150),"chest",.05).ell((0,.03,1.53),(.170,.080,.062),"chest",.04)
    b.path([(0,.025,1.56),(0,.0,1.76)],[.05,.043],["neck"],.045)
    T=[V(0,.05,1.05),V(0,.36,.84),V(0,.70,.72),V(0,1.04,.78),V(0,1.32,1.0),V(0,1.46,1.30)]; cr=lambda i,u:.5*(2*T[i]+(T[i+1]-T[max(i-1,0)])*u+(2*T[max(i-1,0)]-5*T[i]+4*T[i+1]-T[min(i+2,5)])*u*u+(3*T[i]-T[max(i-1,0)]-3*T[i+1]+T[min(i+2,5)])*u**3)
    pts=[cr(i,u) for i in range(5) for u in(0,.25,.5,.75)]+[T[5]]; b.path([tuple(q) for q in pts],list(np.interp(np.linspace(0,1,21),[0,.2,.45,.75,1],[.074,.056,.046,.034,.012])),[f"tail{i//4+1}" for i in range(20)],.03)
    for s,n in((1,"L"),(-1,"R")):
        P=lambda x,y,z:(s*x,y,z)
        b.ell(P(.066,-.050,1.480),(.078,.036,.050),"chest",.03,(8,0,s*16)).ell(P(.10,.06,1.40),(.045,.05,.12),"chest",.03)
        for i in range(2): b.ell(P(.028,-.036-.004*i,1.315-.062*i),(.030,.024,.030),"spine",.016)
        b.ell(P(.062,.0,1.15),(.034,.055,.07),"spine",.025)
        b.ell(P(.190,.02,1.540),(.072,.066,.074),f"clav.{n}",.022).cone(P(.19,.02,1.53),P(.33,.04,1.29),.052,.037,f"arm.{n}",.02).ell(P(.245,.005,1.43),(.043,.043,.08),f"arm.{n}",.014,(0,-s*30,0))
        b.cone(P(.33,.04,1.29),P(.465,-.03,1.06),.038,.022,f"fore.{n}",.016).ell(P(.365,.02,1.235),(.045,.045,.075),f"fore.{n}",.018,(16,-s*30,0))
        b.ell(P(.09,.03,.95),(.090,.098,.15),f"thigh.{n}",.035).cone(P(.09,.02,.96),P(.115,-.04,.58),.085,.043,f"thigh.{n}",.03).ell(P(.105,-.035,.78),(.055,.058,.15),f"thigh.{n}",.02,(-8,0,0))
        b.ell(P(.116,-.062,.575),(.032,.028,.042),f"shin.{n}",.018).cone(P(.115,-.04,.57),P(.12,.055,.17),.043,.020,f"shin.{n}",.02).ell(P(.117,.018,.44),(.042,.050,.095),f"shin.{n}",.02,(-14,0,0))
        b.cone(P(.12,.06,.17),P(.125,-.045,.04),.023,.026,f"foot.{n}",.015).cone(P(.12,.07,.165),P(.12,.10,.12),.017,.007,f"foot.{n}",.015)
        for x,y in((.098,-.165),(.128,-.195),(.158,-.16)): b.cone(P(.125,-.045,.035),P(x,y,.014),.022,.009,f"toe.{n}",.010)
    return b
HO=V(0,-.03,1.86)
def head():
    h=Sculpt(); B="head"; c=lambda x,y,z:tuple(HO+V(x,y,z))
    h.ell(c(0,.025,.02),(.092,.122,.108),B,.04).ell(c(0,-.045,-.045),(.068,.066,.088),B,.03).cone(c(0,-.06,-.10),c(0,-.082,-.142),.036,.013,B,.03).cone(c(0,-.098,.03),c(0,-.108,-.055),.012,.008,B,.02).ell(c(0,-.095,-.092),(.026,.018,.015),B,.012)
    q=[bez([c(0,-.01,.05),c(0,.14,.215),c(0,.38,.30),c(0,.70,.225)],t) for t in np.linspace(0,1,15)]; h.path([tuple(v) for v in q],[.078*(1-t)**.8+.003 for t in np.linspace(0,1,15)],["head"]*3+["crest1"]*5+["crest2"]*6,.02)
    for s in S2:
        h.cone(c(s*.012,-.100,.022),c(s*.082,-.040,.062),.013,.016,B,.012).cone(c(s*.074,-.02,-.018),c(s*.034,-.085,-.090),.022,.012,B,.022)
        q=[bez([c(s*.060,.01,.02),c(s*.135,.15,.075),c(s*.190,.32,.04),c(s*.175,.50,-.05)],t) for t in np.linspace(0,1,12)]; h.path([tuple(v) for v in q],[.046*(1-t)**.8+.002 for t in np.linspace(0,1,12)],["head"]*3+["crest1"]*4+["crest2"]*4,.016)
        h.ell(c(s*.045,-.105,-.010),(.037,.022,.0110),B,.005,(0,-s*28,s*30),True).cone(c(s*.012,-.108,.000),c(s*.086,-.052,.040),.009,.013,B,.006)
    return h
def hand(s,n):
    h=Sculpt(); P=lambda p:tuple(V(*p)*V(1,1,1))
    a,b,_=BONES[f"hand.{n}"]; a,b=V(*a),V(*b); q=V(s*.45,.85,-.03); q/=np.linalg.norm(q)
    for o in(-.024,-.008,.009,.025): h.cone(a+q*-o*.5,b+q*-o*1.05,.0165,.0145,f"hand.{n}",.010)
    for i in range(4):
        for k,(r1,r2) in(("a",(.0118,.0100)),("b",(.0104,.0030))): x,y,_=BONES[f"f{i}{k}.{n}"]; h.cone(x,y,r1,r2,f"f{i}{k}.{n}",.005)
    x,y,_=BONES[f"tha.{n}"]; h.cone(a+(b-a)*.25,x,.016,.0135,f"hand.{n}",.012).cone(x,y,.0135,.0105,f"tha.{n}",.006); x,y,_=BONES[f"thb.{n}"]; h.cone(x,y,.0108,.0030,f"thb.{n}",.005)
    return h
def band(X,a,b,ref,ang,w):
    """Thin line running along a limb at a fixed angle around it. >0 inside the line."""
    a,b=V(*a),V(*b); L=np.linalg.norm(b-a); d=(b-a)/L; t=(X-a)@d; R=X-a-t[:,None]*d; u=V(*ref)-d*(V(*ref)@d); u/=np.linalg.norm(u); v=np.cross(d,u); r=np.linalg.norm(R,axis=1); th=np.arctan2(R@v,R@u)-math.radians(ang); th=(th+math.pi)%(2*math.pi)-math.pi
    return np.minimum(w-np.abs(th)*r,np.minimum(t+.0,L-t)*.4)
def build(c,fx):
    arm=armature("Fighter_B_Rig",BONES,c); M=mats.get(); ink=M["ink"]; parts=[]
    b=body(); X,Q=b.mesh(.0056); X=smooth(X,Q,6); X=smooth(X,Q,22,.5,(X[:,1]-.16)/.10); names,W=b.weights(X,.022)
    o=obj("Fighter_B_Body",X,Q,c,M["b_skin"]); x,y,z=X.T; ax=np.abs(x)
    ab=np.minimum(np.interp(z,[.93,1.0,1.10,1.24,1.36,1.405],[.0,.040,.050,.042,.060,.0])-ax,.02-y); side=np.minimum(np.minimum(ax-.058-.10*np.abs(z-1.19),.080-np.abs(z-1.19)*.62),.055-np.abs(y-.025)); inner=np.where((z<.95)&(z>.52),np.minimum(.030-np.abs(y-.01-.0*z)*.55,.092-ax-.0*z),-1.)
    nk=np.where((z>1.585)&(y<.06),np.minimum(z-1.590-.16*ax,.05-ax),-1.); tl=np.where((y>.12)&(z<1.4),(np.interp(y,[.09,.36,.70,1.04,1.32,1.46],[1.01,.84,.72,.78,1.0,1.3])-z)-.004,-1.)
    calf=np.where((z<.53)&(z>.10),np.minimum(np.minimum(np.maximum(y-np.interp(z,[.10,.17,.44,.57],[.045,.040,-.012,-.050]),.026-np.interp(z,[.1,.5],[0,.0])-9*(z>.0)),.505-z),z-.115),-1.); suit=np.where((y<.14)&(z<1.30),np.minimum(np.minimum(1.385-z-.55*np.maximum(ax-.02,0)-.12*(y>.03),z-.735-.9*np.maximum(.10-ax,0)*(y<.03)),.125-ax),-1.); suit=np.where((x*x>0)&(ax>.16),-1,suit); plate=np.where((z<1.17)&(z>.82),.5*np.minimum(ax-.098,1.12-z),-1.); attr(o,"dark",np.where(plate>0,-plate,np.maximum.reduce([ab,side,nk,tl,calf,suit]))); ln=np.full(len(X),-1.)
    for s,n in((1,"L"),(-1,"R")):
        P=lambda p:(s*p[0],p[1],p[2]); m=(x*s>.0)
        for A,Bn,ref,an,w in((P((.19,.02,1.53)),P((.33,.04,1.29)),(s,0,.5),0,.0036),(P((.33,.04,1.29)),P((.465,-.03,1.06)),(s,0,.5),0,.0032),(P((.09,.02,1.0)),P((.115,-.04,.60)),(s,-.35,0),0,.0045),(P((.115,-.04,.52)),P((.12,.055,.17)),(s,-.35,0),0,.0034)): ln=np.where(m,np.maximum(ln,band(X,A,Bn,ref,an,w)),ln)
    e=np.abs(np.hypot(ax*.92,(z-1.445)*1.0)-.052); ln=np.maximum(ln,np.where((y<-.03)&(z>1.38),.0032-e,-1)); cl=np.abs(z-1.545-.10*ax-.0); ln=np.maximum(ln,np.where((y<.0)&(ax>.035)&(ax<.165),.0030-cl,-1)); attr(o,"line",ln); rest(o); skin(o,arm,names,W); outline(o,.0062,ink); parts.append(o)
    h=head(); X,Q=h.mesh(.0032); X=smooth(X,Q,4); X=smooth(X,Q,60,.5,np.maximum((X[:,1]-HO[1]-.075)/.05,(X[:,2]-HO[2]-.095)/.03)); names,W=h.weights(X,.03); o=obj("Fighter_B_Head",X,Q,c,M["b_skin"]); L=X-HO; ax=np.abs(L[:,0])
    sock=np.full(len(X),-1.)
    for s in S2: 
        R=np.array(Euler((0,math.radians(-s*28),math.radians(s*30))).to_matrix()); q=(L-V(s*.045,-.100,-.010))@R; sock=np.maximum(sock,.0045+.0*q[:,0]-np.maximum(np.abs(q[:,2])-.0098*np.sqrt(np.clip(1-(q[:,0]/.040)**2,0,1)),(np.abs(q[:,0])-.040)))
    sock=np.where(L[:,1]<-.03,sock,-1); under=np.where(L[:,1]>.10,(np.interp(L[:,1],[.1,.13,.30,.48,.66],[.10,.135,.215,.250,.232])-.006-L[:,2]),-1); under=np.where(ax>.05+.02*(L[:,1]>.2),np.where(L[:,1]>.07,(np.interp(L[:,1],[.02,.14,.29,.44],[.0,.030,.022,-.025])-L[:,2]),-1),under)
    mouth=np.where(L[:,1]<-.05,np.minimum(.0012+.0010*(ax<.012)-np.abs(L[:,2]+.0955-ax*.20),(.027-ax)*.2),-1); attr(o,"dark",np.maximum(np.maximum(sock,under),mouth)); brow=np.where((L[:,1]<.09)&(L[:,2]>.045),.0030-ax,-1); ck=np.where((L[:,1]<-.02)&(L[:,2]<-.02),.0022-np.abs((ax-.050)-(-.095-L[:,2])*-.35),-1); ck=np.where((L[:,2]>-.10),ck,-1); attr(o,"line",np.maximum(brow,ck)); rest(o); skin(o,arm,names,W); outline(o,.0048,ink); parts.append(o)
    for s,n in((1,"L"),(-1,"R")):
        g=Sculpt().ell(tuple(HO+V(s*.0445,-.0905,-.010)),(.0355,.0165,.0100),"head",.01,(0,-s*28,s*30)); X,Q=g.mesh(.0022); o=obj(f"Fighter_B_Eye.{n}",X,Q,c,M["b_eye"]); R=np.array(Euler((0,math.radians(-s*28),math.radians(s*30))).to_matrix()); q=(X-HO-V(s*.0445,-.0905,-.010))@R; qx=q[:,0]+s*.004
        attr(o,"iris",.0112-np.hypot(qx,q[:,2])); attr(o,"slit",.0032-np.hypot(qx*1.5,q[:,2]*.6)); attr(o,"glint",.0026-np.hypot(qx+.0045,q[:,2]-.0042)); bind(o,arm,"head"); parts.append(o)
        h=hand(s,n); X,Q=h.mesh(.0034); X=smooth(X,Q,1); names,W=h.weights(X,.007); o=obj(f"Fighter_B_Hand.{n}",X,Q,c,M["b_skin"]); K=V(s*.515,-.06,.965); D=(X-K)@(V(s*.05,-.03,-.095)/np.linalg.norm(V(.05,-.03,.095))); attr(o,"dark",D-.062); attr(o,"line",.0022-np.abs(D-.056)); rest(o); skin(o,arm,names,W); outline(o,.0034,ink); parts.append(o)
        def plates(name,L,mat,bn,t=.0040,bev=.0016):
            m=merge(L); o=obj(f"Fighter_B_{name}.{n}",m[0],m[1],c,M[mat],False); attr(o,"along",m[2]*.92); rest(o)
            if bev: v=o.modifiers.new("Bevel","BEVEL"); v.width=bev; v.segments=2
            bind(o,arm,bn); outline(o,t,ink); parts.append(o)
        Q_=lambda x,y,z:(s*x,y,z); fr=(0,-1,.1)
        plates("Greave",[shard(Q_(.1185,.018,.205),Q_(.116,-.088,.560),.034,80,fr,.42),shard(Q_(.1400,.030,.225),Q_(.1500,-.045,.475),.022,81,(s*.8,-.6,0),.40),shard(Q_(.0985,.030,.225),Q_(.0850,-.045,.475),.022,82,(-s*.8,-.6,0),.40)],"b_cuff",f"shin.{n}")
        plates("Knee",[shard(Q_(.116,-.082,.525),Q_(.117,-.128,.675),.036,83,fr,.45)],"b_blade",f"shin.{n}"); plates("CalfFin",[shard(Q_(.119,.058,.350),Q_(.123,.150,.520),.026,84,(1,0,0),.26),shard(Q_(.120,.060,.270),Q_(.123,.128,.385),.018,85,(1,0,0),.26)],"b_blade",f"shin.{n}")
        plates("Instep",[shard(Q_(.1265,-.070,.052),Q_(.1205,.020,.178),.027,86,(0,-.75,.65),.42),shard(Q_(.1275,-.105,.036),Q_(.1255,-.040,.092),.024,87,(0,-.55,.83),.42)],"b_cuff",f"foot.{n}"); plates("HeelBlade",[shard(Q_(.120,.082,.135),Q_(.121,.165,.215),.018,88,(1,0,0),.35)],"b_blade",f"foot.{n}")
        plates("ToePlates",[shard(Q_(.125+(x_-.125)*.95,y_*.93,.026),Q_(.125+(x_-.125)*.45,y_*.55,.046),.0135,89+k,(0,0,1),.5) for k,(x_,y_) in enumerate(((.098,-.165),(.128,-.195),(.158,-.16)))],"b_cuff",f"toe.{n}",.0030)
        tc=[]
        for x_,y_ in((.098,-.165),(.128,-.195),(.158,-.16)): d_=V(x_-.125,y_+.045,0); d_/=np.linalg.norm(d_); q_=V(s*x_,y_,.014); d_[0]*=s; tc.append(horn([q_-d_*.012,q_+d_*.022+V(0,0,.010),q_+d_*.050+V(0,0,-.010)],.0115,9,8,.8,.12))
        m=merge(tc); o=obj(f"Fighter_B_ToeClaws.{n}",m[0],m[1],c,M["b_blade"]); attr(o,"along",m[2]*.9); rest(o); bind(o,arm,f"toe.{n}"); outline(o,.0028,ink); parts.append(o)
        def ring(name,a,b,t,r,bn,w=.018):
            a,b=V(*a),V(*b); d=(b-a)/np.linalg.norm(b-a); p=a+(b-a)*t; q=sweep([p-d*w,p-d*w*.6,p+d*w*.6,p+d*w],[r*.96,r*1.12,r*1.12,r*.96],28); o=obj(f"Fighter_B_{name}.{n}",q[0],q[1],c,M["b_cuff"]); attr(o,"along",q[2]); rest(o); m=o.modifiers.new("Bevel","BEVEL"); m.width=.002; m.segments=2; bind(o,arm,bn); outline(o,.0036,ink); parts.append(o)
        ring("Wristband",*BONES[f"fore.{n}"][:2],.95,.0245,f"fore.{n}"); ring("Ankleband",*BONES[f"shin.{n}"][:2],.93,.026,f"shin.{n}",.014)
        sp=[shard((s*.215,.025,1.575),(s*.325,.085,1.700),.034,4,(0,1,0),.35),shard((s*.235,.035,1.545),(s*.335,.090,1.600),.026,6,(0,1,0),.35)]; m=merge(sp); o=obj(f"Fighter_B_ShoulderBlade.{n}",m[0],m[1],c,M["b_blade"],False); attr(o,"along",m[2]); rest(o); bind(o,arm,f"clav.{n}"); outline(o,.0042,ink); parts.append(o)
    # breastplate mantle: overlapping wedges that rise to the shoulders, and four hip panels that hang free
    for s_,n in((1,"L"),(-1,"R")):
        W=[]; 
        for k,(a,b_,w) in enumerate((((.020,-.105,1.525),(.200,-.055,1.605),.040),((.018,-.112,1.480),(.175,-.085,1.560),.034),((.016,-.108,1.440),(.140,-.098,1.505),.026))): W.append(shard((s_*a[0],a[1],a[2]),(s_*b_[0],b_[1],b_[2]),w,k+30,(0,1,0),.35))
        for k,(a,b_,w) in enumerate((((.030,.115,1.560),(.200,.095,1.620),.038),((.028,.125,1.510),(.165,.115,1.560),.030))): W.append(shard((s_*a[0],a[1],a[2]),(s_*b_[0],b_[1],b_[2]),w,k+40,(0,1,0),.35))
        m=merge(W); o=obj(f"Fighter_B_Mantle.{n}",m[0],m[1],c,M["b_cuff"],False); attr(o,"along",m[2]); rest(o); v=o.modifiers.new("Bevel","BEVEL"); v.width=.002; v.segments=1; bind(o,arm,"chest"); outline(o,.0042,ink); parts.append(o)
        if s_>0:
            FB=[shard((0,-.088,1.110),(0,-.150,.720),.062,61,(0,1,0),.20),shard((.0,-.082,1.150),(.0,-.108,1.000),.050,62,(0,1,0),.3),shard((0,.105,1.090),(0,.160,.840),.055,63,(0,1,0),.2)]; m=merge(FB); o=obj("Fighter_B_Tasset",m[0],m[1],c,M["b_blade"],False); attr(o,"along",m[2]*.92); rest(o); bind(o,arm,"pelvis"); outline(o,.0042,ink); parts.append(o)
            SP=[shard((0,.100-.004*k,1.485-.062*k),(0,.155-.004*k,1.452-.062*k),.034-.002*k,70+k,(1,0,0),.7) for k in range(6)]; m=merge(SP); o=obj("Fighter_B_SpinePlates",m[0],m[1],c,M["b_cuff"],False); attr(o,"along",m[2]); rest(o); bind(o,arm,"spine"); outline(o,.0036,ink); parts.append(o)
        H=[shard((s_*.112,-.050,1.075),(s_*.150,-.085,.700),.050,51,(1,0,0),.22),shard((s_*.128,.045,1.075),(s_*.190,.085,.590),.056,52,(1,0,0),.22),shard((s_*.055,.115,1.060),(s_*.100,.210,.640),.046,53,(0,1,0),.22)]
        m=merge(H); o=obj(f"Fighter_B_HipPanels.{n}",m[0],m[1],c,M["b_blade"],False); attr(o,"along",m[2]*.92); rest(o); bind(o,arm,"pelvis"); outline(o,.0042,ink); parts.append(o)
    q=sweep([(0,.02,1.585),(0,.018,1.600),(0,.012,1.622),(0,.010,1.634)],[.058,.066,.062,.053],36); o=obj("Fighter_B_Collar",q[0],q[1],c,M["b_cuff"]); attr(o,"along",q[2]); rest(o); m=o.modifiers.new("Bevel","BEVEL"); m.width=.002; m.segments=2; bind(o,arm,"neck"); outline(o,.0036,ink); parts.append(o)
    g=shard((0,-.112,1.405),(0,-.112,1.490),.021,2,(0,1,0),.62,6); o=obj("Fighter_B_ChestCore",g[0],g[1],c,M["b_core"],False); attr(o,"along",g[2]); bind(o,arm,"chest"); outline(o,.0036,ink); parts.append(o)
    fin=merge([shard((0,1.44,1.24),(0,1.47,1.74),.052,3,(1,0,0),.16),shard((0,1.45,1.22),(0,1.66,1.56),.038,5,(1,0,0),.16),shard((0,1.42,1.18),(0,1.68,1.36),.028,6,(1,0,0),.16),shard((0,1.43,1.22),(0,1.31,1.50),.030,8,(1,0,0),.16)]); o=obj("Fighter_B_TailFin",fin[0],fin[1],c,M["b_blade"],False); attr(o,"along",fin[2]); rest(o); bind(o,arm,"tail5"); outline(o,.0042,ink); parts.append(o)
    aura(arm,fx,M)
    for n in "LR": ik(arm,f"fore.{n}",2,f"IK_hand.{n}"); ik(arm,f"shin.{n}",2,f"IK_foot.{n}")
    return arm,parts
def aura(arm,fx,M):
    """Sharp ribbons that coil round the hands and body."""
    def coil(name,ctr,axis,r0,r1,h,turns,w,bn,ph=0):
        x,y,z=frame(axis); n=90; X=[];F=[];T=[]
        for i in range(n):
            t=i/(n-1); a=ph+t*turns*2*math.pi; r=r0+(r1-r0)*t+.012*math.sin(a*2.3); p=V(*ctr)+z*h*(t-.5)+x*math.cos(a)*r+y*math.sin(a)*r; ww=w*math.sin(math.pi*t)**.7; X+= [p-z*ww,p+z*ww*.6]; T+= [t,t]
            if i<n-1: F.append((2*i,2*i+1,2*i+3,2*i+2))
        o=obj(name,X,F,fx,M["b_aura"]); attr(o,"along",T); attr(o,"across",[0,1]*n); bind(o,arm,bn)
    for s,n in((1,"L"),(-1,"R")):
        for k in range(2): coil(f"Fighter_B_AuraHand{k}.{n}",(s*.52,-.065,.95),(s*.05,-.03,-.095),.055+.02*k,.085+.02*k,.17,1.3,.012,f"hand.{n}",k*2.6)
    for k in range(3): coil(f"Fighter_B_PowerCoil{k}",(0,.05,1.15),(0,.05,1),.34+.05*k,.24+.05*k,1.5,1.5,.020,"spine",k*2.1)
