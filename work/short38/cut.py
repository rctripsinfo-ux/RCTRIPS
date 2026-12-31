# two-pose sprites: white background out, light rim, nothing bent. flip = turn a left-facing drawing to the right
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../short37'))
from rig import *
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
for n,f,flip in(('sq_flat','sq_flat',0),('sq_up','sq_up',0),('stand','stand',1),('kw_a','kw_a_sq',1),('kw_b','kw_b',1),('kw_c','kw_c',1)):
    if n in('kw_b','kw_c'): # the grey wall of the reference is painted out, scenes.js draws the real one
        a=cv2.imread(f'art/{f}.png')[...,:3];w=int(np.median([np.argmax(a[y].min(1)>240) for y in range(1100,1150)]));a[:,:w+1]=255;f='_'+n;cv2.imwrite(f'art/{f}.png',a);print(n,'wall edge in the flipped sprite x =',a.shape[1]-1-w+10)
    b=matte(f);b=b[:,::-1].copy() if flip else b;b[...,:3]*=b[...,3:]/255;b=cv2.copyMakeBorder(b,10,10,10,10,cv2.BORDER_CONSTANT);a=b[...,3]>200;ys,xs=np.where(a);sole=ys.max();r=a[sole-60:sole-20];print(n,b.shape[1],b.shape[0],'sole',sole,'toe',np.where(r.any(0))[0].max(),'top',ys.min(),'right',xs.max());save(n,rim(b))
    if f[0]=='_': os.remove(f'art/{f}.png')
