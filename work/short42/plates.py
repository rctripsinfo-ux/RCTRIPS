# plates of Short 42: head, belt, legs, bench and floor of all press pictures come from light_a, so only the arms and the dumbbells change. No warping.
import cv2,numpy as np,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
rd=lambda n:cv2.imread(f'art/{n}.png').astype(np.float32);A=rd('light_a');P={'light_a':A}
for n in('light_am','light_m','light_mb','light_b','heavy_a','heavy_m','heavy_b'):
    if not os.path.exists(f'art/{n}.png'): continue
    I=rd(n);m=np.zeros(A.shape[:2],np.float32);m[985:,:]=1;m[516:690,346:480]=1;m=cv2.GaussianBlur(m,(0,0),3)[...,None];P[n]=A*m+I*(1-m)
P['rack']=rd('rack')
if os.path.exists('art/final.png'): P['final']=rd('final')
y=np.mgrid[0:1920,0:1080][0].astype(np.float32)
for n,a in P.items():
    a=cv2.resize(a,(1080,round(1080*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_LANCZOS4)[:1920];a=cv2.copyMakeBorder(a,0,1920-a.shape[0],0,0,cv2.BORDER_REPLICATE);a=a+.4*(a-cv2.GaussianBlur(a,(0,0),2.0));a=np.clip((a-6)*255/249,0,255)
    cv2.imwrite(f'cache/{n}.webp',a.astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
# the padded back rest behind the neck was missing in the middle poses: drawn in like in the other poses, only where the picture is empty black
R=lambda n:cv2.imread(f'cache/{n}.webp')
def rest(top):
    k=4;X0,Y0=280,700;L=np.zeros((180*k,160*k,3),np.float32);P=np.array([(307,868),(303,800),(302,760),(303,top+12),(309,top+4),(322,top+1),(350,top-1),(380,top),(402,top+2),(430,top+6),(430,868)],np.float32);Q=((P-[X0,Y0])*k).astype(np.int32)
    m=np.zeros(L.shape[:2],np.uint8);cv2.fillPoly(m,[Q],255);yy=np.linspace(0,1,L.shape[0])[:,None,None];L[:]=np.array([21,20,20])*(1.15-.5*yy)
    cv2.polylines(L,[Q[1:10]],False,(78,76,74),2*k,cv2.LINE_AA);cv2.polylines(L,[Q[:10]+np.array([5*k,6*k])],False,(7,7,7),int(1.6*k),cv2.LINE_AA)
    L=L*(m[...,None]/255.);return cv2.resize(L,(160,180),interpolation=cv2.INTER_AREA)
for n,top in(('light_m',725),('light_mb',725),('heavy_m',732)):
    a=R(n);k=np.zeros((1922,1082),np.uint8);cv2.floodFill(a.copy(),k,(385,750),0,(14,)*3,(14,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8));k=k[1:-1,1:-1].copy()
    b=np.zeros_like(k);b[700:880,280:402]=1;k=cv2.dilate(k,np.ones((3,3),np.uint8))*b;s=np.zeros_like(a,np.float32);s[700:880,280:440]=rest(top);k=(cv2.GaussianBlur(k,(0,0),.7)/255.)[...,None]
    cv2.imwrite(f'cache/{n}.webp',(a*(1-k)+np.maximum(s,a)*k).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
S='/tmp/claude-0/s/284045664494/scratchpad/';N=[n for n in('heavy_a','heavy_m','heavy_b','light_m','light_b') if n in P];cv2.imwrite(S+'p6.jpg',np.hstack([cv2.resize(cv2.imread(f'cache/{n}.webp'),None,fx=.45,fy=.45,interpolation=3) for n in N]))
g=cv2.imread('cache/light_a.webp')[800:1120,210:720];g=cv2.resize(g,None,fx=3,fy=3,interpolation=3)
for k in range(0,320,20): cv2.line(g,(0,k*3),(1530,k*3),(255,160,0),1);cv2.putText(g,str(800+k),(0,k*3+11),0,.4,(0,0,0),1)
for k in range(0,510,20): cv2.line(g,(k*3,0),(k*3,960),(255,160,0),1);cv2.putText(g,str(210+k),(k*3,10),0,.4,(0,0,0),1)
cv2.imwrite(S+'dl.png',g)
