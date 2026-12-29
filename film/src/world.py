"""Wet basalt storm canyon: left ledge, high right ledge, central pillar (whole and broken), ridges, crater, rain, mist, lights."""
from lib import *
import mats
LEDGE_A=V(-3.0,0,0.); LEDGE_B=V(3.4,1.2,3.0); PILLAR=V(.35,5.6,-3.)
def column(R,x,y,z0,z1,r,sides=6,tilt=.03):
    a0=R.random()*6.28; k=[r*(.86+.28*R.random()) for _ in range(sides)]; X=[];n=max(2,int((z1-z0)/1.6)+1)
    for i in range(n+1):
        z=z0+(z1-z0)*i/n; q=1-.10*(i==n)-.06*R.random(); ox,oy=(R.random(2)-.5)*tilt*r*3
        for j in range(sides): a=a0+6.283*j/sides; X.append((x+ox+math.cos(a)*k[j]*q,y+oy+math.sin(a)*k[j]*q,z+(R.random()-.5)*.10*r*(i==n)))
    F=[(i*sides+j,i*sides+(j+1)%sides,(i+1)*sides+(j+1)%sides,(i+1)*sides+j) for i in range(n) for j in range(sides)]+[tuple(range(sides))[::-1],tuple(n*sides+j for j in range(sides))]
    return np.array(X),F,np.zeros(len(X))
def cluster(R,cx,cy,rx,ry,top,bottom,r,rough=.4):
    out=[]; s=r*1.68
    for i in range(-int(rx/s)-1,int(rx/s)+2):
        for j in range(-int(ry/s)-1,int(ry/s)+2):
            x=i*s+(j%2)*s/2; y=j*s*.87; d=(x/rx)**2+(y/ry)**2
            if d<1: out.append(column(R,cx+x,cy+y,bottom,top-(d**2.2)*rough*4-R.random()*rough*(d>.22),r*1.03))
    return merge(out)
def rockobj(name,p,c,bev=.03,t=.02):
    o=obj(name,p[0],p[1],c,mats.get()["rock"],False)
    if bev: m=o.modifiers.new("Bevel","BEVEL"); m.width=bev; m.segments=1
    if t: outline(o,t,mats.get()["ink"])
    return o
def build():
    R=np.random.default_rng(11); W=coll("Canyon"); C={k:coll(k,W) for k in("Ledges","Pillar_Intact","Pillar_Shattered","Ridges","Crater","Rubble","Rain","Mist")}
    rockobj("Ledge_Left",cluster(R,-3.4,.5,3.0,2.6,0.,-7,.55,.25),C["Ledges"]); rockobj("Ledge_Right",cluster(R,3.7,1.7,2.0,2.0,3.0,-7,.48,.25),C["Ledges"])
    rockobj("Pillar",cluster(R,*PILLAR[:2],1.35,1.2,9.5,-7,.48,.8),C["Pillar_Intact"])
    st=cluster(R,*PILLAR[:2],1.35,1.2,1.6,-7,.48,2.6); rockobj("Pillar_Stump",st,C["Pillar_Shattered"])
    for i in range(46):                                                                                                        # pre-cut chunks, thrown out and settled
        a=R.random()*6.28; d=1.2+R.random()**.7*3.6; s=.18+R.random()**2*.75; z=-2.6+R.random()*.5+(s*.4); q=column(R,0,0,-s*.8,s*.8,s*.55); M=np.array(Euler(R.random(3)*6.28).to_matrix()); o=rockobj(f"Pillar_Chunk{i:02d}",(q[0]@M.T,q[1],q[2]),C["Pillar_Shattered"],.02); o.location=(PILLAR[0]+math.cos(a)*d,PILLAR[1]-1.5+math.sin(a)*d*.8,z)
    q=column(R,0,0,-2.6,2.6,.62); M=np.array(Euler((1.25,.35,.5)).to_matrix()); o=rockobj("Pillar_Fallen",(q[0]@M.T,q[1],q[2]),C["Pillar_Shattered"]); o.location=(1.4,3.6,-1.7)
    for i,(y,n,h,w) in enumerate(((15,9,9,2.3),(26,11,15,3.2),(42,13,23,5.))):
        for s in(-1,1):
            parts=[]
            for k in range(n): x=s*(3.2+i*1.7+k*w*.62+R.random()*w*.3); parts.append(column(R,x,y+R.random()*4,-9,h*(.45+.55*min(1,k/3.))+R.random()*h*.25-2,w*.62,7))
            rockobj(f"Ridge{i}{'LR'[s>0]}",merge(parts),C["Ridges"],0,.02+.02*i)
    # canyon floor with a crater ring
    n=90; X=[];F=[]
    for i in range(n+1):
        for j in range(n+1):
            x=(i/n-.5)*46; y=-6+j/n*44; X.append((x,y,-3+.28*math.sin(x*1.3+y*.4)*math.cos(y*1.1)+R.random()*.16))
    for i in range(n):
        for j in range(n): F.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
    rockobj("Floor",(np.array(X),F,None),C["Ledges"],0,0)
    parts=[]
    for ring,(r,h,k) in enumerate(((1.7,.75,17),(2.4,.45,21))):
        for i in range(k):
            a=6.283*i/k+R.random()*.2; p=V(math.cos(a)*r,math.sin(a)*r*.8,-.25); d=V(math.cos(a)*(.6+.3*R.random()),math.sin(a)*(.6+.3*R.random())*.8,h*(.7+.6*R.random())); parts.append(shard(p,p+d,.34+.14*R.random(),i+ring*40,(0,0,1),.45))
    o=rockobj("Crater_Rim",merge(parts),C["Crater"],.02); o.location=(0,1.6,-2.9)
    pr=[]
    for i in range(60): s=.05+R.random()**2*.24; q=column(R,0,0,-s,s,s*.8,5); M=np.array(Euler(R.random(3)*6.28).to_matrix()); a=R.random()*6.28; d=1.2+R.random()*3; pr.append((q[0]@M.T+V(math.cos(a)*d,1.6+math.sin(a)*d*.8,-2.75),q[1],q[2]))
    rockobj("Rubble",merge(pr),C["Rubble"],0,.012)
    # sky
    m,g=mats.new("Sky"); tc=g.n("ShaderNodeTexCoord").outputs["Window"]; nz=g.noise(g.vm("MULTIPLY",tc,(1.4,3.4,1)),2.2,5); s=g.n("ShaderNodeSeparateXYZ"); g.put(s.inputs[0],tc); v=g.m("ADD",s.outputs[1],g.m("MULTIPLY",g.m("SUBTRACT",nz,.5),.65)); c=g.mix(g.gt(v,.34),mats.lin("97A2B0"),mats.lin("8792A1")); c=g.mix(g.gt(v,.56),c,mats.lin("717C8B")); c=g.mix(g.gt(v,.76),c,mats.lin("5A6472")); c=g.mix(g.gt(v,.93),c,mats.lin("48515E")); mats.finish(g,c,0.,bw=1.)
    o=obj("Sky",[(-300,70,-90),(300,70,-90),(300,70,420),(-300,70,420)],[(0,1,2,3)],C["Ridges"],m)
    for i,(x,y,z,w,h) in enumerate(((-1,9,-1.2,16,5),(2,13,1.5,22,6),(-3,20,3,30,9),(0,4.4,-2.3,13,2.6))): o=obj(f"Mist{i}",[(-.5,0,-.5),(.5,0,-.5),(.5,0,.5),(-.5,0,.5)],[(0,1,2,3)],C["Mist"],mats.get()["mist"]); o.location=(x,y,z); o.scale=(w,1,h); o.visible_shadow=False
    L=coll("Lights")
    for nm,col in(("Key_Grey","L_grey"),("Blue","L_blue"),("Violet","L_violet")):
        l=bpy.data.lights.new(nm,"SUN"); l.color=mats.lin(mats.PAL[col])[:3]; l.energy=1; l.angle=.0; o=bpy.data.objects.new(nm,l); L.objects.link(o)
    lights(); s_=bpy.context.scene.eevee; s_.shadow_pool_size="1024"
    w=bpy.context.scene.world or bpy.data.worlds.new("World"); bpy.context.scene.world=w; return C
def aim(o,d): o.rotation_euler=Vector(d).to_track_quat("-Z","Y").to_euler()
def lights(key=(.35,.75,-.75),blue=(.95,-.35,-.12),violet=(-.95,-.30,-.05)):
    """Directions the light travels."""
    for n,d in(("Key_Grey",key),("Blue",blue),("Violet",violet)): o=bpy.data.objects[n]; o.hide_render=d is None; d and aim(o,d)
def rain(cam,seed=0,n=520,near=1.6,far=16,lean=.13):
    """Slanted streaks filling whatever the camera sees."""
    old=bpy.data.objects.get("Rain"); 
    if old: bpy.data.objects.remove(old)
    R=np.random.default_rng(seed); sc=bpy.context.scene; mw=cam.matrix_world; X=[];F=[]; tx=cam.data.sensor_height/2/cam.data.lens; asp=sc.render.resolution_x/sc.render.resolution_y; rt=mw.to_3x3()@Vector((1,0,0)); dn=Vector((lean,0,-1)).normalized()
    for i in range(n):
        d=near+(far-near)*R.random()**1.4; p=mw@Vector(((R.random()*2.3-1.15)*tx*asp*d,(R.random()*2.3-1.15)*tx*d,-d)); l=(.10+.16*R.random())*tx*d*1.1; w=.0011*tx*d*(1+1.0*(R.random()>.85)); a=p-dn*l/2; b=p+dn*l/2; k=len(X); X+=[tuple(a-rt*w*.3),tuple(a+rt*w*.3),tuple(b+rt*w),tuple(b-rt*w)]; F.append((k,k+1,k+2,k+3))
    o=obj("Rain",X,F,bpy.data.collections["Rain"],mats.get()["rain"],False); o.visible_shadow=False; return o
