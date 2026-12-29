"""Measures every orchestra sample once: true pitch, where the sound starts, how loud it is. Writes map.json."""
import os,glob,json,numpy as np,soundfile as sf
from concurrent.futures import ProcessPoolExecutor as P
R=os.path.dirname(os.path.abspath(__file__))+"/orchestra/"; NOP=("bd","gong","cym","bells","timp")
def f(p):
    import librosa
    x,sr=sf.read(p,always_2d=True); m=x.mean(1); pk=np.abs(m).max()+1e-9; h=int(sr*.002); e=np.array([np.abs(m[i:i+h]).max() for i in range(0,len(m)-h,h)]); on=int(np.argmax(e>pk*.05))*h; k=os.path.basename(os.path.dirname(p)); q=0.
    if k not in NOP or k=="timp":
        a=on+int(sr*(.06 if "spic" in k else .25)); s=m[a:a+int(sr*(.5 if "spic" in k else 1.4))]; s=librosa.resample(s,orig_sr=sr,target_sr=22050) if len(s)>3000 else m
        lo,hi=(45,200) if k=="timp" else (27,2200) if k in("glock","harp","piano") else (30,1500); hi=4500 if k=="glock" else hi
        if k=="glock": F=np.abs(np.fft.rfft(s*np.hanning(len(s)),2**17)); q=float(np.argmax(F)*22050/2**17)
        else: v=librosa.yin(s,fmin=lo,fmax=hi,sr=22050,frame_length=4096); q=float(np.median(v))
    mx=int(np.argmax(e))*h; return os.path.relpath(p,R),dict(k=k,hz=round(q,2),midi=round(69+12*np.log2(q/440),2) if q>0 else None,on=round(on/sr,4),top=round(mx/sr,4),len=round(len(m)/sr,2),pk=round(float(pk),4),sr=sr)
if __name__=="__main__":
    L=sorted(glob.glob(R+"*/*.wav"))
    with P(8) as p: D=dict(p.map(f,L,chunksize=4))
    json.dump(D,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"map.json"),"w"),indent=0)
    k0=""
    for n,d in D.items():
        if d["k"]!=k0: k0=d["k"]; print("\n##",k0,end=" ")
        print(n.split("/")[1][:-4][-18:],d["midi"],d["on"],d["top"],d["len"],sep=",",end=" ; ")
