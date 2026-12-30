# lays the muscle drawing exactly inside the skin drawing (thin-plate landmarks), so the reveal is one arm and not a second picture
import cv2,numpy as np;from scipy.interpolate import RBFInterpolator
s,m=[cv2.imread(f'cache/{n}.webp',-1).astype(np.float32) for n in('arm_skin','arm_mus')]
L=[(285,430,285,455),(445,550,520,565),(100,620,130,720),(45,800,45,900),(15,1040,30,1250),(90,1150,90,1400),(410,650,475,680),(420,740,510,900),(400,830,510,1015),(535,787,700,930),(665,825,750,935),(270,1310,330,1540),(480,1365,520,1585),(680,1325,680,1560),(825,270,940,200),(950,900,950,1100),(900,1500,800,1680),(410,250,390,260)]
L=np.array(L,float);h,w=s.shape[:2];Y,X=np.mgrid[0:h:8,0:w:8];q=RBFInterpolator(L[:,:2],L[:,2:],kernel='thin_plate_spline')(np.stack([X.ravel(),Y.ravel()],1)).reshape(*X.shape,2).astype(np.float32);q=cv2.resize(q,(X.shape[1]*8,X.shape[0]*8),interpolation=cv2.INTER_LINEAR)[:h,:w]
if q.shape[:2]!=(h,w): q=cv2.copyMakeBorder(q,0,h-q.shape[0],0,w-q.shape[1],cv2.BORDER_REPLICATE)
o=cv2.remap(m,q[...,0],q[...,1],cv2.INTER_CUBIC);k=np.zeros((h,w),np.uint8);cv2.fillPoly(k,[np.int32([(300,440),(440,548),(400,650),(408,740),(385,840),(535,800),(660,840),(740,930),(800,1080),(780,1190),(690,1290),(480,1350),(280,1295),(110,1150),(30,1060),(40,900),(60,800),(110,640),(200,520)])],255)
k=cv2.GaussianBlur(k,(0,0),5);o[...,3]=np.minimum(o[...,3],np.minimum(k,s[...,3]));cv2.imwrite('cache/arm_in.webp',np.clip(o,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92])
a=s.copy();f=o[...,3:]/255;a[...,:3]=a[...,:3]*(1-f)+o[...,:3]*f;cv2.imwrite('cache/dbg_arm.png',(a[...,:3]*(a[...,3:]/255)).astype(np.uint8))
