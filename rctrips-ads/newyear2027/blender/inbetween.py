# fills the odd frames of slow scenes from both neighbours with dense optical flow. python inbetween.py B D E F G H
import cv2,numpy as np,sys,os,glob
from concurrent.futures import ThreadPoolExecutor
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'render');cv2.setNumThreads(1)
def mid(a,b):
    ga,gb=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(a,b)];d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);f,g=d.calc(ga,gb,None),d.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));m=lambda im,fl:cv2.remap(im,X-fl[...,0]*.5,Y-fl[...,1]*.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    A,B=m(a,f).astype(np.float32),m(b,g).astype(np.float32);ea,eb=[cv2.GaussianBlur(np.linalg.norm(q,axis=2),(0,0),3) for q in(cv2.remap(f+cv2.remap(g,X+f[...,0],Y+f[...,1],1),X,Y,1),cv2.remap(g+cv2.remap(f,X+g[...,0],Y+g[...,1],1),X,Y,1))];wa=1/(1+ea);wb=1/(1+eb);w=(wa/(wa+wb))[...,None];return np.clip(A*w+B*(1-w),0,255).astype(np.uint8)
def one(j):
    s,i=j;p=lambda k:f'{R}/{s}/{s}_{k:04d}.jpg'
    if not os.path.exists(p(i)) and os.path.exists(p(i-1)) and os.path.exists(p(i+1)): cv2.imwrite(p(i),mid(cv2.imread(p(i-1)),cv2.imread(p(i+1))),[1,95])
J=[(s,i) for s in sys.argv[1:] for i in range(1,420,2)]
with ThreadPoolExecutor(4) as e: list(e.map(one,J))
