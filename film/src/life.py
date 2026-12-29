"""Life: how the bodies move between the big poses.
 run(rig,w,poser,f,...)  poser(f) -> dict(P=bone angles, loc, rot(3x3) or eul, sc, gaze, curl). Everything hanging off the body (tail, wing fingers, crest, legs in the air,
 fingers, toes) is a chain of small weights on springs, stepped 240 times a second from before the shot starts, so it lags, whips and settles by itself.
 flap()  one wing beat, folding on the way up and snapping open on the way down.   Flight()  turns a path into lean, bank and body lift."""
import math,numpy as np,bpy
from mathutils import Matrix,Vector,Euler,Quaternion
V=lambda *a:np.array(a,float); rad=math.radians
def ss(a,b,x): t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
# springs: (cycles per second, damping, weight, air drag) -------------------------------------------------------------------------
def _side(d): return {k+s:v for s in(".L",".R") for k,v in d.items()}
SPR=dict(A=dict(tail1=(3.3,.34,.10,.06),tail2=(2.5,.28,.16,.10),tail3=(1.9,.24,.20,.14),tail4=(1.55,.21,.22,.18),tail5=(1.3,.20,.22,.24),jaw=(6.5,.40,.10,0.),**_side({"web1":(4.0,.36,.06,.34),"web2":(4.3,.36,.06,.30),"web3":(4.6,.36,.06,.24),"web4":(5.0,.38,.06,.18),"fing1":(6.,.26,.2,.02),"fing2":(5.5,.25,.2,.02),"fing3":(5.8,.26,.2,.02),"toe":(5.,.3,.3,.02)})),
         B=dict(tail1=(2.9,.32,.06,.10),tail2=(2.2,.26,.10,.16),tail3=(1.7,.23,.12,.20),tail4=(1.4,.21,.12,.26),tail5=(1.2,.20,.10,.32),crest1=(5.2,.30,.03,.04),crest2=(4.0,.26,.04,.08),**_side({**{f"f{i}a":(10.5-.4*i,.50,.04,.01) for i in range(4)},**{f"f{i}b":(9.-.4*i,.42,.04,.01) for i in range(4)},"toe":(4.5,.3,.2,.02)})))
AIR=dict(A=_side({"thigh":(2.6,.36,.40,.05),"shin":(2.2,.30,.45,.06),"meta":(2.8,.28,.4,.04)}),B=_side({"thigh":(2.6,.40,.22,.05),"shin":(2.1,.32,.30,.06),"foot":(2.6,.28,.3,.04)}))
LIM=dict(web=34,fing=26,toe=32,jaw=9,tail=30,crest1=7,crest2=9,thigh=30,shin=34,meta=30,foot=34,f=34)
REST={}
def rest(arm):
    if arm.name not in REST:
        L=[]
        for b in sorted(arm.data.bones,key=lambda b:len(b.parent_recursive)): pa=b.parent.name if b.parent else None; L.append((b.name,pa,(b.parent.matrix_local.inverted()@b.matrix_local) if b.parent else b.matrix_local.copy(),b.length))
        REST[arm.name]=(L,{b.name:b.matrix_local.to_3x3() for b in arm.data.bones})
    return REST[arm.name]
CURL={}                                                             # knuckle line of each hand, in the resting body
for s,n in((1,"L"),(-1,"R")):
    for i in range(4): CURL[f"f{i}a.{n}"]=CURL[f"f{i}b.{n}"]=Vector((s*.45,.85,-.03)).normalized()*s
    CURL[f"tha.{n}"]=CURL[f"thb.{n}"]=Vector((s*.2,.3,-1.)).normalized()*s
    for i in(1,2,3): CURL[f"fing{i}.{n}"]=Vector((-1,0,0))
def rot2(a,b):
    a,b=Vector(a),Vector(b); return a.rotation_difference(b).to_matrix() if a.length>1e-9 and b.length>1e-9 else Matrix.Identity(3)
def slerp(R,t): return Quaternion().slerp(R.to_quaternion(),t).to_matrix()
def world(o): 
    R=o["rot"] if "rot" in o else Euler([rad(x) for x in o["eul"]]).to_matrix(); return Matrix.Translation(Vector(o["loc"]))@R.to_4x4()@Matrix.Scale(o.get("sc",1.),4),R
def fk(arm,o,w):
    """armature-space matrices; angles about the body's own axes, then curls, then the look of the head"""
    P=o["P"]; C=o.get("curl",{}); L,RR=rest(arm); W={}; T,R=world(o); D={}
    def go(G=None):
        for nm,pa,rel,_ in L:
            m=(W[pa]@rel) if pa else rel; e=P.get(nm); h=m.translation.copy(); r=m.to_3x3(); g=G and G.get(nm)
            if G and pa in D and nm not in ("neck1","neck2","neck","head"): pass
            if e is not None and (e[0] or e[1] or e[2]): r=(D[pa]@Euler([rad(x) for x in e]).to_matrix()@D[pa].inverted() if G and pa in D else Euler([rad(x) for x in e]).to_matrix())@r
            c=C.get(nm)
            if c: B=W[pa].to_3x3()@RR[pa].inverted(); r=(B@Matrix.Rotation(rad(c),3,CURL[nm])@B.inverted())@r
            if G:
                D[nm]=D.get(pa,Matrix.Identity(3))
                if g is not None: q=g@D[nm].inverted(); r=q@r; D[nm]=g
            W[nm]=Matrix.Translation(h)@r.to_4x4()
    go(); z=o.get("gaze")
    if z is not None:
        # turn neck and head so the face points at the target, keeping the crown up
        tgt,amt,up_,mx=(tuple(z)+(1.,.7,78))[:4] if len(z)<4 else z; Ri=R.inverted(); hd=W["head"]; fw=hd.to_3x3()@RR["head"].inverted()@Vector((0,-1,.02)); cu=hd.to_3x3()@RR["head"].inverted()@Vector((0,0,1)); p=T.inverted()@Vector(tgt)-hd.translation; p.normalize()
        u=(Ri@Vector((0,0,1)))*up_+cu*(1-up_); u=(u-p*u.dot(p)).normalized(); fr=lambda f,c:Matrix((f.cross(c),f,c)).transposed(); fw.normalize(); cu=(cu-fw*cu.dot(fw)).normalized(); Q=fr(p,u)@fr(fw,cu).inverted(); q=Q.to_quaternion(); 
        if q.w<0: q.negate()
        a=q.angle; a2=min(a,rad(mx))*amt; Q=Matrix.Rotation(a2,3,q.axis) if a>1e-5 else Matrix.Identity(3); G=dict(neck1=slerp(Q,.28),neck2=slerp(Q,.62),head=Q) if w=="A" else dict(chest=slerp(Q,.12),neck=slerp(Q,.5),head=Q); W.clear(); D.clear(); go(G)
    return W,T,R
CACHE={}; HIST={}                                                   # where head, tail tip and every burning bone were on each past frame
FB=('neck1','neck2','chest','spine','pelvis','tail1','tail2','tail3','tail4','tail5')
def remember(arm,key,g,o,W,R,p,names,w):
    T,_=world(o); h=arm.data.bones['head'].matrix_local; at={n:np.array(T@W[n].translation) for n in FB if n in W}; idx={n:i for i,n in enumerate(names)}
    for n in FB:
        if n in idx: at[n]=p[idx[n]].copy()
    HIST.setdefault(key,{})[round(g,3)]=dict(head=T@W['head']@h.inverted(),tip=p[idx['tail5']].copy(),at=at)
def run(arm,w,poser,f,key=None,air=False,pre=14,kick=(),stiff=1.,sub=8,off=()):
    """Pose the rig for frame f of the shot, with everything that hangs simulated from pre frames before the shot."""
    spr={**SPR[w],**(AIR[w] if air else {})}; spr={b:v for b,v in spr.items() if not any(b.startswith(o) for o in off)}; L,_=rest(arm); order=[(nm,pa) for nm,pa,_,_ in L if nm in spr]; par={nm:pa for nm,pa,_,_ in L}; ln={nm:l for nm,_,_,l in L}
    names=[n for n,_ in order]; idx={n:i for i,n in enumerate(names)}; anc=[]
    for n in names:
        q=par[n]
        while q and q not in idx: q=par[q]
        anc.append(idx[q] if q else -1)
    st=CACHE.get(key) if key else None
    if st is None or st["f"]>f+1e-6: st=None
    def frame(g):
        o=poser(g); W,T,R=fk(arm,o,w); sc=o.get("sc",1.); H=np.array([T@W[n].translation for n in names]); U=np.array([R@(W[n].to_3x3()@Vector((0,ln[n]*sc,0))) for n in names]); return o,W,R,H,U
    if st is None:
        fr=frame(-pre); st=dict(f=-pre,last=fr,p=fr[3]+fr[4],v=np.zeros_like(fr[3])); fr2=frame(-pre+1); st["v"]=((fr2[3]+fr2[4])-(fr[3]+fr[4]))*30.; HIST.pop(key,None); remember(arm,key,-pre,fr[0],fr[1],fr[2],st["p"],names,w)
    par_={n:np.array([spr[n][j] for n in names]) for j,n in enumerate("fzgd")}; W0=2*math.pi*par_["f"]*stiff; Z=par_["z"]; G=par_["g"]*9.81; DR=par_["d"]; lim=np.array([next(v for k_,v in LIM.items() if n.startswith(k_)) for n in names]); dt=1/30/sub
    while st["f"]<f-1e-6:
        g=min(st["f"]+1,f); a,b=st["last"],frame(g); Ha,Ua,Hb,Ub=a[3],a[4],b[3],b[4]; p,v=st["p"].copy(),st["v"].copy(); dts=dt*(g-st["f"])
        for kf,kv,*bn in kick:
            if st["f"]<kf<=g: v+=np.array([V(*kv)*(1. if not bn or n.startswith(tuple(bn[0])) else 0.)*(.5+.5*i/len(names)) for i,n in enumerate(names)])
        hp=None; vH=(Hb-Ha)/max(1e-6,(g-st["f"])/30)
        for q in range(sub):
            t=(q+1)/sub; H=Ha+(Hb-Ha)*t; U=Ua+(Ub-Ua)*t; hs=np.zeros_like(H); Q=[None]*len(names)
            for i,n in enumerate(names):
                j=anc[i]
                if j<0: h=H[i]; u=U[i]; Qp=None; vh=vH[i]
                else: Qp=Q[j]; h=hs[j]+Qp@(H[i]-H[j]); u=Qp@U[i]; vh=v[j]*.85+vH[i]*.15
                l=np.linalg.norm(U[i]); tg=h+u; w0=W0[i]; vv=v[i]; ac=w0*w0*(tg-p[i])-2*Z[i]*w0*(vv-vh)-DR[i]*vv*np.linalg.norm(vv)*.45; ac[2]-=G[i]
                vv=vv+ac*dts; q_=p[i]+vv*dts; d=q_-h; d/=np.linalg.norm(d)+1e-9; u_=u/l; c=float(np.clip(d@u_,-1,1)); an=math.acos(c)
                if an>rad(lim[i]): ax=np.cross(u_,d); ax/=np.linalg.norm(ax)+1e-9; th=rad(lim[i]); d=u_*math.cos(th)+np.cross(ax,u_)*math.sin(th); vv=vv*.6+vh*.4
                q_=h+d*l; v[i]=vv-(d*((vv-vh)@d)); p[i]=q_; hs[i]=h; M=np.array(rot2(u_,d)); Q[i]=M@Qp if Qp is not None else M
        st=dict(f=g,last=b,p=p,v=v,Q=Q); remember(arm,key,g,b[0],b[1],b[2],p,names,w)
    if "Q" not in st: st["Q"]=[np.eye(3)]*len(names)
    if key: CACHE[key]=st
    o,W1,R=st["last"][:3]; Ri=R.inverted(); W={}; DV={}
    for nm,pa,rel,_ in L:
        h=(W[pa]@rel).translation if pa else rel.translation; dv=DV.get(pa); 
        if nm in idx: dv=Ri@Matrix(st["Q"][idx[nm]].tolist())@R
        DV[nm]=dv; r=W1[nm].to_3x3(); W[nm]=Matrix.Translation(h)@((dv@r) if dv is not None else r).to_4x4(); m0=(W[pa]@rel) if pa else rel; arm.pose.bones[nm].matrix_basis=m0.inverted()@W[nm]
    arm.rotation_mode="XYZ"; arm.location=Vector(o["loc"]); arm.rotation_euler=R.to_euler(); arm.scale=(o.get("sc",1.),)*3; bpy.context.view_layer.update(); return o
# ------------------------------------------------------------------ the wing beat
DOWN=.40                                                            # share of the beat spent pushing down
def flap(ph,amp=1.,glide=0.,tuck=0.,flare=0.,bank=0.):
    """bone angles of both wings. ph counts beats. glide holds them open, tuck folds them for a dive, flare spreads them to brake."""
    p=ph%1.; 
    if p<DOWN: t=p/DOWN; t=t*t*(3-2*t); a=-46+t*94; fold=max(0,1-p/.06)*.12-.10*math.sin(min(1,p/.22)*math.pi); sw=12-30*t; px=12*math.sin(t*math.pi)
    else: t=(p-DOWN)/(1-DOWN); e=t*t*(3-2*t); a=48-e*94; fold=math.sin(min(1,t*1.12)*math.pi)**.75 if t*1.12<1 else 0.; sw=-18+30*e+14*math.sin(t*math.pi); px=-16*math.sin(t*math.pi)
    k=dict(a=a*amp,sw=sw*amp,px=px*amp,fold=fold*min(1,amp*1.1)); mix=lambda q,b,t:{n:q[n]*(1-t)+b[n]*t for n in q}
    k=mix(k,dict(a=-12.,sw=4.,px=0.,fold=.05),glide); k=mix(k,dict(a=30.,sw=62.,px=18.,fold=.92),tuck); k=mix(k,dict(a=-24.,sw=-26.,px=-20.,fold=-.14),flare); P={}
    for s,n in((1,"L"),(-1,"R")):
        a=k["a"]+bank*s; f=k["fold"]; P[f"wing1.{n}"]=(k["px"],s*a,s*k["sw"]); P[f"wing2.{n}"]=(0,s*(-6+58*f),s*24*f)
        for i,(y,z) in enumerate(((62,10),(40,8),(18,4),(-4,2))): P[f"web{i+1}.{n}"]=(0,s*y*f,s*z*f)
    return P
def _bob():
    t=np.linspace(0,1,400,endpoint=False); L=np.where(t<DOWN,np.sin(np.clip(t/DOWN,0,1)*math.pi)**1.2,0.)-.10*np.where(t>DOWN,np.sin((t-DOWN)/(1-DOWN)*math.pi),0); a=L/L.mean()-1; v=np.cumsum(a)/400; v-=v.mean(); z=np.cumsum(v)/400; return z-z.mean(),v
BOB=_bob()
def bob(ph,T,k=1.): return float(np.interp(ph%1.,np.linspace(0,1,400,endpoint=False),BOB[0],period=1.))*9.81*T*T*k   # metres the body rises and sinks in each beat
# ------------------------------------------------------------------ flight along a path
class Path:
    """Smooth curve through (frame,(x,y,z)) with continuous speed and acceleration."""
    def __init__(s,K):
        s.t=np.array([q[0] for q in K],float); s.y=np.array([q[1] for q in K],float); n=len(K); h=np.diff(s.t); A=np.zeros((n,n)); r=np.zeros((n,3)); A[0,0]=A[-1,-1]=1
        for i in range(1,n-1): A[i,i-1]=h[i-1]; A[i,i]=2*(h[i-1]+h[i]); A[i,i+1]=h[i]; r[i]=6*((s.y[i+1]-s.y[i])/h[i]-(s.y[i]-s.y[i-1])/h[i-1])
        s.m=np.linalg.solve(A,r); s.h=h
    def __call__(s,f,d=0):
        if f<s.t[0] or f>s.t[-1]: e=s.t[0] if f<s.t[0] else s.t[-1]; v=s(e,1); return s(e)+v*(f-e) if d==0 else v if d==1 else V(0,0,0)
        i=min(len(s.h)-1,max(0,np.searchsorted(s.t,f)-1)); h=s.h[i]; a,b=s.t[i+1]-f,f-s.t[i]; m0,m1,y0,y1=s.m[i],s.m[i+1],s.y[i],s.y[i+1]
        if d==0: return m0*a**3/(6*h)+m1*b**3/(6*h)+(y0/h-m0*h/6)*a+(y1/h-m1*h/6)*b
        if d==1: return -m0*a*a/(2*h)+m1*b*b/(2*h)-(y0/h-m0*h/6)+(y1/h-m1*h/6)
        return m0*a/h+m1*b/h
def attitude(v,a,face,s0=3.5,s1=11.,mx=.80,drag=.55,lean=1.):
    """Body axes from speed v and acceleration a (m/s). Upright when it hangs in the air, stretched along the path when it is fast, tipped into every turn, thrown back when it brakes."""
    a=V(*a); n_=np.linalg.norm(a); a=a*min(1,8.5/(n_+1e-9)); a[2]=max(a[2],-2.); up=V(0,0,9.81)+a*lean+v*V(1,1,.15)*drag; up/=np.linalg.norm(up); sp=np.linalg.norm(v); s=ss(s0,s1,sp)*mx; vh=v/(sp+1e-9); b=up*(1-s)+vh*s; b/=np.linalg.norm(b); fh=V(*face); fh=fh/np.linalg.norm(fh); fc=fh*(1-s)+(-up)*s+vh*.25*s; fc=fc-b*(fc@b); fc/=np.linalg.norm(fc); y=-fc; x=np.cross(y,b); return Matrix((x,y,b)).transposed()
def steady(fn,f,w=3):
    """a heavy body turns slowly: blend its axes over a few frames"""
    q=None
    for i,k_ in enumerate((-w,-w/2,0,w/2,w)):
        r=fn(f+k_).to_quaternion(); q=r if q is None else q.slerp(r if q.dot(r)>=0 else -r,1/(i+1))
    return q.to_matrix()
def seat(R,com,piv,sc): return V(*com)-np.array(R)@(V(*piv)*sc)                                     # where the feet-origin goes so that the body turns about its middle
# ------------------------------------------------------------------ the hand that holds the camera
def _n(i,j): x=math.sin(i*127.1+j*311.7+11.3)*43758.5453; return (x-math.floor(x))*2-1
def noise(t,j): i=math.floor(t); u=t-i; u=u*u*u*(u*(u*6-15)+10); return _n(i,j)*(1-u)+_n(i+1,j)*u
def hand(F,slow=1.,fine=1.):
    """(x,z,roll) as a share of the picture: a slow drift like breathing, plus a tiny tremor"""
    return tuple(slow*.0135*(noise(F/26.,j)+.4*noise(F/11.,j+7))+fine*.0016*noise(F/2.2,j+20) for j in(1,2))+((slow*.55*noise(F/31.,3)+fine*.05*noise(F/2.6,4)),)
