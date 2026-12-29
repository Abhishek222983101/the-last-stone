"""Real gravity for the little stack (Blender rigid bodies). Natural, faceted rocks settle on each other, the landing kicks the ledge, they fall. Saves shapes and every frame's position to sim/stack.json.
blender -b --factory-startup -P src/bake_stack.py"""
import bpy,bmesh,json,math,os,random,sys
from mathutils import Vector,Matrix,noise
K=10.; OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"sim","stack.json")            # simulated 10x bigger with 10x gravity: same timing, steadier contacts
SIZE=[(.205,.175,.066),(.165,.150,.058),(.135,.118,.052),(.105,.092,.044),(.086,.072,.046)]; SET=40; KICK=SET+3; END=SET+40
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; S.gravity=(0,0,-9.81*K); S.frame_end=END
bpy.ops.rigidbody.world_add(); W=S.rigidbody_world; W.substeps_per_frame=60; W.solver_iterations=60; W.point_cache.frame_end=END
def rock(i,s):
    r=random.Random(40+i); bm=bmesh.new(); n=34
    for q in range(n):
        z=1-2*(q+.5)/n; a=q*2.39996+i; d=Vector((math.cos(a)*math.sqrt(1-z*z),math.sin(a)*math.sqrt(1-z*z),z)); d*=1+.16*noise.noise(d*1.3+Vector((i*7.1,0,0)))+r.uniform(-.05,.05); d.z=max(-.80,min(.80,d.z*1.12)); bm.verts.new((d.x*s[0]*K,d.y*s[1]*K,d.z*s[2]*K*1.2))
    h=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=list({v for v in h["geom_interior"]+h["geom_unused"] if isinstance(v,bmesh.types.BMVert)}),context="VERTS"); bmesh.ops.dissolve_limit(bm,angle_limit=.12,verts=bm.verts,edges=bm.edges); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(f"R{i}"); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(f"R{i}",me); S.collection.objects.link(o); return o
def body(o,t,m=1.,fr=.62,re=.12,shape="CONVEX_HULL"):
    bpy.context.view_layer.objects.active=o; bpy.ops.rigidbody.object_add(type=t); b=o.rigid_body; b.collision_shape=shape; b.mass=m; b.friction=fr; b.restitution=re; b.use_margin=True; b.collision_margin=.004; b.linear_damping=.02; b.angular_damping=.06; b.use_deactivation=False; return b
bpy.ops.mesh.primitive_cube_add(size=1); G=bpy.context.object; G.scale=(1.05*K,.95*K,.4*K); G.location=(0,0,-.2*K); bpy.ops.object.transform_apply(location=False,scale=True); b=body(G,"ACTIVE",50,.7,.15,"BOX"); b.kinematic=True
for f,x,z in((1,0,0),(KICK-1,0,0),(KICK,.10,.16),(KICK+1,-.12,.02),(KICK+2,.09,.10),(KICK+3,-.05,0),(KICK+5,0,0)): G.location=(x*K*.32,-x*K*.18,-.2*K+z*K*.20); G.keyframe_insert("location",frame=f)                      # the shock of the landing
z=0.; R=[]
for i,s in enumerate(SIZE):
    o=rock(i,s); lo=min(v.co.z for v in o.data.vertices); hi=max(v.co.z for v in o.data.vertices); o.location=((.014,-.018,.012,-.008,.002)[i]*K,(0,.010,-.012,.006,0)[i]*K,z-lo+.004*K); o.rotation_euler=(0,0,i*1.3); z+=hi-lo+.004*K; body(o,"ACTIVE",s[0]*s[1]*s[2]*2600*K); R.append(o)
D=[]
for f in range(1,END+1):
    S.frame_set(f); g=bpy.context.evaluated_depsgraph_get(); D.append([[round(c,5) for r in (lambda m:Matrix.Translation(m.translation/K)@m.to_3x3().to_4x4())(o.evaluated_get(g).matrix_world) for c in r][:12] for o in R])
json.dump(dict(shapes=[dict(v=[[round(c/K,5) for c in v.co] for v in o.data.vertices],f=[list(p.vertices) for p in o.data.polygons]) for o in R],still=D[SET-1],fall=D[KICK-1:]),open(OUT,"w"))
T=lambda f,i:[round(D[f][i][c],3) for c in(3,7,11)]
print("faces",[len(o.data.polygons) for o in R]); print("drift while standing",[round(max(abs(D[SET-1][i][c]-D[25][i][c]) for c in(3,7,11)),4) for i in range(5)]); print("standing",[T(SET-1,i) for i in range(5)])
for k in(2,5,8,11,14,18,24,36): print("after kick",k,[T(KICK-1+k,i) for i in range(5)])
