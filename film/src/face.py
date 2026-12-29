"""Faces that act. Real eyelids, brows, nostrils, lips and pupils for both fighters, laid over the locked designs at run time (the .blend is never changed).
apply("A"|"B", {slider:value}) sets a face.  Sliders, 0 = the sculpted face:
 lid 0 wide .. 1 shut | low 0 .. 1 lower lid pushed up | slant -1 tired/sad .. +1 angry | brow -1 worried .. +1 furrowed | lift both brows up
 gx,gz gaze (+gx = towards the nose, +gz = up) | pup pupil size, iris iris size (1 = normal)
 dragon: snarl nose scrunch cheek grim(lower lip)   calm one: open wide(1=normal) corner(-1 down..+1 up) grit skew
 any slider + ".L" / ".R" changes one side only."""
import bpy,math,numpy as np
from mathutils import Euler,Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
from lib import V,attr,bind,outline
import mats
film=None
SINK=.0048                                                                                  # the calm one's eyes sit in the skull, not on it
HA=V(0,-.47,2.80); HB=V(0,-.03,1.86)
BASE=dict(A=dict(lid=.20,low=.12,slant=.45,brow=0.,lift=0.,gx=0.,gz=0.,pup=1.,iris=1.,snarl=0.,nose=0.,scrunch=0.,cheek=0.,grim=0.,frill=0.),
          B=dict(lid=.22,low=.10,slant=.25,brow=0.,lift=0.,gx=0.,gz=0.,pup=1.,iris=1.,open=0.,wide=1.,corner=0.,grit=0.,skew=0.,cheek=0.,glow=.25))
# named faces --------------------------------------------------------------------------------------------------------------
X_=dict(A=dict(
 calm={}, glare=dict(lid=.42,low=.34,slant=1.05,brow=.85,pup=.55,nose=.35,snarl=.28,scrunch=.3,cheek=.3),
 roar=dict(lid=.30,low=.62,slant=1.,brow=1.,pup=.35,iris=.86,nose=1.,snarl=1.,scrunch=1.,cheek=1.,grim=1.,frill=1.),
 snarl=dict(lid=.38,low=.5,slant=1.,brow=.95,pup=.45,nose=.8,snarl=.9,scrunch=.8,cheek=.7,grim=.5,frill=.5),
 shock=dict(lid=-.10,low=-.05,slant=-.25,brow=-.6,lift=.8,pup=.28,iris=.72,nose=.6,grim=.3,frill=.7),
 pain=dict(lid=.74,low=.80,slant=.7,brow=1.,pup=.4,nose=.9,snarl=.85,scrunch=1.,cheek=1.,grim=.9,**{"lid.R":.60}),
 pride=dict(lid=.36,low=.20,slant=.55,brow=.3,lift=.15,pup=.8,nose=.35,gz=-.15), tired=dict(lid=.58,low=.16,slant=-.55,brow=-.75,pup=1.7,iris=1.08,gz=-.25), shut=dict(lid=1.,low=.25,slant=0.)),
 B=dict(calm={}, serene=dict(lid=1.,low=.05,slant=.25,brow=.12,corner=-.1,wide=.84), snap=dict(lid=.16,low=.10,slant=.80,brow=.55,pup=.45,iris=.95,corner=-.2,wide=.84,glow=.8),
 glare=dict(lid=.50,low=.36,slant=1.1,brow=1.,pup=.5,corner=-.4,wide=.86,glow=.6), strain=dict(lid=.50,low=.46,slant=1.15,brow=1.,pup=.40,iris=.95,open=.0,wide=.84,corner=-.55,cheek=.35,glow=1.),
 shock=dict(lid=.06,low=.05,slant=.45,brow=.25,lift=.25,pup=.45,iris=.90,wide=.8,corner=-.25,glow=.5),recoil=dict(lid=.64,low=.56,slant=1.2,brow=1.,pup=.35,wide=.80,corner=-.6,cheek=.4,glow=.8), smirk=dict(lid=.50,low=.24,slant=.6,brow=.35,corner=.20,skew=.6,wide=.82),
 respect=dict(lid=.56,low=.14,slant=-.35,brow=-.5,pup=1.3,gz=-.25,corner=-.05,wide=.82)))
def named(w,e): return {**BASE[w],**X_[w][e]} if isinstance(e,str) else {**BASE[w],**e}
def blend(a,b,t): return {q:a.get(q,a.get(q.split(".")[0],0.))*(1-t)+b.get(q,b.get(q.split(".")[0],0.))*t for q in {**a,**b}}
# geometry helpers ---------------------------------------------------------------------------------------------------------
def seg(X,a,b,r):
    a,b=V(*a),V(*b); ba=b-a; t=np.clip((X-a)@ba/(ba@ba),0,1); d=np.linalg.norm(X-a-t[:,None]*ba,axis=1); return np.exp(-(d/r)**2),t
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def get(o): X=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get("co",X); return X.reshape(-1,3)
def ga(o,n): a=np.empty(len(o.data.vertices)); o.data.attributes[n].data.foreach_get("value",a); return a
def sa(o,n,v): o.data.attributes[n].data.foreach_set("value",np.asarray(v,np.float32))
H={}; EY={}; LID={}; NU,NV=26,9
EYE=dict(A=lambda s:(HA+V(s*.0965,-.125,.029),V(.026,.064,.0235),(-20,s*8,-s*20)),B=lambda s:(HB+V(s*.0445,-.0905+SINK,-.010),V(.0355,.0165,.0100),(0,-s*28,s*30)))
def eyept(w,s,t,psi,g):
    """Point on the eyeball grown by g. t -1..1 = outer to inner corner, psi 90 = top, 0 = facing out, -90 = bottom."""
    c,r,rot=EYE[w](s); R=np.array(Euler([math.radians(q) for q in rot]).to_matrix()); r=r+g; q=np.sqrt(np.clip(1-t*t,0,1)); a=np.radians(psi)
    P=np.stack([s*r[0]*q*np.cos(a),-r[1]*t,r[2]*q*np.sin(a)],-1) if w=="A" else np.stack([-s*r[0]*t,-r[1]*q*np.cos(a),r[2]*q*np.sin(a)],-1)
    return c+P@R.T
def deltas(w,o,X):
    D={}; z=lambda:np.zeros_like(X)
    if w=="A":
        L=X-HA; ax=np.abs(L[:,0]); D={q:z() for q in("brow+","brow-","lift","snarl","nose","scrunch","cheek","grim")}
        for s in(1,-1):
            m=ss(-.012,.012,s*L[:,0]); g,t=seg(L,(s*.040,-.225,.052),(s*.140,.01,.100),.040); g=g*m*ss(-.005,.030,L[:,2]); i=1-t
            D["brow+"]+=np.stack([-s*.012*i,-.024*np.ones_like(i),-.046*i-.030*t],1)*g[:,None]; D["brow-"]+=np.stack([-s*.004*i,.004*i,.042*i-.024*t],1)*g[:,None]; D["lift"]+=np.stack([0*i,.004*i,.018+0*i],1)*g[:,None]
            g,t=seg(L,(s*.084,-.10,-.052),(s*.056,-.50,-.056),.030); g=g*m*np.sin(np.clip(t*1.15,0,1)*math.pi*.92)**.7; D["snarl"]+=np.stack([s*.010*g,-.002*g,.036*g],1)
            c=V(s*.036,-.530,.004); g=np.exp(-(np.linalg.norm(L-c,axis=1)/.030)**2)*m; D["nose"]+=(L-c)*g[:,None]*.55+np.stack([s*.007*g,0*g,.008*g],1)
            g,t=seg(L,(s*.090,-.20,-.024),(s*.142,.04,-.014),.030); D["cheek"]+=np.stack([s*.006*g*m,0*g,.018*g*m],1)
            if "Jaw" in o.name: g,t=seg(L,(s*.074,-.14,-.110),(s*.05,-.49,-.106),.022); D["grim"]+=np.stack([s*.009*g*m,0*g,-.017*g*m],1)
        g=np.exp(-(L[:,0]/.066)**2)*ss(-.02,.02,L[:,2])*ss(-.47,-.42,L[:,1])*(1-ss(-.20,-.15,L[:,1])); u=(L[:,1]+.55*ax)/.050; sw=1-np.abs((u%1)*2-1); D["scrunch"][:,2]=g*(.012*sw**1.6-.003); D["scrunch"][:,1]=g*.006
    else:
        L=X-HB; ax=np.abs(L[:,0]); D={q:z() for q in("brow+","brow-","lift","cheek","chin")}
        for s in(1,-1):
            m=ss(-.004,.004,s*L[:,0]); g,t=seg(L,(s*.014,-.100,.020),(s*.082,-.042,.058),.017); g=g*m*(L[:,1]<.02); i=1-t
            D["brow+"]+=np.stack([-s*.003*i,-.0055*i-.002*t,-.0135*i+.004*t],1)*g[:,None]; D["brow-"]+=np.stack([0*i,0*i,.010*i-.004*t],1)*g[:,None]; D["lift"]+=np.stack([0*i,0*i,.009+0*i],1)*g[:,None]
            g,t=seg(L,(s*.030,-.092,-.045),(s*.066,-.060,-.034),.016); D["cheek"]+=np.stack([0*g,-.002*g,.0065*g],1)*m[:,None]
        g=ss(-.090,-.099,L[:,2])*ss(.0,-.045,L[:,1])*(1-ss(.045,.075,ax)); D["chin"]=np.stack([0*g,.10*g,-1.*g],1)
    return D
def lidmesh(w,s,up,coll,arm,mat,ink):
    n=("L" if s>0 else "R"); X=np.zeros((NU*NV,3)); F=[(i*NU+j,i*NU+j+1,(i+1)*NU+j+1,(i+1)*NU+j) for i in range(NV-1) for j in range(NU-1)]
    if (s>0)!=up: F=[f[::-1] for f in F]
    if w=="B": F=[f[::-1] for f in F]
    me=bpy.data.meshes.new("lid"); me.from_pydata(X.tolist(),[],F); o=bpy.data.objects.new(f"Fighter_{w}_{'UpLid' if up else 'LowLid'}.{n}",me); coll.objects.link(o); me.materials.append(mat); me.polygons.foreach_set("use_smooth",[True]*len(F))
    for a in(("belly","seam","crack","mouth","along") if w=="A" else ("dark","line")): attr(o,a,np.full(len(X),0. if a in("seam","along") else -1.))
    r=eyept(w,s,np.tile(np.linspace(-1,1,NU),NV),np.repeat(np.linspace(100,0,NV),NU),.002); a=o.data.attributes.new("rest","FLOAT_VECTOR","POINT"); a.data.foreach_set("vector",r.astype(np.float32).ravel())
    bind(o,arm,"head"); me.materials.append(ink)                                        # the last rows of faces are the inked lid edge
    me.polygons.foreach_set("material_index",[1 if i//(NU-1)>=NV-2 else 0 for i in range(len(F))]); o.visible_shadow=False; o.hide_viewport=True; return o
def setup(flat):
    """Once after the scene is open."""
    M=mats.get(); 
    for w,nm in(("A",("Fighter_A_Head","Fighter_A_Jaw","Fighter_A_CheekShards")),("B",("Fighter_B_Head",))):
        arm=bpy.data.objects[f"Fighter_{w}_Rig"]
        for q in nm:
            o=bpy.data.objects[q]; X=get(o); H[q]=(w,o,X.copy(),deltas(w,o,X) if "Shards" not in q else None)
        sk=bpy.data.objects[f"Fighter_{w}_Head"]; col=sk.users_collection[0]
        for s,n in((1,"L"),(-1,"R")):
            e=bpy.data.objects[f"Fighter_{w}_Eye.{n}"]; EY[w,n]=(e,get(e),s)
            if w=="B": q=EY[w,n][1]+V(0,SINK,0); e.data.vertices.foreach_set("co",q.ravel()); e.data.update(); EY[w,n]=(e,q,s)
            LID[w,n]=[lidmesh(w,s,u,col,arm,sk.data.materials[0] if w=="A" or not u else flat("5B5289",None,0.,0),flat("0B0A12" if w=="A" else "1A1230",None,0.,0)) for u in(True,False)]
    o=bpy.data.objects["Fighter_B_Head"]; X=get(o); L=X-HB; ax=np.abs(L[:,0]); mo=np.where(L[:,1]<-.05,np.minimum(.0012+.0010*(ax<.012)-np.abs(L[:,2]+.0955-ax*.20),(.027-ax)*.2),-1); d=ga(o,"dark"); H["drawn"]=(d,np.where((mo>-.004)&(L[:,1]<-.05)&(np.abs(L[:,2]+.0955-ax*.2)<.006)&(ax<.036),-.01,d))
    Q=[tuple(p.vertices) for p in o.data.polygons]; H["bvh"]=BVHTree.FromPolygons([tuple(v) for v in X],Q)
    H["m"]=dict(ink=flat("140D22",None,0.,0),dark=flat("2A1030",None,0.,0),teeth=o.data.materials[0]); H["ink"]=flat("0B0A12",None,0.,0); H["m"]["pale"]=flat("6D7686",None,0.,0)
    o=bpy.data.objects["Fighter_A_Head"]; X=get(o); H["bvhA"]=BVHTree.FromPolygons([tuple(v) for v in X],[tuple(p.vertices) for p in o.data.polygons]); kd=KDTree(len(X)); [kd.insert(v,i) for i,v in enumerate(X)]; kd.balance(); H["kdA"]=kd
TONE={}
def sockets(m,c): return [i for n in m.node_tree.nodes for i in n.inputs if hasattr(i,"default_value") and getattr(i,"type","")=="RGBA" and not i.is_linked and max(abs(a-b) for a,b in zip(i.default_value[:3],c[:3]))<1e-4]
def tone(dark=0.,glow=0.):
    """dark 0..1 = drama of the calm one's shadow side; glow 0..1 = its eyes"""
    L=mats.lin; P=mats.PAL; b=bpy.data.objects["Fighter_B_Head"].data.materials[0]; e=EY["B","L"][0].data.materials[0]
    if not TONE: TONE.update(sh=sockets(b,L(P["b_skin_sh"])),lit=sockets(b,L(P["b_skin"])),wh=sockets(e,L("F6F4FC")),ir=sockets(e,L(P["b_eye"])),co=sockets(e,L("C07CFF"))); 
    for k,a,z,t in(("sh",P["b_skin_sh"],"3A3258",dark),("lit",P["b_skin"],"C9C4DC",dark*.6),("wh","E4DEF6","4B3590",glow*.9),("ir",P["b_eye"],"B050FF",glow),("co","C07CFF","F1DCFF",glow)):
        for i in TONE[k]: i.default_value=(*[x+(y-x)*t for x,y in zip(L(a)[:3],L(z)[:3])],1)
def surf(x,z,off=.0009):
    h=H["bvh"].ray_cast(Vector((x,-.30,z)),Vector((0,1,0))); return V(*(h[0]+h[1]*off)) if h[0] is not None else V(x,-.12,z)
def strips(name,parts,arm,coll):
    """parts=[(points NxMx3, material)] as one object on the head bone"""
    X=[];F=[];MI=[];ms=[]
    for P,m in parts:
        a,b,_=P.shape; o=len(X); X+=P.reshape(-1,3).tolist(); q=[(o+i*b+j,o+i*b+j+1,o+(i+1)*b+j+1,o+(i+1)*b+j) for i in range(a-1) for j in range(b-1)]; F+=q
        if m not in ms: ms.append(m)
        MI+=[ms.index(m)]*len(q)
    me=bpy.data.meshes.new(name); me.from_pydata(X,[],F); [me.materials.append(m) for m in ms]; me.polygons.foreach_set("material_index",MI); me.polygons.foreach_set("use_smooth",[True]*len(F)); o=bpy.data.objects.new(name,me); coll.objects.link(o); o.visible_shadow=False
    for a,v in(("dark",-1.),("line",-1.)): attr(o,a,np.full(len(X),v))
    h=arm.pose.bones["head"]; o.matrix_world=arm.matrix_world@h.matrix@arm.data.bones["head"].matrix_local.inverted(); return o
def apply(w,E,fx):
    E=named(w,E); g=lambda q,n=None:E.get(f"{q}.{n}",E.get(q,0.)) if n else E.get(q,0.); arm=bpy.data.objects[f"Fighter_{w}_Rig"]
    if arm.location.y<-100: return
    for q in[q for q in H if q.startswith(f"Fighter_{w}")]:
        _,o,X,D=H[q]
        if D is None:                                                                  # cheek blades stand up when it rages
            c=np.where(X[:,:1]>0,1,-1); k=(np.clip(X[:,1:2]+.45,0,.3)/.3); Y=X+np.concatenate([c*.055,0*c,.030+0*c],1)*k*E["frill"]
        else:
            Y=X.copy(); b=E["brow"]; W=dict(snarl=E.get("snarl",0),nose=E.get("nose",0),scrunch=E.get("scrunch",0),grim=E.get("grim",0),cheek=E["cheek"],lift=E["lift"],chin=E.get("open",0)*.024); W["brow+"]=max(b,0); W["brow-"]=max(-b,0)
            for n_,d in D.items():
                if abs(W[n_])>1e-4: Y+=d*W[n_]
        o.data.vertices.foreach_set("co",Y.ravel()); o.data.update()
    for n,s in(("L",1),("R",-1)):
        e,X,_=EY[w,n]; c,r,rot=EYE[w](s); R=np.array(Euler([math.radians(q) for q in rot]).to_matrix()); gx,gz,pu,ir=g("gx",n),g("gz",n),g("pup",n),g("iris",n)
        if w=="A":
            d=X-(HA+V(s*.122,-.137,.027)); y,z=d[:,1]+gx*.020,d[:,2]-gz*.010; sa(e,"iris",.0205*ir-np.hypot(y,z)); sa(e,"slit",.0042*pu*np.clip(1-np.abs(z)/(.024*ir),0,1)-np.abs(y)); sa(e,"glint",.0052-np.hypot(y+.009,z-.009))
        else:
            q=(X-c)@R; y,z=q[:,0]+s*.004+s*gx*.010,q[:,2]-gz*.004; sa(e,"iris",.0112*ir-np.hypot(y,z)); sa(e,"slit",.0032*pu-np.hypot(y*1.5,z*.6)); sa(e,"glint",.0026-np.hypot(y+.0045,z-.0042))
        e.data.update(); t=np.linspace(-1,1,NU); L=g("lid",n); sl=g("slant",n); lo=g("low",n)
        up=(66-96*L if w=="A" else 64-92*L)-sl*(30 if w=="A" else 34)*t*(1-.55*max(L-.6,0)/.4)+(4 if w=="A" else 7)*(1-t*t); dn=-(70-84*lo)-sl*8*t; up=np.minimum(up,88); dn=np.maximum(dn,-92); m_=ss(.80,1.,np.array(L)); up=up*(1-m_)+(-24-10*(1-t*t))*m_; dn=dn*(1-m_)+(up+3)*m_; dn=np.minimum(dn,up+3)
        for o,edge,st in((LID[w,n][0],up,118),(LID[w,n][1],dn,-118)):
            v=np.concatenate([np.linspace(0,1-((.17 if w=="A" else .12+.10*max(0,min(1,(L-.75)/.25))) if st>0 else .06),NV-1),[1.]]); P=np.stack([eyept(w,s,t,st+(edge-st)*q,(.0030 if w=="A" else .0011)+(.0016 if w=="A" else .0006)*(q>.85)) for q in v]); o.data.vertices.foreach_set("co",P.ravel()); o.data.update()
    if w=="B": mouth(E,arm,fx); tone(film.SP.get("dark",.35),E.get("glow",0.))
    if w=="B" and E.get("glow",0)>.05 and E["lid"]<.95:
        for n,s in(("L",1),("R",-1)):
            p=arm.matrix_world@arm.pose.bones["head"].matrix@arm.data.bones["head"].matrix_local.inverted()@Vector(tuple(HB+V(s*.0445,-.1085,-.010))); cp=film.cam.location; nrm=(arm.matrix_world.to_3x3()@arm.pose.bones["head"].matrix.to_3x3()@arm.data.bones["head"].matrix_local.to_3x3().inverted())@Vector((s*.45,-.9,0)); vis=ss(-.05,.35,np.array(nrm.normalized().dot((cp-p).normalized())))
            if vis>.05: q=p+(cp-p).normalized()*.02; g_=E["glow"]*float(vis)*(1-.15*E["lid"]); film.glow(q,.120,"8A3CFF",.62*g_,2.8); film.glow(q,.050,"B777FF",.70*g_,2.2); film.glow(q,.022,"F6EAFF",.95*g_,1.6)
    creases(w,E,arm,fx)
def mouth(E,arm,fx):
    o=H["Fighter_B_Head"][1]; sa(o,"dark",H["drawn"][1]); o.data.update(); m=H["m"]; op,wd,co,gr,sk=E["open"],E["wide"],E["corner"],E["grit"],E["skew"]; N=25; x=np.linspace(-1,1,N); hw=.0265*wd; z0=-.0955
    up=[];dn=[]
    for u in x:
        a=abs(u); c=co*(1+sk*u) ; z=HB[2]+z0+.0030+(.03+.16*max(c,0))*hw*a+min(c,0)*.0075*a**1.6+(.0025*op*(1-a*a)); p=surf(u*hw,z,.0012); sh=(1-a**(3.2 if gr>.5 else 2.2)); up.append(p); dn.append(p+V(0,.0010*op,-.026*op*sh-.0004)*1.)
    up,dn=np.array(up),np.array(dn); mid=lambda t:up*(1-t)+dn*t+V(0,-.0018*math.sin(t*math.pi)*(op>.05),0); th=(.0009+.0010*np.exp(-(x/.35)**2)*(op<.1)+.0005*(op>.1))[:,None]*V(0,0,1)*(.35+.65*np.sqrt(1-x**2*.94))[:,None]
    P=[(np.stack([up+th+V(0,-.0010,0),up-th+V(0,-.0010,0)]),m["ink"])]
    if op>.04:
        P.append((np.stack([mid(t) for t in np.linspace(0,1,5)]),m["dark"])); P.append((np.stack([dn+th*.8+V(0,-.0010,0),dn-th*.8+V(0,-.0010,0)]),m["ink"])); f=V(0,-.0009,0)
        if gr>.05:
            P.append((np.stack([mid(.10)+f,mid(.90)+f])[:,2:-2],m["teeth"])); P.append((np.stack([mid(.47)+f*1.7,mid(.53)+f*1.7])[:,2:-2],m["ink"]))
            for j in range(4,N-3,3): c_=np.stack([np.stack([mid(t)[j]+f*1.7+V(-.00035,0,0),mid(t)[j]+f*1.7+V(.00035,0,0)]) for t in(.12,.88)]); P.append((c_,m["ink"]))
        else: P.append((np.stack([mid(.03)+f,mid(.26)+f])[:,3:-3],m["teeth"]))
    strips("Mouth",P,arm,fx)
def creases(w,E,arm,fx):
    """The few ink strokes an animator adds for anger or pain; they grow out of nothing as the face tightens."""
    b=max(0,E["brow"]); P=[]; ink=H["m"]["ink"]
    def stroke(pts,wd,out):
        p=np.array(pts); n_=len(p); t=np.linspace(0,1,n_); d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; q=np.cross(d,out); q/=np.linalg.norm(q,axis=1)[:,None]+1e-9; h=(wd*np.sin(np.clip(t*.85+.12,0,1)*math.pi)**.8)[:,None]; P.append((np.stack([p-q*h,p+q*h]),ink))
    if w=="B":
        if b>.15:
            for s in(1,-1):
                u=np.linspace(0,1,9); L=.25+.75*b; stroke([surf(s*(.0095+.058*q*L),HB[2]+.0135-.004*b+.034*q*L-.008*(q*L)**2,.0016)+V(0,-.0030*b*(1-q),0) for q in u],.0021*b,V(0,-1,0)); 
            if b>.6:
                for s in(1,-1): stroke([surf(s*.0048,HB[2]+.020+.016*q*(b-.6)*2.5,.0014) for q in np.linspace(0,1,5)],.0008,V(0,-1,0))
        if E["cheek"]>.3:
            for s in(1,-1): stroke([surf(s*(.034+.024*q),HB[2]-.040+.010*q-.012*(1-q),.0014) for q in np.linspace(0,1,7)],.0009*E["cheek"],V(0,-1,0))
    if w=="A":
        k=max(b,E["scrunch"]); lt=H["m"]["pale"]
        if k>.15:
            o=H["Fighter_A_Head"]; Y=get(o[1]); L0=o[2]-HA; tr=H["kdA"]
            def on(s,y,z,out=.0025):                                                    # sits on the moved skin
                r=H["bvhA"].ray_cast(Vector((s*.40,HA[1]+y,HA[2]+z)),Vector((-s,0,0))); p=r[0] if r[0] is not None else Vector((s*.1,HA[1]+y,HA[2]+z)); i=tr.find(p)[1]; return V(*p)+(Y[i]-o[2][i])+(V(*r[1]) if r[1] is not None else V(s,0,0))*out
            for s in(1,-1):
                u=np.linspace(0,1,9)
                stroke([on(s,-.225+.175*q,.040+.062*q**1.2+.006*math.sin(q*3.1)) for q in u],.0060*k,V(s,0,.2)); P[-1]=(P[-1][0],H["ink"])          # the black under the brow
                for y0,z0,dy,dz,w_ in((-.215,-.006,.120,-.016,.0026),(-.200,-.026,.085,-.020,.0020)): stroke([on(s,y0+dy*q*k,z0+dz*q*k+.012*math.sin(q*2.6)) for q in u],w_*k,V(s,0,.2)); P[-1]=(P[-1][0],lt)
                if E["snarl"]>.3:
                    for j in range(3): stroke([on(s,-.300-.055*j-.018*q,.020-.034*q*E["snarl"]) for q in u],.0021*E["snarl"],V(s,0,.2)); P[-1]=(P[-1][0],lt)
    if P: strips("Creases",P,arm,fx)
