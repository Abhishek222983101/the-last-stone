"""THE DUEL: the whole 42 s film, 41 story shots, in the storm canyon.
FR=0-1259 SCALE SPP STEP OUTF SKIP: see docs/CODE-MAP.md. Shots live in duel1..4.py, the tools they share live here."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,time,traceback
from test1 import *
import test1 as TT, film_shots as fs, canyon, mats as mats_
M=mats_.get(); ROCK=TT.M_["rock"]=next((m for n,m in M.items() if "rock" in n.lower() or "stone" in n.lower()),None) or flat("3A4152")
canyon.install(film); WZ=canyon.WZ; SA=sh.SA; LOTUS={**sh.Bpose["stand"],**fs.LOTUS}; CX,CY,CZ=fs.CX,fs.CY,fs.CZ; STK=V(CX,CY,CZ); SEAT=V(*fs.SEAT); LAND=V(-1.55,.75,.02)
W2="F0DCFF"; B2="DDF4FF"; world=film.world
def nm(): return film.seg_of(film.CF)[0]
def cl(x,a=0.,b=1.): return min(b,max(a,x))
def dec(j,t): return math.exp(-j/t) if j>=0 else 0.
def E3(f,a,b,e="io"): return ez(a,b,f,e)
# ------------------------------------------------------------------ actors
def pose_(w,b): return dict((sh.Apose if w=="A" else sh.Bpose)[b]) if isinstance(b,str) else dict(b)
def act(w,base_,K=(),loc=((0,(0,0,0)),),rot=((0,(0,0,0)),),gaze=None,curl=None,wing=None,br=1.,t=None,jit=None,over=None):
    """A living body: base pose + keyed changes + breath. loc = where the feet are when it stands upright, rot turns it about its middle."""
    sc=SA if w=="A" else 1.; piv=PA if w=="A" else PB; Z={**pose_(w,base_),**(over or {})}
    if wing: Z={b:v for b,v in Z.items() if not b.startswith(("wing","web"))}
    lo=loc if callable(loc) else (lambda g:at(loc,g,1,(0,0,0))); ro=rot if callable(rot) else (lambda g:at(rot,g,1,(0,0,0))); o1=0. if w=="A" else 1.3
    def P(f):
        g=t(f) if t else f; F=film.F-film.k+g; s=math.sin(F*.19+o1); D=[Z,keyed(K,g) if K else {},{"chest":(-1.8*s*br,0,0),"spine":(-.8*s*br,0,0),"clav.L":(0,-1.6*s*br,0),"clav.R":(0,1.6*s*br,0),"head":(.9*br*math.sin(F*.19-.9+o1),0,1.1*br*math.sin(F*.11+.5)),"tail1":(0,0,3*br*math.sin(F*.09+o1)),"tail3":(0,0,5*br*math.sin(F*.09-1.+o1))}]
        if wing: q=dict(wing(g)); D.append(flap(q.pop("ph",0.),**q))
        if jit: D.append(jit(g))
        R=Euler([rad(x) for x in ro(g)]).to_matrix(); return dict(P=add(*D),loc=seat(R,V(*lo(g))+V(0,0,piv[2]*sc),piv,sc),rot=R,sc=sc,gaze=gaze(g) if gaze else None,curl=curl(g) if curl else {})
    return P
RIG=lambda w:A if w=="A" else B
def fkp(w,o,bone,off=(0,0,0),end=1.):
    """where a joint is, without touching the scene"""
    W,T,R=life.fk(RIG(w),o,w); l=RIG(w).data.bones[bone].length; return V(*(T@(W[bone]@Vector((off[0],l*end+off[1],off[2])))))
def feet(P,w,spot,wt=lambda f:1.,xy=1.):
    """keeps the soles where they belong while the body moves above them"""
    def Q(f):
        o=P(f); a=wt(f)
        if a<=0: return o
        W,T,R=life.fk(RIG(w),{**o,"gaze":None},w); e=[V(*(T@(W[n]@Vector((0,RIG(w).data.bones[n].length,0))))) for n in("toe.L","toe.R")]; s=V(*(spot(f) if callable(spot) else spot)); m=(e[0]+e[1])/2; return {**o,"loc":V(*o["loc"])+V((s[0]-m[0])*xy,(s[1]-m[1])*xy,s[2]-min(e[0][2],e[1][2]))*a}
    return Q
def reach(P,w,bone,tgt,wt=lambda f:1.,off=(0,0,0)):
    """moves the whole body so that one joint touches a point"""
    def Q(f): o=P(f); a=wt(f); return o if a<=0 else {**o,"loc":V(*o["loc"])+(V(*(tgt(f) if callable(tgt) else tgt))-fkp(w,o,bone,off))*a}
    return Q
def arm(P,w,S_,tgt,wt=lambda f:1.,bone=None,off=(0,0,0),it=6):
    """bends one arm so that the hand (or a finger) goes to a point; the body stays where it is"""
    bone=bone or f"hand.{S_}"; C={}
    def Q(f):
        o=P(f); a=wt(f)
        if a<=.01: return o
        kk=round(f,3)
        if kk not in C:
            q=np.zeros(4); T=V(*(tgt(f) if callable(tgt) else tgt)); G=lambda q:fkp(w,{**o,"P":add(o["P"],{f"arm.{S_}":tuple(q[:3]),f"fore.{S_}":(q[3],0,0)})},bone,off)
            for _ in range(it):
                e0=G(q); r=T-e0
                if np.linalg.norm(r)<.006: break
                J=np.stack([(G(q+2.*e)-e0)/2. for e in np.eye(4)],1); q=q+np.clip(J.T@np.linalg.solve(J@J.T+2e-6*np.eye(3),r),-28,28)
            C[kk]=np.clip(q,-120,120)
        q=C[kk]*a; return {**o,"P":add(o["P"],{f"arm.{S_}":tuple(q[:3]),f"fore.{S_}":(q[3],0,0)})}
    return Q
PO={}
def dragon(P,face_="glare",fire=1.,jaw=1.,fwd=0.,suck=0.,near=1.,smoke=1.,air_=False,kick=(),eye=0.,f=None,tail=1.,stiff=1.):
    k=film.k if f is None else f; key_=nm()+"A"+"ga"[bool(air_)]; run(A,"A",P,k,key_,air=air_,kick=kick,stiff=stiff); PO["A"]=P; face.apply("A",faceat(face_,film.k) if isinstance(face_,(list,tuple)) else FA(face_) if isinstance(face_,str) else face_,FX); 
    if fire>.02: air.fire2(key_,k,fire)
    if jaw>.02 or fwd>.02: air.jaw(key_,k,jaw,smoke,fwd,suck,near,tail*min(1,fire))
    if eye: air.eyes(key_,k,"A","FF3B2A","FFC2A8",eye)
def calm(P,face_="calm",air_=False,kick=(),eye=0.,f=None,stiff=1.):
    k=film.k if f is None else f; key_=nm()+"B"+"ga"[bool(air_)]; run(B,"B",P,k,key_,air=air_,kick=kick,stiff=stiff); PO["B"]=P; face.apply("B",faceat(face_,film.k) if isinstance(face_,(list,tuple)) else FB(face_) if isinstance(face_,str) else face_,FX)
    if eye: air.eyes(key_,k,"B","A866FF","F0DCFF",eye)
def glider(path,face_to,K=(),base_="stand",gaze=None,curl=None,mx=.8,over=None,roll=lambda f:0.):
    """the calm one flying: leans into its speed, no wings"""
    Z={**pose_("B",base_),**(over or {})}
    def P(f):
        R=steady(lambda g:life.attitude(path(g,1)*30,path(g,2)*900,face_to(g),mx=mx,s0=3.),f); r=roll(f)
        if r: R=R@Euler((0,rad(r),0)).to_matrix()
        s=math.sin((film.F-film.k+f)*.19); return dict(P=add(Z,keyed(K,f) if K else {},{"chest":(-1.8*s,0,0)}),loc=seat(R,path(f),PB,1.),rot=R,gaze=gaze(f) if gaze else None,curl=curl(f) if curl else {})
    return P
def lt(P,e=1.,n=.0): return P
def curlB(L=20,R=20,sp=5.,th=10): return lambda f:{**{f"f{i}{q}.{s}":(v+sp*i)+4*math.sin(f*.17+i*.9+(s=="R")) for s,v in(("L",L),("R",R)) for i in range(4) for q in "ab"},f"tha.L":th,f"tha.R":th}
def headA(q=(0,-.60,2.80)): return V(*headpt(A,q))
def headB(q=(0,-.06,1.86)): return V(*headpt(B,q))
def tipof(w,bone,end="tail"): return V(*wp(RIG(w),bone,end))
def swipe(w,bones,span=2.6,wd=.05,c="19A8FF",core="E0F8FF",f=None,n=12,amt=1.):
    """the path a claw or a hand has just cut through the air"""
    f=film.k if f is None else f; P=PO[w]
    if amt<=.05: return
    O=[P(f-span*(1-i/(n-1))) for i in range(n)]
    for b in bones:
        L=[fkp(w,o,b) for o in O]
        if sum(np.linalg.norm(y-x) for x,y in zip(L,L[1:]))<.25: continue
        film.bd_trail(L,wd*amt,c,core)
def stretch(w,bones,a):
    for b in bones: RIG(w).pose.bones[b].scale=(1/math.sqrt(a),a,1/math.sqrt(a))
    bpy.context.view_layer.update()
# ------------------------------------------------------------------ the place
def scene(gap=(0,.985,.2),st=1.15,size=1.,k_=(-.35,.55,-.75),b=(.9,.3,.1),v=(-.9,.3,.1),cold=.6,bolt=None,tint=(1,1,1)):
    paint.sky(gap,st,size,tint); key(k_,b,v); fl=air.weather(bolt); ice((.05,-.9,-.45),cold+1.8*fl); return fl
def out(rn=(41,-.24,1.,.7),walls=(420,420),wy=6.5,wz=-1.6,bub=None,pull=None,push=None,speed=1.,**q):
    if walls: canyon.walls(*walls,y=wy,z=wz)
    haze()
    if rn: rain(rn[0],gl_(rn[1]),rn[2],rn[3],pull,push,bubble=bub,speed=speed)
    canyon.live(film,**q)
def haze():
    """thick air at the far end of the canyon, where the floor stops"""
    o=obj("HazeEnd",[(-30,46,-6.5),(30,46,-6.5),(30,46,.6),(-30,46,.6)],[(0,1,2,3)],FX,flat("16314F",None,1.,0),False); o.visible_shadow=False; film.bd_mist((0,41,-2.2),13,3.4,"1D4265",.9,31+film.F*.004,.25)
def veil(c,a,d=.32):
    """the whole picture under one colour: the flash of a big hit, or thick dust"""
    if a<.02: return
    tx=cam_.data.sensor_height/2/cam_.data.lens*d*1.3; mw=cam_.matrix_world; q=[mw@Vector((x*tx,y*tx,-d)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; o=obj("Veil",[tuple(p) for p in q],[(0,1,2,3)],FX,flat(c,None if a>.97 else round(a*25)/25,1.,0),False); o.visible_shadow=False
def split(cl_,cr=None,x=0.,y=6.,rays=None,q=None,sd=1):
    """one or two flat walls of pure colour behind the fighters, meeting on the line x; rays = darker wedges painted on them that point at q"""
    for i,(c,a,b) in enumerate(((cl_,-60,x),(cr,x,60)) if cr else ((cl_,-60,60),)):
        o=obj(f"Split{i}",[(a,y,-30),(b,y,-30),(b,y,40),(a,y,40)],[(0,1,2,3)],FX,flat(c,None,1.,0),False); o.visible_shadow=False
        if not rays: continue
        Q=np.random.default_rng(sd+i); X=[];T=[]
        for n in range(44):
            t=6.283*(n+.8*Q.random())/44; w=.012+.045*Q.random()**2; r=1.9+1.5*Q.random(); s=math.cos(t)
            if cr and s*(1 if i else -1)<.03: continue
            k_=len(X); X+=[(q[0]+s*r,y-.04,q[2]+math.sin(t)*r)]+[(q[0]+math.cos(t+e)*24,y-.04,q[2]+math.sin(t+e)*24) for e in(-w,w)]; T.append((k_,k_+1,k_+2))
        o=obj(f"SplitRays{i}",X,T,FX,flat(rays[i],None,1.,0),False); o.visible_shadow=False
def webrim(a):
    """how much coloured light the wing skin takes on its edges (.80 as built). Changes the loaded material only, never the file"""
    nt=bpy.data.materials["A_WingWeb"].node_tree
    for n in nt.nodes:
        if n.type=="LIGHT_INFO" or n.bl_idname=="ShaderNodeLightInfo":
            for l in n.outputs["Color"].links:
                t=l.to_node
                if t.type=="MIX":
                    s=[i for i in t.inputs if i.name.startswith("Factor") and i.enabled and not i.is_linked]
                    if s: s[0].default_value=a
                elif t.type=="VECT_MATH" and t.operation=="SCALE": t.inputs["Scale"].default_value=.75*a/.80
# ------------------------------------------------------------------ what a blow does
def hit(q,j,r=.6,c="v",n=22,sd=4,w=.030,gl=1.):
    """star of light at the point of contact, dead within six frames"""
    if not 0<=j<7: return
    m=M["fx_violet"] if c=="v" else film.M_FL if c=="b" else flat("FFFFFF",None,1.,0); q=V(*q); e=EZ["out"](min(1,j/4)); burst(q+V(0,.10,0),r*(.12+.22*j/2),r*(.55+.95*e),n,m,sd,w*max(.06,1-j/6.),(0,1,0)); glow(q+V(0,-.10,0),r*(1.+.2*j)*math.exp(-j/3.)*(.4+.6*gl),("E9D8FF" if c=="v" else "D6F0FF") if gl>.9 else "8A3CFF" if c=="v" else "2E9BFF",.8*math.exp(-j/2.4),1.6); glow(q+V(0,-.14,0),r*.42*math.exp(-j/2.),"FFFFFF",.95*math.exp(-j/2.),1.3)
def chunks(c,n,sd,j,v=6.,s=(.04,.22),up=.5,sp=1.,g=9.8,bias=(0,0,0),r0=.2,drag=.35,floor=None,near=None):
    """broken rock on real falling curves"""
    if j<0: return
    Q=np.random.default_rng(sd); t=j/30.; k1=(1-math.exp(-drag*t*3))/(drag*3)
    for i in range(n):
        d=Q.normal(size=3)*V(1,.7,1)*sp+V(0,0,up)+V(*bias); d/=np.linalg.norm(d)+1e-9; a=Q.random(4); vv=d*v*(.35+.9*a[0]); p=V(*c)+d*r0*a[1]+vv*k1-V(0,0,.5*g*t*t); 
        if p[2]<(WZ if floor is None else floor)-.05: continue
        o=real.chunk(FX,"Chunk",i+sd,(s[0]+(s[1]-s[0])*a[2]**2.6)*(1. if near is None else cl(1-(near-p[1])/3.,.16,1.))); o.location=p; o.rotation_euler=Q.random(3)*6.28+Q.normal(size=3)*t*7
def puff(c,j,w,h,col="6F80A2",a=.8,sd=1,rise=.02,life_=26.,g=.2,sc=.6):
    if j<0: return
    e=1-math.exp(-(j+1)*g); al=a*max(0,1-j/life_)
    if al>.03: film.bd_mist(V(*c)+V(0,0,rise*j),w*(.25+.9*e),h*(.25+.9*e),col,al,sd+j*.03,sc)
def wring(q,j,R=3.,a=1.,life_=20):
    """rings running out over the water: thin, a little uneven, broken in places, gone quickly"""
    if not 0<=j<life_: return
    X=[];Q=[]; m=220; e=(1-j/life_)**1.5
    for z,(dl,w) in enumerate(((0,.026),(3,.016),(6,.010))):
        r=R*(1-math.exp(-max(0,j-dl)*.13))+.05
        if j<dl: continue
        b=len(X); w=w*e*(1+r*.22)
        for i in range(m):
            t=i/m*6.283; rr=r*(1+.011*math.sin(2*t+1.3+z*1.9)+.007*math.sin(3*t+.6+z*2.7)+.004*math.sin(5*t+z*4.1+j*.08)); ww=w*max(.04,.50+.38*math.sin(2*t+.4+z*2.2)+.30*math.sin(5*t+1.1+z*3.1)+.14*math.sin(9*t+z)); X+=[(q[0]+math.cos(t)*(rr-ww*.5),q[1]+math.sin(t)*(rr-ww*.5),WZ+.012),(q[0]+math.cos(t)*(rr+ww*.5),q[1]+math.sin(t)*(rr+ww*.5),WZ+.012)]
        Q+=[(b+2*i,b+2*i+1,b+(2*i+3)%(2*m),b+(2*i+2)%(2*m)) for i in range(m)]
    if X: o=obj("WRing",X,Q,FX,flat("A9D2F2",round(max(.04,.46*a*e**.6)*25)/25,1.,0),False); o.visible_shadow=False
def drops(L,name,col="CFE6FA",al=.85,rnd_=.35):
    """water in the air: L = (place, velocity, size). Most are short uneven drops drawn out along their path, some are round beads"""
    P=[];B=[];S_=[]
    for i,(p,d,s) in enumerate(L):
        v=np.linalg.norm(d)+1e-9; u=(i*.6180339)%1.
        if u<rnd_: B.append(p); S_.append(s*(.55+.7*((i*.7548)%1.)))
        else: l=s*(1.3+.42*min(v,7.)*((i*.5698)%1.)); P.append(sh.shard(p-d/v*l*.6,p+d/v*l,s*(.55+.55*((i*.3247)%1.)),i,flat=.85))
    if P: fobj(name,merge(P),flat(col,al,1.,0)).visible_shadow=False
    if B:                                                              # real round beads: facing discs with a small bright glint
        R_=np.array(cam_.matrix_world.to_3x3()); x,y,z=R_[:,0],R_[:,1],R_[:,2]; C=[(math.cos(i*.6283),math.sin(i*.6283)) for i in range(10)]; X=[p+(x*a+y*b)*r for p,r in zip(B,S_) for a,b in C]; o=obj(name+"Bead",X,[tuple(range(10*i,10*i+10)) for i in range(len(B))],FX,flat("9CC6E8",round(al*.8,2),1.,0),False); o.visible_shadow=False
        X=[p+z*.004+(x*(a*.42-.28)+y*(b*.42+.28))*r for p,r in zip(B,S_) for a,b in C]; o=obj(name+"Glint",X,[tuple(range(10*i,10*i+10)) for i in range(len(B))],FX,flat("F2FAFF",None,1.,0),False); o.visible_shadow=False
def splash(q,j,R=1.,H=2.,n=90,sd=1,col="BFDDF5",life_=22,lean=(0,0)):
    """crown of water: short uneven drops, round beads and a light mist, thrown up and falling back"""
    if not 0<=j<life_: return
    Q=np.random.default_rng(sd); L=[]; t=(j+.6)/30.; g=9.8; f_=1-.55*j/life_
    for i in range(int(n*1.5)):
        a=Q.random(5); th=a[0]*6.283; vz=math.sqrt(2*g*H)*(.22+.80*a[1]**1.3); vr=R*(.9+2.4*a[2]); z=vz*t-.5*g*t*t
        if z<0: continue
        L.append((V(q[0],q[1],WZ)+V(math.cos(th),math.sin(th)*.8,0)*(.30*R*a[4]+vr*t)+V(lean[0]*t,lean[1]*t,z),V(math.cos(th)*vr+lean[0],math.sin(th)*vr*.8+lean[1],vz-g*t),(.010+.026*a[3]**2.2)*f_*(.7+.3*H)*min(1.,.45+.2*j)))
    drops(L,"Splash_",col)
    puff((q[0],q[1]+.12,WZ+.10+.16*H),j,1.7*R,.62*H,"86A9CC",.34,sd,.006,life_*.8,.35)
    wring(q,j,R*2.6,1.,life_)
def spray(q,j,d=(0,0,1),r=.6,n=44,sd=3,col="CFE4FA",life_=13,w=.011,sp=.55,mist_=.5):
    """a wet, heavy blow: water and grit torn off the point of contact along the direction of the hit, no star"""
    if not 0<=j<life_: return
    Q=np.random.default_rng(sd); d=V(*d); d=d/np.linalg.norm(d); t=(j+.6)/30.; P=[]
    for i in range(n):
        o=Q.random(4); u=d+Q.normal(size=3)*V(sp,sp*.7,sp); u/=np.linalg.norm(u); v=r*(4.+10.*o[0]**1.5); p=V(*q)+u*(.05*r+v*(1-math.exp(-5*t))/5.)-V(0,0,4.9*t*t); dv=u*v*math.exp(-5*t)-V(0,0,9.8*t); s=np.linalg.norm(dv); l=(.016+.013*s)*(.5+o[1]); P.append(sh.shard(p-dv/s*l,p+dv/s*l*.7,w*(.35+1.5*o[2]**2)*(1-.75*j/life_),i,flat=.8))
    fobj("Spray_",merge(P),flat(col,None,1.,0)).visible_shadow=False
    if mist_>0: puff(V(*q)+d*r*.25+V(0,.1,0),j,2.4*r,1.6*r,"7C9CC6",mist_,sd,.012,15)
def wipe(u,sd=5,ang=.62):
    """a sheet of river water thrown right across the lens. u 0-1 it covers the picture, 1-2 it runs off the other side; never flat, never a fade"""
    if not 0<u<2: return
    q=.34; hh=cam_.data.sensor_height/2/cam_.data.lens*q; mw=np.array(cam_.matrix_world); a=(math.cos(ang),math.sin(ang)); b=(-a[1],a[0]); lo,hi=-1.22,1.22; Q=np.random.default_rng(sd)
    W=lambda s,v,dz=0.: tuple(mw[:3,3]+mw[:3,:3]@V((a[0]*s+b[0]*v)*hh,(a[1]*s+b[1]*v)*hh,-q+dz))
    jag=lambda v,i,F_: .26*noise(v*1.7+i*7.3,81)+.17*noise(v*5.3+i*3.1+F_*.25,82)+.42*max(0.,noise(v*15.+i*5.+F_*.1,83))**2+.30*max(0.,noise(v*37.+i*9.,84))**2
    front=lo+(hi-lo)*1.12*min(u,1.06); tail=lo-.42+(hi-lo+.95)*max(0.,u-.90)/1.0
    for i,(c,al,lead,lag) in enumerate((("9FBEDF",.30,.20,.24),("5F83AF",.62,.09,.13),("34527D",None,-.03,.04),("1C3050",None,-.20,-.08))):      # thin foam runs ahead, the dark heavy water follows
        X=[];Y=[]; m=300
        for j_ in range(m+1):
            v=-1.7+3.4*j_/m; f1=front+lead+jag(v,i,film.F); f0=(tail-lag+jag(v+5.,i,film.F)) if u>.90 else lo-1.; f1=max(f1,f0+.0005); X+=[W(f0,v,i*.0006),W(f1,v,i*.0006)]
        Y=[(2*j_,2*j_+1,2*j_+3,2*j_+2) for j_ in range(m)]; o=obj(f"Wipe{i}",X,Y,FX,flat(c,al,1.,0),False); o.visible_shadow=False
    P=[[],[],[]]                                                      # streaks inside the sheet and drops thrown ahead of it
    for i in range(620):
        o=Q.random(6); v=-1.6+3.2*o[0]; s=lo-.3+(hi-lo+.6)*((o[1]+u*(.9+.8*o[2]))%1.); f1=front+jag(v,1,film.F)-.02; f0=tail+jag(v+5.,1,film.F) if u>.90 else lo-2
        if not f0<s<f1: continue
        l=.10+.50*o[3]**1.6; wd=.0012+.0058*o[4]**3; dz=.0032; b_=len(P[i%3]); P[i%3].append([W(s-l,v,dz),W(s,v-wd,dz),W(min(s+l*.35,f1+.02),v,dz),W(s,v+wd,dz)])
    for i in range(190):
        o=Q.random(5); v=-1.6+3.2*o[0]; s=front+.12+.70*o[1]**2; r_=.0022+.0085*o[2]**3
        if u<1.05: P[0].append([W(s-r_*(2+5*o[3]),v,.003),W(s,v-r_,.003),W(s+r_*1.2,v,.003),W(s,v+r_,.003)])
    for c,p in zip(("C9DEF4","5E84B4","101F38"),P):
        if p: o=obj("WipeS",[x for y in p for x in y],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(p))],FX,flat(c,None,1.,0),False); o.visible_shadow=False
def beads(c,n,sd,j,v=3.,s=(.004,.012),col="8FE0FF",life_=16,g=3.,sp=(1,.6,1),bias=(0,0,0)):
    if not 0<=j<life_: return
    Q=np.random.default_rng(sd); t=j/30.; air.dots([V(*c)+(Q.normal(size=3)*V(*sp)+V(*bias))*v*(1-math.exp(-t*4))/4.-V(0,0,.5*g*t*t) for i in range(n)],[(s[0]+(s[1]-s[0])*Q.random())*max(.08,1-j/life_) for i in range(n)],flat(col,None,1.,0))
# ------------------------------------------------------------------ violet power
def power(p,a=1.,r=.12,sd=0,n=5):
    """mind-force gathered at a hand: hot core, soft bloom, thin arcs that jump round it"""
    if a<=.03: return
    p=V(*p); F=film.F; f_=.9+.18*math.sin(F*1.9+sd)+.1*rnd(F+sd); glow(p,r*3.4*(.5+.5*a),"8A2BFF",.55*a*f_); glow(p+V(0,-.02,0),r*1.5*(.5+.5*a),"B985FF",.75*a*f_,1.8); glow(p+V(0,-.03,0),r*.62*(.6+.4*a),"F6EAFF",.98*a,1.4); pt(p+V(-.02,-.25,.05),VI,24*a*f_)
    Q=np.random.default_rng(int(F//2)*7+sd+70000)
    for i in range(int(n*a+.5)): th=Q.random()*6.28; e=Q.random()*2.2+.8; R_=r*(1.5+1.2*Q.random()); u=Q.normal(size=3); u/=np.linalg.norm(u); x,y,_=frame(u); film.bd_ribbon if False else ribbon([p+(x*math.cos(th+e*t)+y*math.sin(th+e*t))*R_*(1+.10*Q.normal()) for t in np.linspace(0,1,9)],.006+.006*a,flat("D9B8FF",None,1.,0),.5)
def grit(c,rd,n,sd,lift=.02,s=(.01,.045),t0=0.,spin=.09,amp=1.):
    """small stones that float up for the mind-force"""
    k=film.k-t0
    if k<0 or n<1: return
    Q=np.random.default_rng(sd); X=[]
    for i in range(n):
        o=Q.random(7); u=max(0,k-5*o[3]); p=V(*c)+V(*rd)*(V(o[0],o[1],o[2])*2-1)+V(.03*math.sin(film.F*.08+i),0,lift*u*(.5+o[4])+.03*math.sin(film.F*.11+i*2)); r=(s[0]+(s[1]-s[0])*o[5]**2)*amp*min(1,u/4+.1); a=i*2.1+film.F*spin*(1+o[0]); X.append((np.array(life.rot2((0,0,1),(math.sin(a),math.cos(a*1.3),math.sin(a*.7)+.2)))@(sh.shard((0,0,-r),(0,0,r*1.2),r*.85,i,flat=.8)[0]).T).T+p)
    F0=sh.shard((0,0,-1),(0,0,1),1,0)[1]; m=len(X[0]); obj("Grit",np.concatenate(X),[tuple(v+m*i for v in q) for i in range(len(X)) for q in F0],FX,ROCK,False)
def grip(c,ax,r,n,a=1.,brk=0.,sd=3,w=.045):
    """hoops of force round a body"""
    if a>.05: film.bd_bands(V(*c),ax,r*(1+.03*math.sin(film.F*1.3)),n,"9440FF",sd+film.F//3%3,brk,w*a)
def beam(J,q,amt=1.,w0=.09,w1=.30,fan=1.,n=15,m=26,sd=1,heat=1.,up=.6,R_=1.,ang=(0,6.283)):
    """blue fire from the jaw to a point: ropes of flame that twist and run, a white heart, and petals thrown back where it is stopped"""
    if amt<.04: return
    J,q=V(*J),V(*q); F=film.F; Q=np.random.default_rng(sd); d=q-J; L=np.linalg.norm(d); u=d/L; x,y,_=frame(u); P=[]; C=[]; T=np.linspace(0,amt,16); g=.9+.12*math.sin(F*1.7)+.08*rnd(F)
    wv=lambda t,p:(x*noise(t*L*1.1-F*.52+p,71)+y*noise(t*L*1.1-F*.52+p,72))*(.03+.16*t)*heat
    for i in range(n):
        o=Q.random(5); a0=o[0]*6.283; rr=(.25+.85*o[1]); pts=[J+d*t+(x*math.cos(a0+t*2.4-F*.11)+y*math.sin(a0+t*2.4-F*.11))*(w0+(w1-w0)*t**.8)*rr*g+wv(t,o[2]*30) for t in T]; rad_=[max(.004,(.35+.9*t)*w1*.42*(.65+.6*o[3])*(.8+.6*noise(t*L*1.7-F*.75+i*5,73))*min(1,(1-(j/15.)**4)+.05)*min(1.,.35+j*.22)) for j,t in enumerate(T)]; X=sweep(pts,rad_,8,.75); P.append((X[0],X[1],.10+.55*X[2]))
    X=sweep([J+d*t+wv(t,4.)*.5 for t in T],[(w0*.55+w1*.34*t)*g*(1+.18*math.sin(t*19-F*1.3)) for t in T],10); C.append(X)
    if amt>=.97 and fan>.05:
        for i in range(m):
            o=Q.random(6); a=ang[0]+(ang[1]-ang[0])*(i+.6*o[0])/m+.12*math.sin(F*.3+i); ln=(.75+.75*o[1])*(.72+.45*noise(F*.31+i*3.,74))*fan; e=x*math.cos(a)+y*math.sin(a); S_=np.linspace(0,1,11); pts=[q-u*.03+e*(.10+1.15*s_**.75*ln)*R_+u*(.05+1.05*s_**1.7*ln)+V(0,0,up*s_*s_*ln)+(x*noise(s_*3.2-F*.42+i*7,75)+y*noise(s_*3.2-F*.42+i*7,76))*.20*s_*ln for s_ in S_]; X=sweep(pts,[max(.004,.105*(.6+.8*o[2])*(1-s_**1.6)*(.45+1.3*min(1,s_*2.6))*fan**.5) for s_ in S_],8,.7); P.append((X[0],X[1],.12+.88*X[2]))
    fobj("Beam",merge(P),film.M_FL).visible_shadow=False; fobj("BeamCore",merge(C),flat("EAF9FF",None,1.,0)).visible_shadow=False
    for t in(.12,.45,.8): 
        if t<amt: glow(J+d*t+V(0,.25,0),(.55+.7*t)*(w1/.3)*g,BL,.34*heat)
def lick(P,r,ph,F):
    """a flame that is thin at both ends"""
    n=len(P); return sweep(P,[max(.0012,r*(.55+.9*math.sin(min(1.,(i/(n-1)+.10)*1.5)*math.pi*.62))*min(1.,(i+.15)/2.6)**.8*(1-(i/(n-1))**1.5)*(.80+.45*noise((F-i*.8)*.33+ph,51))) for i in range(n)],8,.66)
def vflame():
    """the same flame as the dragon's, in violet"""
    m=bpy.data.materials.get("V_Flame")
    if not m:
        m=film.M_FL.copy(); m.name="V_Flame"; m.use_fake_user=True; C={(.01,.392):(.155,.014,.90),(.114,.687):(.27,.055,1.),(.745,.939):(.50,.22,1.),(.005,.144):(.050,.003,.34)}
        for n in m.node_tree.nodes:
            for s in n.inputs:
                if s.type=="RGBA":
                    for q,c in C.items():
                        if abs(s.default_value[0]-q[0])+abs(s.default_value[1]-q[1])<.004: s.default_value=(*c,1); break
    return m
def blaze(c,d,L=2.,R_=.6,n=40,a=1.,w=.10,sd=1,mat=None,spread=.35,curl_=.0,sq=(1,1),name="Blaze",r0=.35):
    """a body of flame that streams one way: tongues leave a ring round c and run along d"""
    if a<.04: return
    c,d=V(*c),V(*d); d=d/np.linalg.norm(d); x,y,_=frame(d,(0,0,1) if abs(d[2])<.9 else (0,1,0)); Q=np.random.default_rng(sd); F=film.F; P=[]; T=np.linspace(0,1,11)
    for i in range(n):
        o=Q.random(6); an=o[0]*6.283; r=R_*(r0+(1-r0)*o[1]**.5); ln=L*(.45+.8*o[2])*a*(.78+.36*noise(F*.34+i*3.1,74)); b=c+x*math.cos(an)*r*sq[0]+y*math.sin(an)*r*sq[1]-d*(.25*o[3])*L*.4
        pts=[b+d*ln*s_+(x*math.cos(an+curl_*s_)+y*math.sin(an+curl_*s_)-x*math.cos(an)-y*math.sin(an))*r*.8+(x*math.cos(an)*sq[0]+y*math.sin(an)*sq[1])*spread*s_**1.4*ln*.4+(x*noise(s_*3-F*.44+i*5,75)+y*noise(s_*3-F*.44+i*5,76))*.22*s_*ln**.7 for s_ in T]; P.append(lick(pts,w*(.55+.9*o[4])*a**.5,i*3.,F))
    fobj(name,merge(P),mat or film.M_FL).visible_shadow=False
def ribbons(L,mat,peak=.8,name="Ribbons"):
    """many tapered strokes in one mesh"""
    X=[];F=[]; eye=V(*cam_.location)
    for P,w in L:
        n=len(P); P=[V(*p) for p in P]; o0=len(X)
        if n<2: continue
        for i,p in enumerate(P):
            d=P[min(i+1,n-1)]-P[max(i-1,0)]; e=np.cross(d,eye-p); e/=np.linalg.norm(e)+1e-9; t=i/(n-1); ww=w*(min(t/peak,1)**1.4 if t<peak else max(0,(1-t)/(1-peak))**.6); X+=[p-e*ww,p+e*ww]
            if i<n-1: F.append((o0+2*i,o0+2*i+1,o0+2*i+3,o0+2*i+2))
    if X: o=obj(name,X,F,FX,mat,False); o.visible_shadow=False
def fracs(Q,x,y,a,ln,w,dep=0,L=None):
    """how stone breaks: straight runs of uneven length, hard turns, forks that get thinner. gives [(points, width, depth)]"""
    L=[] if L is None else L; n=max(3,int(2.6+ln*4.6)); P=[V(x,y)]; s=1 if Q.random()<.5 else -1
    for t in range(n):
        s=-s if Q.random()<.82 else s; b=a+s*(.38+.62*Q.random()); st=ln/n*(.40+1.25*Q.random()); P.append(P[-1]+st*V(math.cos(b),math.sin(b))); a+=.40*(Q.random()-.5)
        if dep<2 and t>0 and Q.random()<(.60,.34)[dep]: fracs(Q,P[-1][0],P[-1][1],b+(1 if Q.random()<.5 else -1)*(.75+.65*Q.random()),ln*(.24+.34*Q.random()),w*.6,dep+1,L)
    L.append((P,w,dep)); return L
_top={}
def ground(x,y,z0=6.,skip=("Fighter","Chunk")):
    """height of the still world under a point (measured once)"""
    q=(round(x,2),round(y,2))
    if q not in _top:
        dg=bpy.context.evaluated_depsgraph_get(); p=Vector((x,y,z0)); _top[q]=WZ
        for _ in range(60):
            ok,l,_n,_i,o,_m=S.ray_cast(dg,p,Vector((0,0,-1)))
            if not ok: break
            if o.name.startswith(("Ledge","Cliff","Pillar","Rock","Wall","Floor","Slab","Step","Column")): _top[q]=l.z; break
            p=l-Vector((0,0,.01))
    return _top[q]
def wreck(c,n=15,R_=1.8,sd=5,s=(.16,.55),sq=.75):
    """the ring of broken river bed the fall has left"""
    Q=np.random.default_rng(sd)
    for i in range(n):
        o=Q.random(7); a=6.283*(i+.5*o[0])/n; r=R_*(.85+.5*o[1]); z=s[0]+(s[1]-s[0])*o[2]**1.6; h=real.chunk(FX,"Wreck",i+sd,1.); h.location=(c[0]+math.cos(a)*r,c[1]+math.sin(a)*r*sq,WZ+z*.10); h.scale=(z*1.25,z,z*.55); h.rotation_euler=(.55*math.sin(a)*(.5+o[3]),-.55*math.cos(a)*(.5+o[4]),o[5]*6.28)
def seg_(i,p,r,h,rot=(0,0,0)): o=bpy.data.objects.new("Seg",bpy.data.meshes[f"Prism{i%6}"]); FX.objects.link(o); o.location=p; o.scale=(r,r,h); o.rotation_euler=rot; return o
def pillar(x,y,z0,z1,r,j=-1,hz=0.,dirx=-1.,sd=1,h=1.15):
    """a stone column in blocks. j>=0 frames since something hit it at height hz: the middle bursts, the top topples"""
    n=int((z1-z0)/h); t=max(0,j)/30.; Q=np.random.default_rng(sd)
    for i in range(n):
        z=z0+(i+1)*h; o=Q.random(6); mid=z-h/2; D_=mid-hz; rt=(0,0,o[0]*6.28); p=V(x+.05*(o[1]-.5),y+.05*(o[2]-.5),z)
        if j>=0 and D_>-h*.6:
            near=math.exp(-(D_/1.1)**2); fr=max(0,t-.05-.05*max(0,D_)); v=V(dirx*(1.2+3.6*near),(o[3]-.5)*2.2*near,.8*near); p=p+v*fr-V(0,0,.5*9.8*fr*fr); w=(o[4]-.4)*1.6*near; rt=(w*fr*3,dirx*(.35+1.2*near)*fr*2.2,o[0]*6.28+w*fr)
        if p[2]>WZ-.3: seg_(i+sd,tuple(p),r*(1+.06*(o[5]-.5)),h*1.01,rt)
# ------------------------------------------------------------------ the little stack, from the real-gravity run
SJ=json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"sim","stack.json")))
def smat(i): return fs.pmat("PebbleKey","E4E6F2","8A86B8") if i==4 else fs.pmat(f"Peb{i%3}",("3E495F","333D52","47526A")[i%3],("141B2A","111725","181F31")[i%3])
def m34(q): return Matrix((q[0:4],q[4:8],q[8:12],(0,0,0,1)))
def stone_(i,mw,sc=1.,glow_=1.):
    s=SJ["shapes"][i]; n_=f"ChunkStk{i}"; me=bpy.data.meshes.get(n_)
    if me is None:
        me=bpy.data.meshes.new(n_); me.from_pydata([tuple(v) for v in s["v"]],[],[tuple(f) for f in s["f"]]); me.materials.append(smat(i)); me.use_fake_user=True; me.update()
    o=bpy.data.objects.new("Stk",me.copy()); FX.objects.link(o); o.matrix_world=mw@Matrix.Scale(sc,4); outline(o,.006,M["ink"]); o.modifiers["Ink"].thickness=.006
    if i==4:                                                         # the last stone: pale, with one violet vein
        X=[];Q=[]; pl=[(p.normal.copy(),p.center.dot(p.normal)) for p in me.polygons]; m=60
        for a in range(m):
            t=6.283*a/m
            for h in(-.05,.05): d=Vector((math.cos(t),h*1.4+.30*math.sin(t*2+.6),math.sin(t))).normalized(); e=min([c/max(n.dot(d),1e-6) for n,c in pl if n.dot(d)>1e-4]); X.append(d*(e+.0016))
            Q.append((2*a,2*a+1,(2*a+3)%(2*m),(2*a+2)%(2*m)))
        v=obj("KeyVein",[tuple(x) for x in X],Q,FX,flat("A45CFF",None,1.,0),False); v.matrix_world=o.matrix_world; v.visible_shadow=False
    return o
ST=[Matrix.Translation(tuple(STK))@m34(q) for q in SJ["still"]]; TOP=V(*ST[4].translation)
def stackon(m_=4): [stone_(i,ST[i]) for i in range(m_)]
def stackfall(i_):
    """i_ = frames since just before the shock"""
    q=SJ["fall"][int(cl(i_,0,len(SJ["fall"])-1))]; [stone_(i,Matrix.Translation(tuple(STK))@m34(q[i])) for i in range(5)]
def last(p,rot=(0,0,0),sc=1.): return stone_(4,Matrix.Translation(tuple(p))@Euler(rot).to_matrix().to_4x4(),sc)
RS=tuple(ST[4].to_euler())
# ------------------------------------------------------------------ the cut
SEG=[]
def shot(name,a,b,**sp): 
    def d(fn): SEG.append((name,a,b,fn,sp)); return fn
    return d
_sg=film.seg_of
def render(f,out_,W,spp):
    """like film.render, but the last shot runs on the clock of the first one, so that the end flows into the start"""
    n_,a,b,fn,spec=film.seg_of(f); film.CF=f; film.k=k=f-a; film.n=b-a+1; film.SP={**spec}; film.F=f-(1260 if spec.get("loop") else 0); film.BWF[0]=True; webrim(spec.get("web",float(os.environ.get("WEB",.80))))
    if "bw" in spec:
        film.BWF[0]=k>=spec["bw"]
        if film.BWF[0]: q=spec.get("bwd",3); film.k=spec["bw"]+(k-spec["bw"])//q*q; film.F=a+film.k
    S.render.resolution_x,S.render.resolution_y=1080,1920; bpy.data.collections["RealSet"].hide_render=False; fn(); film.k=k
    S.render.resolution_x,S.render.resolution_y=int(1080*W)//2*2,int(1920*W)//2*2; S.eevee.taa_render_samples=spp; S.render.filepath=out_; bpy.ops.render.render(write_still=True); S.render.resolution_x,S.render.resolution_y=1080,1920
def mirror(f,p,ext):
    """shots marked flip=1 are turned left-right after the render, once, at whatever size they were made"""
    if not film.seg_of(f)[4].get("flip"): return
    import subprocess; q=p[:-len(ext)-1]+".flip."+ext; subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-vf","hflip"]+(["-q:v","1"] if ext=="jpg" else [])+[q],check=True,stdin=subprocess.DEVNULL); os.replace(q,p)
def main():
    import duel1,duel2,duel3,duel4
    film.SEG=SEG; SEG.sort(key=lambda s:s[1]); bad=[(a[0],a[2],b[1]) for a,b in zip(SEG,SEG[1:]) if a[2]+1!=b[1]]; print("CUT",len(SEG),"pieces",SEG[0][1],SEG[-1][2],"gaps",bad)
    O=os.environ["OUTF"]; os.makedirs(O,exist_ok=True); W=float(os.environ.get("SCALE",.25)); SPP=int(os.environ.get("SPP",3)); FR=[]; ext=os.environ.get("EXT","jpg")
    for q in os.environ["FR"].split(","): a,_,b=q.partition("-"); FR+=range(int(a),int(b or a)+1,int(os.environ.get("STEP",1)))
    FR=[f for f in FR if any(s[1]<=f<=s[2] for s in SEG)]
    if os.environ.get("SKIP"):                                          # going on after a stop: an unfinished shot is made again from its first frame, because flames and trails remember the frames before
        sg=lambda f:film.seg_of(f)[1]; todo={sg(f) for f in FR if not os.path.exists(f"{O}/{f:04d}.{ext}")}; FR=[f for f in FR if sg(f) in todo]
    if not FR: print("DUEL nothing to do"); return
    S.render.image_settings.file_format="PNG" if ext=="png" else "JPEG"; S.render.image_settings.quality=92; t=time.time(); bad=0; render(FR[0],O+f"/.w{os.getpid()}.{ext}",.1,1); os.remove(O+f"/.w{os.getpid()}.{ext}"); t1=time.time()
    for i,f in enumerate(FR):
        try: 
            tmp=f"{O}/.p{os.getpid()}.{ext}"; render(f,tmp,W,SPP); mirror(f,tmp,ext); os.replace(tmp,f"{O}/{f:04d}.{ext}")
        except Exception: print("FAIL",f,film.seg_of(f)[0]); traceback.print_exc(); bad+=1
        if bad>5: break
        if i%8==7: film.purge()
    print("DUEL",FR[0],len(FR),"frames",round(time.time()-t1,1),"s, warm",round(t1-t,1),"fail",bad)
if __name__=="__main__":
    sys.modules["duel"]=sys.modules["__main__"]; main()
