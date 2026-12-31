# two-pose sprites: white background out, light rim, nothing bent. flip = turn a left-facing drawing to the right
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../short37'))
from rig import *
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
for n,flip in(('sq_flat',0),('sq_up',0),('kw_a',1),('kw_b',1),('kw_c',1)):
    if not os.path.exists(f'art/{n}.png'): continue
    b=matte(n);b=b[:,::-1].copy() if flip else b;b[...,:3]*=b[...,3:]/255;b=cv2.copyMakeBorder(b,10,10,10,10,cv2.BORDER_CONSTANT);a=b[...,3]>200;ys,xs=np.where(a);print(n,b.shape[1],b.shape[0],'box',xs.min(),ys.min(),xs.max(),ys.max());save(n,rim(b))
