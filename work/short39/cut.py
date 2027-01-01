# sprites in ONE common frame (941x1672 + 10 px): nothing bent. hinge is scaled once to the others, every pose stands on the same shoes.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../short37'))
from rig import *
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
W0,H0=941,1672
def g(n): return cv2.cvtColor(cv2.imread(f'art/{n}.png')[...,:3],cv2.COLOR_BGR2GRAY)
ref=g('stand_db');tp=ref[1410:1545,280:530]  # the front shoe
def place(n,like=None):
    a=cv2.imread(f'art/{like or n}.png');best=None
    for s in np.arange(.94,1.0,.004) if a.shape[0]>1700 else [1,.99,1.01]:
        q=cv2.resize(cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY),None,fx=s,fy=s,interpolation=cv2.INTER_AREA);m=cv2.matchTemplate(q[1300:],tp,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(m)
        if best is None or v>best[0]: best=(v,s,280-l[0],1410-l[1]-1300)
    return best
def put(b,p): # premultiplied picture into the common frame
    _,s,dx,dy=p;return cv2.warpAffine(b,np.float32([[s,0,dx+10],[0,s,dy+10]]),(W0+20,H0+20),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
for n,mus in(('stand_db',None),('bad','bad_red'),('hinge','hinge_or')):
    p=place(n) if n!='stand_db' else (1,1,0,0);print(n,[round(float(x),3) for x in p]);b=matte(n,dict(bad=[(499,1190)],hinge=[(477,1045)]).get(n,()));b[...,:3]*=b[...,3:]/255;o=put(b,p);save(n,rim(o))
    if mus: # only the coloured muscle as its own layer
        m=cv2.imread(f'art/{mus}.png')[...,:3].astype(np.float32);B,G_,R_=m[...,0],m[...,1],m[...,2];k=((R_-np.maximum(G_*.75,B)>95)&(R_>120)).astype(np.uint8);k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9)));l,lab,st_,_=cv2.connectedComponentsWithStats(k);i=1+np.argmax(st_[1:,4]);k=np.isin(lab,[j for j in range(1,l) if st_[j,4]>st_[i,4]*.12]).astype(np.float32);print(mus,st_[i]);k=cv2.GaussianBlur(k,(0,0),1.6)
        m=m*np.float32([.5,.45,1.]) if n=='hinge' else m;q=np.dstack([m*k[...,None],k*255]);save(n+'_m',put(q,p))
b=matte('back2');b[...,:3]*=b[...,3:]/255;save('back2',rim(cv2.copyMakeBorder(b,10,10,10,10,cv2.BORDER_CONSTANT)))
# ---- car, turned to face right: body with an open doorway + the door panel by itself
P=[(404,680),(405,740),(410,800),(415,850),(420,880),(428,890),(440,895),(778,892),(775,840),(777,760),(781,680),(787,600),(792,520),(796,440),(740,441),(680,448),(620,463),(560,488),(500,521),(460,548),(432,570),(418,595),(410,625)]
cl_=cv2.imread('art/car_closed.png')[...,:3].astype(np.float32);op=cv2.imread('art/car_open.png')[...,:3].astype(np.float32);h,w=cl_.shape[:2]
bd=matte('car_closed');dm=poly((h,w),P,.7);dark=np.zeros_like(op)+np.float32([38,30,26]);inn=op.copy()
wh=(op.min(2)>225).astype(np.uint8);l,lab,st_,_=cv2.connectedComponentsWithStats(wh);win=lab==lab[600,660];win=cv2.dilate(win.astype(np.uint8),np.ones((3,3)))>0;inn[win]=(52,40,30)
yy,xx=np.mgrid[:h,:w];edge=np.interp(yy[:,0],[400,600,960],[556,513,509]);left=xx<edge[:,None];inn[left]=dark[left]
body=bd.copy();body[...,:3]=bd[...,:3]*(1-dm[...,None])+inn*dm[...,None];body[...,3]=np.maximum(bd[...,3],dm*255);body[...,:3]*=body[...,3:]/255
save('car_body',rim(body)[:,::-1]);door=np.dstack([cl_*dm[...,None],dm*255])[:,::-1];save('door',door);print('car',w,h,'hinge x',w-1-404,'free edge',w-1-787)
