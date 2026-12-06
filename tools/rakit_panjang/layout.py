import json, subprocess, numpy as np, os
from scipy.io import wavfile
R="/home/claude/pulangngantor/data/produksi/2026-11-22-ramayana-3-pengasingan-perang/"
VO="/mnt/user-data/uploads/Downloads/RAMAYANA PART 3/VO/"
CL="/mnt/user-data/uploads/Downloads/RAMAYANA PART 3/CLIP VIDEO/"
OUT="/mnt/user-data/outputs/"
sc=json.load(open(R+"scenes.json"))["scenes"]
repl={"S02":"S02_fix","S09":"S09_v2","S10":"S10_fix","S13":"S13_v2","S14":"S14_fix","S21":"S21_fix","S24":"S24_v2","S28":"S28_fix","S31":"S31_fix","S34":"S34_v2","S39":"S39_v2","S40":"S40_v2","S43":"S43_v2","S48":"S48_v2"}
def clip(i):
    n=repl.get(i,i)
    p=OUT+n+".mp4"
    return p if os.path.exists(p) else CL+n+".mp4"
def probe(p):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
info=[]
for s in sc:
    i=s["id"]
    sr,w=wavfile.read(VO+i+"_VO.wav")
    if w.ndim>1: w=w.mean(1)
    w=w.astype(np.float32)/32768
    win=int(sr*0.01)
    n=len(w)//win
    env=np.sqrt((w[:n*win].reshape(n,win)**2).mean(1))
    thr=max(env.max()*0.02,1e-4)
    act=np.where(env>thr)[0]
    st=max(0,act[0]*0.01-0.05); en=min(len(w)/sr,(act[-1]+1)*0.01+0.12)
    # pauses inside speech >=0.18s
    quiet=env<thr*1.5
    pauses=[];j=act[0]
    while j<act[-1]:
        if quiet[j]:
            k=j
            while k<act[-1] and quiet[k]: k+=1
            if (k-j)*0.01>=0.17: pauses.append(((j+k)/2*0.01,(k-j)*0.01))
            j=k
        else: j+=1
    c=clip(i)
    info.append(dict(id=i,bagian=s["bagian"],on_screen=s["on_screen"],vo=s["vo"],clip=c,clipdur=probe(c),wav_dur=len(w)/sr,sp_start=st,sp_end=en,pauses=pauses))
# timeline
t=0.0
INTRO=4.2917; 
prev=None
for k,d in enumerate(info):
    new_sec = (k==0) or d["bagian"]!=info[k-1]["bagian"]
    d["X"]=0.6 if k==0 else (0.9 if new_sec else 0.5)
    d["sec_start"]=new_sec
    d["trans"]="fadeblack" if (new_sec and k>0) else "fade"
for k,d in enumerate(info):
    sp=d["sp_end"]-d["sp_start"]
    last = k==len(info)-1
    sec_end = last or info[k+1]["sec_start"]
    pause = 1.0 if sec_end else 0.7
    d["L"]=sp+d["X"]+0.1+pause-(0 if True else 0)  # L = speech + X + pause (+0.1 lead)
    d["pauseafter"]=pause
# start times: scene1 starts at INTRO - X1
S=INTRO-info[0]["X"]
for k,d in enumerate(info):
    d["S"]=S
    d["vo_t"]=S+d["X"]+0.1       # timeline time where speech start lands
    S=S+d["L"]-(info[k+1]["X"] if k+1<len(info) else 0)
last=info[-1]
body_end=last["S"]+last["L"]
json.dump(dict(intro=INTRO,scenes=info,body_end=body_end),open("layout.json","w"),ensure_ascii=False,indent=1)
print("body_end",body_end, "total speech",sum(d["sp_end"]-d["sp_start"] for d in info))
for d in info: print(d["id"],round(d["clipdur"],2),round(d["L"],2),round(d["L"]/d["clipdur"],3),round(d["sp_end"]-d["sp_start"],2),len(d["pauses"]))
