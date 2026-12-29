"""Living air: everything around the bodies that must never stand still.
 jaw()     electric-blue fire and curling blue-white smoke that stream from the corners of the dragon's mouth (and its tail tip). Each tongue is a streak line:
           every point on it left the mouth a moment ago and has been carried by the wind and by the way the head was moving then. So it curls when the head turns.
 fire2()   the fire along the spine: every tongue bends against its own speed, flares and shrinks.
 weather() clouds, gusts, distant lightning   falls() rain water pouring off the ledges   shafts() light through the gap   eyes() light trails"""
import math,numpy as np,bpy
from mathutils import Vector,Matrix
import life,mats
from life import V,ss,noise
from lib import merge,sweep,attr
film=None                                                            # set by whoever uses this
def fl(c,a): return film.flat(c,max(.02,round(a*25)/25),1.,0)               # few distinct strengths = few materials to compile
HC=V(0,-.47,2.80)                                                    # middle of the dragon's skull in the resting body
def gust(F): return 1+.55*noise(F/17.,31)+.30*noise(F/6.,32)
def wind(F): return V(-1.5*gust(F),.15*noise(F/23.,33),.12)
def _hist(key,g):
    H=life.HIST.get(key); ks=sorted(H); 
    if g<=ks[0]: return H[ks[0]],H[ks[0]],0.
    if g>=ks[-1]: return H[ks[-1]],H[ks[-1]],0.
    i=int(np.searchsorted(ks,g)); a,b=ks[i-1],ks[i]; return H[a],H[b],(g-a)/(b-a)
def pt_(key,g,q,what="head"):
    a,b,t=_hist(key,g); f=lambda h:V(*(h[what]@Vector(tuple(q)))) if what!="tip" else h["tip"]; return f(a)*(1-t)+f(b)*t
def dr_(key,g,d,what="head"): a,b,t=_hist(key,g); r=V(*(a[what].to_3x3()@Vector(tuple(d))))*(1-t)+V(*(b[what].to_3x3()@Vector(tuple(d))))*t; return r/(np.linalg.norm(r)+1e-9)
def streak(key,g,F,q,d,what,ages,speed,rise,tau,curl,ph,carry=.35,grow=1.,wk=1.,fq=.21,att=0.,soft=0,cap=None,hold=8.):
    """points that left q (body space) at g-age, heading d, slowed by the air, lifted by heat, pushed by the wind"""
    P=[]; w=wind(F)*wk
    for a in ages:
        tb=g-a; s=a/30; p0=pt_(key,tb,q,what); e_=att*math.exp(-a/hold); p0=p0*(1-e_)+pt_(key,g,q,what)*e_; vh=(pt_(key,tb+.5,q,what)-pt_(key,tb-.5,q,what))*30; dd=dr_(key,g-a*(1-att*.8),d,what) if what=="head" else V(*d); k=tau*(1-math.exp(-s/tau)); u=F-a
        P.append(p0+(dd*speed+vh*carry)*k+w*(s-k)+V(0,0,rise)*s*s*.5/(1+s*1.4)+curl*(a**grow)*V(noise(u*fq+ph,41)+.4*noise(u*fq*2.1+ph,42),noise(u*fq*.9+ph,43),noise(u*fq*1.1+ph,44)+.4*noise(u*fq*2.3+ph,45)))
    for _ in range(soft):                                              # smoke spreads: old kinks melt away
        P=[P[0]]+[(P[i-1]+2*P[i]+P[i+1])/4 for i in range(1,len(P)-1)]+[P[-1]]
    if cap:                                                            # a flame can only stretch so far before it tears off
        l=np.concatenate([[0],np.cumsum([np.linalg.norm(b-a) for a,b in zip(P,P[1:])])]); 
        if l[-1]>cap: u=np.linspace(0,cap,len(P)); A=np.array(P); P=[V(*[np.interp(x,l,A[:,i]) for i in range(3)]) for x in u]
    return P
def tongue(P,r,ph,F,tip=1.):
    n=len(P); R=[max(.0012,r*(.55+.9*math.sin(min(1.,(i/(n-1)+.10)*1.5)*math.pi*.62))*(1-(i/(n-1))**1.5)*(.80+.45*noise((F-i*.8)*.33+ph,51))) for i in range(n)]; return sweep(P,R,8,.66)
def facing(P,w,mat,name,al=None):
    f=film; X=[];Q=[]; n=len(P); C=V(*f.cam.location)
    for i,p in enumerate(P):
        d=P[min(i+1,n-1)]-P[max(i-1,0)]; e=np.cross(d,C-p); e/=np.linalg.norm(e)+1e-9; X+=[p-e*w[i],p+e*w[i]]
        if i<n-1: Q.append((2*i,2*i+1,2*i+3,2*i+2))
    o=f.obj(name,X,Q,f.FX,mat,False); o.visible_shadow=False; return o
def dots(P,s,mat,name="Embers"):
    f=film; X=[];Q=[]; R=np.array(f.cam.matrix_world.to_3x3()); x,y=R[:,0],R[:,1]
    for p,r in zip(P,s): k=len(X); X+=[p-x*r*.6,p-y*r,p+x*r*.6,p+y*r*1.5]; Q.append((k,k+1,k+2,k+3))
    if X: o=f.obj(name,X,Q,f.FX,mat,False); o.visible_shadow=False
def jaw(key,g,amt=1.,smoke=1.,fwd=0.,suck=0.,near=1.,tail=1.,seed=0):
    """amt fire at the mouth corners, fwd fire thrown out of the open throat, suck pulls it back in (the breath before a roar), near >1 = finer detail for a close-up"""
    f=film; F=f.F; T=[]; M=f.M_FL; Q=np.random.default_rng(700+seed); L=8.5
    if amt>.03:
        for s in(1,-1):
            for i in range(7):
                u=i/6; q=HC+V(s*(.112-.018*u),-.050-.17*u,-.088-.010*(i%2)); d=V(s*(.62-.2*u),.80-.25*u-.45*suck,-.22+.16*(i%3)); n=11; life_=6.4*(.55+.6*Q.random())*(1-.40*u)*(.55+.45*amt)*(1+.45*noise(F*.23+i*3+s,61)); ages=np.linspace(0,max(1.5,life_),n)
                T.append(tongue(streak(key,g,F,q,d,"head",ages,(2.5-.9*u)*(.6+.4*amt)*(1-.35*suck),5.5,.15,.0105,i*7.3+s*2,.08,1.05,1.,.30,.98,2,.46*(.62+.38*Q.random()),16.),(.038-.012*u)*(.5+.5*amt)*(1-.35*suck),i*5+s*3,F))
    if fwd>.03:
        for i in range(9):
            a=i*2.399; r=.016+.030*(i%3)/2; q=HC+V(math.cos(a)*r,.0-.03*(i%4),-.135+math.sin(a)*r*.5); d=V(math.cos(a)*.22,-1.,-.62+math.sin(a)*.16); ages=np.linspace(0,(7.5+3*Q.random())*(.4+.6*fwd)*(1+.25*noise(F*.3+i,62)),11); T.append(tongue(streak(key,g,F,q,d,"head",ages,(4.2+2.2*Q.random())*fwd,4.2,.13,.0150,i*4.1,.10,1.05,1.,.34,.96,2,.62),.050*(.6+.6*Q.random())*fwd,i*3,F))
    if tail>.03 and what_tail(key):
        for i in range(5): ages=np.linspace(0,(4.5+3*Q.random())*tail,9); T.append(tongue(streak(key,g,F,(0,0,0),(noise(F*.1+i,63)*.6,.2,.8),"tip",ages,1.1,6.,.2,.010,i*9.,.10,1.05,1.,.30,.5,2,.7),.060*tail,i*4+1,F))
    if T: o=f.fobj("JawFire",merge(T),M); o.visible_shadow=False
    # smoke: two or three threads each side that curl, widen and fade
    if smoke>.03:
        for s in(1,-1):
            for i in range(2):
                q=HC+V(s*(.108-.010*i),-.05-.10*i,-.080); A0,A1=2.+i,(15+6*i)*(.7+.3*smoke); ages=np.linspace(A0,A1,32); P=streak(key,g,F,q,V(s*(.6-.1*i),.75-.2*i,.10+.12*i),"head",ages,1.9,2.9,.22,.0085,i*13.+s*5,.12,1.18,1.2,.11,.80,9,.85,14.)
                W=[(.006+.030*(j/31.)**.8)*(.30+1.1*abs(noise((F-a)*.16+i*3+s,71)))*(1-(j/31.)**3)*min(1,(j+1)/5) for j,a in enumerate(ages)]
                for m_,al in((1.,.09),(.62,.09),(.30,.10)): facing(P,[w_*m_ for w_ in W],f.flat("BFD9F6",round(al*smoke,2) or .02,1.,0),"Smoke")
            q=HC+V(s*.10,-.08,-.075); nn=int(5+4*min(near,1.6)); lf=22.
            for j in range(nn):
                a=((F+j*lf/nn)%lf)+2; c=streak(key,g,F,q,V(s*.6,.8,.15),"head",[a],1.9,2.8,.22,.006,s*5.,.12,1.18,1.2,.085,.80,0,None,14.)[0]; r=.030+.0125*a; f.mist(c,r*1.35,r,("7FA8DC","A9C9EE")[j%2],.42*smoke*math.sin(math.pi*min(1,a/24))**.8,j*5+s+F*.03+int((F+j*lf/nn)//lf)*.7,3.2)
        if tail>.03 and what_tail(key): 
            ages=np.linspace(2,26,24); P=streak(key,g,F,(0,0,0),(0,0,1),"tip",ages,.8,2.6,.25,.007,3.,.10,1.1,1.2,.085,.3,12); W=[.0055*(1+.08*a)*(.5+.8*abs(noise((F-a)*.2,72)))*(1-max(0,(j/23-.7)/.3)) for j,a in enumerate(ages)]; facing(P[:13],W[:13],fl("8FB6E6",.16*smoke),"Smoke"); facing(P[12:],W[12:],fl("8FB6E6",.08*smoke),"Smoke")
    # sparks
    P=[];S=[]; n=int(20*max(amt,fwd*1.6)*near)
    for i in range(n):
        lf=10+16*Q.random(); a=((F+Q.random()*40)%lf); s=1 if i%2 else -1; tail_=(i%5==0) and what_tail(key) and tail>.03; q=HC+V(s*.10*(.5+Q.random()*.5),-.06-.3*Q.random(),-.08); d=V(s*.6*Q.random(),(.8-1.7*(Q.random()<fwd*.7))+Q.normal()*.3,.3+Q.normal()*.35); sp=2.+2.6*Q.random()*(1+fwd)
        P+=streak(key,g,F,q if not tail_ else (0,0,0),d if not tail_ else (Q.normal()*.5,Q.normal()*.5,.6),"head" if not tail_ else "tip",[a],sp,1.6,.30,.006,i*3.7,.25,1.15); S.append((.0052+.0062*Q.random())*(1-a/lf)**.6*(1.6 if near<=1 else 1.))
    dots(P,S,f.flat("BDEBFF",None,1.,0))
def what_tail(key): return True
FL2=None
def fire2(key,g,st=1.,a_=None):
    """Spine and tail fire. Every tongue: pulses, leans back against its own movement, and a wave runs up it."""
    global FL2; f=film; F=f.F; arm=f.A; mats.dial(Phase=F*.085)
    if FL2 is None:
        FL2=[]
        for o,X,a in f.FLM:
            n=len(X)//110; Y=X[:n*110].reshape(n,110,3); al=a[:n*110].reshape(n,110); b=Y[:,:10].mean(1); ax=Y[:,-10:].mean(1)-b; L=np.linalg.norm(ax,axis=1); FL2.append((o,X,Y,al,b,ax,L,o.name.split(".")[-1]))
    for i,(o,X,Y,al,b,ax,L,bn) in enumerate(FL2):
        a,c,_=_hist(key,g); h=life.HIST[key]; ks=sorted(h); j=max(1,min(len(ks)-1,int(np.searchsorted(ks,g)))); v=(h[ks[j]]["at"][bn]-h[ks[j-1]]["at"][bn])*30/max(1e-6,ks[j]-ks[j-1]) if len(ks)>1 else V(0,0,0)
        w=wind(F)*1.1-v*.9+V(0,0,2.8); pb=arm.pose.bones[bn]; R=(arm.matrix_world.to_3x3()@pb.matrix.to_3x3()@pb.bone.matrix_local.to_3x3().inverted()); wl=V(*(R.inverted()@Vector(w))); sp=np.linalg.norm(wl); wd=wl/(sp+1e-9); ph=np.arange(len(b))*2.17+i*1.3
        pu=np.array([.84+.42*noise(F*.26+p,81)+.16*noise(F*.61+p,82) for p in ph])*st*(1+.045*min(sp,12)); be=min(.88,.22+.085*sp); A_=al[:,:,None]; ux=ax/L[:,None]; tgt=ux*(1-be)+wd*be; tgt/=np.linalg.norm(tgt,axis=1)[:,None]
        sd=np.cross(ux,V(.3,.2,1.)); sd/=np.linalg.norm(sd,axis=1)[:,None]+1e-9; wv=np.sin(2*math.pi*(al*1.35-F*.145)+ph[:,None])*al**1.4*.13*L[:,None]; wv2=np.cos(2*math.pi*(al*1.1-F*.118)+ph[:,None]*1.7)*al**1.5*.10*L[:,None]
        Z=Y+(tgt*(L*pu)[:,None]-ax)[:,None,:]*A_**1.5+sd[:,None,:]*wv[:,:,None]+np.cross(ux,sd)[:,None,:]*wv2[:,:,None]; q=X.copy(); q[:Z.size//3]=Z.reshape(-1,3); o.data.vertices.foreach_set("co",q.ravel()); o.data.update()
def eyes(key,g,w,col,core,amt=1.,n=6):
    """light left behind by the eyes when the head moves fast"""
    f=film; C=[(HC+V(s*.128,-.137,.027)) if w=="A" else (V(0,-.03,1.86)+V(s*.0445,-.106,-.010)) for s in(1,-1)]
    for q in C:
        P=[pt_(key,g-a,q)+wind(f.F)*a/30*.3 for a in np.linspace(0,n,14)]; l=sum(np.linalg.norm(P[i+1]-P[i]) for i in range(13)); mx=.20 if w=="A" else .10; P=[P[0]+(p_-P[0])*min(1.,mx/(l+1e-6)) for p_ in P]; al=amt*ss(.25 if w=="A" else .10,.9 if w=="A" else .35,l)
        if al>.05: r=.020 if w=="A" else .0095; W=[r*(1-i/13.)**1.2 for i in range(14)]; facing(P,W,fl(col,.75*al),"EyeTrail"); facing(P[:9],[x*.4 for x in W[:9]],fl(core,.9*al),"EyeTrail")
def weather(bolt=None):
    """moving cloud, gusts and sheet lightning. bolt=(k0,x,seed)"""
    f=film; F=f.F; n=f.S.world.node_tree.nodes; 
    if "WindX" not in n: f.paint.skymat(); n=f.S.world.node_tree.nodes
    n["WindX"].outputs[0].default_value=F*.0105+.10*noise(F/40.,91); n["WindZ"].outputs[0].default_value=F*.0032; n["Boil"].outputs[0].default_value=F*.0085
    if bolt:
        j=f.k-bolt[0]; fl=[1.,.35,.9,.55,.25,.12][j] if 0<=j<6 else 0.
        if fl>0:
            f.real.flash(.62*fl); Q=np.random.default_rng(bolt[2]); 
            import sys; cy=sys.modules.get("canyon")
            if cy: c_=f.cam.location; q=V(bolt[1]-c_[0],58-c_[1],40-c_[2]); cy.bolt(tuple(q/np.linalg.norm(q)),1.3*fl); cy.H["struck"]=1
            if j in(0,2,3):
                def path(a,b,m_,s): t=np.linspace(0,1,m_); return [V(*a)*(1-u)+V(*b)*u+V(Q.normal(),0,Q.normal()*.4)*s*(0<i<m_-1) for i,u in enumerate(t)]
                P=path((bolt[1],58,46),(bolt[1]+3.5,58,17),15,.95); facing(P,[.17*(1-.6*i/14) for i in range(15)],f.flat("DCEBFF",None,1.,0),"Bolt"); k=6; P2=path(P[k],V(*P[k])+V(-5,0,-9),8,.6); facing(P2,[.09*(1-i/8) for i in range(8)],f.flat("A9C8F2",None,1.,0),"Bolt")
        return fl
    return 0.
def falls(L):
    """rain water running off the rock: (x,y,z,height,width,seed)"""
    f=film; X1=[];X2=[]
    for x,y,z,h,w,sd in L:
        Q=np.random.default_rng(sd)
        for i in range(int(30*w/.5)):
            u=Q.random(); sp=.20+.10*Q.random(); l=.30+.75*Q.random(); t=((f.F*sp+Q.random()*50)%(h+l)); fx=x+(u-.5)*w*(1+.35*t/h)-.10*(t/h)**2*gust(f.F); z1=z-max(0,t-l); z0=z-min(h,t); r=.006+.012*Q.random(); (X1 if i%3 else X2).append((V(fx,y-.05*Q.random(),z1),V(fx-.012,y-.05,z0),r))
        f.mist((x-.1*gust(f.F),y-.3,z-h),w*1.6,.45,"9FB6D8",.42,sd+f.F*.05,.6)
    for S_,c,al in((X1,"8FA9D0",.42),(X2,"DCE9FA",.55)):
        if S_: o=f.obj("Falls",[q for a,b,r in S_ for q in(a-V(r*.4,0,0),a+V(r*.4,0,0),b+V(r,0,0),b-V(r,0,0))],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(S_))],f.FX,fl(c,al),False); o.visible_shadow=False
def shafts(x=0.,y=30.,z=20.,n=4,al=.055,sd=1):
    f=film; Q=np.random.default_rng(sd)
    for i in range(n):
        c=x+(i-(n-1)/2)*4.2+1.2*noise(f.F/70.+i*5,95); w0,w1=.5+.5*Q.random(),2.2+1.6*Q.random(); l=9+3*Q.random(); g_=.75+.5*noise(f.F/30.+i*3,96)
        for m_ in(1.,.78,.56,.36,.18): o=f.obj("Shaft",[(c+l-w0*m_,y,z+36),(c+l+w0*m_,y,z+36),(c-l*.9+w1*1.4*m_,y-6,z-46),(c-l*.9-w1*1.4*m_,y-6,z-46)],[(0,1,2,3)],f.FX,f.flat("C4D8F4",.01 if g_<.75 else .015,1.,0),False); o.visible_shadow=False
