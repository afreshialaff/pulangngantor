import json, subprocess
lay=json.load(open('/tmp/w/layout.json')); S=json.load(open('/tmp/w/secs.json'))
A='/home/claude/pulangngantor/assets/'
files=[A+'INTRO_PULANG_NGANTOR_1080p.mp4']+S['files']+[A+'OUTRO_PULANG_NGANTOR_1080p.mp4']
durs=[lay['intro']]+S['durs']+[7.93]
Xs=[0,0.6]+S['xs'][1:]+[1.0]
tr=['fade','fade']+['fadeblack']*(len(S['files'])-1)+['fadeblack']
cmd=["ffmpeg","-v","error","-stats","-y"]
for f in files: cmd+=["-i",f]
cmd+=["-i","/tmp/w/final_audio.wav"]
fc="".join(f"[{k}:v]fps=24,settb=1/24,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[n{k}];" for k in range(len(files)));cur="[n0]";acc=durs[0]
for k in range(1,len(files)):
    off=acc-Xs[k]; lab=f"[v{k}]"
    fc+=f"{cur}[n{k}]xfade=transition={tr[k]}:duration={Xs[k]:.3f}:offset={off:.3f}{lab};"
    cur=lab;acc+=durs[k]-Xs[k]
fc+=f"{cur}ass=/tmp/w/sub.ass:fontsdir=/usr/share/fonts/truetype/google-fonts/ofl/montserrat[vout]"
print('total video',acc)
cmd+=["-filter_complex",fc,"-map","[vout]","-map",f"{len(files)}:a","-c:v","libx264","-crf","18","-preset","fast","-pix_fmt","yuv420p","-r","24","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest","/tmp/w/final.mp4"]
subprocess.run(cmd,check=True)
