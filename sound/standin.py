"""Free stand-ins for the 19 sounds that may not be shared (see README.md). Each one is put together from CC0 recordings, with its hits at the same
times as in the original, so every cue still lands on its frame. Used only when the original is not in sound/pro/.
One line = one piece: (its mark lands here, recording, mark inside the recording, seconds before, seconds after, pitch, how loud, backwards?)"""
import numpy as np
W="WEAPWhip_Whip_whoosh"; H="Heavy_stone"; C="Cement_slab"; D="Dropping_large"; Y="WHSH_Scifi_swish_by"
PARTS={
 "Rain_Heavy":[(t,"RAIN_Steady_Heavy",.5,0,41,1.,1.,0) for t in(0,40,80)],
 "Storm_Medium":[(0,"RAIN_with_Wind",1.5,0,42,1.,1.,0)],
 "Storm_Far":[(0,"RAIN_Distant_Thunder",0,0,47,.9,1.,0)],
 "Thunder_Boom":[(6.66,"dull_could",.12,.1,10,.9,1.,0)],
 "Thunder_Crack":[(7.09,"Castle_Thunder",.23,.1,14,1.,1.,0)],
 "HandDrum_Reverse":[(6.2,"Castle_Thunder",.23,.02,6.1,.8,1.,1)],
 "Action_Swirl":[(.22,W,1.56,.2,.8,.7,1.,0)],
 "Action_Swish":[(t,W,m,.10,.5,1.1,1.,0) for t,m in((.17,3.27),(1.08,7.63),(1.78,5.48),(2.55,9.80),(3.32,11.78))],
 "Fast_Action":[(t,W,m,.08,.35,1.4,1.,0) for t,m in((.14,5.48),(.61,3.27),(1.12,9.80),(1.60,7.63))],
 "EFX_SD_Sliding_Whoosh_By_06":[(1.15,Y,34.45,1.,2.2,.9,1.,0)],
 "EFX_SD_Sliding_Whoosh_By_15":[(.8,Y,47.2,.8,3.5,.9,1.,0)],
 "EFX_SD_Sliding_Whoosh_By_34":[(.8,Y,38.7,.8,4.5,.9,1.,0)],
 "Swirl_Whoosh_HW_42":[(0,Y,3.2,0,9.6,.8,1.,0)],
 "Heavy_Sci_Fi":[(.96,C,.04,.03,1.3,.65,1.,0)],
 "Hit_Rock":[(.12,D,.40,.02,.5,1.2,1.,0),(.56,D,1.66,.02,.6,1.2,.8,0)],
 "Seq_2_1_Hit_3":[(.08,"Body_hit",.05,.03,.28,.9,1.,0)],
 "Smash_Rock":[(.06,H,2.64,.05,1.4,.9,1.,0),(.06,C,.04,.03,1.2,.8,.7,0),(1.57,H,8.53,.05,1.2,.9,1.,0),(1.57,D,.40,.02,1.,.9,.7,0)],
 "Drop_Rock":[(t,H,m,.03,.42,r,1.,0) for t,m,r in((.30,.21,1.7),(.66,4.54,1.9),(.87,2.64,1.8),(1.91,6.66,1.6),(2.12,.21,2.),(2.42,4.54,2.1))],
 "Scree_Rock":[(0,"Rocks_falling",18.6,0,9.8,1.1,1.,0)]}
def build(name,find,raw,pitch,SR):
    """the stand-in as a recording of its own, or None if its parts are missing"""
    k=next((n for n in PARTS if n.startswith(name) or name.startswith(n)),None)
    if k is None or not all(find(p[1]) for p in PARTS[k]): return None
    out=np.zeros((int(SR*125),2),np.float32); end=0
    for t,rec,m,b,a,r,g,back in PARTS[k]:
        x=raw(find(rec)); x=x[max(0,int((m-b)*SR)):int((m+a)*SR)].copy(); x=pitch(x,r) if r!=1 else x; n=len(x); pre=min(m,b)/r
        if back: x=x[::-1]; pre=n/SR-pre
        x=x/(np.abs(x).max()+1e-9)*g; f=min(n//3,int(SR*(1. if a>20 else .02))); w=np.sin(np.linspace(0,np.pi/2,max(f,2)))[:,None]; x[:len(w)]*=w; x[-len(w):]*=w[::-1]
        i=int((t-pre)*SR); x=x[max(0,-i):]; i=max(0,i); out[i:i+len(x)]+=x[:len(out)-i]; end=max(end,i+len(x))
    return out[:end]
