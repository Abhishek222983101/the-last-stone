#!/usr/bin/env python3
"""The Last Stone, one command for everything. Needs only Python 3.9+, Blender 5.3 and ffmpeg.

  python studio.py check                  is everything here? (start with this)
  python studio.py shots                  list the 41 shots and their frames
  python studio.py still 1020             one finished picture, full size
  python studio.py still 1020 --look clay the same picture as bare 3D models (or: --look wire)
  python studio.py shot S32               one shot as a small video with sound
  python studio.py mine                   your own shot, from film/src/my_shot.py
  python studio.py preview                the whole film at half size
  python studio.py final                  the whole film at 1080x1920
  python studio.py build                  build the scene from code (happens by itself the first time)

Everything lands in renders/. Stopping with Ctrl+C is safe: run the same command again and it goes on."""
import argparse,json,os,platform,shutil,subprocess,sys,time
from pathlib import Path
R=Path(__file__).resolve().parent; FILM=R/"film"; SRC=FILM/"src"; OUT=R/"renders"; SOUND=R/"media"/"the-last-stone-540p.mp4"; SCENE=FILM/"canyon_duel.blend"
DATA=json.loads((FILM/"shots.json").read_text(encoding="utf-8")); SHOTS=DATA["shots"]; LAST=1259; FPS=30
def die(t): sys.exit("\n  "+t+"\n")
def find_blender():
    c=[os.environ.get("BLENDER"),shutil.which("blender"),"/Applications/Blender.app/Contents/MacOS/Blender"]
    for base in(os.environ.get("ProgramFiles",r"C:\Program Files"),):
        p=Path(base)/"Blender Foundation"
        if p.is_dir(): c+=[str(q) for q in sorted(p.glob("Blender */blender.exe"),reverse=True)]
    for q in c:
        if q and Path(q).is_file(): return q
def version(b):
    try: t=subprocess.run([b,"--version"],capture_output=True,text=True,timeout=60).stdout.split()[1]; return t,tuple(int(x) for x in t.split(".")[:2])
    except Exception: return "?",(0,0)
def need():
    b=find_blender()
    if not b: die("Blender was not found. Install Blender 5.3 from blender.org, or tell me where it is:\n  Linux / Mac:  BLENDER=/path/to/blender python studio.py ...\n  Windows:      set BLENDER=C:\\path\\to\\blender.exe")
    if version(b)[1]<(5,3): die(f"This film needs Blender 5.3 or newer. {b} is version {version(b)[0]}.")
    if not shutil.which("ffmpeg"): die("ffmpeg was not found. Install it and make sure `ffmpeg -version` works in this terminal.")
    return b
def blender(b,script,env,log,scene): 
    return subprocess.Popen([b,"-b","--factory-startup",str(scene),"-P",str(SRC/script)],env={**os.environ,**{k:str(v) for k,v in env.items()}},stdin=subprocess.DEVNULL,stdout=open(log,"a",encoding="utf-8"),stderr=subprocess.STDOUT)
def have(d,ext,a,b): return sum((d/f"{f:04d}.{ext}").is_file() for f in range(a,b+1))
def cut(a,b,n):
    """splits a..b into n parts, always at the start of a shot: flames and trails remember the frames before them"""
    starts=[s["first"] for s in SHOTS if a<s["first"]<=b]; e=[a]
    for i in range(1,n):
        c=[x for x in starts if x>e[-1]]
        if c: e.append(min(c,key=lambda x:abs(x-(a+(b-a+1)*i/n))))
    return [(x,(e[i+1]-1 if i+1<len(e) else b)) for i,x in enumerate(e)]
def frames(b,a,z,size,samples,ext,name,workers,scene):
    d=OUT/name; d.mkdir(parents=True,exist_ok=True); tag=d/"settings.txt"; now=f"size {size} samples {samples} {ext} scene {Path(scene).name}"
    if tag.is_file() and tag.read_text()!=now and any(d.glob(f"*.{ext}")): die(f"{d} holds pictures made with other settings ({tag.read_text()}).\n  Move or delete that folder first, so two versions never get mixed.")
    tag.write_text(now); total=z-a+1; done0=have(d,ext,a,z); t0=time.time(); print(f"  {total} pictures, {done0} already done, into {d}")
    for attempt in range(3):
        todo=[(x,y) for x,y in cut(a,z,workers) if have(d,ext,x,y)<y-x+1]
        if not todo: break
        P=[blender(b,"duel.py",dict(FR=f"{x}-{y}",SKIP=1,SCALE=size,SPP=samples,EXT=ext,OUTF=d),d/f"log_{x:04d}.txt",scene) for x,y in todo]
        try:
            while any(p.poll() is None for p in P):
                time.sleep(2); n=have(d,ext,a,z); s=(time.time()-t0)/max(1,n-done0); left=f"about {int(s*(total-n)/60)+1} min left" if n-done0>=5 else "starting"
                print(f"\r  {n}/{total}  {left}          ",end="",flush=True)
        except KeyboardInterrupt:
            for p in P: p.terminate()
            die("Stopped. Run the same command again to go on.")
    n=have(d,ext,a,z); print(f"\r  {n}/{total} in {(time.time()-t0)/60:.1f} min          ")
    if n<total: die(f"{total-n} pictures are missing. The reason is at the end of the log files in {d}.")
    return d
def video(d,ext,a,z,out,crf):
    part=[] if (a,z)==(0,LAST) else ["-ss",f"{a/FPS:.4f}"]; snd=["-i",str(SOUND)] if SOUND.is_file() else []
    cmd=["ffmpeg","-y","-v","error","-framerate",str(FPS),"-start_number",str(a),"-i",str(d/f"%04d.{ext}")]+(part+snd if snd else [])+["-frames:v",str(z-a+1),"-map","0:v"]+(["-map","1:a","-c:a","aac","-b:a","256k"] if snd else [])
    cmd+=["-t",f"{(z-a+1)/FPS:.4f}","-c:v","libx264","-preset","slow","-crf",str(crf),"-pix_fmt","yuv420p","-vf","scale=out_color_matrix=bt709:out_range=tv,setparams=color_trc=bt709:color_primaries=bt709:colorspace=bt709","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",str(out)]
    subprocess.run(cmd,check=True,stdin=subprocess.DEVNULL); print("  video:",out)
def check(_):
    ok=True; print()
    def line(good,name,text): nonlocal ok; ok&=bool(good); print(f"  {'ok ' if good else 'NO '} {name:<12}{text}")
    line(sys.version_info>=(3,9),"Python",platform.python_version()); b=find_blender(); v=version(b) if b else ("not found",(0,0)); line(v[1]>=(5,3),"Blender",f"{v[0]}  {b or 'install 5.3 from blender.org or set BLENDER'}"); line(shutil.which("ffmpeg"),"ffmpeg",shutil.which("ffmpeg") or "not found")
    want=[FILM/"sim"/"stack.json",FILM/"textures"/"sky.hdr",*[FILM/"textures"/f"{n}_{k}.jpg" for n in("rock_face_03","dry_riverbed_rock") for k in("Diffuse","Rough","Displacement")]]; miss=[p.name for p in want if not p.is_file() or p.stat().st_size<1000]
    line(not miss,"scene files","all here" if not miss else "missing: "+", ".join(miss)); line(SOUND.is_file(),"soundtrack","taken from "+SOUND.name if SOUND.is_file() else "missing, videos will be silent")
    free=shutil.disk_usage(R).free/1e9; line(free>1.5,"disk",f"{free:.0f} GB free (preview needs about 1 GB, final about 4 GB)"); print("\n  "+("Ready. Try:  python studio.py still 1020" if ok else "Fix the lines marked NO, then run this again.")+"\n"); sys.exit(0 if ok else 1)
def shots(_):
    for s in SHOTS: print(f"  {s['id']}  {s['first']:>4} to {s['last']:>4}  {s['first']/FPS:5.1f} s  {s['name']}")
def still(a):
    if not 0<=a.frame<=LAST: die(f"Frames go from 0 to {LAST}.")
    b=need(); OUT.mkdir(exist_ok=True); f=OUT/f"{a.look}_{a.frame:04d}.png"; t=time.time(); f.unlink(missing_ok=True); print(f"  making frame {a.frame} ({a.look}) ...")
    blender(b,"look.py",dict(LOOK=a.look,FR=a.frame,SCALE=a.size,SPP=a.samples,EXT="png",OUTF=OUT),OUT/"log_still.txt",a.scene).wait()
    if not f.is_file(): die(f"No picture came out. The reason is at the end of {OUT/'log_still.txt'}")
    print(f"  {f}  ({time.time()-t:.0f} s)")
def shot(a):
    s=next((s for s in SHOTS if s["id"].lower()==a.id.lower()),None) or die("No such shot. See: python studio.py shots")
    b=need(); n=f"{s['id']}_{a.size}_{a.samples}"; d=frames(b,s["first"],s["last"],a.size,a.samples,"jpg",n,1,a.scene); video(d,"jpg",s["first"],s["last"],OUT/f"{n}.mp4",16)
def mine(a):
    b=need(); d=OUT/"mine"; d.mkdir(parents=True,exist_ok=True); [p.unlink() for p in d.glob("*.jpg")]; log=OUT/"log_mine.txt"; log.unlink(missing_ok=True); t=time.time(); print("  rendering film/src/"+a.file+".py ...")
    blender(b,"mine.py",dict(MINE=a.file,SCALE=a.size,SPP=a.samples,OUTF=d),log,a.scene).wait(); F=sorted(int(p.stem) for p in d.glob("[0-9]*.jpg"))
    T=log.read_text(encoding="utf-8",errors="replace")
    if "Traceback" in T: die("Your shot has a mistake:\n\n"+T[T.rindex("Traceback"):].split("Blender quit")[0].strip()[-900:])
    if not F: die(f"No picture came out. The reason is at the end of {log}")
    o=OUT/"mine.mp4"; subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(FPS),"-start_number",str(F[0]),"-i",str(d/"%04d.jpg"),"-c:v","libx264","-crf","16","-pix_fmt","yuv420p","-movflags","+faststart",str(o)],check=True,stdin=subprocess.DEVNULL); print(f"  {len(F)} pictures, {o}  ({time.time()-t:.0f} s)")
def whole(a):
    b=need(); f=a.cmd=="final"; d=frames(b,0,LAST,a.size,a.samples,"png" if f else "jpg",a.cmd,a.workers,a.scene); video(d,"png" if f else "jpg",0,LAST,OUT/f"the-last-stone_{a.cmd}.mp4",16 if f else 18)
def build(_=None):
    """both fighters, the canyon, every material: made from the code, saved as one .blend"""
    b=need(); OUT.mkdir(exist_ok=True); tmp=FILM/"building.blend"; tmp.unlink(missing_ok=True); print("  building the canyon and both fighters from code, only needed once ..."); t=time.time()
    with open(OUT/"log_build.txt","w",encoding="utf-8") as log: subprocess.run([b,"-b","--factory-startup","-P",str(SRC/"build_scene.py")],env={**os.environ,"OUT":str(tmp)},stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT)
    if not tmp.is_file(): die(f"No scene came out. The reason is at the end of {OUT/'log_build.txt'}")
    os.replace(tmp,SCENE); print(f"  {SCENE}  ({time.time()-t:.0f} s)")
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); q=p.add_subparsers(dest="cmd",required=True)
    q.add_parser("check").set_defaults(go=check); q.add_parser("shots").set_defaults(go=shots); q.add_parser("build").set_defaults(go=build)
    x=q.add_parser("still"); x.add_argument("frame",type=int); x.add_argument("--look",choices=("final","clay","wire"),default="final"); x.set_defaults(go=still,size=1.,samples=48)
    y=q.add_parser("shot"); y.add_argument("id"); y.set_defaults(go=shot,size=.5,samples=8)
    m_=q.add_parser("mine"); m_.add_argument("file",nargs="?",default="my_shot"); m_.set_defaults(go=mine,size=.5,samples=8)
    z=q.add_parser("preview"); z.set_defaults(go=whole,size=.5,samples=8); w=q.add_parser("final"); w.set_defaults(go=whole,size=1.,samples=48)
    for k in(x,y,m_,z,w):
        g=k.get_default("size"); m=k.get_default("samples"); k.add_argument("--size",type=float,default=g,help="1 = 1080x1920"); k.add_argument("--samples",type=int,default=m,help="smoothing passes"); k.add_argument("--scene",default=str(SCENE),help="another .blend made from this one")
    for k in(z,w): k.add_argument("--workers",type=int,choices=(1,2,3),default=1,help="Blenders at once. 2 is faster but needs about 8 GB of graphics memory")
    a=p.parse_args()
    if hasattr(a,"scene"):
        a.scene=str(Path(a.scene).resolve())
        if not Path(a.scene).is_file(): build() if a.scene==str(SCENE) else die(f"{a.scene} does not exist.")
    a.go(a)
if __name__=="__main__": main()
