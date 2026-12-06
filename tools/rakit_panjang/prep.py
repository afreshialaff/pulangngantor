import json, subprocess, sys, numpy as np, os
sys.path.insert(0,'/tmp/w')
import dewm
W,H=1920,1080
lay=json.load(open('/tmp/w/layout.json'))
def run(d):
    out=f"/tmp/w/seg/{d['id']}.mp4"
    if os.path.exists(out): return
    f=min(d['L']/d['clipdur'],1.12); f=max(f,1.0)
    vf=f"setpts={f:.5f}*PTS,fps=24,tpad=stop_mode=clone:stop_duration=4,trim=duration={d['L']:.4f},setpts=PTS-STARTPTS,format=bgr24"
    dec=subprocess.Popen(["ffmpeg","-v","error","-i",d['clip'],"-an","-vf",vf,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","24","-i","-","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-r","24",out+".tmp.mp4"],stdin=subprocess.PIPE)
    n=0;sz=W*H*3
    while True:
        b=dec.stdout.read(sz)
        if len(b)<sz: break
        fr=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
        enc.stdin.write(dewm.clean(fr).tobytes()); n+=1
    enc.stdin.close(); enc.wait(); dec.wait()
    os.rename(out+".tmp.mp4",out)
    print(d['id'],n,'frames f=',round(f,3),flush=True)
ids=sys.argv[1:]
for d in lay['scenes']:
    if not ids or d['id'] in ids: run(d)
