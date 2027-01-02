# sprites for short40: white background and the green block out, thin light rim, nothing bent. All pictures keep their own 1536x1024 frame (+10 px).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../short37'))
from rig import *
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
for n in('inc_a','inc_m','inc_b','lo_a','hi_a','flo_a','knee_a','knee_m','knee_b','hands'):
    raw=cv2.imread(f'art/{n}.png')[...,:3].astype(np.float32);b=matte(n);g=raw[...,1]-np.maximum(raw[...,0],raw[...,2]);blk=g>90
    if blk.sum()>500:
        ys,xs=np.where(blk);box=np.zeros(blk.shape,bool);box[max(0,ys.min()-14):ys.max()+14,max(0,xs.min()-14):xs.max()+14]=True
        k=np.clip(g/120,0,1)*box;k=np.where(k>.12,k,0);b[...,3]*=1-k;c=b[...,:3];lim=np.maximum(c[...,0],c[...,2]);c[...,1]=np.where(box&(c[...,1]>lim),lim,c[...,1])
        b[...,3][blk]=0;lab_n,lab,st_,_=cv2.connectedComponentsWithStats((b[...,3]>40).astype(np.uint8));big=1+np.argmax(st_[1:,4]);b[...,3]*=(lab==big)|(b[...,3]<=40)&(cv2.dilate((lab==big).astype(np.uint8),np.ones((5,5)))>0)
    b[...,:3]*=b[...,3:]/255;save(n,rim(cv2.copyMakeBorder(b,10,10,10,10,cv2.BORDER_CONSTANT),px=3 if n!='hands' else 5));print(n,end=' ')
