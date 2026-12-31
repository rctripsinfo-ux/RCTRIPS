# lists odd frames where both neighbours disagree after optical flow (smears): render those for real. python flowcheck.py B G
import cv2,numpy as np,sys,os
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
def one(j):
    s,i=j;p=lambda k:f'render/{s}/{s}_{k:04d}.jpg'
    if not(os.path.exists(p(i-1)) and os.path.exists(p(i+1))): return None
    a,b=[cv2.resize(cv2.imread(p(k)),(324,576),interpolation=cv2.INTER_AREA) for k in(i-1,i+1)];ga,gb=[cv2.cvtColor(x,6) for x in(a,b)];d=cv2.DISOpticalFlow_create(1);f,g=d.calc(ga,gb,None),d.calc(gb,ga,None);X,Y=np.meshgrid(np.arange(324,dtype=np.float32),np.arange(576,dtype=np.float32));m=lambda im,fl:cv2.remap(im,X-fl[...,0]*.5,Y-fl[...,1]*.5,1,borderMode=1).astype(np.float32)
    e=cv2.GaussianBlur(np.abs(m(a,f)-m(b,g)).max(2),(0,0),2);return i,float((e>14).mean()*100)
for s in sys.argv[1:]:
    with ThreadPoolExecutor(3) as x: r=[q for q in x.map(one,[(s,i) for i in range(1,413,2)]) if q]
    if os.environ.get('JOBS'):   # job lines for queue2 (gaps up to 16 frames are joined)
        o=[]
        for i,v in r:
            if v>.8:
                if o and i-o[-1][1]<=16: o[-1][1]=i
                else: o.append([i,i])
        for a,b in o:
            m=(a+b)//4*2+1;[print(s,x,y,2,90 if s!='E' else 100) for x,y in((a,m),(m+2,b)) if x<=y]
        continue
    print(s,' '.join(f'{i}:{v:.1f}' for i,v in r if v>.25))
