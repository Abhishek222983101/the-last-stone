"""Final sound: the score + 52 cues built from real recordings (USC film library CC0, Sonniss GDC royalty-free), mixed to the frame.
python finish_audio.py   writes mix/full_mix.wav, music_only.wav, effects_only.wav (48 kHz, -14 LUFS). Needs the recordings: see README.md in this folder."""
import os,sys,glob,json,math,subprocess,re,numpy as np,soundfile as sf
from scipy import signal as sg
H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0)
from sampler import SR,N,L,TAIL,R,raw,pitch,pan,ir,room,eq
from cues import load,DIPS,BW,REST
import standin
F=lambda f:int(f/30*SR); Q=np.random.default_rng(11); FX=np.zeros((L,2)); AMB=np.zeros((L,2)); BIG=np.zeros((L,2)); FILE={os.path.basename(p)[:-5]:p for p in glob.glob(R+"film/*.flac")+glob.glob(R+"pro/*.flac")}; USED=set(); STAND={}; CUE={}
def find(k): return min((p for n,p in FILE.items() if k in n),key=len,default=None)
def src(k):
    c=[p for n,p in FILE.items() if k in n]
    if not c:                                                  # a recording you do not have: a free one takes its place, or it stays silent
        if k not in STAND: STAND[k]=standin.build(k,find,raw,pitch,SR); print("free stand-in for" if STAND[k] is not None else "not found, left out:",k)
        return STAND[k] if STAND[k] is not None else np.zeros((SR*90,2),np.float32)
    USED.add(min(c,key=len)); return raw(min(c,key=len))
FLIP=((295,327),(483,527),(910,927),(1068,1078),(1079,1085)); LOG=[]                         # shots whose picture is mirrored: whatever starts there is heard on the other side too
def side_(k,f,p):
    m=any(a<=f<=b for a,b in FLIP); 
    if m and p: LOG.append((round(f),k,p,-p))
    return -p if m else p
def lay(k,f,g=0.,s=0.,d=1.,r=1.,peak=None,hp=0,lp=0,fi=.002,fo=.15,p=0.,bus=None,rev=False,env=None,wide=1.):
    """k file, f film frame, g level in dB (peak of the piece = 0), s start inside the file, d length on screen, r pitch, peak = place the piece so that this file time lands on frame f"""
    x=src(k)[int(s*SR):int((s+d*r)*SR)+4].copy(); 
    if rev: x=x[::-1].copy()
    x=pitch(x,r).astype(float)
    if hp: x=sg.sosfilt(sg.butter(2,hp,"hp",fs=SR,output="sos"),x,axis=0)
    if lp: x=sg.sosfilt(sg.butter(3,lp,"lp",fs=SR,output="sos"),x,axis=0)
    if fi<=.01 and peak is None and not rev: q=np.abs(x[:int(.25*SR)]).max(1); x=x[max(0,int(np.argmax(q>.16*np.abs(x).max()))-48):]      # the hit itself lands on the frame
    p=side_(k,f,p); n=len(x); t=np.arange(n)/SR; x/=np.abs(x).max()+1e-9; e=np.minimum(1,t/max(fi,1e-4))*np.minimum(1,(n/SR-t)/max(fo,1e-4)).clip(0)
    if env: e=e*np.interp(t*30,[a for a,_ in env],[b for _,b in env])
    x=pan(x*e[:,None],p)*10**(g/20); a=F(f)-(int((peak-s)/r*SR) if peak is not None else 0); 
    if a<0: x=x[-a:]; a=0
    B=FX if bus is None else bus; m=min(len(x),L-a); B[a:a+m]+=x[:m]
def fly(k,f0,f1,path,g=0.,s=0.,r=1.,c=26.,hp=0,lp=0,fo=.12):
    """path=[(frame,x,distance),...] in metres, x<0 = left of the camera. Loudness ~1/distance, pan from the angle, pitch from the speed towards us (Doppler)."""
    D=(f1-f0)/30; n=int(D*SR); t=np.arange(n)/SR; f=f0+t*30; X=np.interp(f,[q[0] for q in path],[q[1] for q in path]); Y=np.interp(f,[q[0] for q in path],[q[2] for q in path]); w=int(.04*SR); K=np.ones(w)/w
    X,Y=(np.convolve(np.pad(v,w,mode="edge"),K,"same")[w:-w] for v in(X,Y)); d=np.sqrt(X*X+Y*Y)+.25; v=np.gradient(d)*SR; ra=r*np.clip(1/(1+v/(c*4)),.72,1.4); i=np.cumsum(ra); x=src(k)[int(s*SR):].astype(float); 
    while len(x)<i[-1]+9: x=np.concatenate([x,x[::-1]])
    j=i.astype(int); u=(i-j)[:,None]; y=x[j]*(1-u)+x[j+1]*u; y=y.mean(1); 
    if hp: y=sg.sosfilt(sg.butter(2,hp,"hp",fs=SR,output="sos"),y)
    if lp: y=sg.sosfilt(sg.butter(2,lp,"lp",fs=SR,output="sos"),y)
    y/=np.abs(y).max()+1e-9; a=np.clip(X/(np.abs(Y)*.75+.6),-1,1)*.92; gain=np.clip(1.6/d,.05,1.3); e=np.minimum(1,t/.03)*np.minimum(1,(D-t)/fo).clip(0); y=y*gain/gain.max()*e*10**(g/20); FX[F(f0):F(f0)+n]+=np.stack([y*np.cos((a+1)*np.pi/4),y*np.sin((a+1)*np.pi/4)],1)*1.3
def sub(f,g,f0=95,f1=32,d=1.6,drop=9,bus=None):         # low drop under the big blows (the only generated tone in the mix)
    n=int(d*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*(f1*t+(f0-f1)*(1-np.exp(-t*drop))/drop))*np.exp(-t*2.6/d)*np.minimum(1,t/.002)*np.minimum(1,(d-t)/.1); B=BIG if bus is None else bus; a=F(f); m=min(n,L-a); B[a:a+m]+=x[:m,None]*10**(g/20)
def bed(k,a,b,g,s=0.,r=1.,hp=0,lp=0,env=None,fi=.4,fo=.4,side=0,room_=0.):   # long sound, level set by loudness not by peak
    D=(b-a)/30; x=src(k); n=int((D*r+.1)*SR); x=x[int(s*SR):]; 
    while len(x)<n+SR: c=SR; y=src(k); w=np.linspace(0,1,c)[:,None]; x=np.concatenate([x[:-c],x[-c:]*np.sqrt(1-w)+y[:c]*np.sqrt(w),y[c:]])
    x=pitch(x[:n],r).astype(float)[:int(D*SR)]
    if hp: x=sg.sosfilt(sg.butter(2,hp,"hp",fs=SR,output="sos"),x,axis=0)
    if lp: x=sg.sosfilt(sg.butter(2,lp,"lp",fs=SR,output="sos"),x,axis=0)
    t=np.arange(len(x))/SR; x/=np.sqrt((x**2).mean())+1e-9; e=np.minimum(1,t/fi)*np.minimum(1,(D-t)/fo).clip(0)
    if env: e*=np.interp(t*30+a,[q for q,_ in env],[q for _,q in env])
    if side: x=np.stack([x[:,0]*(1.35 if side<0 else .35),x[:,1]*(1.35 if side>0 else .35)],1)                 # two different recordings, one per ear = wide
    if room_: w=room(x,CAN); x=x*(1-room_)+w*room_*np.sqrt((x**2).mean()/((w**2).mean()+1e-12))
    AMB[F(a):F(a)+len(x)]+=x*e[:,None]*10**(g/20)
new=max(os.path.getmtime(H0+"/"+q) for q in("score.py","sampler.py")); old=R+"stems/music_pad.wav"
PS=subprocess.Popen([sys.executable,H0+"/score.py"] if not os.path.exists(old) or os.path.getmtime(old)<new else ["true"],stdout=subprocess.DEVNULL)   # the score is only played again when it changed
C={c["n"]:c for c in load()}
CAN=ir(2.6,.055,seed=5)
def cue(n): CUE[n]=1; c=C[n]; return c["a"],c["b"]
# ambience -------------------------------------------------------------------------------------------------------
a,b=cue(1); bed("Rain_Heavy",0,1260,-37,env=[(0,.55),(89,.6),(92,1),(200,1),(689,1),(690,0),(749,0),(752,.9),(1110,1),(1160,.8),(1189,.7),(1196,.55),(1259,.55)],fi=.01,fo=.01)
a,b=cue(2)                                                                                              # the pause: a whole canyon of rain, far and soft, no single splash close to the ear
for k_,s0,g,lp,sh in(("Storm_Medium",2.,-29.5,4200,-1),("Storm_Medium",12.,-29.5,4200,1),("Rain_Heavy",20.,-34,2600,0),("Storm_Far",1.,-27,1800,0)): bed(k_,a,b+4,g,s0,.92 if sh<0 else .97,lp=lp,side=sh,room_=.55)
a,b=cue(3); bed("Whistling_wind",a,b,-40,20.,env=[(0,1.1),(110,1),(160,.7),(640,.8),(689,1.6)]); bed("Eerie_wind",0,115,-43,4.,hp=300)
a,b=cue(4); bed("Whistling_wind",a,b,-38,2.); a,b=cue(5); bed("Cold_Arctic",a,b,-37,8.,fo=.2); bed("Eerie_wind",1190,1259,-43,4.,hp=300)
a,b=cue(6); lay("Thunder_Crack",a,-9,7.0,2.2,1.,fo=.9,p=-.2); lay("dull_could",a+3,-13,.1,1.4,.8,fo=.6,p=.2)
a,b=cue(7); lay("Castle",a,-9,.2,2.0,.9,fo=.7,p=.3); lay("Castle",a+32,-13,7.8,1.,.9,fo=.4,p=-.4)
a,b=cue(8); lay("long_distant",a,-20,.2,2.6,.8,fo=1.2,lp=900,fi=.3)
# movement -------------------------------------------------------------------------------------------------------
a,b=cue(9); lay("Drop_Rock",a-1,-15,.44,.16,.86,fo=.09,p=.08); lay("Heavy_stone",a-1,-19,.2,.4,1.25,fo=.3); lay("Drop_Rock",a+3,-25,.65,.08,1.15,fo=.05,p=.1); lay("Drop_Rock",a+6,-30,.83,.07,1.25,fo=.05,p=.05)
a,b=cue(10); lay("Smash_Rock",a,-4,.05,1.4,.72,fo=.5,p=-.1); lay("Heavy_stone",a,-4,.2,1.7,.55,fo=.8); lay("heavy_explosions_1",a,-6,.02,1.6,.72,fo=.8,lp=1400); lay("Boulders",a+2,-13,37.5,2.2,.9,fo=1.4,p=.25); sub(a,-7,80,34,1.2); lay("body_falls",a,-9,4.5,.6,.5,fo=.3)
a,b=cue(11); bed("Scree_Rock",a,b,-44,3.5,.6,hp=700,fo=.3); [lay("Drop_Rock",f,-31,.44+.21*(i%3),.10,1.3+.12*i,fo=.07,p=-.6+.3*i) for i,f in enumerate((40,52,61,70,82))]
a,b=cue(12); lay("bird_wings",a,-5,.26,.5,.55,fo=.25); lay("bird_wings",a+8,-9,1.1,.5,.6,fo=.3)
a,b=cue(13); bed("Whistling_wind",92,115,-29,30.,1.5,env=[(92,.1),(114,1.4)],fo=.02)
a,b=cue(14); lay("Rocks_falling",a,-9,33.2,1.,.95,fo=.4,p=-.3); lay("Heavy_stone",a,-11,2.62,.8,.6,fo=.4,p=.3); lay("Rocks_falling",a,-12,4.18,.9,.8,fo=.4,p=.2)
a,b=cue(15); lay("Smash_Rock",a,-4,1.55,1.1,.85,fo=.5,p=.1); lay("Hit_Rock",a,-6,.10,.9,.7,fo=.4); lay("falling_debris",a,-6,0,1.3,.8,fo=.6); sub(a,-9,85,38,.7)
a,b=cue(16); [lay("Drop_Rock",f,g,s,.22,r,fo=.12,p=p) for f,g,s,r,p in((130,-8,.44,.80,.05),(133,-10,.65,.92,.2),(135,-9,.83,.74,-.1),(138,-6,1.90,.66,.12),(141,-13,2.11,1.0,.3),(143,-16,2.23,1.15,.35))]; lay("Heavy_stone",130,-10,.2,.8,.8,fo=.5); lay("Heavy_stone",138,-11,4.52,.8,.95,fo=.5,p=.15)
a,b=cue(17); lay("bird_wings",a-6,-8,.26,.45,.5,fo=.2); lay("Action_Swirl",b-3,-9,0,.8,.6,fo=.1)
a,b=cue(18); lay("Scree_Rock",a,-8,4.2,1.1,.62,fi=.05,fo=.4,p=.2,env=[(0,.3),(12,1),(33,.5)]); lay("Landslide",a,-10,10.,1.4,.7,fi=.1,fo=.6,p=.3); lay("Hit_Rock",a+3,-11,.54,.5,.6,fo=.3,p=.3)
a,b=cue(19); lay("falling_debris",a,-3,0,1.8,.62,fo=.9); lay("Smash_Rock",a,-4,.05,1.2,.66,fo=.5,p=.15); lay("Boulders",a,-6,9.9,2.2,.85,fo=1.3,p=-.2); lay("Landslide",a+3,-8,12.,1.8,.8,fo=1.,p=.3); sub(a,-5,90,33,1.1)
for n,g in((20,-6),(21,-3)): a,b=cue(n); lay("body_falls",a,g-2,4.5,.6,.48,fo=.3); lay("Dull_expl",a,g-2,0,.9,.7,fo=.5,lp=900); lay("Drop_Rock",a+1,g-14,2.11,.5,.7,fo=.3,p=.2); sub(a,g-5,70,36,.5)
a,b=cue(22); lay("Fist_crack",a,-3,0,.4,.62,fo=.2); lay("Seq_2_1_Hit_3",a,-3,0,.37,.8,fo=.12); lay("Heavy_stone",a,-7,.2,.25,1.7,fo=.15,hp=500); lay("Dull_expl",a,-7,0,.8,.8,fo=.4,lp=700); lay("Hit_Rock",a,-9,.1,.2,1.1,fo=.1,hp=900)
a,b=cue(23); lay("Seq_2_1_Hit_3",563,-7,0,.37,.95,fo=.12,p=-.1); lay("Fist_crack",563,-10,0,.35,.75,fo=.15); lay("Action_Swirl",565,-14,0,.7,.6,fo=.2,p=-.3)
a,b=cue(24); lay("Fast_Action",a-1,-6,.6,.4,.45,fo=.2); lay("Seq_2_1_Hit_3",a,-5,0,.37,.7,fo=.15); lay("Body_hit",a,-7,.04,.7,.7,fo=.4); sub(a,-10,75,38,.45)
a,b=cue(25); lay("EFX_SD_Sliding_Whoosh_By_06",629,-4,.3,1.4,1.25,peak=1.15,fo=.04); lay("Action_Swish",626,-10,1.0,.35,.5,fo=.1)
a,b=cue(26); bed("Whistling_wind",a,b,-22,40.,1.25,env=[(a,.25),(660,.7),(675,1.5)],fi=.1,fo=.01); lay("bird_wings",652,-12,1.1,.4,.7,fo=.2,p=-.3); lay("bird_wings",664,-11,2.5,.4,.75,fo=.2,p=.3)
a,b=cue(27); lay("Smash_Rock",a+7,-6,1.55,.7,.7,fo=.4,p=-.2); lay("Heavy_stone",a+7,-9,.2,.7,.6,fo=.5); lay("Hit_Rock",a+13,-14,.54,.5,.75,fo=.3,p=.1); lay("Scree_Rock",a,-15,3.,1.,.7,fi=.05,fo=.5); lay("Drop_Rock",a+19,-13,1.9,.5,.8,fo=.3)
a,b=cue(28); lay("bird_wings",a,-4,.26,.5,.5,fo=.25,p=-.3); lay("Flare_whoosh",a,-7,.22,.7,.8,fo=.4,p=-.3); lay("Hit_Rock",a,-9,.1,.6,.6,fo=.3,p=-.3)
a,b=cue(29); lay("Action_Swirl",a,-5,0,.9,.7,fo=.2,p=.35); lay("Flare_whoosh",a,-9,.22,.5,1.2,fo=.3,p=.3); lay("Hit_Rock",a,-10,.54,.5,.8,fo=.3,p=.3)
a,b=cue(30); lay("Landslide",a,-24,3.,1.1,1.1,fi=.2,fo=.6,p=-.4); lay("Drop_Rock",a+9,-26,1.9,.4,1.,fo=.3,p=.4); lay("Drop_Rock",a+18,-29,2.23,.3,1.2,fo=.2,p=-.2)
# fly-bys: dragon belongs to the left, the calm one to the right ---------------------------------------------------
W6,W15,W34="EFX_SD_Sliding_Whoosh_By_06","EFX_SD_Sliding_Whoosh_By_15","EFX_SD_Sliding_Whoosh_By_34"
fly(W34,98,117,[(98,3.5,9.),(110,.5,4.),(115,-1.6,2.6),(117,-1.6,2.6)],-7,.6,.95)                       # drops out of the cloud to its ledge
fly(W6,190,204,[(190,-2.2,3.),(197,-.8,1.6),(204,2.4,6.)],-6,.7,1.1); fly("bird_wings",190,204,[(190,-2.2,3.),(204,2.,6.)],-6,.26,.55)      # launch, left to right
fly(W15,206,216,[(206,3.,3.),(211,.4,1.2),(216,-2.,2.)],-9,.3,1.1)                                       # slabs thrown right to left
fly(W6,240,254,[(240,-4.,6.),(249,-1.2,2.),(253,.1,1.2),(254,.1,1.2)],-4,.7,1.)                          # the dive
fly(W34,262,284,[(262,.6,1.6),(284,3.6,6.)],-10,1.1,.9); fly(W15,352,371,[(352,3.6,5.),(364,1.,1.6),(371,-.8,2.)],-7,.2,.9)      # thrown right / hurled into the pillar
fly(W15,556,584,[(556,2.4,3.),(570,.2,1.3),(584,-1.2,5.)],-9,.2,1.2); fly("Action_Swirl",617,631,[(617,2.6,2.2),(626,1.,1.2),(631,0.,1.)],-7,0,.8)
fly(W34,642,677,[(642,-.4,1.6),(660,-1.8,3.),(676,-.6,2.),(677,-.6,2.)],-6,.5,.8)                       # the fall
fly(W6,1040,1056,[(1040,-1.6,16.),(1050,-.6,5.),(1054,-.1,1.),(1056,1.2,2.)],-3,.4,1.05); fly("bird_wings",1040,1055,[(1040,-1.6,16.),(1055,0.,1.)],-6,.26,.6)     # flies over us
fly(W15,1055,1069,[(1055,.8,1.1),(1060,.6,3.),(1069,.2,14.)],-4,.35,1.25)                                # and the calm one shoots away from us
# fire, power, voices ---------------------------------------------------------------------------------------------
a,b=cue(31); lay("Monster_Growls",a,-4,11.4,1.15,.72,fi=.05,fo=.3,p=-.1); lay("alligator_growls",a,-6,1.75,1.1,.75,fi=.05,fo=.3,p=.15); lay("Elephant",a+3,-9,25.1,1.,.8,fi=.1,fo=.3); lay("spits_flame",a+8,-10,11.4,.8,.9,fi=.08,fo=.3)
lay("Panther",118,-12,20.,.8,.8,fi=.12,fo=.3,p=-.1)                                          # breath after landing
a,b=cue(32); bed("Low_and_ominous",a,b,-36,6.,1.3,lp=600,fi=.5,fo=.012)                       # power hum, cut dead when the stack falls
a,b=cue(33); lay("Swirl_Whoosh_HW_42",a,-13,1.4,.9,1.3,fi=.05,fo=.3,p=.2); lay("Heavy_Sci_Fi",a,-14,.94,.8,1.2,fo=.5); lay("Cement_slab",a+4,-14,.02,.8,1.4,fo=.5,hp=600,p=-.2)
a,b=cue(34); bed("Low_and_ominous",a,b,-25,8.,1.,env=[(a,.3),(369,1.2),(371,.5),(395,.3)]); lay("Panther",334,-10,2.,1.2,.9,fi=.2,fo=.3,p=.2,env=[(0,.4),(30,1)]); lay("Rocks_falling",346,-16,30.,.8,.7,fi=.3,fo=.1)
a,b=cue(35); lay("Flare_whoosh",a,-3,.22,.8,.7,fo=.4); lay("spits_flame",a,-6,.55,.6,1.,fo=.4); lay("Dull_expl",a,-9,0,.6,.9,fo=.4)
a,b=cue(36); lay("Flame_thrower",b+1,-12,17.8,.5,.8,rev=True,peak=18.2,fi=.3,fo=.02); lay("Monster_Growls",a,-14,21.9,.5,.6,rev=True,fi=.2,fo=.03,lp=1200)
a,b=cue(37); lay("spits_fire",a,-4,37.5,2.15,.86,fi=.03,fo=.2,p=-.15,env=[(0,1),(52,.9),(64,.55)]); lay("Flame_thrower",a,-6,60.,2.15,.75,fi=.05,fo=.2,p=.2,env=[(0,1),(52,.9),(64,.55)]); lay("Flare_whoosh",a,-5,.22,.8,.6,fo=.4)
lay("Flame_thrower",487,-10,64.,1.47,.6,fi=.1,fo=.01,lp=2600); bed("burning_with_rumble",a,531,-24,5.,1.3,fo=.01)          # inside the fire: duller, all around
a,b=cue(38); lay("Swirl_Whoosh_HW_42",a,-15,4.4,1.6,1.15,fi=.3,fo=.4,p=.4)
a,b=cue(39); bed("burning_with_rumble",a,b+14,-27,20.,1.8,env=[(a,.2),(628,1.5)],fo=.01); lay("Swirl_Whoosh_HW_42",a,-20,2.,1.3,1.6,fi=.8,fo=.02,p=.3)
a,b=cue(40); lay("HandDrum_Reverse",b+1,-11,4.6,1.6,1.,fi=.6,fo=.02,peak=6.2); lay("Swirl_Whoosh_HW_42",a,-14,6.8,1.,1.4,fi=.5,fo=.05)
a,b=cue(41)
for v,f0 in enumerate((843,852,861)):                                                                    # three throws, each a fan of needles, then stone chips where they land
    lay("Action_Swirl",f0-1,-8+v,0,.6,1.1+.1*v,fo=.15,p=.4); [lay("Action_Swish" if i%2 else "Fast_Action",f0+i*1.1,-12+v,(1.06,1.57)[i%2==0],.20,1.+.08*i,fo=.09,p=.7-.35*i) for i in range(4)]; lay("Hit_Rock",f0+4,-3+v,.54,.4,1.05,fo=.25,p=-.4); lay("Dropping_large",f0+5,-7+v,.39,.4,1.3,fo=.3,hp=500,p=-.5); sub(f0,-14+2*v,96,40-2*v,.55,14); lay("Dull_expl",f0,-12+2*v,0,.45,.8-.06*v,fo=.3,lp=900,p=-.2,bus=BIG)
a,b=cue(42); [lay("Atomic",a+q,g,.08,1.2,.9+.1*i,fo=.8,lp=700,p=p) for i,(q,g,p) in enumerate(((0,-7,-.2),(6,-12,.3),(12,-12.5,-.4),(19,-10,.1)))]
a,b=cue(43); lay("Flame_thrower",a,-4,17.7,1.1,.8,fo=.5); lay("Flare_whoosh",a,-3,.22,.9,.55,fo=.5); lay("Dull_expl",a,-5,0,1.,.7,fo=.6); sub(a,-7,90,36,.8)
a,b=cue(44); lay("Monster_Growls",a,0,30.4,1.6,.7,fi=.05,fo=.5,p=-.25); lay("Two_dragons",a+4,-6,2.6,1.3,.62,fi=.1,fo=.4,p=-.2); lay("Swirl_Whoosh_HW_42",a,-12,7.8,2.,1.1,fi=.2,fo=.4,p=.4); bed("burning_with_rumble",a,b+38,-23,8.,1.4,fi=.2,fo=.01)
a,b=cue(45); lay("HandDrum_Reverse",1099,-7,2.9,3.2,1.,fi=1.,fo=.008,peak=6.2); lay("Thunder_Boom",1099,-8,6.65,1.5,1.,rev=True,peak=8.12,fi=.5,fo=.008)
a,b=cue(46); lay("Monster_breathing",a,-19,11.3,2.3,.8,fi=.3,fo=.35,p=-.1); lay("Heavy_fire" if any("Heavy_fire" in k for k in FILE) else "Fire_bomb",a,-34,2.,2.2,.8,fi=.4,fo=.4,p=-.2)
# the blows ---------------------------------------------------------------------------------------------------------
a,b=cue(47); G=dict(bus=BIG); lay("heavy_explosions_1",a,-1,.02,2.2,.66,fo=1.2,**G); lay("Thunder_Boom",a,-3,6.62,2.6,.85,fo=1.6,**G); lay("Seq_2_1_Hit_3",a,-1,0,.37,.7,fo=.12,**G); lay("Smash_Rock",a,-6,.05,.8,.8,fo=.4,**G); sub(a,-1,120,32,1.7)
a,b=cue(48); lay("Cement_slab",a,-6,.02,1.1,.8,fo=.6,p=-.4); lay("Dropping_large",a+1,-7,.38,1.2,.8,fo=.7,p=.4); lay("Boulders",a,-9,22.2,.9,1.05,fo=.5,p=-.2); lay("Smash_Rock",a+4,-11,1.55,1.,1.,fo=.5,p=.5)
a,b=cue(49); lay("Large_expl",a,0,.04,2.4,.6,fo=1.3,**G); lay("Thunder_Crack",a,-3,7.07,2.4,.8,fo=1.5,**G); lay("Seq_2_1_Hit_3",a,0,0,.37,.6,fo=.12,**G); lay("Fist_crack",a,-4,0,.4,.6,fo=.2,**G); lay("Body_hit",a,-4,.04,.7,.6,fo=.4,**G); sub(a,0,130,29,2.)
a,b=cue(50); lay("heavy_explosions_2",a,-4,.02,1.3,.9,fo=.7); lay("Flare_whoosh",a,-6,.22,.7,1.1,fo=.4,p=.2); lay("Swirl_Whoosh_HW_42",a,-12,8.4,.8,1.6,fi=.01,fo=.5); lay("Elephant",a+3,-9,24.7,.9,.9,fi=.05,fo=.5,p=-.1)
a,b=cue(51); lay("Atomic",a,-2,.08,1.6,.75,fo=1.2,**G); lay("body_falls",a,-1,8.15,.7,.42,fo=.4,**G); lay("Smash_Rock",a,-4,.05,.9,.6,fo=.5,**G); lay("Boulders",a+1,-7,49.5,1.3,.8,fo=.9); lay("body_falls",a+6,-8,4.5,.45,.55,fo=.25,**G); sub(a,0,95,30,1.)
a,b=cue(52); lay("Large_expl",a,0,.04,4.4,.5,fo=2.4,**G); lay("Thunder_Boom",a,-1,6.62,4.8,.7,fo=2.6,**G); lay("heavy_explosions_1",a,-1,.02,2.6,.5,fo=1.6,**G); lay("Seq_2_1_Hit_3",a,0,0,.37,.5,fo=.12,**G); lay("Atomic",a+2,-5,.08,5.,.8,fo=2.8,lp=500,**G); lay("Boulders",a+14,-15,37.5,2.6,.8,fo=1.6,p=.3); sub(a,2,140,26,3.2,5)
# version 3: the river, and the new middle and ending. Water is the real rain recording, shaped into splashes ------------------
def water(f,g,d=.9,p=0.,big=0):
    lay("Rain_Heavy",f,g,6.+(f%7)*1.3,d,.82-.22*big,fi=.004,fo=d*.6,p=p,env=[(0,1.),(3,.75),(d*12,.30),(d*24,.10),(d*30,.0)]); lay("Rain_Heavy",f+1,g-5,15.+(f%5),d*.7,1.35,hp=1500,fi=.012,fo=d*.5,p=-p*.6,env=[(0,1.),(6,.5),(d*21,.0)])
    if big: lay("Dull_expl",f,g-3,0,.8,.6,fo=.5,lp=500,p=p)
water(381,-15,.7,-.3); water(386,-17,.7,.1); water(396,-13,1.0,0.,1); water(428,-20,.6,.4); water(487,-11,.8,0.,1); water(507,-9,.9,0.,1); water(575,-8,1.3,-.1,1); lay("bird_wings",574,-5,.26,.55,.45,fo=.3,p=-.2); lay("bird_wings",581,-9,1.1,.5,.5,fo=.3,p=-.1)
water(676,-4,1.6,0.,1); water(679,-9,1.4,.3); lay("Scree_Rock",680,-17,3.,.5,.6,fi=.05,fo=.15)
for f_,g_,p_ in((757,-30,.05),(761,-34,.1),(765,-33,-.05),(770,-36,.1)): lay("Drop_Rock",f_,g_,.65,.05,2.3,fo=.04,p=p_,hp=900)              # drops leave the stone
lay("Swirl_Whoosh_HW_42",757,-24,2.,1.2,1.5,fi=.4,fo=.5,p=.1)
for f_,g_,p_ in((843,-19,-.2),(852,-17,-.3),(861,-15,-.1)): water(f_,g_,.7,p_)
for f_,g_,p_ in((878,-21,-.2),(884,-22,.3),(890,-21,-.4),(897,-15,.1)): water(f_,g_,1.3,p_)
lay("Heavy_stone",937,-7,.2,1.0,.62,fo=.5,p=.05); sub(937,-10,90,34,.7,bus=FX)                     # the claw goes into the river bed: stone, and a low knock under it
lay("Monster_Growls",914,-15,11.4,.55,.55,fi=.10,fo=.25,p=-.1,lp=1500); water(937,-5,.9,.1,1); water(968,-8,1.3,0.,1); water(1048,-13,.5,-.2)
lay("Seq_2_1_Hit_3",1095,-2,0,.13,.8,fo=.02); lay("Fist_crack",1095,-5,0,.13,.7,fo=.02); lay("Flare_whoosh",1095,-9,.22,.13,1.2,fo=.02)      # contact: four frames, then nothing
for f_,p_,g_ in((1119,-.45,0),(1121,.45,-2)):                                                       # the two walls: body, rock, then what falls off it
    lay("Smash_Rock",f_,-4+g_,.05,1.0,.72,fo=.5,p=p_); lay("Heavy_stone",f_,-3+g_,.2,1.1,.55,fo=.6,p=p_*.7); lay("body_falls",f_,-1+g_,4.5,.6,.5,fo=.35,p=p_); sub(f_,-5+g_,82,32,.7,bus=FX)
for f_,g_,p_ in((1124,-24,-.4),(1129,-26,.45),(1137,-29,-.35)): lay("Scree_Rock",f_,g_,3.,.8,.8,fi=.05,fo=.4,p=p_)
for f_,d_,p_,r_ in((1138,.74,-.45,.62),(1142,.60,.45,.74)):                                          # both bodies slide down the wall: stone dragged on stone, pebbles, louder as they gather speed
    lay("Cement_slab",f_,-17,.10,d_,r_,fi=.22,fo=.14,lp=2600,p=p_,env=[(0,.25),(d_*30*.6,.8),(d_*30,1.)]); lay("Scree_Rock",f_+2,-20,5.,d_-.06,.9,fi=.2,fo=.14,p=p_,env=[(0,.3),(d_*30,1.)])
lay("Fist_crack",1180,-22,.02,.2,.8,fo=.1,p=-.05,lp=1800); lay("Drop_Rock",1180,-17,.44,.16,1.1,fo=.09); lay("Scree_Rock",1181,-34,5.,.4,1.1,fi=.02,fo=.2)     # the claw closes on the stone
lay("bird_wings",1191,-13,.26,.5,.5,fo=.25,p=-.2); lay("body_falls",1198,-7,4.5,.6,.45,fo=.35); lay("Heavy_stone",1198,-9,.2,1.1,.6,fo=.6,p=-.1); lay("Smash_Rock",1198,-14,.05,.9,.75,fo=.5,p=.1); sub(1198,-11,75,34,.8,bus=FX); lay("Drop_Rock",1201,-22,2.11,.3,.9,fo=.2,p=.25); lay("Panther",1200,-15,20.,1.0,.72,fi=.12,fo=.4,p=-.15)
for i,(f_,r_) in enumerate(((1212,.78),(1215,.86),(1218,.95),(1221,1.05))): lay("Drop_Rock",f_,-19-i,(.44,.65,.83,.44)[i],.12,r_,fo=.08,p=.06); lay("Heavy_stone",f_,-25-i,.2,.3,1.1+.1*i,fo=.2)
lay("Scree_Rock",1226,-37,5.,.35,1.3,fi=.05,fo=.2,p=-.2); lay("Swirl_Whoosh_HW_42",1243,-27,2.,.8,1.6,fi=.30,fo=.35,p=.05); lay("Drop_Rock",1239,-15,.44,.15,1.08,fo=.09,p=.03); lay("Heavy_stone",1239,-23,.2,.35,1.15,fo=.22)      # the last stone is put down
lay("body_falls",534,-9,4.5,.5,.55,fo=.3,p=-.1); sub(534,-13,78,36,.5,bus=FX); water(534,-17,.6,-.1); water(563,-16,.5,.1); lay("Scree_Rock",564,-25,3.,.35,1.1,fi=.02,fo=.2,p=.1)     # the head is driven down; the wrist is caught
lay("Swirl_Whoosh_HW_42",682,-9,2.,.42,1.15,fi=.16,fo=.12,p=-.2); lay("Rain_Heavy",683,-3,9.,.36,.95,fi=.12,fo=.10,p=.1,hp=300)                                                      # the sheet of water crosses the lens
assert sorted(CUE)==list(range(1,53))
# mix ---------------------------------------------------------------------------------------------------------------
def env_of(x,a=.002,r=.18):                              # follower at 1 ms steps
    h=SR//1000; e=np.abs(x).max(1)[:len(x)//h*h].reshape(-1,h).max(1); o=np.empty_like(e); v=0.; ka,kr=math.exp(-.001/a),math.exp(-.001/r)
    for i,z in enumerate(e): k=ka if z>v else kr; v=k*v+(1-k)*z; o[i]=v
    return np.repeat(o,h).tolist() and np.interp(np.arange(len(x)),np.arange(len(o))*h,o)
def gate(pts): return np.interp(np.arange(L)/SR*30,[p for p,_ in pts],[g for _,g in pts])[:,None]
def limit(x,c):                                          # look-ahead limiter
    m=int(.0015*SR); pk=np.abs(x).max(1); from_=sg.fftconvolve; from scipy.ndimage import maximum_filter1d as mx,uniform_filter1d as uf
    g=np.minimum(1,c/np.maximum(mx(pk,2*m+1),1e-9)); g=uf(-mx(-g,2*m+1),2*m+1); return x*g[:,None]
def lufs(p): o=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr; o=o[o.rfind("Summary"):]; return [float(re.search(k+r":\s+(-?[\d.]+)",o)[1]) for k in("I","LRA","Peak")]
d6=10**(-6/20); dip=[(0,1)]
for a,b in DIPS: dip+=[(a-3,1),(a+1,d6),(b-1,d6),(b+1,1)]
dip+=[(1260,1)]
def music():
    return {b:sf.read(R+f"stems/music_{b}.wav")[0] for b in("str","brass","drum","keys","pad")}
def mix(st,vol=dict(str=.74,brass=.70,drum=.95,keys=.85,pad=1.1)):
    can=ir(1.7,.045,seed=9); fx=FX+.16*room(FX,can); big=BIG+.14*room(BIG,can); amb=AMB
    dk=env_of(st['drum']*vol['drum'],.001,.09); pump=(1-.42*np.clip(dk*1.3,0,1))[:,None]                                  # strings and brass breathe under the drums
    mu=sum(vol[k]*x*(pump if k in('str','brass') else 1.) for k,x in st.items()); key=env_of(FX*.55+BIG); mu=mu*(1-.50*np.clip(key,0,1))[:,None]          # music steps back under every blow
    mu*=gate(dip); mu*=gate([(0,.33),(89,.36),(114,.62),(148,1),(158,.80),(203,.92),(260,1),(750,.75),(810,.9),(840,1),(1110,1),(1160,.62),(1188,.33),(1260,.33),(1440,.33)])
    mu*=gate([(0,1),(832,1),(841,.56),(872,.56),(886,.62),(903,.62),(914,1),(988,1),(998,.66),(1018,.66),(1030,1),(1440,1)])                              # room for the barrage and for the roar
    mu*=gate([(0,1),(115,1),(115.2,0),(148.6,0),(148.8,1),(254,1),(254.4,.45),(259.6,.45),(260,1),(530.6,1),(531,0),(537,0),(538,1),(632,1),(632.5,.35),(640.5,.35),(641,1),(689,1),(690,0),(750,0),(750.3,1),(1098.8,1),(1099,0),(1110,0),(1110.03,1),(1260,1),(1260+TAIL/SR*30,1)])
    amb=amb*gate(dip)*gate([(0,1),(530.6,1),(531,.2),(537,.2),(540,1),(1098.8,1),(1099,0),(1110,0),(1110.03,1),(1260,1),(1440,1)])
    fx=fx*gate([(0,1),(689,1),(690.5,0),(749,0),(750,1),(1098.8,1),(1099,0),(1110,0),(1110.03,1),(1440,1)]); big=big*gate([(0,1),(688,1),(690.5,0),(749,0),(750,1),(1098.8,1),(1099,0),(1110,0),(1110.03,1),(1135,1),(1165,.35),(1190,.06),(1260,0),(1440,0)])
    big=big*gate([(0,1),(1114.5,1),(1118,.43),(1124,.43),(1131,.85),(1136,1),(1440,1)])                      # the boom leans back while the two bodies hit the rock
    return mu,fx,big,amb
def glue(x,th=.32,ratio=2.2):                             # gentle bus compression
    e=env_of(x,.012,.16); g=np.where(e>th,(e/th)**(1/ratio-1),1.); return x*g[:,None]
def wrap(x): y=x[:N].copy(); t=x[N:N+int(1.2*SR)]; y[:len(t)]+=t*.5*np.linspace(1,0,len(t))[:,None]; return y       # last ring carries over into the first second
def join(y,n=480):                                        # the last sample runs into the first one without a step (10 ms, far too small to hear)
    d=(y[0]-y[-1])-(y[1]-y[0]+y[-1]-y[-2])/2; r=(1-np.cos(np.linspace(0,np.pi,n)))[:,None]/2; y=y.copy(); y[-n:]+=r*d/2; y[:n]-=r[::-1]*d/2; return y
def master(x,p,target=-14.,ceil=.78):
    x=wrap(x); g=1.; 
    for _ in range(4): y=join(limit(x*g,ceil)); sf.write(p,y.astype(np.float32),SR,subtype="PCM_24"); I,lra,pk=lufs(p); g*=10**((target-I)/20)
    return y,dict(LUFS=I,range=lra,peak=pk,gain=round(20*math.log10(g),1))
if __name__=="__main__":
    out=R+os.environ.get("MIX","mix")+"/"; os.makedirs(out,exist_ok=True); PS.wait(); assert PS.returncode==0; st=music(); mu,fx,big,amb=mix(st); full=glue(mu+fx+amb+big)
    from concurrent.futures import ThreadPoolExecutor as TP
    J=[(full,out+f"full_mix.wav",-14.),(mu,out+f"music_only.wav",-16.),(fx+big+amb,out+"effects_only.wav",-17.)]
    for (_,p,_t),(y,i) in zip(J,TP(3).map(lambda j:master(*j),J)): print(os.path.basename(p),i)
    for k,x in dict(mu=mu,fx=fx,big=big,amb=amb).items(): np.save(out+k+".npy",x[:N].astype(np.float32))
    json.dump(sorted(os.path.relpath(p,R) for p in USED),open(out+"used_effects.json","w"),indent=0)
