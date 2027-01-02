# plates of Short 42: head, belt, legs, bench and floor of all press pictures come from light_a, so only the arms and the dumbbells change. No warping.
import cv2,numpy as np,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
rd=lambda n:cv2.imread(f'art/{n}.png').astype(np.float32);A=rd('light_a');P={'light_a':A}
for n in('light_m','light_b','heavy_a','heavy_m','heavy_b'):
    if not os.path.exists(f'art/{n}.png'): continue
    I=rd(n);m=np.zeros(A.shape[:2],np.float32);m[985:,:]=1;m[516:690,346:480]=1;m=cv2.GaussianBlur(m,(0,0),3)[...,None];P[n]=A*m+I*(1-m)
P['rack']=rd('rack')
if os.path.exists('art/final.png'): P['final']=rd('final')
y=np.mgrid[0:1920,0:1080][0].astype(np.float32)
for n,a in P.items():
    a=cv2.resize(a,(1080,round(1080*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_LANCZOS4)[:1920];a=cv2.copyMakeBorder(a,0,1920-a.shape[0],0,0,cv2.BORDER_REPLICATE);a=a+.4*(a-cv2.GaussianBlur(a,(0,0),2.0));a=np.clip((a-6)*255/249,0,255)
    cv2.imwrite(f'cache/{n}.webp',a.astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
S='/tmp/claude-0/s/284045664494/scratchpad/';N=[n for n in('heavy_a','heavy_m','heavy_b','light_m','light_b') if n in P];cv2.imwrite(S+'p6.jpg',np.hstack([cv2.resize(cv2.imread(f'cache/{n}.webp'),None,fx=.45,fy=.45,interpolation=3) for n in N]))
g=cv2.imread('cache/light_a.webp')[800:1120,210:720];g=cv2.resize(g,None,fx=3,fy=3,interpolation=3)
for k in range(0,320,20): cv2.line(g,(0,k*3),(1530,k*3),(255,160,0),1);cv2.putText(g,str(800+k),(0,k*3+11),0,.4,(0,0,0),1)
for k in range(0,510,20): cv2.line(g,(k*3,0),(k*3,960),(255,160,0),1);cv2.putText(g,str(210+k),(k*3,10),0,.4,(0,0,0),1)
cv2.imwrite(S+'dl.png',g)
