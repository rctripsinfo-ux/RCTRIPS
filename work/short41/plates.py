# the three seated pictures as full-frame plates. Bench ends, shoes, second dumbbell and floor are taken from the first picture in all three, so nothing but H moves. No warping.
import cv2,numpy as np,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
I={n:cv2.imread(f'art/{n}.png').astype(np.float32) for n in('sit','lean','reach')};I['lean']=cv2.warpAffine(I['lean'],np.float32([[1,0,1],[0,1,1]]),(941,1672),borderMode=cv2.BORDER_REPLICATE)
def lock(n):
    m=np.zeros((1672,941),np.float32);m[1385:,:]=1;m[1095:,:118]=1;m[1000:,832:]=1
    if n=='reach': m[1300:1600,296:560]=0
    if n=='lean': m[1300:1400,296:560]=0
    m=cv2.GaussianBlur(m,(0,0),5)[...,None];return I['sit']*m+I[n]*(1-m)
y,x=np.mgrid[0:1920,0:1080].astype(np.float32);f=lambda v,lo,hi:np.clip((v-lo)/(hi-lo),0,1);P={}
def fade(a):
    a=cv2.resize(a,(1080,1919),interpolation=cv2.INTER_LANCZOS4);a=cv2.copyMakeBorder(a,0,1,0,0,cv2.BORDER_REPLICATE);a=a+.45*(a-cv2.GaussianBlur(a,(0,0),2.2));a=np.clip((a-9)*255/246,0,255);l=a.max(2)
    fl=(1-f(l,62,95))*f(y,1380,1500);e=1-(1-f(y,1740,1905))*f(x,0,110)*(1-f(x,970,1080));e=e*e*(3-2*e);a=a*(1-fl*e)[...,None];return a*(1-f(y,1880,1919)*.6)[...,None]
for n in I: P[n]=fade(I[n] if n=='sit' else lock(n));cv2.imwrite(f'cache/p_{n}.webp',P[n].astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,96])
d=np.abs(P['sit']-P['reach']).max(2);e=np.abs(P['sit']-P['lean']).max(2);cv2.imwrite('/tmp/claude-0/s/284045664494/scratchpad/df.png',np.hstack([P['lean'],P['reach'],np.repeat(np.clip(e*2,0,255)[...,None],3,2),np.repeat(np.clip(d*2,0,255)[...,None],3,2)])[::2,::2])
# the curl for the next sentence: the same drawing as before, lit like the bench scene (warm from the upper left, cooler and darker to the lower right), nothing redrawn
a=cv2.imread('cache/curl_m.webp',-1).astype(np.float32);h,w=a.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(np.float32);Y/=h;X/=w;k=a[...,3:]/255
L=np.clip(1.16-.62*f(X,.25,.85)-.50*f(Y,.28,.62),.34,1.2)[...,None];c=a[...,:3]/255;c=np.clip(c,0,1)**1.18*L;c=c*(np.float32([.90,.98,1.06])*(1-f(X,.45,.9))[...,None]+np.float32([1.10,1.0,.90])*f(X,.45,.9)[...,None])
al=cv2.GaussianBlur(a[...,3],(0,0),1);gx=cv2.GaussianBlur(al,(0,0),5)-np.roll(cv2.GaussianBlur(al,(0,0),5),-9,1);rim=np.clip(gx/60,0,1)*f(X,.45,.6)*(a[...,3]/255)*(1-f(Y,.45,.62));c=c+rim[...,None]*np.float32([.62,.44,.34])*.55
cv2.imwrite('cache/curl_lit.webp',np.dstack([np.clip(c,0,1)*255,a[...,3]]).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
