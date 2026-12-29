"""Sculpting and rigging helpers: blended volumes -> clean quad mesh, crisp zones as vertex values, bones, posing."""
import bpy, numpy as np, math
from mathutils import Matrix, Vector, Euler
V=lambda *a: np.array(a,dtype=np.float64)

# ---------------------------------------------------------------- volumes
class Sculpt:
    def __init__(s): s.p=[]
    def cone(s,a,b,r1,r2,bone,k=.06,sub=False): s.p.append(("c",V(*a),V(*b),r1,r2,bone,k,sub,None)); return s
    def ell(s,c,r,bone,k=.06,rot=(0,0,0),sub=False): s.p.append(("e",V(*c),V(*r),0,0,bone,k,sub,np.array(Euler([math.radians(x) for x in rot]).to_matrix()))); return s
    def box(s,c,r,rd,bone,k=.03,rot=(0,0,0),sub=False): s.p.append(("b",V(*c),V(*r),rd,0,bone,k,sub,np.array(Euler([math.radians(x) for x in rot]).to_matrix()))); return s
    def path(s,pts,rad,bones,k=.06):
        for i in range(len(pts)-1): s.cone(pts[i],pts[i+1],rad[i],rad[i+1],bones[i] if isinstance(bones,(list,tuple)) else bones,k)
        return s
    @staticmethod
    def dist(q,P):
        t,a,b,r1,r2,_,_,_,R=q
        if t=="c":
            ba=b-a; h=np.clip(((P-a)@ba)/max(ba@ba,1e-9),0,1); return np.linalg.norm(P-a-h[...,None]*ba,axis=-1)-(r1+(r2-r1)*h)
        L=(P-a)@R
        if t=="e":
            k0=np.linalg.norm(L/b,axis=-1); k1=np.linalg.norm(L/(b*b),axis=-1); return k0*(k0-1)/np.maximum(k1,1e-6)
        d=np.abs(L)-(b-r1); return np.linalg.norm(np.maximum(d,0),axis=-1)+np.minimum(d.max(-1),0)-r1
    @staticmethod
    def bounds(q):
        t,a,b,r1,r2,*_=q
        if t=="c": r=max(r1,r2); return np.minimum(a,b)-r,np.maximum(a,b)+r
        r=float(np.linalg.norm(b)) if t=="b" else float(b.max()); return a-r,a+r
    def field(s,h):
        B=[s.bounds(q) for q in s.p if not q[7]]; lo=np.min([b[0] for b in B],0)-4*h; hi=np.max([b[1] for b in B],0)+4*h
        n=np.ceil((hi-lo)/h).astype(int)+1; F=np.full(n,9.,np.float32); ax=[lo[i]+h*np.arange(n[i]) for i in range(3)]
        for q in s.p:
            k,sub=q[6],q[7]; b0,b1=s.bounds(q); m=k+4*h
            i0=np.maximum(((b0-m-lo)/h).astype(int),0); i1=np.minimum(((b1+m-lo)/h).astype(int)+2,n)
            if (i1<=i0).any(): continue
            sl=tuple(slice(i0[i],i1[i]) for i in range(3)); P=np.stack(np.meshgrid(*[ax[i][sl[i]] for i in range(3)],indexing="ij"),-1)
            d=s.dist(q,P).astype(np.float32); f=F[sl]
            if sub: d=-d; e=np.maximum(k-np.abs(f-d),0)/k; F[sl]=np.maximum(f,d)+e*e*k*.25
            else: e=np.maximum(k-np.abs(f-d),0)/k; F[sl]=np.minimum(f,d)-e*e*k*.25
        return F,lo
    def mesh(s,h):
        F,lo=s.field(h); I=F<0; n=F.shape
        c=lambda i,j,k: F[i:n[0]-1+i,j:n[1]-1+j,k:n[2]-1+k]
        cnt=sum((c(i,j,k)<0).astype(np.int8) for i in(0,1) for j in(0,1) for k in(0,1)); act=(cnt>0)&(cnt<8); idx=np.full(act.shape,-1,np.int64); A=np.argwhere(act); idx[act]=np.arange(len(A))
        S=np.zeros((len(A),3)); N=np.zeros(len(A)); g=lambda o: F[A[:,0]+o[0],A[:,1]+o[1],A[:,2]+o[2]]
        for d in range(3):
            for u in(0,1):
                for v in(0,1):
                    o=[0,0,0]; o[(d+1)%3]=u; o[(d+2)%3]=v; e=list(o); e[d]=1; f0,f1=g(o),g(e); m=(f0<0)!=(f1<0); t=np.where(m,f0/np.where(m,f0-f1,1),0); p=np.array(o,float)[None].repeat(len(A),0); p[:,d]=t; S[m]+=p[m]; N+=m
        X=lo+h*(A+S/N[:,None]); Q=[]
        for d in range(3):
            a,b=(d+1)%3,(d+2)%3; s0=[slice(None)]*3; s1=[slice(None)]*3; s0[d]=slice(0,-1); s1[d]=slice(1,None); ch=I[tuple(s0)]!=I[tuple(s1)]; E=np.argwhere(ch); E=E[(E[:,a]>0)&(E[:,b]>0)&(E[:,a]<n[a]-1)&(E[:,b]<n[b]-1)]
            def cell(u,v): T=E.copy(); T[:,a]-=u; T[:,b]-=v; return idx[T[:,0],T[:,1],T[:,2]]
            q=np.stack([cell(1,1),cell(0,1),cell(0,0),cell(1,0)],1); fl=I[E[:,0],E[:,1],E[:,2]]; q[~fl]=q[~fl][:,::-1]; Q.append(q)
        return X,np.concatenate(Q)
    def weights(s,X,soft=.045,keep=4):
        names=[]; D=[]
        for q in s.p:
            if q[7]: continue
            d=np.concatenate([s.dist(q,X[i:i+60000]) for i in range(0,len(X),60000)])
            if q[5] in names: i=names.index(q[5]); D[i]=np.minimum(D[i],d)
            else: names.append(q[5]); D.append(d)
        D=np.stack(D,1); W=np.exp(-(D-D.min(1,keepdims=True))/soft); th=np.sort(W,1)[:,-min(keep,W.shape[1])][:,None]; W[W<th]=0; W[W<.02]=0; W/=W.sum(1,keepdims=True); return names,W

# ---------------------------------------------------------------- mesh objects
def coll(name,parent=None):
    c=bpy.data.collections.get(name) or bpy.data.collections.new(name); p=parent or bpy.context.scene.collection
    if c.name not in p.children: p.children.link(c)
    return c
def obj(name,X,faces,c,mat=None,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(X).tolist() if len(X)<40000 else [tuple(v) for v in np.asarray(X).tolist()],[],[tuple(int(i) for i in f) for f in faces]); me.update()
    o=bpy.data.objects.new(name,me); c.objects.link(o)
    if mat: me.materials.append(mat)
    me.polygons.foreach_set("use_smooth",[smooth]*len(me.polygons)); return o
def attr(o,name,val):
    a=o.data.attributes.new(name,"FLOAT","POINT"); a.data.foreach_set("value",np.asarray(val,np.float32))
def rest(o):
    X=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get("co",X); a=o.data.attributes.new("rest","FLOAT_VECTOR","POINT"); a.data.foreach_set("vector",X)
def smooth(X,Q,it=2,f=.5,mask=None):
    if mask is not None: f=np.clip(mask,0,1)[:,None]*f
    for _ in range(it):
        S=np.zeros_like(X); N=np.zeros(len(X))
        for i in range(4): np.add.at(S,Q[:,i],X[Q[:,(i+1)%4]]+X[Q[:,(i-1)%4]]); np.add.at(N,Q[:,i],2)
        X=X+(S/np.maximum(N,1)[:,None]-X)*f
    return X
def skin(o,arm,names,W):
    for i,n in enumerate(names):
        g=o.vertex_groups.new(name=n); w=np.round(W[:,i]*20).astype(int)
        for lv in range(1,21):
            v=np.flatnonzero(w==lv)
            if len(v): g.add(v.tolist(),lv/20,"REPLACE")
    bind(o,arm)
def bind(o,arm,bone=None):
    if bone: o.vertex_groups.new(name=bone).add(range(len(o.data.vertices)),1,"REPLACE")
    m=o.modifiers.new("Armature","ARMATURE"); m.object=arm; o.parent=arm
def outline(o,t,ink,vary=None):
    """Black inverted hull: faces flipped, back faces hidden by the material, so only the edge shows."""
    o.data.materials.append(ink); m=o.modifiers.new("Ink","SOLIDIFY"); m.thickness=t; m.offset=1; m.use_flip_normals=True; m.use_rim=False; m.material_offset=len(o.data.materials)-1; m.use_quality_normals=True
    if vary: m.vertex_group=vary; m.thickness_vertex_group=.25
    return m

# ---------------------------------------------------------------- hard parts
def frame(d,up=(0,0,1)):
    d=V(*d); d=d/np.linalg.norm(d); u=V(*up); x=np.cross(u,d)
    if np.linalg.norm(x)<1e-3: x=np.cross(V(1,0,0),d)
    x/=np.linalg.norm(x); return x,np.cross(d,x),d
def bez(p,t):
    p=[V(*q) for q in p]
    while len(p)>1: p=[p[i]*(1-t)+p[i+1]*t for i in range(len(p)-1)]
    return p[0]
def sweep(pts,rad,sides=12,flat=1.,ridge=0,up=(0,0,1),cap=True):
    """Tapered curved solid. flat squashes it, ridge>0 gives it knife edges. Returns points, faces, position along it 0..1"""
    pts=[V(*p) for p in pts]; n=len(pts); X=[];F=[];T=[]
    for i,p in enumerate(pts):
        d=pts[min(i+1,n-1)]-pts[max(i-1,0)]; x,y,_=frame(d,up)
        for j in range(sides):
            a=2*math.pi*j/sides; k=1+ridge*(abs(math.cos(a))**6); X.append(p+x*math.cos(a)*rad[i]*k+y*math.sin(a)*rad[i]*flat); T.append(i/(n-1))
    for i in range(n-1):
        for j in range(sides): a=i*sides+j;b=i*sides+(j+1)%sides; F.append((a,b,b+sides,a+sides))
    if cap: F.append(tuple(range(sides))[::-1]); F.append(tuple((n-1)*sides+j for j in range(sides)))
    return np.array(X),F,np.array(T)
def horn(p,r,n=14,sides=12,flat=1.,ridge=0,pw=.75,up=(0,0,1)):
    t=np.linspace(0,1,n); return sweep([bez(p,x) for x in t],[max(r*(1-x**(1/pw))**1. ,r*.015) for x in t],sides,flat,ridge,up)
def shard(base,tip,w,seed=0,up=(0,0,1),flat=.6,sides=6):
    """Faceted volcanic-glass blade with a chisel tip."""
    R=np.random.default_rng(seed); b,t=V(*base),V(*tip); d=t-b; x,y,_=frame(d,up); X=[];T=[]
    for s,k in((-.12,.72),(.18,1.),(.62,.62),(1.,.02)):
        for j in range(sides):
            a=2*math.pi*(j+.5)/sides; q=k*w*(1+(R.random()-.5)*.28*(s<1)); X.append(b+d*(s+(R.random()-.5)*.1*(0<s<1))+x*math.cos(a)*q+y*math.sin(a)*q*flat); T.append(max(s,0))
    F=[(i*sides+j,i*sides+(j+1)%sides,(i+1)*sides+(j+1)%sides,(i+1)*sides+j) for i in range(3) for j in range(sides)]+[tuple(range(sides))[::-1],tuple(3*sides+j for j in range(sides))]
    return np.array(X),F,np.array(T)
def merge(parts):
    X=[];F=[];A=[];o=0
    for p in parts: X.append(p[0]); F+= [tuple(i+o for i in f) for f in p[1]]; A.append(p[2]); o+=len(p[0])
    return np.concatenate(X),F,np.concatenate(A)
def flame(base,d,L,w,seed,up=(0,0,1),n=11,sides=10,curl=.25):
    """One licking tongue: fat near the base, S-curved, torn to a point."""
    R=np.random.default_rng(seed); x,y,z=frame(d,up); a,b=R.random(2)*6.28; pts=[];rad=[]
    for i in range(n):
        t=i/(n-1); pts.append(V(*base)+z*L*t+x*math.sin(a+t*4.4)*L*curl*t*.55+y*(math.sin(b+t*3.6)*L*curl*t*.45+.16*L*t*t)); rad.append(w*(math.sin(min(1,(t+.16)*1.25)*math.pi)**.8*(1-t)**.35*.95+.015) if t<.72 else w*.5*((1-t)/.28)**1.15+.001)
    return sweep(pts,rad,sides,.62)

# ---------------------------------------------------------------- bones
def armature(name,bones,c):
    a=bpy.data.armatures.new(name); o=bpy.data.objects.new(name,a); c.objects.link(o); bpy.context.view_layer.objects.active=o; bpy.ops.object.mode_set(mode="EDIT")
    for n,(h,t,p) in bones.items():
        b=a.edit_bones.new(n); b.head=h; b.tail=t
        if p: b.parent=a.edit_bones[p]; b.use_connect=(Vector(h)-a.edit_bones[p].tail).length<1e-4
    bpy.ops.object.mode_set(mode="OBJECT"); a.display_type="STICK"; o.show_in_front=True; return o
def ik(arm,chain,length,name,pole=None):
    """Adds a target bone and an IK constraint, off by default so poses stay FK until a shot needs exact contact."""
    bpy.context.view_layer.objects.active=arm; bpy.ops.object.mode_set(mode="EDIT"); eb=arm.data.edit_bones; t=eb.new(name); t.head=eb[chain].tail; t.tail=t.head+Vector((0,0,.2)); t.use_deform=False; bpy.ops.object.mode_set(mode="OBJECT")
    c=arm.pose.bones[chain].constraints.new("IK"); c.target=arm; c.subtarget=name; c.chain_count=length; c.influence=0
def pose(arm,P,loc=None,rot=(0,0,0),scale=1):
    """P: bone -> (pitch x, roll y, yaw z) degrees around the character's own axes, applied parent first."""
    for b in arm.pose.bones: b.matrix_basis=Matrix()
    if loc is not None: arm.location=loc
    arm.rotation_euler=[math.radians(r) for r in rot]; arm.scale=(scale,)*3; bpy.context.view_layer.update()
    order=[b.name for b in arm.data.bones]
    for n in sorted(P,key=lambda n:(len(arm.data.bones[n].parent_recursive),order.index(n))):
        pb=arm.pose.bones[n]; h=pb.matrix.translation.copy(); R=Euler([math.radians(r) for r in P[n]]).to_matrix().to_4x4(); pb.matrix=Matrix.Translation(h)@R@Matrix.Translation(-h)@pb.matrix; bpy.context.view_layer.update()
