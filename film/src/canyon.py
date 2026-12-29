"""The storm canyon, second build. Basalt cliffs in strata and columns, spires at several depths, jagged ridges, a flooded river
that mirrors the fight, storm cloud lit from inside, bloom and grade. install(film) swaps it in; the old set stays in the .blend untouched."""
import bpy,math,os,numpy as np
from mathutils import Vector,Euler
import mats,paint,real
from lib import V
D=bpy.data; WZ=-4.96; H={}
# ------------------------------------------------------------------ fast noise on whole arrays
def _h(i,sd=0):
    i=i.astype(np.int64); n=(i[...,0]*73856093)^(i[...,1]*19349663)^(i[...,2]*83492791)^(sd*2654435761); n=(n^(n>>13))*1274126177&0xffffffff; n=(n^(n>>16))*2246822519&0xffffffff; return ((n^(n>>13))&0xffffff)/16777216.
def vn(p,sd=0):
    i=np.floor(p); f=p-i; u=f*f*f*(f*(f*6-15)+10); r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): r=r+_h(i+np.array([a,b,c]),sd)*(u[...,0] if a else 1-u[...,0])*(u[...,1] if b else 1-u[...,1])*(u[...,2] if c else 1-u[...,2])
    return r*2-1
def fbm(p,o=4,sd=0): return sum(vn(p*2.03**k,sd+k)*.5**k for k in range(o))
def ridge(p,o=5,sd=0):
    r=0;w=1.
    for k in range(o): n=1-np.abs(vn(p*2.07**k,sd+k)); n=n*n*w; w=np.clip(n*1.6,0,1); r=r+n*.52**k
    return r
def P3(x,y,z): return np.stack(np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(z,float)),-1)
def blur(a,r):
    k=np.exp(-.5*(np.arange(-3*r,3*r+1)/r)**2); k/=k.sum()
    for ax in(0,1): a=np.apply_along_axis(lambda q:np.convolve(np.pad(q,3*r,mode="edge"),k,"valid"),ax,a)
    return a
# ------------------------------------------------------------------ meshes
def mesh(name,X,F,mat,ink=0.,at={},inkz=1.):
    """ink>0 adds a black inside-out shell to the mesh itself, so copies stay cheap"""
    X=np.asarray(X,float).reshape(-1,3); F=np.asarray(F); n=len(X); me=D.meshes.new(name); FF=F
    if ink:
        a,b,c=X[F[:,0]],X[F[:,1]],X[F[:,2]]; fn=np.cross(b-a,c-a); N=np.zeros_like(X); [np.add.at(N,F[:,j],fn) for j in range(F.shape[1])]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; X=np.concatenate([X,X+N*ink*np.array([1,1,inkz])]); FF=np.concatenate([F,F[:,::-1]+n])
    k=F.shape[1]; me.vertices.add(len(X)); me.vertices.foreach_set("co",X.astype(np.float32).ravel()); me.loops.add(FF.size); me.loops.foreach_set("vertex_index",FF.astype(np.int32).ravel()); me.polygons.add(len(FF)); me.polygons.foreach_set("loop_start",np.arange(0,FF.size,k,dtype=np.int32))
    me.materials.append(mat)
    if ink: me.materials.append(mats.get()["ink"]); mi=np.zeros(len(FF),np.int32); mi[len(F):]=1; me.polygons.foreach_set("material_index",mi)
    for q,v in at.items(): v=np.asarray(v,np.float32).ravel(); a=me.attributes.new(q,"FLOAT","POINT"); a.data.foreach_set("value",np.concatenate([v,v]) if ink else v)
    me.update(calc_edges=True); me.validate(); return me
def quads(nu,nv,flip=False):
    i,j=np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing="ij"); a=(i*nv+j).ravel(); F=np.stack([a,a+nv,a+nv+1,a+1],1); return F[:,::-1] if flip else F
def add(name,me,c): o=D.objects.new(name,me); c.objects.link(o); return o
# ------------------------------------------------------------------ the shapes
def strata(y,z,sd,Q,z0,z1,big=1.):
    """how far the rock stands out at (y,z): lava flows, each its own depth, undercut below, some broken into columns"""
    d=np.zeros_like(y); Z=z0; k=0; wav=.55*big*fbm(P3(y*.22/big,sd,0),3,sd)+.035*y
    while Z<z1:
        th=(1.1+2.3*Q.random()**1.3)*big; col=(k%2==1) or Q.random()<.25; w=(.55+.42*Q.random())*big; off=(-.45+1.25*Q.random())*big; c=y/w+.35*vn(P3(y*.9,k*3.1,sd),sd+k); i=np.floor(c); f=c-i; r1=_h(P3(i,k,sd),7); r2=_h(P3(i,k,sd),8)
        low=Z+wav+((r2-.5)*1.15*big if col else .30*big*vn(P3(y*1.1,k,sd),sd+31)); t=np.clip((z-low)/th,0,1)
        if col: e=off+r1*.62*big+.20*big*(1-np.abs(2*f-1))-.10*big*np.floor((z/big+r1*3)*.9+r2)%1.*.4
        else:
            u=y/(1.5*big)+.4*vn(P3(y*.6,z*.8,k),sd+3); v=z/(.85*big)+.35*vn(P3(y*.9,z*.5,k+9),sd+4)+.5*(np.floor(u)%2); e=off+.52*big*_h(P3(np.floor(u),np.floor(v),k),sd+5)-.16*big*((np.abs(u%1-.5)>.44)|(np.abs(v%1-.5)>.42))
        e=e-.75*big*np.clip(1-t/.20,0,1)**1.5+.22*big*np.clip((t-.80)/.2,0,1); m=z>=low; d=np.where(m,e,d); Z+=th; k+=1
    return d
def cliff(side,sd,y0,y1,x0,top,butt,nu=430,nv=270):
    Q=np.random.default_rng(sd); u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing="ij"); y=y0+(y1-y0)*u; crest=top+2.6*ridge(P3(y*.16,sd,0),4,sd)-2.0+1.6*_h(P3(np.floor(y/.8),sd,1))+.05*(y-y0); z=-7+(crest+7)*v
    d=strata(y,z,sd,Q,-7.,24.); body=x0+.030*(y-y0)+.9*np.sin(y*.23+sd)+.20*np.maximum(0,z+1.5)
    for yb,w,a,h in butt: body=body-a*np.exp(-((y-yb)/w)**2)*np.clip((h-z)/2.5+1,0,1)                    # buttresses that step into the gorge
    d=d+.30*fbm(P3(y*.8,z*.8,sd),3,sd+9)+.9*fbm(P3(y*.14,z*.10,sd),2,sd+12); x=body-d; cav=d-blur(d,7); cav2=d-blur(d,2); k=np.clip((v-.94)/.06,0,1); x=x+k*k*2.
    return P3(side*x,y+.10*vn(P3(y*2,z*2,sd),3),z).reshape(-1,3),quads(nu,nv,side>0),dict(cav=cav*.7+cav2*1.4)
def range_(y0,w,h,sd,vee,big,nu=420,nv=120,n=26,lean=.55):
    """one jagged volcanic ridge; vee keeps the middle low so the light has somewhere to break through"""
    Q=np.random.default_rng(sd); u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing="ij"); x=(u-.5)*w; X0=(np.arange(n)+.5+.7*(Q.random(n)-.5))/n*w-w/2; side=np.clip(np.abs(X0)/(w*vee),0,1); hh=h*(.40+.60*side**.9)*(.62+.55*Q.random(n)); sl=(1.0+1.5*Q.random(n)); sr=(1.0+1.5*Q.random(n))
    C=np.max([a-np.where(x<b,l,r)*np.abs(x-b)*(1+.18*np.sin(x*3/big+i)) for i,(a,b,l,r) in enumerate(zip(hh,X0,sl,sr))],0); C=np.maximum(C,h*.10*(1+side.mean()*np.abs(x)/(w*.3))); C=C+big*(.55*ridge(P3(x*.35/big,sd,0),4,sd)-.5)+.35*big*_h(P3(np.floor(x/(.55*big)),sd,2)); z=-9+(C+9)*v
    g=ridge(P3(x*.22/big+.05*z/big,z*.035/big,sd),5,sd+2)*2.2*big+strata(x,z,sd+5,Q,-9.,h*1.25,big*1.6)*.55; y=y0+(C-z)*-lean+C*lean*.2-g; cav=g-blur(g,5); return P3(x,y,z).reshape(-1,3),quads(nu,nv),dict(cav=cav/big)
def ground(nu=300,nv=430):
    u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing="ij"); x=(u-.5)*34; y=-12+v**1.25*66; r=ridge(P3(x*.20,y*.20,2.),5,3); z=-5.72+.62*r+.16*fbm(P3(x*.9,y*.9,1),4,6)+np.maximum(0,np.abs(x+.7*np.sin(y*.21))-4.3)**1.25*.34; s=.16; z=np.where(z>-5.0,-5.0+np.floor((z+5.0)/s+.25*vn(P3(x*1.3,y*1.3,0),8))*s*.75+(z+5.0)*.25,z); z=np.where(np.abs(x)<3.2,np.minimum(z,-4.86+.05*vn(P3(x,y,0),4)),z)
    return x,y,np.maximum(z,-5.35),quads(nu,nv)
def prism(sd,sides=6,seg=5):
    """one basalt column: uneven sides, cooling joints, a broken cap. radius 1, height 1, top at z=0"""
    Q=np.random.default_rng(sd); a=(np.arange(sides)+.30*(Q.random(sides)-.5))/sides*2*np.pi; r=.86+.24*Q.random(sides); X=[]; zs=[-1.]
    for i in range(1,seg): q=-1+i/seg+.05*(Q.random()-.5); zs+=[q-.0012,q+.0012]
    zs+=[-.0045]; tilt=(Q.random(2)-.5)*.035
    for i,z in enumerate(zs): k=(1-.05*Q.random()) if 0<i<len(zs)-1 else 1.; X+=[(math.cos(b)*s*k,math.sin(b)*s*k,z+(math.cos(b)*tilt[0]+math.sin(b)*tilt[1] if i==len(zs)-1 else 0)) for b,s in zip(a,r)]
    X+=[(math.cos(b)*s*.90,math.sin(b)*s*.90,math.cos(b)*tilt[0]+math.sin(b)*tilt[1]) for b,s in zip(a,r)]+[(0,0,.0)]; n=len(zs); F=[]
    for i in range(n):
        for j in range(sides): F.append((i*sides+j,i*sides+(j+1)%sides,(i+1)*sides+(j+1)%sides,(i+1)*sides+j))
    m=(n+1)*sides
    for j in range(0,sides,2): F.append((n*sides+j,n*sides+(j+1)%sides,n*sides+(j+2)%sides,m))
    return np.array(X),np.array(F)
def stone(sd,sub=3):
    """fractured block: a ball cut by flat planes"""
    import bmesh; Q=np.random.default_rng(sd); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub+1,radius=1); X=np.array([v.co[:] for v in bm.verts]); F=np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free()
    N=Q.normal(size=(13,3)); N/=np.linalg.norm(N,axis=1)[:,None]; r=np.min(np.where(X@N.T>.05,(.55+.32*Q.random(13))/np.maximum(X@N.T,.05),9),1); r=np.minimum(r,1.15); X=X*r[:,None]*np.array([1.,.8,.72]); X=X+X*(.05*fbm(X*2.2+sd,3,sd))[:,None]; return X,F
# ------------------------------------------------------------------ copies
def scatter(name,src,pts,rot,scl,idx,c):
    """thousands of copies of a few meshes, drawn as instances"""
    if True:
        ng=D.node_groups.new("Scatter","GeometryNodeTree"); I=ng.interface; I.new_socket("Geometry",in_out="INPUT",socket_type="NodeSocketGeometry"); I.new_socket("Geometry",in_out="OUTPUT",socket_type="NodeSocketGeometry"); n=ng.nodes; gi,go=n.new("NodeGroupInput"),n.new("NodeGroupOutput"); ci,ip,er=n.new("GeometryNodeCollectionInfo"),n.new("GeometryNodeInstanceOnPoints"),n.new("FunctionNodeEulerToRotation"); ci.inputs["Separate Children"].default_value=True; ci.inputs["Reset Children"].default_value=True; ip.inputs["Pick Instance"].default_value=True; L=ng.links.new; L(gi.outputs[0],ip.inputs["Points"]); L(ci.outputs[0],ip.inputs["Instance"])
        for a,t,s in(("rot","FLOAT_VECTOR",er.inputs[0]),("scl","FLOAT_VECTOR",ip.inputs["Scale"]),("idx","INT",ip.inputs["Instance Index"])): x=n.new("GeometryNodeInputNamedAttribute"); x.data_type=t; x.inputs[0].default_value=a; L(next(o for o in x.outputs if o.enabled and o.name=="Attribute"),s)
        L(er.outputs[0],ip.inputs["Rotation"]); L(ip.outputs[0],go.inputs[0])
    kit=D.collections.new(name+"_Kit"); [kit.objects.link(D.objects.new(f"{name}_{i:02d}",m)) for i,m in enumerate(src)]; ci.inputs["Collection"].default_value=kit
    me=D.meshes.new(name); me.from_pydata([tuple(p) for p in pts],[],[]); a=me.attributes.new("rot","FLOAT_VECTOR","POINT"); a.data.foreach_set("vector",np.asarray(rot,np.float32).ravel()); a=me.attributes.new("scl","FLOAT_VECTOR","POINT"); a.data.foreach_set("vector",np.asarray(scl,np.float32).ravel()); a=me.attributes.new("idx","INT","POINT"); a.data.foreach_set("value",np.asarray(idx,np.int32)); o=add(name,me,c); m=o.modifiers.new("Scatter","NODES"); m.node_group=ng; return o
# ------------------------------------------------------------------ rock that is painted, wet and solid
def hue_(g,col,keep):
    q=g.n("ShaderNodeSeparateColor"); g.put(q.inputs[0],col); mx=g.m("MAXIMUM",g.m("MAXIMUM",q.outputs[0],q.outputs[1]),g.m("MAXIMUM",q.outputs[2],.002)); return g.mix(keep,g.vm("SCALE",col,scale=g.m("DIVIDE",1.,mx)),(.62,.72,.88,1))
def stone_mat(name,plane,lit,sh,wet=1.,tex="rock_face_03",scale=.30,facet=.50,bump=.30,far=0.,rand=.35):
    m=D.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); g=mats.G(nt); geo=g.n("ShaderNodeNewGeometry"); pos=geo.outputs["Position"]; z=g.n("ShaderNodeSeparateXYZ"); g.put(z.inputs[0],pos); Z=z.outputs[2]
    vo=g.n("ShaderNodeTexVoronoi"); g.put(vo.inputs["Vector"],g.vm("MULTIPLY",pos,(1.,1.,.55))); vo.inputs["Scale"].default_value=plane; N=g.vm("NORMALIZE",g.vm("ADD",geo.outputs["Normal"],g.vm("SCALE",g.vm("SUBTRACT",vo.outputs["Color"],(.5,.5,.5)),scale=facet)))
    def t(k,s=scale): x=g.n("ShaderNodeTexImage",projection="BOX",projection_blend=.25); x.image=real.img(f"{tex}_{k}.jpg",k!="Diffuse"); g.put(x.inputs[0],g.vm("SCALE",pos,scale=s)); w=g.n("ShaderNodeRGBToBW"); g.put(w.inputs[0],x.outputs[0]); return w.outputs[0]
    ht=g.m("ADD",t("Displacement"),g.m("MULTIPLY",t("Displacement",scale*.27),1.7)); b=g.n("ShaderNodeBump"); b.inputs["Strength"].default_value=bump; b.inputs["Distance"].default_value=.05/scale*.35; g.put(b.inputs["Height"],ht); g.put(b.inputs["Normal"],N); nb=b.outputs[0]
    def lum(sock): w=g.n("ShaderNodeRGBToBW"); g.put(w.inputs[0],sock); return w.outputs[0]
    d=g.n("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(.8,.8,.8,1); g.put(d.inputs["Normal"],nb); r=g.n("ShaderNodeShaderToRGB"); nt.links.new(d.outputs[0],r.inputs[0]); L=r.outputs[0]; l=lum(L); cut=g.m("MULTIPLY",l,g.m("ADD",.80,g.m("MULTIPLY",g.noise(pos,plane*5.,3),.40)))
    s=None
    for th,v in((.05,.12),(.16,.20),(.42,.34),(1.1,.46),(3.2,.60)): q=g.m("MULTIPLY",g.m("DIVIDE",g.m("SUBTRACT",cut,th),th*.10,clamp=True),v); s=q if s is None else g.m("ADD",s,q)
    # stone colour: flows of different lava, photograph cut to three tones, each block its own value
    ph=g.m("ADD",t("Diffuse"),g.m("MULTIPLY",g.m("SUBTRACT",g.noise(pos,plane*2.4,4),.5),.25)); tone=g.m("ADD",.72,g.m("ADD",g.m("MULTIPLY",g.gt(ph,.20),.22),g.m("MULTIPLY",g.gt(ph,.35),.30))); rn=g.n("ShaderNodeObjectInfo").outputs["Random"]; tone=g.m("MULTIPLY",tone,g.m("ADD",1-rand/2,g.m("MULTIPLY",rn,rand)))
    ly=g.noise(g.vm("ADD",g.vm("MULTIPLY",pos,(.05,.05,.62)),(0,0,3.)),1.,2); hue=g.mix(g.gt(ly,.50),(1.,1.,1.,1),(.70,.86,1.10,1)); hue=g.mix(g.gt(ly,.60),hue,(1.18,.98,1.16,1)); base=g.vm("MULTIPLY",lit,hue)
    sn=g.n("ShaderNodeSeparateXYZ"); g.put(sn.inputs[0],nb); up=sn.outputs[2]; cv=g.attr("cav")
    # shade side is never one flat colour: sky from above, black below, cold light from the break behind
    a=g.m("ADD",g.m("MULTIPLY",g.m("DIVIDE",g.m("SUBTRACT",up,-.15),.05,clamp=True),.45),g.m("ADD",g.m("MULTIPLY",g.m("DIVIDE",g.m("SUBTRACT",up,.35),.05,clamp=True),.75),g.m("MULTIPLY",g.m("DIVIDE",g.m("SUBTRACT",up,.78),.04,clamp=True),1.1))); bk=g.m("DIVIDE",g.m("SUBTRACT",g.vm("DOT_PRODUCT",nb,(0,.93,.36)),.18),.05,clamp=True)
    col=g.vm("SCALE",sh,scale=g.m("MULTIPLY",g.m("ADD",.26,a),tone)); col=g.vm("ADD",col,g.vm("SCALE",(.020,.052,.092),scale=g.m("MULTIPLY",bk,.55+far)))
    col=g.vm("ADD",col,g.vm("SCALE",g.vm("MULTIPLY",hue_(g,L,.22),base),scale=g.m("MULTIPLY",s,tone)))
    # wet skin: water runs where the stone is smooth, rough basalt stays dull
    run=g.noise(g.vm("MULTIPLY",pos,(2.6,2.6,.28)),1.,4); w=g.m("MULTIPLY",g.m("ADD",g.m("DIVIDE",g.m("SUBTRACT",run,.50),.06,clamp=True),g.m("DIVIDE",g.m("SUBTRACT",up,.55),.1,clamp=True),clamp=True),wet)
    gl=g.n("ShaderNodeBsdfGlossy"); g.put(gl.inputs["Roughness"],g.m("SUBTRACT",g.m("ADD",.36,g.m("MULTIPLY",t("Rough"),.30)),g.m("MULTIPLY",w,.24))); g.put(gl.inputs["Normal"],nb); r2=g.n("ShaderNodeShaderToRGB"); nt.links.new(gl.outputs[0],r2.inputs[0]); gb=lum(r2.outputs[0]); hs=g.m("ADD",g.m("MULTIPLY",g.gt(gb,.55),.07),g.m("ADD",g.m("MULTIPLY",g.gt(gb,1.6),.20),g.m("MULTIPLY",g.gt(gb,5.),.45))); col=g.vm("ADD",col,g.vm("SCALE",hue_(g,r2.outputs[0],.35),scale=g.m("MULTIPLY",hs,g.m("ADD",.12,g.m("MULTIPLY",w,.88)))))
    # depth drawn in: crevices go black, broken edges catch light, ink cracks
    col=g.vm("SCALE",col,scale=g.m("SUBTRACT",1.,g.m("MULTIPLY",g.m("ADD",g.m("MULTIPLY",g.m("LESS_THAN",cv,-.10),.45),g.m("MULTIPLY",g.m("LESS_THAN",cv,-.30),.35)),1.))); ed=g.m("MULTIPLY",g.gt(cv,.20),g.gt(g.noise(pos,plane*2.,3),.47)); col=g.vm("ADD",col,g.vm("SCALE",(.030,.060,.098),scale=g.m("MULTIPLY",ed,g.m("ADD",.35,g.m("MULTIPLY",bk,.9)))))
    ce=g.n("ShaderNodeTexVoronoi",feature="DISTANCE_TO_EDGE"); g.put(ce.inputs["Vector"],g.vm("MULTIPLY",pos,(1.,1.,.45))); ce.inputs["Scale"].default_value=plane*.8; col=g.mix(g.m("MULTIPLY",g.m("MULTIPLY",g.m("LESS_THAN",ce.outputs["Distance"],.016),g.gt(g.noise(pos,plane*1.3,2),.52)),.9),col,(.001,.002,.005,1))
    # deep air: navy close by, teal far away, thick over the water. never grey
    cd=g.n("ShaderNodeCameraData").outputs["View Distance"]; f=g.m("SUBTRACT",1.,g.m("EXPONENT",g.m("MULTIPLY",g.m("MAXIMUM",g.m("SUBTRACT",cd,14.),0.),-.0135))); lo=g.m("MULTIPLY",g.m("SUBTRACT",1.,g.m("EXPONENT",g.m("MULTIPLY",g.m("MAXIMUM",g.m("SUBTRACT",cd,11.),0.),-.050))),g.m("EXPONENT",g.m("MULTIPLY",g.m("ADD",Z,4.6),-.42))); wsp=g.noise(g.vm("MULTIPLY",pos,(.16,.16,.42)),1.,3); f=g.m("ADD",f,g.m("MULTIPLY",g.m("MULTIPLY",lo,.62),g.m("ADD",.45,wsp)),clamp=True); f=g.m("ADD",g.m("MULTIPLY",f,.55),g.m("MULTIPLY",g.m("DIVIDE",g.m("FLOOR",g.m("ADD",g.m("MULTIPLY",f,9.),wsp)),9.),.45),clamp=True)
    fl=g.n("ShaderNodeValue"); fl.name="Flash"; fl.outputs[0].default_value=0; air=g.n("ShaderNodeRGB"); air.name="Air"; air.outputs[0].default_value=(.022,.034,.060,1); q=g.m("DIVIDE",g.m("SUBTRACT",cd,16.),95.,clamp=True); fog=g.vm("MULTIPLY",air.outputs[0],g.mix(q,(.42,.72,1.02,1),(1.15,2.35,2.75,1))); dc=g.vm("LENGTH",g.vm("MULTIPLY",g.vm("SUBTRACT",pos,(0,2.5,1.6)),(1.,.55,.8))); gg=g.m("MULTIPLY",g.m("EXPONENT",g.m("MULTIPLY",dc,-.26)),fl.outputs[0]); sd=g.m("ADD",g.m("MULTIPLY",z.outputs[0],.45),.5,clamp=True)
    fog=g.vm("ADD",fog,g.vm("SCALE",g.mix(sd,(.020,.220,.700,1),(.250,.050,.700,1)),scale=gg)); col=g.mix(f,col,fog); mats.finish(g,col,0.); m["Painted"]=1; m.use_fake_user=True; return m
# ------------------------------------------------------------------ river
def water_mat():
    m=D.materials.new("RiverWater"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); g=mats.G(nt); pos=g.n("ShaderNodeNewGeometry").outputs["Position"]; T=g.n("ShaderNodeValue"); T.name="T"; T=T.outputs[0]; cd=g.n("ShaderNodeCameraData").outputs["View Distance"]; tv=g.n("ShaderNodeCombineXYZ"); g.put(tv.inputs[1],g.m("MULTIPLY",T,-.9)); g.put(tv.inputs[2],g.m("MULTIPLY",T,.55)); xy=g.vm("MULTIPLY",pos,(1,1,0))
    h=g.m("ADD",g.m("MULTIPLY",g.noise(g.vm("ADD",g.vm("MULTIPLY",xy,(.8,.32,0)),tv.outputs[0]),1.,3),1.5),g.m("MULTIPLY",g.noise(g.vm("ADD",g.vm("MULTIPLY",xy,(3.4,1.3,0)),g.vm("SCALE",tv.outputs[0],scale=2.2)),1.,2),.42))
    ring=None
    for sc,sp,am,o in((1.5,1.15,1.,0.),(2.6,1.6,.7,7.3),(4.2,2.1,.45,3.1)):                                   # every raindrop: a ring that opens and dies
        v=g.n("ShaderNodeTexVoronoi",voronoi_dimensions="2D"); g.put(v.inputs["Vector"],g.vm("ADD",xy,(o,o*.7,0))); v.inputs["Scale"].default_value=sc; s=g.n("ShaderNodeSeparateXYZ"); g.put(s.inputs[0],v.outputs["Color"]); t=g.m("FRACT",g.m("ADD",g.m("MULTIPLY",T,sp),s.outputs[0])); e=g.m("SUBTRACT",v.outputs["Distance"],g.m("MULTIPLY",t,.46)); q=g.m("MULTIPLY",g.m("MULTIPLY",g.m("SINE",g.m("MULTIPLY",e,46.)),g.m("EXPONENT",g.m("MULTIPLY",g.m("MULTIPLY",e,e),-260.))),g.m("MULTIPLY",g.m("SUBTRACT",1.,t),am/sc)); ring=q if ring is None else g.m("ADD",ring,q)
    near=g.m("EXPONENT",g.m("MULTIPLY",cd,-.060)); b=g.n("ShaderNodeBump"); b.inputs["Distance"].default_value=.10; g.put(b.inputs["Strength"],g.m("MULTIPLY",near,.42)); g.put(b.inputs["Height"],g.m("ADD",g.m("MULTIPLY",h,.55),g.m("MULTIPLY",ring,1.5)))
    gl=g.n("ShaderNodeBsdfGlossy"); g.put(gl.inputs["Roughness"],g.m("ADD",.03,g.m("MULTIPLY",g.m("SUBTRACT",1.,near),.10))); gl.inputs["Color"].default_value=(.80,.92,1.,1); g.put(gl.inputs["Normal"],b.outputs[0]); lw=g.n("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.30; g.put(lw.inputs["Normal"],b.outputs[0]); fr=g.m("ADD",.46,g.m("MULTIPLY",lw.outputs[0],.80),clamp=True)
    sh=g.attr("shore"); foam=g.m("MULTIPLY",g.m("LESS_THAN",g.m("ABSOLUTE",g.m("SUBTRACT",g.m("ADD",sh,g.m("MULTIPLY",g.noise(g.vm("ADD",g.vm("SCALE",xy,scale=2.4),tv.outputs[0]),1.,3),.10)),g.m("ADD",.085,g.m("MULTIPLY",g.m("SINE",g.m("MULTIPLY",T,2.2)),.012)))),.012),g.gt(g.noise(xy,3.1,2),.42))
    body=g.mix(g.m("DIVIDE",sh,.35,clamp=True),(.0045,.0140,.0240,1),(.0012,.0042,.0100,1)); q=g.m("DIVIDE",g.m("SUBTRACT",cd,16.),80.,clamp=True); body=g.mix(foam,body,(.10,.20,.29,1)); em=g.n("ShaderNodeEmission"); c=g.n("ShaderNodeGroup"); c.node_tree=mats.controls(); g.put(em.inputs[0],g.mix(c.outputs["BW"],body,(0,0,0,1)))
    mx=g.n("ShaderNodeMixShader"); g.put(mx.inputs[0],g.m("MULTIPLY",g.m("MULTIPLY",fr,g.m("SUBTRACT",1.,g.m("MULTIPLY",foam,.8))),g.m("SUBTRACT",1.,c.outputs["BW"]))); nt.links.new(em.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2])
    fe=g.n("ShaderNodeEmission"); fe.inputs[0].default_value=(.020,.052,.088,1); m2=g.n("ShaderNodeMixShader"); g.put(m2.inputs[0],g.m("MULTIPLY",g.m("SUBTRACT",1.,g.m("EXPONENT",g.m("MULTIPLY",g.m("MAXIMUM",g.m("SUBTRACT",cd,20.),0.),-.120))),g.m("SUBTRACT",.94,g.m("MULTIPLY",c.outputs["BW"],.94)))); nt.links.new(mx.outputs[0],m2.inputs[1]); nt.links.new(fe.outputs[0],m2.inputs[2]); o=g.n("ShaderNodeOutputMaterial"); nt.links.new(m2.outputs[0],o.inputs[0])
    try: m.use_raytrace_refraction=False
    except Exception: pass
    m.use_fake_user=True; return m
# ------------------------------------------------------------------ storm
def skymat():
    """Cloud with a lit side and a dark side: the same cloud is measured twice, once a step toward the light, and the difference is its form."""
    w=bpy.context.scene.world; nt=w.node_tree; nt.nodes.clear(); g=mats.G(nt); d=g.vm("NORMALIZE",g.n("ShaderNodeTexCoord").outputs["Generated"])
    def val(n,v): x=g.n("ShaderNodeValue"); x.name=n; x.outputs[0].default_value=v; return x.outputs[0]
    def rgb(n,v): x=g.n("ShaderNodeRGB"); x.name=n; x.outputs[0].default_value=(*v,1); return x.outputs[0]
    def xyz(a,b,c): x=g.n("ShaderNodeCombineXYZ"); [g.put(x.inputs[i],v) for i,v in enumerate((a,b,c))]; return x.outputs[0]
    s=g.n("ShaderNodeSeparateXYZ"); g.put(s.inputs[0],d); el=s.outputs[2]; gap=g.vm("NORMALIZE",xyz(val("GapX",0.),val("GapY",.99),val("GapZ",.16))); inv=g.m("DIVIDE",1.,g.m("MAXIMUM",g.m("ADD",el,.34),.12)); val("Drift",0.)
    q=g.vm("ADD",xyz(g.m("MULTIPLY",g.m("MULTIPLY",s.outputs[0],inv),1.15),g.m("MULTIPLY",inv,.85),g.m("MULTIPLY",el,2.6)),xyz(g.m("MULTIPLY",val("WindX",0.),.45),g.m("MULTIPLY",val("Boil",0.),.7),val("WindZ",0.))); wn=g.n("ShaderNodeTexNoise"); g.put(wn.inputs["Vector"],q); wn.inputs["Scale"].default_value=1.3; wn.inputs["Detail"].default_value=2; q=g.vm("ADD",q,g.vm("SCALE",g.vm("SUBTRACT",wn.outputs[1],(.5,.5,.5)),scale=.75))
    def dens(v):
        def puff(sc,sm): x=g.n("ShaderNodeTexVoronoi",feature="SMOOTH_F1"); g.put(x.inputs["Vector"],v); x.inputs["Scale"].default_value=sc; x.inputs["Smoothness"].default_value=sm; return g.m("SUBTRACT",.62,x.outputs["Distance"])
        n=g.n("ShaderNodeTexNoise"); g.put(n.inputs["Vector"],v); n.inputs["Scale"].default_value=1.05; n.inputs["Detail"].default_value=4.; n.inputs["Roughness"].default_value=.52; return g.m("ADD",g.m("MULTIPLY",n.outputs[0],1.25),g.m("ADD",g.m("MULTIPLY",puff(1.9,.35),.55),g.m("ADD",g.m("MULTIPLY",puff(4.4,.22),.34),g.m("MULTIPLY",puff(9.5,.2),.17))))
    tl=g.vm("SUBTRACT",gap,d); L=g.vm("LENGTH",g.vm("MULTIPLY",tl,(1.,1.,1.2))); st=g.vm("SCALE",g.vm("NORMALIZE",g.vm("ADD",g.vm("MULTIPLY",tl,(1.,0.,1.4)),(0,0,.05))),scale=.17); n0=dens(q); n1=dens(g.vm("ADD",q,st)); form=g.m("ADD",.5,g.m("MULTIPLY",g.m("SUBTRACT",n0,n1),3.1),clamp=True)
    size=val("GapSize",1.); gs=val("Gap",1.); fl=val("Flash",0.); l=g.m("DIVIDE",L,size); near=g.m("EXPONENT",g.m("MULTIPLY",g.m("MULTIPLY",l,l),-8.5)); wide=g.m("EXPONENT",g.m("MULTIPLY",l,-1.55)); hole=g.m("DIVIDE",g.m("SUBTRACT",g.m("MULTIPLY",near,1.30),g.m("MULTIPLY",n0,1.02)),.09,clamp=True)
    v=g.m("ADD",g.m("MULTIPLY",form,g.m("ADD",.16,g.m("MULTIPLY",wide,.62))),g.m("ADD",g.m("MULTIPLY",near,.30),g.m("MULTIPLY",g.m("SUBTRACT",n0,.8),-.16))); v=g.m("MULTIPLY",v,g.m("ADD",.55,g.m("MULTIPLY",g.m("ADD",gs,g.m("MULTIPLY",fl,.35)),.45))); v=g.m("SUBTRACT",v,g.m("MULTIPLY",g.m("MAXIMUM",el,0.),.10))
    bd=g.vm("NORMALIZE",xyz(val("BoltX",0.),val("BoltY",1.),val("BoltZ",.4))); ba=val("Bolt",0.); bl=g.vm("LENGTH",g.vm("SUBTRACT",d,bd)); bg=g.m("MULTIPLY",g.m("MULTIPLY",g.m("EXPONENT",g.m("MULTIPLY",g.m("MULTIPLY",bl,bl),-15.)),ba),g.m("ADD",.25,g.m("MULTIPLY",g.m("SUBTRACT",1.05,g.m("MULTIPLY",n0,.6)),g.m("ADD",.4,form)))); v=g.m("ADD",v,g.m("MULTIPLY",bg,.30))
    col=rgb("Tone0",(.0022,.0040,.0105))
    for i,(th,wd,cc) in enumerate(((.075,.050,(.0050,.0105,.0270)),(.165,.045,(.0105,.0245,.0560)),(.275,.035,(.0230,.0600,.1130)),(.400,.030,(.0540,.1420,.2250)),(.560,.030,(.1500,.3350,.4700)))): col=g.mix(g.m("DIVIDE",g.m("SUBTRACT",v,th),wd,clamp=True),col,rgb(f"Tone{i+1}",cc))
    br=g.m("MULTIPLY",hole,g.m("ADD",.55,g.m("MULTIPLY",near,.55))); col=g.mix(g.m("MULTIPLY",br,g.m("MINIMUM",gs,1.)),col,g.mix(g.m("DIVIDE",g.m("SUBTRACT",near,.62),.34,clamp=True),(.110,.330,.480,1),(.520,.800,.930,1)))
    col=g.vm("ADD",col,g.vm("SCALE",(.20,.24,.66),scale=g.m("MULTIPLY",bg,.40))); vi=g.m("MULTIPLY",g.m("MULTIPLY",g.m("DIVIDE",g.m("ADD",s.outputs[0],-.02),.45,clamp=True),form),g.m("ADD",.35,fl)); col=g.vm("ADD",col,g.vm("SCALE",(.030,.008,.062),scale=vi)); hz=g.m("EXPONENT",g.m("MULTIPLY",g.m("MULTIPLY",el,el),-60.)); col=g.mix(g.m("MULTIPLY",hz,.35),col,(.028,.075,.120,1))
    col=g.mix(1.,col,rgb("Tint",(1,1,1)),"MULTIPLY"); b=g.n("ShaderNodeBackground"); g.put(b.inputs[0],col); g.put(b.inputs[1],val("Power",1.)); o=g.n("ShaderNodeOutputWorld"); nt.links.new(b.outputs[0],o.inputs[0])
    try: w.sun_threshold=0
    except Exception: pass
# ------------------------------------------------------------------ picture finish
def grade(S,bloom=.42):
    n=D.node_groups.new("Finish","CompositorNodeTree"); n.interface.new_socket("Image",in_out="OUTPUT",socket_type="NodeSocketColor"); r=n.nodes.new("CompositorNodeRLayers"); a=n.nodes.new("CompositorNodeGlare"); a.inputs["Type"].default_value="Bloom"; a.inputs["Quality"].default_value="High"; a.inputs["Threshold"].default_value=.42; a.inputs["Smoothness"].default_value=.35; a.inputs["Strength"].default_value=bloom; a.inputs["Saturation"].default_value=1.15; a.inputs["Size"].default_value=.55; a.name="Bloom"
    c=n.nodes.new("CompositorNodeCurveRGB"); m=c.mapping; q=m.curves[3]; q.points.new(.045,.030); q.points.new(.25,.255); q.points.new(.62,.70); m.update(); h=n.nodes.new("CompositorNodeHueSat"); h.inputs["Saturation"].default_value=1.08; o=n.nodes.new("NodeGroupOutput"); L=n.links.new; L(r.outputs[0],a.inputs["Image"]); L(a.outputs["Image"],h.inputs["Image"]); L(h.outputs[0],c.inputs["Image"]); L(c.outputs[0],o.inputs[0]); S.compositing_node_group=n; S.render.use_compositing=True; H["finish"]=n
# ------------------------------------------------------------------ put together
def build(film):
    S=bpy.context.scene; c=D.collections["RealSet"]
    for o in list(c.objects): o.name="Old_"+o.name; c.objects.unlink(o)
    for n in("RealRock","RealGround","RealFar"):
        if n in D.materials: D.materials[n].name="Flat_was_"+n
    R=stone_mat("RealRock",.62,(.105,.135,.190),(.0085,.0155,.0340)); G=stone_mat("RealGround",.85,(.034,.054,.092),(.0055,.0115,.0270),1.,"dry_riverbed_rock",.52,facet=.62); F=stone_mat("RealFar",.13,(.120,.165,.225),(.0110,.0220,.0440),.3,scale=.075,facet=.30,bump=.35,far=.35)
    swap={"Flat_was_RealRock":R,"Flat_was_RealGround":G,"Flat_was_RealFar":F}
    for me in D.meshes:
        for i,m in enumerate(me.materials):
            if m and m.name in swap: me.materials[i]=swap[m.name]
    for o in D.objects:
        for s in o.material_slots:
            if s.material and s.material.name in swap: s.material=swap[s.material.name]
    X,Q,a=cliff(-1,3,-1.,40,6.5,13.,((11.5,1.9,2.6,3.5),(21,2.4,3.1,9.),(33,3.,4.2,15))); add("Cliff_L",mesh("Cliff_L",X,Q,R,.030,a),c)
    X,Q,a=cliff(1,8,-1.,40,6.4,11.,((8.6,1.5,1.7,-.5),(16.5,2.0,2.9,6.5),(28,2.8,3.8,12))); add("Cliff_R",mesh("Cliff_R",X,Q,R,.030,a),c)
    for i,(y,w,h,sd,ve,big) in enumerate(((52,96,17,21,.26,1.1),(84,150,34,34,.24,1.7),(130,230,60,47,.22,2.6),(195,340,98,59,.20,4.0))): X,Q,a=range_(y,w,h,sd,ve,big); add(f"Peaks_{i+1}",mesh(f"Peaks_{i+1}",X,Q,F,.055*big,a),c)
    x,y,z,Q=ground(); add("RealFloor",mesh("RealFloor",P3(x,y,z).reshape(-1,3),Q,G,.018,dict(cav=(z-blur(z,4))*3.)),c)
    o=_riv(mesh("River",P3(x*2.2,y,np.full_like(z,WZ)).reshape(-1,3),Q,water_mat(),0,dict(shore=np.where(np.abs(x*2.2)<17,WZ-_bil(x,y,z,x*2.2),1.)))); o.visible_shadow=False
    # columns: causeways along both banks, stacks standing in the river, colonnades against the cliffs
    E=np.random.default_rng(12); pris=[mesh(f"Prism{i}",*prism(40+i,5+i%3),R,.045,{},.08) for i in range(6)]; pr=[]
    def stack(cx,cy,rad,top,r,fall,pw=1.6,squash=.8):
        s=r*1.72
        for i in range(-9,10):
            for j in range(-9,10):
                px,py=(i+(j%2)*.5)*s,j*s*.87*squash; k=math.hypot(px,py/squash)/rad
                if k<1: q=r*(1.+.05*E.normal()); pr.append((cx+px,cy+py,top-fall*k**pw-abs(E.normal())*.10*(1+fall*.35),q,q,max(1.5,top+8)))
    for cx,cy,rad,top,r,fall in((-4.5,6.6,1.5,-3.2,.34,1.5),(4.7,8.2,1.3,-2.6,.32,1.9),(-3.9,12.4,1.25,-.4,.36,3.2),(4.1,15.4,1.15,2.1,.36,4.6),(-2.9,20.,1.1,3.2,.38,5.2),(3.0,26.,1.2,6.6,.42,7.),(-2.5,34.,1.5,9.2,.52,8.5),(5.2,4.0,1.2,-3.9,.34,.9),(-5.6,3.2,1.2,-3.5,.36,1.1)): stack(cx,cy,rad,top,r,fall)
    for side in(-1,1):
        for i in range(210):
            yy=1.5+36*E.random()**1.15; t=E.random(); xx=side*(4.4+2.6*t+.02*yy); r=.26+.20*E.random(); pr.append((xx,yy,-4.95+1.9*t**1.5+.5*(E.random()**3)*2,r,r,3.5))
    pr=np.array(pr); scatter("Columns",pris,pr[:,:3],np.stack([E.normal(size=len(pr))*.012,E.normal(size=len(pr))*.012,E.random(len(pr))*6.28],1),pr[:,3:],E.integers(0,6,len(pr)),c)
    st=[mesh(f"Block{i}",*stone(90+i,2 if i>4 else 3),R,.035) for i in range(8)]; N=900; yy=-3+38*E.random(N)**1.2; t=E.random(N); xx=np.where(E.random(N)<.5,-1,1)*(3.3+3.9*t); mid=np.arange(N)%7==0; xx=np.where(mid,(E.random(N)*2-1)*3.2,xx); s=.035+.42*E.random(N)**4.5; s=np.where(mid,np.minimum(s,.13),s); zz=np.maximum(WZ-.02,-5.0+np.maximum(0,np.abs(xx)-4.3)**1.25*.34)+s*.20
    scatter("Scree",st,np.stack([xx,yy,zz],1),E.random((N,3))*np.array([.8,.8,6.28]),np.stack([s,s*(.8+.4*E.random(N)),s*(.8+.5*E.random(N))],1),E.integers(0,8,N),c)
    skymat(); paint.skymat=skymat; paint.sky((0,.985,.17))
    # light: one cold storm sun for the rock, the old three only for the bodies
    l=D.lights.new("Storm","SUN"); l.color=(.62,.84,1.); l.energy=2.7; l.angle=.02; o=D.objects.new("Storm",l); D.collections["Lights"].objects.link(o); o.rotation_euler=Vector((-.36,-.52,-.78)).to_track_quat("-Z","Y").to_euler(); H["storm"]=o
    rk=D.collections.new("Lit_Rock"); bo=D.collections.new("Lit_Bodies")
    for q in("Fighter_A","Fighter_B","Fighter_A_FX","Fighter_B_FX"): bo.children.link(D.collections[q])
    bo.children.link(film.FX); [rk.objects.link(q) for q in c.objects]; rk.children.link(film.FX); al=D.collections.new("Lit_Dry"); al.children.link(rk); al.children.link(bo); H["dry"]=al
    for q in("Ledges","Crater","Rubble","Pillar_Intact","Pillar_Shattered"): rk.children.link(D.collections[q])
    H.update(rock=rk,bodies=bo); o.light_linking.receiver_collection=rk
    for q in("Key_Grey","Blue","Violet"): D.objects[q].light_linking.receiver_collection=bo
    # the river's mirror
    p=D.lightprobes.new("Mirror","PLANE"); o=D.objects.new("Mirror",p); c.objects.link(o); o.location=(0,8,WZ+.004); o.scale=(16,24,1); p.influence_distance=.6; p.clip_start=.02; H["mirror"]=o
    e=S.eevee; e.use_raytracing=True; e.ray_tracing_method="SCREEN"; t=e.ray_tracing_options; t.resolution_scale="1"; t.trace_max_roughness=.15; t.screen_trace_thickness=.6; t.use_denoise=False; e.use_fast_gi=False
    grade(S)
def _riv(me):
    k=D.collections.new("River"); D.collections["RealSet"].children.link(k); H["riv"]=k; return add("River",me,k)
def _bil(x,y,z,xq):
    """floor height under a wider water grid (same rows)"""
    out=np.empty_like(z)
    for j in range(z.shape[1]): out[:,j]=np.interp(xq[:,j],x[:,j],z[:,j])
    return out
# ------------------------------------------------------------------ alive, every frame
def bounce(p,c,e,r=.6,wet=.23):
    """light a fire or an aura throws on wet stone, without burning out the body it sits on"""
    o=H["film"].bd_pt(p,c,e*(.9+.2*H["film"].rnd(H["film"].F//2+int(p[0]*9))),r,False); o.light_linking.receiver_collection=H["rock"]
    q=H["film"].bd_pt(V(p[0],p[1]+1.2,max(p[2],WZ+2.6)),c,min(e*wet,150)*H["film"].SP.get("wet",1.),1.5,False); q.light_linking.receiver_collection=H["riv"]; return o
def splashes(n=70,z=WZ):
    f=H["film"]; cam=f.cam; mw=np.array(cam.matrix_world); o=mw[:3,3]; X=[];Q=[]; tx=cam.data.sensor_height/2/cam.data.lens; F=f.F
    if o[2]<=z+.05: return
    for i in range(n):
        a=(F+i*5)%7; E=np.random.default_rng(i*911+(F+i*5)//7+90000); d=mw[:3,:3]@V((E.random()*2-1)*tx*.5625,-E.random()**.7*tx*1.02,-1.)
        if d[2]>-.02: continue
        t=(z-o[2])/d[2]
        if not 1.<t<26: continue
        p=o+d*t; r=(.012+.013*a)*(1+.05*t); k=len(X); m=14; w=.0016+.0007*t
        for j in range(m): b=j/m*6.283; X+=[p+V(math.cos(b)*r,math.sin(b)*r,.004),p+V(math.cos(b)*(r+w),math.sin(b)*(r+w),.004)]
        Q+=[(k+2*j,k+2*j+1,k+(2*j+3)%(2*m),k+(2*j+2)%(2*m)) for j in range(m)]
        if a<4:
            for j in range(3): b=E.random()*6.28; q=p+V(math.cos(b)*.018*a,math.sin(b)*.018*a,.05*a-.012*a*a+.02); k=len(X); s=.0045+.0002*t; X+=[q+V(-s,0,0),q+V(0,0,-s*1.6),q+V(s,0,0),q+V(0,0,s*2.4)]; Q.append((k,k+1,k+2,k+3))
    if Q: o=f.obj("Splash",X,Q,f.FX,f.flat("A9D2F2",.30,1.,0),False); o.visible_shadow=False
def ribbons(a=.42,rows=((9.5,-3.3,5.5,.55,4),(15.,-2.0,7.,.75,9),(23.,.2,8.,1.0,14),(33.,2.5,11.,1.6,21))):
    """low cloud pulled between the cliffs by the wind"""
    f=H["film"]
    for y,z,w,h,sd in rows: f.bd_mist((1.8*math.sin(f.F/95.+sd),y,z+.2*math.sin(f.F/60.+sd)),w,h,"2C5F8C",a,sd+f.F*.016,.42)
def embers(n=34,c="8FD8FF",box=(3.6,6.,5.5),ctr=(0,3.,.5),seed=5,s=.011):
    import air; f=H["film"]; Q=np.random.default_rng(seed); P=[]; Z=[]
    for i in range(n): r=Q.random(6); lf=50+50*r[3]; t=(f.F+r[4]*lf)%lf; P.append(V(*ctr)+V(*box)*(r[:3]*2-1)+V(-.012*t+.10*math.sin(t*.13+i),0,.017*t+.05*math.sin(t*.2+i*2))); Z.append(s*(.4+r[5])*math.sin(math.pi*t/lf)**.6*(.6+.4*math.sin(f.F*.9+i*2)))
    air.dots(P,[max(.0008,q) for q in Z],f.flat(c,None,1.,0),"Drift")
def walls(a=600,b=600,y=6.5,z=-1.6,x=4.3):
    """the fight's own light on the two cliff faces"""
    for s,c,e in((-1,"2EA8F2",a),(1,"9440FF",b)):
        if e: bounce(V(s*x,y,z),c,e,1.2,0.); bounce(V(s*(x+.3),y+7,z+2.5),c,e*.8,1.2,0.)
def bolt(d=(0,1,.4),a=0.):
    n=bpy.context.scene.world.node_tree.nodes
    if "Bolt" not in n: return
    for q,v in zip(("BoltX","BoltY","BoltZ","Bolt"),(*d,a)): n[q].outputs[0].default_value=v
def sheet(F):
    """far lightning inside the cloud, every couple of seconds, never where a shot has its own bolt"""
    i,j=divmod(F+23,67); q=[.8,.25,1.,.55,.3,.15,.07][j] if j<7 else 0.; bolt((-.7+1.4*H["film"].rnd(i),.8,.32+.35*H["film"].rnd(i+5)),q*.8)
def live(f,splash=True,rib=True,emb=True):
    """call after the shot is staged"""
    D.materials["RiverWater"].node_tree.nodes["T"].outputs[0].default_value=(0 if f.SP.get("freeze") else f.F)/30.
    if D.collections["RealSet"].hide_render: return
    if not H.pop("struck",0): sheet(f.F)
    for o in f.FX.objects:
        if o.type=="LIGHT" and o.light_linking.receiver_collection is None: o.light_linking.receiver_collection=H["bodies"] if o.name.startswith("Ice") else H["dry"]
    if splash: splashes()
    if rib: ribbons()
    if emb: embers()
def install(film):
    if "film" in H: return
    H["film"]=film; build(film)
