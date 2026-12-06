import subprocess, numpy as np, glob, cv2
X0,Y0,S=1679,839,120
C="/mnt/user-data/uploads/Downloads/RAMAYANA PART 3/CLIP VIDEO/"
import os
files=sorted(glob.glob(C+"S*.mp4"))
frames=[]
for f in files:
    p=subprocess.run(["ffmpeg","-v","error","-i",f,"-vf",f"fps=2,crop={S}:{S}:{X0}:{Y0}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
    a=np.frombuffer(p.stdout,np.uint8).reshape(-1,S,S,3)
    frames.append(a)
A=np.concatenate(frames).astype(np.float32)
print(A.shape)
np.save('roi_all.npy',A.astype(np.uint8))
lo=np.percentile(A,2,axis=0)   # lower envelope
# bg floor estimate: median of ring far from star
print('corner lo',lo[:10,:10].mean(), 'center lo',lo[55:65,55:65].mean())
np.save('lo.npy',lo)
cv2.imwrite('lo.png',cv2.resize(lo[...,::-1].astype(np.uint8),(480,480),interpolation=cv2.INTER_NEAREST))
