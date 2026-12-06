import json, subprocess, os, sys
lay=json.load(open('/tmp/w/layout.json'))
sc=lay['scenes']
secs=[]
for d in sc:
    if d['sec_start'] or not secs: secs.append([d])
    else: secs[-1].append(d)
os.makedirs('/tmp/w/sec',exist_ok=True)
def xchain(files, durs, Xs, trans, outp, crf, preset, extra_out=[]):
    # files: list; Xs[k]: transition into file k (k>=1); returns offsets
    cmd=["ffmpeg","-v","error","-y"]
    for f in files: cmd+=["-i",f]
    if len(files)==1:
        cmd+=["-c:v","libx264","-crf",str(crf),"-preset",preset,"-pix_fmt","yuv420p",outp]
        subprocess.run(cmd,check=True);return
    fc="";cur="[0:v]";acc=durs[0]
    for k in range(1,len(files)):
        off=acc-Xs[k]
        lab=f"[v{k}]"
        fc+=f"{cur}[{k}:v]xfade=transition={trans[k]}:duration={Xs[k]:.3f}:offset={off:.3f}{lab};"
        cur=lab; acc=acc+durs[k]-Xs[k]
    fc=fc.rstrip(';')
    cmd+=["-filter_complex",fc,"-map",cur,"-c:v","libx264","-crf",str(crf),"-preset",preset,"-pix_fmt","yuv420p","-r","24"]+extra_out+[outp]
    subprocess.run(cmd,check=True)
only=sys.argv[1:]
secfiles=[];secdurs=[]
for n,s in enumerate(secs):
    outp=f"/tmp/w/sec/sec{n:02d}.mp4"
    files=[f"/tmp/w/seg/{d['id']}.mp4" for d in s]
    durs=[d['L'] for d in s]
    Xs=[0]+[d['X'] for d in s[1:]]
    tr=['fade']*len(s)
    dur=sum(durs)-sum(Xs)
    secfiles.append(outp);secdurs.append(dur)
    if os.path.exists(outp): continue
    xchain(files,durs,Xs,tr,outp,14,"veryfast")
    print('sec',n,s[0]['id'],len(s),round(dur,2),flush=True)
json.dump(dict(files=secfiles,durs=secdurs,xs=[0]+[s[0]['X'] for s in secs[1:]]),open('/tmp/w/secs.json','w'))
