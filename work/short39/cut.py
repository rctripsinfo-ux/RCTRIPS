# sprites in ONE common frame (941x1672 + 10 px): nothing bent. hinge is scaled once to the others, every pose stands on the same shoes.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../short37'))
from rig import *
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
W0,H0=941,1672
def g(n): return cv2.cvtColor(cv2.imread(f'art/{n}.png')[...,:3],cv2.COLOR_BGR2GRAY)
ref=g('stand_db');tp=ref[1410:1545,280:530]  # the front shoe
def gaps(n): # white holes between the hands / wrists
    a=cv2.imread(f'art/{n}.png')[...,:3];l,lab,st_,_=cv2.connectedComponentsWithStats((a.min(2)>232).astype(np.uint8),connectivity=4);o=[]
    for q in range(1,l):
        if 50<st_[q,4]<=2500 and st_[q,1]>740 and not(n[0]=='b' and st_[q,0]>560): y,x=np.argwhere(lab==q)[0];o.append((int(x),int(y)))
    return o
def place(n,like=None):
    a=cv2.imread(f'art/{like or n}.png');best=None
    for s in np.arange(.94,1.0,.004) if a.shape[0]>1700 else [1,.99,1.01]:
        q=cv2.resize(cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY),None,fx=s,fy=s,interpolation=cv2.INTER_AREA);m=cv2.matchTemplate(q[1300:],tp,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(m)
        if best is None or v>best[0]: best=(v,s,280-l[0],1410-l[1]-1300)
    return best
def put(b,p): # premultiplied picture into the common frame
    _,s,dx,dy=p;return cv2.warpAffine(b,np.float32([[s,0,dx+10],[0,s,dy+10]]),(W0+20,H0+20),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
for n,mus in(('stand_db',None),('bad','bad_red'),('hinge','hinge_or')):
    p=place(n) if n!='stand_db' else (1,1,0,0);print(n,[round(float(x),3) for x in p]);b=matte(n,gaps(n));b[...,:3]*=b[...,3:]/255;o=put(b,p);save(n,rim(o))
    if mus: # only the coloured muscle as its own layer
        m=cv2.imread(f'art/{mus}.png')[...,:3].astype(np.float32);B,G_,R_=m[...,0],m[...,1],m[...,2];k=((R_-np.maximum(G_*.75,B)>95)&(R_>120)).astype(np.uint8);k=k if n!='hinge' else ((np.abs(m-cv2.imread('art/hinge.png')[...,:3].astype(np.float32)).max(2)>45)&(R_>150)&(np.arange(k.shape[1])<395)&(np.arange(k.shape[0])[:,None]>960)&(np.arange(k.shape[0])[:,None]<1290)).astype(np.uint8);k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9)));l,lab,st_,_=cv2.connectedComponentsWithStats(k);i=1+np.argmax(st_[1:,4]);k=np.isin(lab,[j for j in range(1,l) if st_[j,4]>st_[i,4]*(.12 if n=='bad' else .9)]).astype(np.float32);print(mus,st_[i]);k=cv2.GaussianBlur(k,(0,0),1.6)
        m=m*np.float32([.5,.45,1.]) if n=='hinge' else m;q=np.dstack([m*k[...,None],k*255]);save(n+'_m',put(q,p))
b=matte('back2');b[...,:3]*=b[...,3:]/255;save('back2',rim(cv2.copyMakeBorder(b,10,10,10,10,cv2.BORDER_CONSTANT)))
# ---- car: body with the empty doorway + the front door by itself (it turns around the hinge in scenes.js)
DP=[(634,266),(645,330),(655,400),(664,440),(672,520),(677,600),(677,680),(672,737),(1062,740),(1072,722),(1082,660),(1090,580),(1092,520),(1088,463),(1040,400),(985,352),(930,318),(880,294),(830,279),(760,270),(690,266)]
cc=cv2.imread('art/car_c.png')[...,:3];h,w=cc.shape[:2];b=matte('car_o');b[...,:3]*=b[...,3:]/255;save('car_body',rim(b));dm=poly((h,w),DP,.7);save('door',np.dstack([cc.astype(np.float32)*dm[...,None],dm*255]))
# ---- in-between poses (own drawings): same shoes, gaps between the arms opened
for n in('m05','m0','m1','m3','bm0','bm'):
    a=cv2.imread(f'art/{n}.png')[...,:3];seeds=gaps(n)
    best=None;ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
    for s in np.arange(.985,1.04,.0035):
        q=cv2.resize(ga,None,fx=s,fy=s);m=cv2.matchTemplate(q[1340:],tp,cv2.TM_CCOEFF_NORMED);_,v,_,l_=cv2.minMaxLoc(m)
        if best is None or v>best[0]: best=(v,s,280-l_[0],1410-l_[1]-1340)
    print(n,[round(float(x),3) for x in best],seeds);b=matte(n,seeds);b[...,:3]*=b[...,3:]/255;save(n,rim(put(b,best)))
# ---- skeleton pictures in the same frame, cut with the outline of the skin drawing
for n in('hinge','bad'):
    a=cv2.imread(f'art/{n}_x.png')[...,:3].astype(np.float32);k=961/a.shape[1];a=cv2.resize(a,(961,int(round(a.shape[0]*k))),interpolation=cv2.INTER_CUBIC)[:1692];a=cv2.copyMakeBorder(a,0,max(0,1692-a.shape[0]),0,0,cv2.BORDER_CONSTANT)
    sk=cv2.imread(f'cache/{n}.webp',-1)[...,3];best=None;g0=cv2.resize((np.clip(a.max(2)*4,0,255)).astype(np.uint8),None,fx=.5,fy=.5);s0=cv2.resize(sk,None,fx=.5,fy=.5)
    M=cv2.matchTemplate(cv2.copyMakeBorder(g0,12,12,12,12,cv2.BORDER_CONSTANT),s0,cv2.TM_CCOEFF_NORMED);_,v,_,l_=cv2.minMaxLoc(M);dx,dy=2*(12-l_[0]),2*(12-l_[1]);print(n+'_x',round(v,3),dx,dy)
    a=cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(961,1692));m=cv2.GaussianBlur(cv2.dilate(sk,np.ones((11,11))).astype(np.float32),(0,0),2)/255;save(n+'_x',np.dstack([np.clip(a,0,255)*m[...,None],m*255]))
