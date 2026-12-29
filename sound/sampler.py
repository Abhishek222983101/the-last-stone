"""Plays real recorded instruments: loads a sample, tunes it, shapes it and places it on a film frame. Used by score.py and finish_audio.py."""
import os,json,glob,math,numpy as np,soundfile as sf
from scipy import signal as sg
R=os.path.dirname(os.path.abspath(__file__))+"/"; O=R+"orchestra/"; SR=48000; T=1260; TAIL=6*SR; N=T*SR//30; L=N+TAIL
Q=np.random.default_rng(7); M=json.load(open(R+"map.json")); K={}
for n,d in M.items(): K.setdefault(d["k"],[]).append((n,d))
BUS={b:np.zeros((L,2),np.float32) for b in("str","brass","drum","keys","pad")}; _raw={}; _nt={}
def raw(p):
    if p not in _raw:
        x,sr=sf.read(p,always_2d=True,dtype="float32"); x=x if x.shape[1]>1 else np.repeat(x,2,1); x=x[:,:2]
        if sr!=SR: g=math.gcd(SR,sr); x=sg.resample_poly(x,SR//g,sr//g,axis=0).astype(np.float32)
        _raw[p]=x
    return _raw[p]
def pitch(x,r):                                        # r>1 = higher
    if abs(r-1)<1e-4: return x
    n=int(len(x)/r); i=np.arange(n)*r; j=i.astype(int).clip(0,len(x)-3); u=(i-j)[:,None]; a,b,c,d=x[(j-1).clip(0)],x[j],x[j+1],x[j+2]
    return (b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))).astype(np.float32)
def pan(x,p): return x*np.array([math.cos((p+1)*math.pi/4),math.sin((p+1)*math.pi/4)],np.float32)*1.414
def put(bus,x,f,g=1.,p=0.,late=0.):
    a=int(f/30*SR+late*SR); 
    if a<0: x=x[-a:]; a=0
    n=min(len(x),L-a); BUS[bus][a:a+n]+=pan(x[:n],p)*g
def shape(x,d,att,rel,env=None):
    n=min(len(x),int(d*SR)+int(rel*SR)); y=x[:n].copy(); t=np.arange(n)/SR; e=np.minimum(1,(t+1e-4)/max(att,1e-4)); r=int(rel*SR); e[-r:]*=np.cos(np.linspace(0,math.pi/2,r))**2
    if env: e*=np.interp(t/d,[u for u,_ in env],[v for _,v in env])
    return y*e[:,None].astype(np.float32)
def note(inst,m,f,d,v=1.,p=0.,bus="str",att=.004,rel=.12,env=None,off=0.,hum=.004,cents=4,norm="rms"):
    c=sorted(K[inst],key=lambda q:abs(q[1]["midi"]-m)); best=abs(c[0][1]["midi"]-m); c=[q for q in c if abs(q[1]["midi"]-m)<best+.3]; n,D=c[Q.integers(len(c))]
    key=(n,round(m,2),round(off,2))
    if key not in _nt:
        x=raw(O+n)[int(max(0,D["on"]-.004)*SR):]; x=pitch(x,2**((m-D["midi"])/12)); x=x[int(off*SR):]; w=x[:int((.35 if "spic" in inst else 1.2)*SR)]; _nt[key]=x/(np.sqrt((w**2).mean())*(6 if norm=="rms" else 1)+1e-9)
    x=_nt[key]
    if cents: x=pitch(x[:int((d+rel)*SR*1.1)],2**(Q.normal(0,cents)/1200))
    put(bus,shape(x,d,att,rel,env),f,v*(1+Q.normal(0,.05)),p,Q.normal(0,hum))
def hit(k,name,f,v=1.,r=1.,p=0.,d=3.,rel=.4,bus="drum",hp=0,lp=0,lead=.0):
    c=[(n,D) for n,D in K[k] if name in n]; n,D=c[Q.integers(len(c))]; x=raw(O+n)[int(max(0,D["on"]-.003)*SR):]; x=pitch(x[:int((d+rel)*r*SR)+9],r); x=x/(np.abs(x[:int(.4*SR)]).max()+1e-9)
    if hp: x=sg.sosfilt(sg.butter(2,hp,"hp",fs=SR,output="sos"),x,axis=0).astype(np.float32)
    if lp: x=sg.sosfilt(sg.butter(2,lp,"lp",fs=SR,output="sos"),x,axis=0).astype(np.float32)
    put(bus,shape(x,d,.001,rel),f,v,p,-lead)
WB=[p for p in glob.glob(R+"taiko/world/*/samples/Bongos/*.wav")]+[p for p in glob.glob(R+"taiko/world/*/samples/LowConga/v[34]*.wav")]
def DON(f,v=1.,big=False,ring=None):                    # a row of big drums struck together: 2 to 4 players, never perfectly together
    d=ring or (.75 if big else .30)
    for i in range(4 if big else 2): hit("bd","bdrum_fff",f,.55*v,(.92,1.04,.80,1.12)[i]*(1+Q.normal(0,.008)),(-.35,.35,0,.1)[i],d,.35 if big else .22,lead=-abs(Q.normal(0,.003)))
    hit("timp","_v4",f,.30*v,.74,0,d,.3); hit("bd","muted_fff",f,.80*v,.9,.0,.28,.15); hit("bd","muted_fff",f,.42*v,1.9,.15,.10,.08,hp=700)      # last layer = stick on skin
    if big: hit("cym","hit_fff_loose",f,.16*v,.86,.2,1.2,.9,hp=500)
def DOKO(f,v=.5,p=0.): hit("bd","muted_fff",f,.70*v,1.28+Q.normal(0,.03),p,.16,.10); hit("bd","muted_fff",f,.34*v,2.2,-p,.06,.06,hp=900)
def KA(f,v=.5,p=.3):
    q=WB[Q.integers(len(WB))]; x=raw(q); e=np.abs(x).max(1); x=x[max(0,int(np.argmax(e>.08*e.max()))-60):]; x=pitch(x,.8+Q.normal(0,.03)); x=x/np.abs(x).max(); put("drum",shape(x,.25,.001,.12),f,.42*v,p,Q.normal(0,.003))
# scale helpers -------------------------------------------------------------------------------------------------
SC=[0,2,3,5,7,8,10]                                     # E natural minor, degrees from E
def deg(k,o=0): return 28+SC[k%7]+12*(k//7)+12*o        # deg(0)=E1 (41 Hz)
GR={2:[2],3:[3],4:[4],5:[3,2],6:[3,3],7:[4,3],8:[3,3,2],10:[3,3,4],11:[4,4,3],12:[4,4,4],13:[4,3,3,3],14:[4,4,3,3],20:[4,4,4,4,4]}
PT={4:[0,2,1,0],3:[0,4,5],2:[0,4]}                      # string figure inside each group, scale steps above the root
def drive(f0,f1,n,root,lv,fill=False,mute=()):
    """lv 1 = low strings and big drum; 2 = violas, small drums; 3 = violins on top, brass hits"""
    s=(f1-f0)/n; i=0
    for gi,g in enumerate(GR[n]):
        for j in range(g):
            f=f0+i*s; i+=1
            if any(a<=f<b for a,b in mute): continue
            k=PT[g][j]; a=j==0; v=(1. if a else .62)*(.75+.12*lv)
            note("vc_spic",deg(root+k,1),f,.17 if not a else .24,.40*v,-.30); note("vc_spic",deg(root+k,1),f,.17,.26*v,.34,cents=9)
            if a: note("cb_spic",deg(root,0)+(12 if deg(root,0)<28 else 0),f,.3,.55*v,.12); note("vc_spic",deg(root,2),f,.2,.24*v,-.1)
            if lv>=2: note("va_spic",deg(root+k,2),f,.15,.27*v,.22)
            if lv>=3: note("vn_spic",deg(root+k,3),f,.14,.24*v,-.42); note("vn_spic",deg(root+(k+2 if a else k),3),f,.14,.15*v,-.2,cents=9)
            if a: DON(f,(1. if gi==0 else .62)*(.72+.12*lv),big=gi==0 and lv>=2)
            elif lv>=2: (DOKO if (i+gi)%3 else KA)(f,.36+.1*lv if j==g-1 else .26+.06*lv,.4*(-1)**i)
    if fill:
        for q in range(6): DOKO(f1-(6-q)*s/2,.35+.11*q,.3*(-1)**q)
def stab(f,root,v=1.,d=.32,third=True):
    for m,i,g,p in((deg(root,1),"tb_sus",.50,.25),(deg(root+4,1),"tb_sus",.40,.35),(deg(root,2),"hn_sus",.42,-.3),(deg(root+(2 if third else 4),2),"hn_sus",.30,-.2),(deg(root,0)+12*(deg(root,0)<33),"tu_sus",.55,.1)): note(i,m,f,d,g*v,p,"brass",.006,.16,off=.02)
def chord(f0,f1,ms,v=1.,inst="vn_sus",env=None,p=-.2,bus="str",rel=.35,att=.12):
    for q,m in enumerate(ms): note(inst,m,f0,(f1-f0)/30,v/len(ms)**.6,p+.18*q,bus,att,rel,env,off=.05,hum=.008)
def line(ns,inst,v,p,bus,rel=.10,att=.02,leg=1.06,off=.03):
    for (f,m,*g),nx in zip(ns,ns[1:]+[(None,)]): 
        e=nx[0] if nx[0] is not None else f+30
        if m: note(inst,m,f,(e-f)/30*leg,v*(g[0] if g else 1),p,bus,att,rel,off=off,hum=.005)
UP=[(0,.15),(1,1)]; SW=[(0,.25),(.6,.8),(1,1)]; FA=[(0,1),(1,.05)]
# room ------------------------------------------------------------------------------------------------------------
def ir(rt,pre,lo=150,hi=6500,seed=3):
    q=np.random.default_rng(seed); n=int((rt*1.2)*SR); t=np.arange(n)/SR; w=np.zeros((n,2))
    for a,b,k in((60,300,1.12),(300,1500,1.),(1500,4500,.72),(4500,11000,.42)): w+=sg.sosfilt(sg.butter(2,(a,b),"bp",fs=SR,output="sos"),q.normal(size=(n,2)),axis=0)*np.exp(-6.9*t/(rt*k))[:,None]*{60:.8,300:1.,1500:.75,4500:.4}[a]
    for d in(.011,.017,.023,.031,.041,.053): j=int(d*SR); w[j]+=q.normal(size=2)*w.std()*9
    w*=np.minimum(1,t/.012)[:,None]; w=np.concatenate([np.zeros((int(pre*SR),2)),w]); return w/np.sqrt((w**2).sum(0))
def room(x,h): return np.stack([sg.fftconvolve(x[:,c],h[:,c])[:len(x)] for c in(0,1)],1)
def eq(x,*bands):
    for f,g,q in bands:                                 # peaking filters
        A=10**(g/40); w=2*math.pi*f/SR; al=math.sin(w)/(2*q); c=math.cos(w); b=np.array([1+al*A,-2*c,1-al*A]); a=np.array([1+al/A,-2*c,1-al/A]); x=sg.lfilter(b/a[0],a/a[0],x,axis=0)
    return x
