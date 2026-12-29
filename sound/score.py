"""The duel's own music, written to the frame and played by real recorded instruments (VSCO-2 orchestra, CC0; drums CC0).
Key: E minor, Japanese hirajoshi colour (E F# G B C). 16th note = 3.2 frames in the fight, 3.0 frames in the climax, stretched a hair so every bar starts on a cut or a blow."""
from sampler import *
import sampler as S_
# 1. stones and rain: the motif --------------------------------------------------------------------------------
MOT=[(3,76),(18,78),(36,83),(57,84),(75,83),(90,79),(104,78)]
def motif(o,upto=999,v=1.):
    for i,(f,m) in enumerate(MOT):
        if f<upto:
            note("piano",m,o+f,4.5,.50*v,-.08,"keys",.002,1.2,cents=0,hum=.003); note("glock",m+12,o+f,4.,.085*v,.25,"keys",.001,1.,cents=0,hum=.004)
            if i%2==0: note("piano",(40,None,47,None,43,None,42)[i],o+f,5.,.30*v,.1,"keys",.002,1.4,cents=0); note("harp",(52,None,59,None,55,None,54)[i],o+f,4.,.20*v,.3,"keys",.002,1.,cents=0)
motif(0); motif(1190,60)
chord(0,115,(52,59),.30,"vc_soft",[(0,.35),(.6,.8),(1,1.15)],-.25,"pad",.02,.5); chord(30,115,(71,78),.10,"vn_sus",UP,.0,"pad",.02,.9)
hit("bells","fx_med",34,.16,.75,.2,6.,1.,"pad"); hit("bells","fx3_short",74,.12,.62,-.3,4.,1.,"pad")
note("cb_sus",28,88,27/30,.55,0,"pad",.5,.02,UP); hit("cym","scrape_2",96,.12,.7,.3,.6,.05,"pad")
# 2. the eyes open ----------------------------------------------------------------------------------------------
for m,p in((52,-.4),(53,.0),(58,.3),(64,-.2)): note("vc_spic",m,149,.45,.60,p,att=.001,hum=.001)
for m,p in((76,-.4),(77,.4),(83,0)): note("vn_spic",m,149,.35,.42,p,att=.001,hum=.001)
hit("cym","metal_2_ff",149,.42,1.12,.1,2.2,.5,"drum",hp=600); hit("gong","scrape_3",149,.30,1.25,-.2,1.2,.4,"drum")
chord(150,158,(76,77),.20,"vn_trem",UP,.1,"pad",.05,.02); hit("bd","roll_short",150,.30,.9,0,.3,.05,"drum")
# 3. the fight ---------------------------------------------------------------------------------------------------
drive(158,203,14,0,1); chord(158,203,(40,47),.42,"vc_sus",UP); note("cb_sus",28,158,45/30,.55,.1,att=.2,env=UP)
stab(158,0,.8,.5); line([(168,59),(178,60),(188,59),(196,54),(203,None)],"hn_sus",.34,-.3,"brass")
drive(203,215,4,5,2,True); stab(203,5,.7,.3)
drive(215,253,12,0,2,mute=((229,248),)); stab(215,0,1.,.35)
for f in(232,240): DON(f,.42)
chord(226,253,(71,72,76),.42,"vn_trem",UP,-.2,rel=.02); chord(228,253,(47,53),.42,"vc_sus",UP,rel=.02,att=.3)
# blow one at 253, black and white until 259: the drums let it ring
stab(253,0,1.1,.25,False); DON(253,1.15,True,1.6)
drive(260,295,11,5,3); stab(260,5,1.,.5); line([(260,79),(273,83),(284,84),(295,None)],"vn_sus",.34,-.35,"str"); 
drive(295,328,10,0,2,True); stab(295,0,.7); line([(302,64),(312,67),(320,66),(328,None)],"hn_sus",.34,-.3,"brass")
drive(328,350,7,3,2); chord(328,370,(76,81),.40,"vn_trem",UP,-.2,rel=.05); note("tb_sus",45,328,22/30,.35,.3,"brass",.2,.1,UP)
drive(350,370,6,5,3,True); stab(350,5,.8); note("tb_sus",48,352,18/30,.42,.3,"brass",.2,.04,UP)
drive(370,396,8,4,3); stab(370,4,1.15,.5); DON(370,1.,True); line([(370,83),(383,81),(390,78),(396,None)],"vn_sus",.36,-.35,"str")
stab(396,0,.8,.3); DON(396,.9); chord(396,423,(47,54,59),.45,"vc_sus",UP,rel=.02,att=.3); chord(400,423,(71,78),.36,"vn_trem",UP,-.2,rel=.02); note("cb_sus",35,398,25/30,.55,.1,att=.3,env=UP,rel=.02)
hit("bd","roll_short",407,.5,.9,0,.52,.03)
# the fire: brass theme over the full row of drums
TH=lambda o,s:[(o,64),(o+8*s,66),(o+12*s,71,1.1),(o+20*s,72,1.15),(o+24*s,71),(o+28*s,67),(o+32*s,66)]
drive(423,487,20,0,3); stab(423,0,1.2,.6); DON(423,1.1,True)
b=TH(423,2.0)+[(487,64)]; line(b,"hn_sus",.52,-.30,"brass"); line([(f,m-12,*g) for f,m,*g in b],"tb_sus",.46,.30,"brass"); note("cb_sus",28,423,64/30,.6,.1); chord(423,487,(40,47),.4,"vc_sus")
# walking through it: only the steps, a held low note and the theme, quieter and closer
DON(487,1.15,True); DON(507,1.3,True); note("cb_sus",28,487,40/30,.75,.0,rel=.02); note("tu_sus",40,487,42/30,.40,.1,"brass",.05,.02); chord(487,529,(64,67),.40,"vn_trem",UP,-.1,rel=.02)
line([(490,59),(499,64),(507,66),(516,71,1.2),(529,None)],"hn_sus",.50,-.2,"brass",rel=.03)
for q,f in enumerate((517,520,523,525,527)): DOKO(f,.4+.13*q,.3*(-1)**q)
# jaw shut at 531, two bars of air
drive(540,555,5,0,1); stab(540,0,.6,.3)
drive(555,575,6,5,2); drive(575,598,7,4,3); stab(575,4,1.,.4); DON(575,1.,True); line([(555,76),(561,78),(568,79),(575,83),(585,84),(592,83),(598,None)],"vn_sus",.36,-.35,"str")
drive(598,630,10,4,1,mute=((598,630),))
for f in(601,608,614,619,623,626,628): DON(f,.30+.012*(f-601))
chord(596,630,(71,72,78),.55,"vn_trem",UP,-.2,rel=.01); chord(596,630,(47,53),.50,"vc_sus",UP,rel=.01,att=.3); note("tb_sus",47,604,26/30,.45,.3,"brass",.4,.01,UP); note("hn_sus",59,610,20/30,.40,-.3,"brass",.3,.01,UP)
DON(630,1.3,True,1.6); stab(630,4,1.3,.25,False)
# the fall: strings slide down with the body
s=35/11
for i,m in enumerate((84,83,79,78,76,72,71,67,66,64,60)): note("vn_spic",m,641+i*s,.2,.42,-.3); note("va_spic",m-12,641+i*s,.2,.36,.3); note("vc_spic",m-24,641+i*s,.22,.42,0)
chord(641,676,(84,79),.40,"vn_sus",[(0,1),(1,.7)],-.2,rel=.02); chord(641,676,(48,43),.42,"vc_sus",UP,rel=.02)
for i in range(11): DOKO(641+i*s,.25+.05*i,.3*(-1)**i)
hit("bd","roll_short",664,.7,.85,0,.38,.02); DON(676,1.4,True,1.2); stab(676,0,1.2,.45,False); hit("gong","hit_fff",676,.45,.7,0,3.,.5)
# 4. rain alone 690-749, then one note, then the cello -----------------------------------------------------------
note("piano",40,752,5.,.55,0,"keys",.002,1.5,cents=0); note("piano",64,752,5.,.30,-.1,"keys",.002,1.5,cents=0); note("piano",67,776,4.,.30,.1,"keys",.002,1.2,cents=0); note("piano",66,794,3.,.28,0,"keys",.002,1.2,cents=0)
line([(762,52),(780,55),(796,54),(810,None)],"vc_sus",.42,-.2,"str",.2,.35,1.15); line([(768,40),(796,35),(810,None)],"cb_sus",.36,.15,"str",.25,.3,1.1); chord(780,812,(64,71),.20,"vn_sus",UP,-.2,"pad",.1,.5)
# 5. both at full power --------------------------------------------------------------------------------------------
drive(810,840,10,4,1,True); chord(810,840,(47,54,59),.42,"vc_sus",UP); chord(810,840,(71,78),.42,"vn_trem",UP,-.2,rel=.03)
PR=[(840,870,10,0),(870,910,13,5),(910,928,6,2),(928,958,10,6),(958,968,3,5),(968,998,10,5),(998,1040,14,0),(1040,1055,5,5),(1055,1068,4,3),(1068,1079,4,4),(1079,1086,2,4),(1086,1099,4,4)]
for a,b_,n,r in PR:
    quiet=1060<=a<1083; drive(a,b_,n,r,2 if quiet or a==870 else 3,fill=b_-a>=18); stab(a,r,.65 if quiet else 1.05,.45); lo=deg(r,1); note("cb_sus",lo-12 if lo-12>=28 else lo,a,(b_-a)/30,.6,.1); chord(a,b_,(lo+12,lo+19 if r!=1 else lo+18),.36,"vc_sus",p=-.1)
CL=[(840,64),(852,66),(858,71,1.1),(870,72,1.15),(882,71),(894,67),(903,69),(910,71,1.1),(919,74,1.1),(928,78,1.15),(943,76),(951,74),(958,72),(968,76,1.15),(983,79,1.15),(998,83,1.25),(1016,84,1.25),(1026,83,1.2),(1040,79),(1048,76),(1055,81,1.15),(1068,83,1.2),(1079,84,1.2),(1086,87,1.3),(1099,None)]
line(CL,"vn_sus",.46,-.38,"str",.08,.03); line([(f,m and m-12,*g) for f,m,*g in CL],"hn_sus",.54,-.25,"brass",.06,.01); line([(f,m and m-24,*g) for f,m,*g in CL if f>=958],"tb_sus",.44,.32,"brass",.06,.01)
chord(998,1099,(76,83),.26,"vn_trem",UP,.3,rel=.01)
for q in range(12): DOKO(1080+q*1.6,.35+.05*q,.35*(-1)**q)
# 6. the late boom, one wide chord -----------------------------------------------------------------------------------
RL=[(0,1),(.25,.8),(1,.12)]
for m,i,g,p in((28,"cb_sus",.9,0),(40,"vc_sus",.5,-.3),(47,"vc_sus",.5,.3),(40,"tu_sus",.5,.1),(52,"tb_sus",.42,.35),(59,"tb_sus",.40,.25),(64,"hn_sus",.42,-.35),(66,"hn_sus",.30,-.25),(71,"vn_sus",.34,-.4),(78,"vn_sus",.30,-.2),(83,"vn_sus",.26,.2)): note(i,m,1110,(2.6 if i=="tu_sus" else 3.4),g,p,"brass" if i[:2] in("tb","tu","hn") else "str",.004,1.2,RL,off=.03)
DON(1110,1.6,True,3.); DON(1110.4,1.2,True,2.4); hit("gong","hit_fff",1110,.75,.62,0,6.,2.); hit("cym","fff_loose_2",1110,.45,.8,-.2,4.5,2.)
chord(1160,1259,(48,55,64),.30,"vc_soft",[(0,.2),(.3,.8),(.8,.6),(1,.35)],-.2,"pad",.6,.8); note("piano",48,1160,5.,.30,0,"keys",.002,1.5,cents=0)
def cresc(f_end,v,name="roll2_cresc",top=3.84,r=1.):    # cymbal swell that arrives exactly on a frame
    n,D=[q for q in K["cym"] if name in q[0]][0]; x=pitch(raw(O+n),r); e=int((top/r)*SR); x=x[max(0,e-int(1.6*SR)):e].copy(); x*=np.linspace(0,1,len(x))[:,None]**1.6; x[-240:]*=np.linspace(1,0,240)[:,None]; put("drum",x/np.abs(x).max(),f_end-len(x)/SR*30,v)
for f,v in((253,.30),(423,.34),(630,.38),(840,.34),(998,.34),(1099,.55)): cresc(f,v)
# koto-like plucks: harp, hard and short, falling hirajoshi run on the cuts
for f0 in(223,390,870,1016):
    for i,m in enumerate((88,84,83,79,78,76)): note("harp",m,f0+i*1.6,.35,.26,-.5+.2*i,"keys",.001,.2,cents=3)
def score():
    H=ir(2.3,.018); wet=dict(str=.30,brass=.34,drum=.11,keys=.42,pad=.45); lvl=dict(str=1.,brass=.95,drum=1.,keys=1.,pad=1.); out={}
    for b,x in BUS.items():
        x=x.astype(float)
        if b=="str": x=eq(sg.sosfilt(sg.butter(2,48,"hp",fs=SR,output="sos"),x,axis=0),(220,-4,.9),(2600,3.,.8))
        if b=="brass": x=eq(sg.sosfilt(sg.butter(2,70,"hp",fs=SR,output="sos"),x,axis=0),(320,-3,1.),(1800,2.5,.9))
        if b=="drum": x=eq(x,(62,3.,1.),(300,-5,.9),(3600,5,.8))
        out[b]=(x+wet[b]*room(x,H))*lvl[b]
    return out
if __name__=="__main__":
    out=score(); os.makedirs(R+"stems",exist_ok=True)
    for b,x in out.items(): sf.write(R+f"stems/music_{b}.wav",x.astype(np.float32),SR,subtype="FLOAT"); print(b,"peak",round(float(np.abs(x).max()),2),"rms by section",[round(float(20*np.log10(np.sqrt((x[a*1600:z*1600]**2).mean())+1e-9)),1) for a,z in((0,115),(158,253),(260,423),(423,531),(540,630),(641,690),(750,810),(840,998),(998,1099),(1110,1190),(1190,1260))])
    json.dump(sorted(os.path.relpath(p,R) for p in S_._raw),open(R+"used_music.json","w"),indent=0)
