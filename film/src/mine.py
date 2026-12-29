"""Renders the shots in my_shot.py (or MINE=another_file) instead of the film. Used by studio.py mine."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import duel,film; from duel import S,SEG
__import__(os.environ.get("MINE","my_shot")); film.SEG=SEG; SEG.sort(key=lambda s:s[1])
O=os.environ["OUTF"]; os.makedirs(O,exist_ok=True); S.render.image_settings.file_format="JPEG"; S.render.image_settings.quality=92
for n,a,b,fn,_ in SEG:
    for f in range(a,b+1):
        t=f"{O}/.p.jpg"; duel.render(f,t,float(os.environ.get("SCALE",".5")),int(os.environ.get("SPP","8"))); duel.mirror(f,t,"jpg"); os.replace(t,f"{O}/{f:04d}.jpg")
        if f%8==7: film.purge()
    print("MINE",n,a,b,flush=True)
