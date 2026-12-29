"""The moving film. Every shot = a storyboard picture (board.py) as its key moment, plus motion into and out of it.
FR=a,b,c or FR=0-1259 picks film frames; SCALE, SPP, OUTF as elsewhere."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import shots as sh, board as bd
from board import *
from mathutils import Euler
S.eevee.shadow_resolution_scale=.5; paint.build()
for o in bpy.data.objects:                                       # posing moves bones only; meshes are evaluated once, at render
    if o.type=="MESH" and o.name.startswith("Fighter_"): o.hide_viewport=True
k=0; n=1; F=0; SP={}; DL={"A":V(0,0,0),"B":V(0,0,0)}
# ------------------------------------------------------------------ time
EZ=dict(io=lambda t:t*t*(3-2*t),out=lambda t:1-(1-t)**3,**{"in":lambda t:t**2.6},lin=lambda t:t,hold=lambda t:0.,back=lambda t:1+2.4*(t-1)**3+1.4*(t-1)**2)
def mix(a,b,t):
    if isinstance(a,dict): return {q:mix(a.get(q,(0,0,0)),b.get(q,(0,0,0)),t) for q in {**a,**b}}
    if isinstance(a,(tuple,list,np.ndarray)): return tuple(x+(y-x)*t for x,y in zip(a,b))
    return a+(b-a)*t
def at(keys,f,i=1,d=0.):
    """Value of keyed list at frame f. key=(frame,value,...,ease of the move that arrives here)."""
    if not keys: return d
    g=lambda q:q[i] if len(q)>i and not isinstance(q[i],str) else d
    if f<=keys[0][0]: return g(keys[0])
    for p,q in zip(keys,keys[1:]):
        if f<=q[0]: return mix(g(p),g(q),EZ[q[-1] if isinstance(q[-1],str) else "io"]((f-p[0])/(q[0]-p[0])))
    return g(keys[-1])
def env(name,d=1.): v=SP.get(name); return d if v is None else at(v,k,1,0.)
def rnd(i): return (math.sin(i*127.1+11.3)*43758.5)%1.
def grow(j,r=.3): return 1-math.exp(-max(j,0)*r)
def shake():
    x=z=r=0.
    for f,a,d in SP.get("shake",()):
        j=k-f
        if 0<=j<d*2.2: e=a*math.exp(-j*2.6/d); x+=e*(-1)**j*(1-.3*rnd(F)); z+=e*(-1)**(j//2)*.8*(1-.4*rnd(F+9)); r+=e*22*(-1)**j*.5
    return x,z,r
# ------------------------------------------------------------------ poses, with drag on tails, wings and heads
LAG=dict(tail1=1.,tail2=2.,tail3=3.2,tail4=4.4,tail5=5.6,head=.6,neck2=.4,crest1=1.2,crest2=2.); LAG.update({b+s:v for s in(".L",".R") for b,v in dict(wing1=1.6,wing2=2.8,web1=2.8,hand=.4,fing1=.5,fing2=.5,fing3=.5,meta=.6,foot=.6).items()})
REST={}
def fastpose(arm,P,loc,rot,scale):
    if arm.name not in REST: REST[arm.name]=[(b.name,b.parent.name if b.parent else None,b.matrix_local.copy(),(b.parent.matrix_local.inverted()@b.matrix_local) if b.parent else b.matrix_local.copy()) for b in sorted(arm.data.bones,key=lambda b:len(b.parent_recursive))]
    W={}
    for nm,pa,ml,rel in REST[arm.name]:
        m0=(W[pa]@rel) if pa else rel; m=m0; e=P.get(nm)
        if e is not None and any(e): h=m0.translation.copy(); m=Matrix.Translation(h)@Euler([rad(x) for x in e]).to_matrix().to_4x4()@Matrix.Translation(-h)@m0
        W[nm]=m; pb=arm.pose.bones[nm]; pb.matrix_basis=m0.inverted()@m
    arm.location=loc; arm.rotation_euler=[rad(r) for r in rot]; arm.scale=(scale,)*3; bpy.context.view_layer.update()
def place(rig,w,base_,loc,yaw,extra,rx,ry,sc):
    keys=SP.get(w); f=k if SP.get("ones") else k//2*2; P={**base_,**extra}
    if keys:
        for b in set().union(*[q[1].keys() for q in keys]):
            d=at([(q[0],q[1].get(b,(0,0,0)))+((q[-1],) if isinstance(q[-1],str) else ()) for q in keys],f-LAG.get(b,0)); P[b]=tuple(x+y for x,y in zip(P.get(b,(0,0,0)),d))
        D=V(*at(keys,f,2,(0,0,0))); R=at(keys,f,3,(0,0,0))
    else: D=V(0,0,0); R=(0,0,0)
    if not SP.get("freeze"):                                     # never a switched-off statue: breath, tail and wing sway
        g=(F//2*2)*.105; a=SP.get("alive",1.); s=1 if w=="A" else -1
        for b,x,y,z in(("chest",1.5*math.sin(g),0,0),("spine",.8*math.sin(g-.5),0,0),("head",1.2*math.sin(g-1.1),0,1.2*math.sin(g*.6)),("tail1",0,0,3*math.sin(g*.8)),("tail2",0,0,5*math.sin(g*.8-.8)),("tail3",2*math.sin(g),0,7*math.sin(g*.8-1.6)),("tail4",0,0,8*math.sin(g*.8-2.4)))+((("wing1.L",0,-2.5*math.sin(g*.9),0),("wing1.R",0,2.5*math.sin(g*.9),0)) if w=="A" else (("arm.L",.8*math.sin(g-.7),0,0),("arm.R",.8*math.sin(g-.9),0,0))): P[b]=tuple(p+a*q for p,q in zip(P.get(b,(0,0,0)),(x,y,z)))
        if w=="B" and SP.get("hover",True): D=D+V(0,0,.028*math.sin(g*.7))
    j=SP.get("tremble"); 
    if j and w in j[2] and j[0]<=k<=j[1]: D=D+V((-1)**k*.012,0,(-1)**(k//2)*.008)
    DL[w]=D; fastpose(rig,P,V(*loc)+D,(rx+R[0],ry+R[1],yaw+R[2]),sc)
def setA(p,loc,yaw=60,extra={},rx=0,ry=0): place(A,"A",sh.Apose[p],loc,yaw,extra,rx,ry,sh.SA)
def setB(p,loc,yaw=-60,extra={},rx=0,ry=0): place(B,"B",sh.Bpose[p],loc,yaw,extra,rx,ry,1.)
def put(rig,bone,target,end="tail"):
    d=V(*target)+DL["A" if rig is A else "B"]-V(*wp(rig,bone,end)); rig.location+=Vector(d); bpy.context.view_layer.update()
def look(pos,to,mm=50,roll=0):
    c=SP.get("cam"); x,z,r=shake(); q=wob(); dp=V(*at(c,k,1,(0,0,0))) if c else V(0,0,0); da=V(*at(c,k,2,(0,0,0))) if c else V(0,0,0); dm=at(c,k,3,0.) if c else 0.; dr=at(c,k,4,0.) if c else 0.
    sc=.035*np.linalg.norm(V(*pos)-V(*to)); sh.look(V(*pos)+dp+V(x*sc+q[0],0,z*sc+q[1]),V(*to)+da+V(x*sc*1.3+q[0]*.4,0,z*sc*1.3),mm+dm,roll=roll+dr+r)
def wob(): a=0 if SP.get("freeze") or SP.get("locked") else .012; return a*math.sin(F*.13),a*math.sin(F*.097+2)
# ------------------------------------------------------------------ eyes that open and close
EYE={}; SKIN=next(o for o in bpy.data.objects if o.name.startswith('Fighter_B_') and 'Head' in o.name and o.type=='MESH').data.materials[0] if any('Fighter_B_' in o.name and 'Head' in o.name for o in bpy.data.objects) else None
for o in bpy.data.objects:
    if "_Eye." in o.name:
        N_=len(o.data.vertices); X=np.empty(N_*3); o.data.vertices.foreach_get("co",X); X=X.reshape(-1,3); s=1 if o.name.endswith("L") else -1; u=V(*(Euler([rad(q) for q in((-20,s*8,-s*20) if "_A_" in o.name else (0,-s*28,s*30))]).to_matrix()@Vector((0,0,1)))); EYE[o.name]=(o,X.copy(),X.mean(0),u,o.data.materials[0])
def lids(w,v):
    for nm,(o,X,c,u,m) in EYE.items():
        if f"_{w}_" not in nm: continue
        h=(X-c)@u; o.data.vertices.foreach_set("co",(X-np.outer(h*(1-(max(v,.11) if v>.14 or w=="A" else 1.)),u)).ravel()); o.data.materials[0]=m if v>.14 else flat("050508",None,0.,0) if w=="A" else SKIN; o.data.update()
        if w=="B" and v<=.14 and B.location.y>-100:
            q=(X-np.outer(h*.90,u)-c)*np.array([1.04,1.,1.])+c+V(0,-.0065,-.002)+np.outer(-26*(X[:,0]-c[0])**2,-u)*-.55; me=o.data.copy(); me.vertices.foreach_set("co",q.ravel()); me.materials.clear(); me.materials.append(flat("1A1230",None,0.,0)); me.update(); l=bpy.data.objects.new("Lash",me); FX.objects.link(l); l.visible_shadow=False; hb=B.pose.bones["head"]; l.matrix_world=B.matrix_world@hb.matrix@B.data.bones["head"].matrix_local.inverted()
# ------------------------------------------------------------------ dragon's own flames
FLM=[]
for o in bpy.data.collections["Fighter_A_FX"].objects:
    if o.name.startswith("Fighter_A_Flame"):
        N_=len(o.data.vertices); X=np.empty(N_*3); o.data.vertices.foreach_get("co",X); a=np.empty(N_); o.data.attributes["along"].data.foreach_get("value",a); FLM.append((o,X.reshape(-1,3).copy(),a))
def fire():
    f=0 if SP.get("freeze") else F//2*2; lag=env("drag",.10); s=env("burn",1.)
    for o,X,a in FLM:
        w=a**1.6; ph=X[:,1]*3.1+X[:,2]*2.3+f*1.9; D=np.stack([np.sin(ph)*.11,lag+np.cos(ph*1.3)*.08,-abs(lag)*.35+np.sin(ph*.7+1)*.10],1)*w[:,None]; o.data.vertices.foreach_set("co",(X+D).ravel()); o.data.update()
        if "burn" in SP: o.hide_render=s<.15
# ------------------------------------------------------------------ effects that live in time
TW=lambda:0 if SP.get("freeze") else F//2                         # new drawing every second frame
_flame=sh.flame; TPL={}
def flame(b,d,L,w,seed,up=(0,0,1),**kw):
    """Each tongue is born at the source, travels, thins and dies; its shape is swapped every two frames."""
    s=env("fire",1.)*env("lite",1.)**.5
    age=(TW()*.17+rnd(seed*3+1))%1.; q=(seed*7+TW())%14
    if q not in TPL: X,f_,al=_flame((0,0,0),(0,0,1),1.,.16,q+3); TPL[q]=(np.asarray(X),f_,al)
    X,f_,al=TPL[q]; x,y,z=frame(d,up); sz=max(.02,s)*(.35+.9*math.sin(math.pi*min(.97,age+.12))**.8); ww=w/.16*sz; LL=L*sz; o=V(*b)+z*L*.55*(age-.35)*s
    return o+np.outer(X[:,0]*ww,x)+np.outer(X[:,1]*ww,y)+np.outer(X[:,2]*LL,z),f_,al
def shard(a,b,w,seed=0,**kw):
    """Streaks flow along their own direction."""
    a,b=V(*a),V(*b); fl=SP.get("flow",1.6); ph=0. if SP.get("freeze") else ((k*SP.get("flowv",.09)+rnd(seed+5))%1.-.5); a,b=a+(b-a)*ph*fl,b+(b-a)*ph*fl
    if "boom" in SP and k<SP["boom"]: w*=.001
    return sh.shard(a,b,w,seed,**kw)
def burst(c,r0,r1,m_,mat,seed=2,w=.06,flatten=None,name="Burst"):
    g=1.
    if "boom" in SP:
        j=k-SP["boom"]
        if j<0 or j>SP.get("bl",9): return
        g=(.45+.75*grow(j+1,.7))*(1. if j<4 else .80**(j-3)); w=w*(1.25 if j<3 else 1.)
    g*=max(.05,env("lite",1.)); return sh.burst(c,r0*g,r1*g,m_,mat,seed+TW()%7,w,flatten,name)
def j_(): return k-SP["boom"] if "boom" in SP else None
def stones(ctr,rd,m_,seed,s0=.03,s1=.25,hollow=0.,mat=None):
    Q=np.random.default_rng(seed); j=j_(); fz=SP.get("freeze")
    for i in range(m_):
        d=Q.normal(size=3); d/=np.linalg.norm(d); s=s0+(s1-s0)*Q.random()**2.4; q=hollow+(1-hollow)*Q.random()**.6; r=Q.random(3)*6.28
        if j is not None and j<0: continue
        o=real.chunk(FX,"Stone",i+seed,s)
        if j is None: t=0 if fz else k; o.location=V(*ctr)+d*V(*rd)*q+V(.03*math.sin(t*.08+i),0,SP.get("lift",.008)*t*(.5+rnd(i))); o.rotation_euler=r+t*.04*(d)
        else: g=grow(j+.6,.23); o.location=V(*ctr)+d*V(*rd)*q*(.18+1.25*g*(.7+.6*rnd(i)))+V(0,0,-SP.get("grav",.0035)*j*j); o.rotation_euler=r+d*(j*.16)
def slab(p,s,rot,seed,edge=None):
    j=j_(); p=V(*p); rot=V(*rot)
    if j is not None and max(s)<1.2 and not edge:
        if j<0 and "near" not in SP: return
        c=V(*SP.get("bc",tuple(p))); j=max(j,0); p=c+(p-c)*(.25+1.0*grow(j+.6,.22))+V(0,0,-.004*j*j) if "bc" in SP else p; rot=rot+V(.13,.09,.05)*j
    if edge: t=at(SP.get("slabs"),k,1,1.) if SP.get("slabs") else 1.; p=p*t+V(*SP["slab0"](p))*(1-t) if "slab0" in SP else p; rot=rot+V(.05,.08,.03)*k
    return bd_slab(p,s,tuple(rot),seed,edge)
def shockring(p,r,wd,c,a=.8,seed=2):
    j=j_()
    if j is None: return bd_ring(p,r,wd,c,a,seed)
    if j<0: return
    g=grow(j+1,SP.get("rv",.11)); al=a*math.exp(-j*SP.get("rd",.055))
    if al>.03: return bd_ring(p,r*(.12+1.35*g),wd*(1+.6*g),c,al,seed)
def mist(p,w,h,c="5B6E8C",a=.5,seed=1,sc=.35):
    j=j_(); q=V(*p)+V(.006*(0 if SP.get("freeze") else k),0,0)
    if j is not None and SP.get("dust"):
        if j<0: return
        g=.35+.8*grow(j+1,.18); w,h,a=w*g,h*g,a*math.exp(-j*.02)
    return bd_mist(q,w,h,c,a,seed,sc)
def glow(p,r,c,a=.8,q=2.2):
    l=env("lite",1.)*(1. if SP.get("freeze") else .94+.12*rnd(TW()+int(r*100))); return bd_glow(p,max(.01,r*(.6+.4*l)),c,min(1,a*l),q) if l>.03 else None
def pt(p,c,e,r=.4,shd=False): return bd_pt(p,c,e*env("lite",1.)*(1. if SP.get("freeze") else .92+.16*rnd(TW()*3+int(abs(p[0])*10))),r,shd)
def trail(P,w,c,core):
    t=SP.get("trail"); 
    if t:
        hd=EZ["out"](min(1,max(0,(k-t[0])/(t[1]-t[0])))); tl=EZ["in"](min(1,max(0,(k-t[0]-t[2])/(t[1]-t[0])))) if len(t)>2 else 0.
        if hd-tl<.04: return
        m_=len(P); P=[V(*x) for x in P]; ip=lambda u:P[int(u*(m_-1))]*(1-(u*(m_-1))%1)+P[min(m_-1,int(u*(m_-1))+1)]*((u*(m_-1))%1); P=[ip(u) for u in np.linspace(tl,hd*.999,20)]
    bd_trail(P,w,c,core)
def bands(ctr,ax,r,m_,c="9440FF",seed=1,brk=0.,w=.035):
    t=SP.get("band"); f=1.
    if t:
        if k<t[0] or (len(t)>2 and k>t[2]): return
        f=1+1.1*(1-EZ["out"](min(1,(k-t[0])/max(1,t[1]))))
    if "boom" in SP and brk:
        j=k-SP["boom"]
        if j<0: brk=0.
        elif j>10: return
        else: brk=.2+1.8*grow(j+1,.25); w*=.88**j
    return bd_bands(ctr,ax,r*f,m_,c,seed+(TW()//2)%3,brk,w)
def speedlines(t,m_=90,inner=.42,mat=None,d=.6,seed=3,w=.030,side=0): return sh.speedlines(t,m_,inner,mat,d,seed+TW(),w,side)
def stream(pts,w0,w1,m_,mat,seed=1,L=.9,name="Stream",spread=.5,fade=False):
    g=at(SP.get("jet"),k,1,1.) if SP.get("jet") else 1.
    if name=="Bent": g=at(SP.get("bent"),k,1,1.) if SP.get("bent") else g
    if g<.05: return
    if g<1: P=[V(*p) for p in pts]; m2=len(P)-1; u=g*m2; i=min(int(u),m2-1); P=P[:i+1]+[P[i]*(1-(u-i))+P[i+1]*(u-i)]; pts=P if len(P)>2 else [P[0],(P[0]+P[-1])/2,P[-1]]; m_=max(8,int(m_*g))
    return sh.stream(pts,w0,w1,m_,mat,seed,L,name,spread,fade)
def wall(c,nr,r,seed=1,broken=0.,hit=None):
    g=at(SP.get("wall"),k,1,1.) if SP.get("wall") else 1.
    if "brk" in SP: broken=at(SP["brk"],k); hit=hit if broken>.05 else None
    return sh.wall(c,nr,max(.2,r*g),seed,broken,hit) if g>.05 else None
def orb(p,r): return bd_orb(p,r*max(.05,env("lite",1.)*(.95+.1*rnd(TW()))))
def rocks(c,rd,m_,seed,a=.04,b=.3,name="Debris"): return sh.rocks(c,V(*rd)*(.35+.9*grow(max(0,k-SP.get("rk",0))+1,.3)),m_,seed,a,b,name)
KEEPW=[None]
def rain(seed,lean=-.34,dens=1.,near=1.,pull=None,push=None,col=("7F9AC4","B4CBEC","CFE2FF"),bubble=None,speed=1.,faces=()):
    """Three depths of rain that really falls. Near drops are thin and soft and never cross a face."""
    show(Rain=False); speed=at(SP["rs"],k) if "rs" in SP else speed; dens*=env("rain",1.); 
    if dens<=.01: return
    lean=lean+env("lean",0.); tx=cam.data.sensor_height/2/cam.data.lens; asp=1080/1920; mw=np.array(cam.matrix_world); rt,up,bk=mw[:3,0],mw[:3,1],mw[:3,2]; cl=mw[:3,3]; iw=np.array(cam.matrix_world.inverted()); wd=iw[:3,:3]@V(0,0,-1); dn=rt*wd[0]+up*wd[1]; dn=dn/np.linalg.norm(dn) if np.linalg.norm(dn)>.25 else -up; vx,vy=float(dn@rt),float(dn@up); f2=V(lean+vx,vy,0)[:2]; f2/=np.linalg.norm(f2)
    pc=lambda q:(lambda c:np.array([c[0]/-c[2]/(tx*asp),c[1]/-c[2]/tx,-c[2]]))(iw[:3,:3]@V(*q)+iw[:3,3])
    fc=[(pc(q)[:2],r) for q,r in list(faces)+[(wp(r_,"head"),rr) for r_,rr in((A,.95),(B,.42)) if r_.location.y>-100 for rr in[rr]]]
    for nm,m_,d0,d1,L,w,hx,al,sp in(("Far",520,9,20,.055,.00070,col[0],.30,.075),("Mid",170,4.2,9,.105,.00095,col[1],.24,.15),("Near",int(13*near),1.4,2.8,.26,.0017,col[2],.085,.30)):
        N_=int(m_*dens); Q=np.random.default_rng(900+seed*3+len(nm)); 
        if N_<1: continue
        d=d0+(d1-d0)*Q.random(N_); u=Q.random(N_)*2.6; v=Q.random(N_)*2.6; g1=Q.random(N_); fall=(0 if SP.get("freezeall") else F)*sp*speed*(.85+.3*g1); u=(u+fall*f2[0]/asp)%2.6-1.3; v=(v+fall*f2[1])%2.6-1.3; dx=np.full(N_,f2[0]); dy=np.full(N_,f2[1]); ok=np.ones(N_,bool); LL=L*(.6+.9*g1)*max(.12,min(1.3,speed**.5))
        for q_,sg in((pull,-1),(push,1)):
            if q_ is None or nm=="Near": continue
            c=pc(q_[0]); s=np.stack([(u-c[0])*asp,v-c[1]],1); rr=np.linalg.norm(s,axis=1)+1e-6; R_=q_[1]/(tx*c[2]); b=np.minimum(1,q_[2]*env("lite",1.)*np.exp(-(rr/R_)**2)); dx=dx*(1-b)+s[:,0]/rr*sg*b*1.4; dy=dy*(1-b)+s[:,1]/rr*sg*b*1.4
        if bubble is not None:
            c=pc(bubble[0]); rr=np.hypot((u-c[0])*asp,v-c[1]); ok&=rr>bubble[1]/(tx*c[2])
        if nm!="Far":
            for c,r_ in fc: ok&=~((np.hypot((u-c[0])*asp,v-c[1])<r_*.55/(tx*max(1.,d0+1))) if nm=="Mid" else (np.hypot((u-c[0])*asp,v-c[1])<.34))
        h=np.hypot(dx,dy)+1e-9; dx,dy=dx/h,dy/h; X=[]; U,W_=u*tx*asp*d,v*tx*d; l=LL*tx*d; ww=w*tx*d*(.7+.7*g1); px,py=-dy,dx
        def P3(a,b): return cl+np.outer(a,rt)+np.outer(b,up)-np.outer(d,bk)
        a=P3(U-dx*l-px*ww*.15,W_-dy*l-py*ww*.15); b=P3(U-dx*l+px*ww*.15,W_-dy*l+py*ww*.15); c=P3(U+dx*l+px*ww,W_+dy*l+py*ww); e=P3(U+dx*l-px*ww,W_+dy*l-py*ww); I=np.where(ok)[0]
        if not len(I): continue
        X=np.stack([a[I],b[I],c[I],e[I]],1).reshape(-1,3); o=obj("Rain"+nm,X,[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(I))],FX,flat(hx,al,1.,0),False); o.visible_shadow=False
def hung(ctr,rd,m_,seed,s=.010,fall=0.,push=0.,shiver=0.):
    """Rain that has stopped in the air. fall lets go of it, push throws it outward."""
    Q=np.random.default_rng(seed); P=[]
    for i in range(m_):
        q=Q.normal(size=3); q=q/np.linalg.norm(q)*Q.random()**.4; z=q*V(*rd); p=V(*ctr)+z*(1+push*(.6+rnd(i)))+V(0,0,-fall*(.8+.4*rnd(i))); p=p+V(math.sin(F*1.9+i)*shiver,0,math.cos(F*2.3+i)*shiver); s2=s*(.6+.8*rnd(i+3)); e=1+min(6,abs(fall)*5+push*4); d=V(0,0,1) if not push else z/np.linalg.norm(z); P.append(sh.shard(p-d*s2*.8*e,p+d*s2*1.6*e,s2*.42,i,flat=1.))
    return fobj("Hung",merge(P),flat("DCEBFF",None,1.,0))
fc_=bd.flamecone
def flamecone(tip,tail,*a,**q): d=DL['A'] if SP.get('cone') else V(0,0,0); return fc_(V(*tip)+d,V(*tail)+d,*a,**q)
bd.flamecone=flamecone
_sky=paint.sky
def sky(gap=(0,.99,.16),st=1.,size=1.,tint=(1,1,1),power=1.,flash=0.,drift=0.,air=(.022,.034,.060)): return _sky(gap,st*env("gap",1.),size*env("gaps",1.),tint,power,flash,drift+F*.0045,air)
_rf=real.flash
def rflash(v): _rf(v*env("lite",1.))
BWF=[True]
def bw_on(g="w"):
    if BWF[0]: return bd_bw(g)
    SP["nolines"]=1; ice(); sky((.0,.985,.17),1.2,1.1); pt((-4.4,5,1),BL,1300); pt((4.5,5,1),VI,1300); rain(12,-.5,.8,.5)
def solid(r,c): return bd_solid(r,c) if BWF[0] else None
sl_=speedlines
def spl(*a,**q): return None if SP.get("nolines") else sl_(*a,**q)
for nm in("slab","shockring","mist","glow","pt","trail","bands","orb","bw_on","solid"): globals()["bd_"+dict(shockring="ring",bw_on="bw").get(nm,nm)]=getattr(bd,nm)
_wl=world.lights
def wl(*a): return _wl(*a) if BWF[0] or not SP.get("nolines") else _wl((.1,.7,-.7),(-.85,.5,-.05),(.85,.5,-.05))
world.lights=wl; paint.sky=sky; real.flash=rflash; sh.flame=flame; sh.wp.__globals__["put"]=put
for nm,f_ in dict(setA=setA,setB=setB,put=put,look=look,aim2=look,flame=flame,shard=shard,burst=burst,stones=stones,slab=slab,shockring=shockring,mist=mist,glow=glow,pt=pt,trail=trail,bands=bands,speedlines=spl,stream=stream,wall=wall,orb=orb,rocks=rocks,rain=rain,bw_on=bw_on,solid=solid).items(): setattr(bd,nm,f_); globals()[nm]=f_
aim2=look
def purge():
    for me in [m for m in bpy.data.meshes if m.users==0 and not m.name.startswith("Chunk")]: bpy.data.meshes.remove(me)
    for m in [m for m in bpy.data.materials if m.users==0 and m.name.startswith("Card")]: bpy.data.materials.remove(m)
    for l in [l for l in bpy.data.lights if l.users==0]: bpy.data.lights.remove(l)
from film_shots import SEG                                        # needs everything above
def seg_of(f): return next(s for s in SEG if s[1]<=f<=s[2])
def render(f,out,W,spp):
    global k,n,F,SP; import film_shots as fs
    nm,a,b,fn,spec=seg_of(f); F=f; k=f-a; n=b-a+1; SP={**spec}; BWF[0]=True
    if "bw" in spec: BWF[0]=k>=spec["bw"]
    if "bw" in spec and BWF[0]: q=spec.get("bwd",4); k=spec["bw"]+(k-spec["bw"])//q*q; F=a+k                                     # held drawing
    if "fz" in spec and spec["fz"][0]<=k<=spec["fz"][1]: SP["freeze"]=1; kk=k; k=spec["fz"][0]
    S.render.resolution_x,S.render.resolution_y=1080,1920; lids("A",1.); lids("B",1.); fn()
    if "eyeA" in SP: lids("A",at(SP["eyeA"],k))
    if "eyeB" in SP: lids("B",at(SP["eyeB"],k))
    fire(); k=f-a; S.render.resolution_x,S.render.resolution_y=int(1080*W)//2*2,int(1920*W)//2*2; S.eevee.taa_render_samples=spp; S.render.filepath=out; bpy.ops.render.render(write_still=True); S.render.resolution_x,S.render.resolution_y=1080,1920
if __name__=="__main__":
    pass
