import numpy as np, cv2
X0,Y0,S=1679,839,120
_lo=np.load('/tmp/w/lo.npy').mean(-1)
k=lambda n:np.ones((n,n),np.uint8)
_iv=np.percentile(_lo[_lo>40],50)
_s=np.clip((_lo-3)/(_iv-3),0,1); _s[_s<0.04]=0
_b=(_s>0.1).astype(np.uint8)
_S3=cv2.GaussianBlur(_s,(0,0),0.7)[...,None]
_M=cv2.dilate(_b,k(7))
_w=cv2.GaussianBlur(_M.astype(np.float32),(0,0),1.5)[...,None]
_ring=cv2.dilate(_b,k(9))-cv2.erode(_b,k(5))
_mr=cv2.GaussianBlur(_ring.astype(np.float32),(0,0),1.0)[...,None]
AA,ADD=0.32,75.9
def clean(fr):
    bgr=fr[Y0:Y0+S,X0:X0+S]
    rec=np.clip((bgr.astype(np.float32)-ADD*_S3)/(1-AA*_S3),0,255)
    fill=cv2.inpaint(bgr,_M,5,cv2.INPAINT_TELEA).astype(np.float32)
    D=cv2.GaussianBlur(fill,(0,0),6)-cv2.GaussianBlur(rec,(0,0),6)
    o=np.clip(rec+D*_w,0,255).astype(np.uint8)
    inp=cv2.inpaint(o,_ring,3,cv2.INPAINT_TELEA)
    fr[Y0:Y0+S,X0:X0+S]=(o*(1-_mr)+inp*_mr).astype(np.uint8)
    return fr
