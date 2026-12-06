import json, subprocess, numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly, butter, sosfilt
SR=48000
lay=json.load(open('/tmp/w/layout.json'))
VO="/mnt/user-data/uploads/Downloads/RAMAYANA PART 3/VO/"
INTRO=lay['intro']; body_end=lay['body_end']
OUTRO_T=body_end-1.0
total=OUTRO_T+7.93
N=int(total*SR)+SR
def load48(path):
    p=subprocess.run(["ffmpeg","-v","error","-i",path,"-f","f32le","-ac","2","-ar",str(SR),"-"],capture_output=True)
    return np.frombuffer(p.stdout,np.float32).reshape(-1,2)
vo=np.zeros((N,2),np.float32)
hp=butter(2,70,'hp',fs=SR,output='sos')
rms_t=0.085
for d in lay['scenes']:
    a=load48(VO+d['id']+"_VO.wav")
    s0=int(d['sp_start']*SR); s1=int(d['sp_end']*SR)
    seg=a[s0:s1].copy()
    seg=sosfilt(hp,seg,axis=0).astype(np.float32)
    r=np.sqrt((seg**2).mean())
    g=min(rms_t/max(r,1e-5),3.0)
    seg*=g
    fi=int(0.03*SR); seg[:fi]*=np.linspace(0,1,fi)[:,None]; seg[-fi:]*=np.linspace(1,0,fi)[:,None]
    st=int(d['vo_t']*SR)
    vo[st:st+len(seg)]+=seg
# music
mraw=load48('/tmp/w/music_raw.wav')[:N]
if len(mraw)<N: mraw=np.pad(mraw,((0,N-len(mraw)),(0,0)))
open('/tmp/w/m_in.f32','wb').write(mraw.tobytes())
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","/tmp/w/m_in.f32",
  "-af","highpass=f=50,lowpass=f=9500,aecho=0.8:0.6:60|130|230:0.28|0.2|0.12,acompressor=threshold=-24dB:ratio=2.5:attack=20:release=300","-f","f32le","-ar",str(SR),"-ac","2","/tmp/w/m_out.f32"],check=True)
mus=np.frombuffer(open('/tmp/w/m_out.f32','rb').read(),np.float32).reshape(-1,2)
mus=np.pad(mus,((0,max(0,N-len(mus))),(0,0)))[:N]
# normalise music to rms 0.1 over its active part
r=np.sqrt((mus[int(INTRO*SR):int(body_end*SR)]**2).mean()); mus=mus/r*0.10
# envelope of voice for ducking
env=np.sqrt(np.convolve((vo[:,0]**2),np.ones(int(0.05*SR))/int(0.05*SR),'same'))
act=(env>0.012).astype(np.float32)
# smooth: attack 0.2s / release 0.8s
def smooth(x,att,rel):
    out=np.zeros_like(x);y=0.0
    a=1-np.exp(-1/(att*SR));r_=1-np.exp(-1/(rel*SR))
    # decimate for speed
    return out
step=480
act_d=act[:len(act)//step*step].reshape(-1,step).max(1)
y=0.0;sm=np.zeros_like(act_d);a=1-np.exp(-step/(0.25*SR));rl=1-np.exp(-step/(0.9*SR))
for i,v in enumerate(act_d):
    y+= (a if v>y else rl)*(v-y); sm[i]=y
gdb=-9.0*(1-sm)-21.0*sm      # -9 dB gaps, -21 dB under voice  (relative to rms 0.10)
gain=np.interp(np.arange(N),np.arange(len(sm))*step+step/2,10**(gdb/20)).astype(np.float32)
mus*=gain[:,None]
# music in/out
t0=int((INTRO-0.6)*SR); mus[:t0]=0
fi=int(2.5*SR); mus[t0:t0+fi]*=np.linspace(0,1,fi)[:,None]
fo_s=int((body_end-6.0)*SR); fo_e=int((body_end-0.2)*SR)
mus[fo_s:fo_e]*=np.linspace(1,0,fo_e-fo_s)[:,None]; mus[fo_e:]=0
mix=vo+mus
# intro/outro audio
def place(path,t,fade_in=0,fade_out=0):
    a=load48(path).copy()
    if fade_in: k=int(fade_in*SR); a[:k]*=np.linspace(0,1,k)[:,None]
    if fade_out: k=int(fade_out*SR); a[-k:]*=np.linspace(1,0,k)[:,None]
    s=int(t*SR); mix[s:s+len(a)]+=a[:max(0,N-s)] if s+len(a)>N else a
place('/home/claude/pulangngantor/assets/INTRO_PULANG_NGANTOR_1080p.mp4',0,0,0.6)
place('/home/claude/pulangngantor/assets/OUTRO_PULANG_NGANTOR_1080p.mp4',OUTRO_T,1.0,0.0)
mix=mix[:int(total*SR)]*0.8
print('peak',abs(mix).max())
wavfile.write('/tmp/w/premix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
print('total',total)
