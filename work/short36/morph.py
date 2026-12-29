# organic motion from key poses: landmark (thin-plate) morph of the cut-out character over a clean mat plate -> cache/*.npy frames
import numpy as np,cv2,os
from scipy import ndimage as nd
from scipy.interpolate import RBFInterpolator
os.chdir(os.path.dirname(os.path.abspath(__file__)));H,W=1672,941
I={n:cv2.imread(f'art/{n}.png').astype(np.float32) for n in('a0','a05','a1','am','a2')}
def cut(n):
    m=cv2.medianBlur(I[n].astype(np.uint8),7).astype(np.float32);b,g,r=m[...,0],m[...,1],m[...,2]
    mat=(b-r>14)&(b<190);li=(m.min(2)>200)&(b>=r-2)
    def big(q,k0):
        l,k=nd.label(q);z=nd.sum(q,l,range(1,k+1));return np.isin(l,[i+1 for i in range(k) if z[i]>k0])
    mat=big(nd.binary_opening(mat,iterations=2),700);l,k=nd.label(li);e=set(np.unique(np.r_[l[0],l[:,0],l[:,-1]]))-{0};li=np.isin(l,list(e))
    rim=nd.binary_dilation(mat,iterations=13)&nd.binary_dilation(li,iterations=13)&(m.max(2)<120)
    bg=mat|li|rim;bg=nd.binary_closing(np.pad(bg,9,mode='edge'),iterations=5)[9:-9,9:-9]&~((r-b>25))
    f=~bg;f[1150:]=True;l,k=nd.label(nd.binary_opening(f,iterations=3));z=nd.sum(f,l,range(1,k+1));f=l==1+np.argmax(z)
    h=nd.binary_fill_holes(f)&~f;l,k=nd.label(h)
    if k: z=nd.sum(h,l,range(1,k+1));f|=np.isin(l,[i+1 for i in range(k) if z[i]<500 or not mat[l==i+1].mean()>.3])
    z=np.zeros_like(f);z[:330,320:620]=True;sk=nd.binary_opening((r-b>45)&(r>120)&f&z,iterations=2)          # keep the ink line around the skull where it touches the top edge of the mat
    dk=(I[n].max(2)<105)&nd.binary_dilation(sk,iterations=9)&z;f|=nd.binary_closing(dk|(f&z),iterations=2)&z&nd.binary_dilation(sk,iterations=9)&((I[n].max(2)<150)|f)
    f=nd.binary_erosion(f,iterations=1);return cv2.GaussianBlur(f.astype(np.float32),(0,0),.9)
A={n:cut(n) for n in('a0','a05','a1','am','a2')}
# name: a0, a1, a2 (image pixels)
P='''470,207 470,155 469,184;447,217 428,228 438,234;494,217 516,228 501,234;447,246 428,321 438,291;494,246 516,321 501,291
434,277 419,384 433,349;507,277 529,384 506,349;405,270 376,354 400,308;535,270 567,354 539,308;470,295 470,434 469,387;470,322 470,484 469,433
436,328 412,484 441,433;507,328 530,484 499,433;470,363 470,566 469,497;392,297 348,308 379,286;548,297 595,308 561,286;376,368 329,368 367,336;565,368 609,368 570,336
397,390 356,516 397,440;548,390 584,516 545,440;470,500 470,600 469,520;470,542 470,708 469,579;268,541 250,697 293,542;672,541 688,697 647,542
188,571 162,615 243,582;751,571 776,615 701,560;247,613 219,714 274,599;693,613 718,714 663,599;756,379 861,478 769,379;644,336 685,363 627,336;550,288 579,297 552,288
846,533 861,640 791,538;789,692 844,757 760,681;139,856 164,812 131,845;800,856 776,812 802,856;470,600 470,747 469,625;471,787 471,819 468,835;940,670 940,741 940,626
470,946 470,946 470,946;470,984 470,984 470,984;247,944 247,944 247,944;693,944 693,944 693,944;150,930 150,930 150,930;790,930 790,930 790,930;0,885 0,885 0,885;941,885 941,885 941,885;200,1000 200,1000 200,1000;740,1000 740,1000 740,1000
0,1672 0,1672 0,1672;470,1672 470,1672 470,1672;941,1672 941,1672 941,1672;100,1300 100,1300 100,1300;840,1300 840,1300 840,1300;470,1250 470,1250 470,1250;0,0 0,-60 0,0;941,0 941,-60 941,0;470,0 470,-60 470,0'''
P=np.array([[tuple(map(float,q.split(','))) for q in t.split()] for l in P.split('\n') for t in l.split(';')])  # n,3,2
P05='470,191 443,251 500,251 443,310 500,310 425,367 515,367 390,339 552,339 471,418 470,447 424,453 517,453 470,516 374,303 568,303 362,368 581,368 379,467 563,467 470,560 470,719 272,697 666,697 197,653 744,653 252,747 693,747 804,473 679,374 568,308 838,615 798,736 170,867 773,867 470,766 470,818 940,714'
PM='469,146 436,207 503,207 436,272 503,272 433,328 511,328 399,301 544,301 469,377 469,418 444,418 496,418 469,473 373,270 564,270 367,325 571,325 398,418 540,418 466,505 469,604 294,555 644,547 231,571 700,560 264,615 659,610 764,379 626,325 552,270 790,538 757,670 130,856 801,856 469,631 468,835 940,626'
f=lambda q:np.array([tuple(map(float,x.split(','))) for x in q.split()]);n0=len(f(P05));Q05=np.r_[f(P05),P[n0:,0]];QM=np.r_[f(PM),P[n0:,0]]
LA=np.array([[(186,379),(136,473),(83,478)],[(296,336),(263,374),(252,363)],[(389,288),(378,308),(364,297)],[(93,533),(104,615),(78,640)],[(153,692),(142,736),(110,757)],[(0,670),(0,714),(0,741)],[(0,412),(0,495),(0,429)]],float)
K={'a0':np.r_[P[:,0],LA[:,0]],'a05':np.r_[Q05,LA[:,1]],'a1':np.r_[P[:,1],LA[:,2]]}
B_={'a1':P[:,1],'am':QM,'a2':P[:,2]}
S=8;gy,gx=np.mgrid[0:H+S:S,0:W+S:S];G=np.c_[gx.ravel(),gy.ravel()].astype(float)
def wmap(dst,src):
    m=RBFInterpolator(dst,src,kernel='thin_plate_spline',smoothing=2)(G).reshape(gx.shape+(2,)).astype(np.float32)
    big=cv2.resize(m,(m.shape[1]*S,m.shape[0]*S),interpolation=cv2.INTER_CUBIC);M=np.float32([[1,0,-(S-1)/2],[0,1,-(S-1)/2]])
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);return cv2.remap(m,xx/S,yy/S,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def warp(img,m,bv=0): return cv2.remap(img,m[...,0],m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def rgba(n,al=None):
    a=A[n] if al is None else al;return np.dstack([I[n]*a[...,None],a])
def poly(p,bl=1.2):
    m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.array(p,np.int32)],1);return cv2.GaussianBlur(m,(0,0),bl)
# clean mat plate
pl=np.zeros((H,W,3),np.float32);have=np.zeros((H,W),bool)
for n in('a0','a2','a05','a1'):
    q=nd.binary_dilation(A[n]>.02,iterations=7);t=~q&~have;pl[t]=I[n][t];have|=t
# hidden parts of the mat: smooth colour from the visible mat + its own weave
mt=have&(pl[...,0]-pl[...,2]>14)&(pl.max(2)<190);w=mt.astype(np.float32);base=cv2.GaussianBlur(pl*w[...,None],(0,0),70)/np.maximum(cv2.GaussianBlur(w,(0,0),70),1e-4)[...,None]
tile=pl[205:262,140:330]-cv2.GaussianBlur(pl[205:262,140:330],(0,0),6);tile=np.vstack([np.hstack([tile,tile[:,::-1]]),np.hstack([tile,tile[:,::-1]])[::-1]]);tx=np.tile(tile,(H//tile.shape[0]+1,W//tile.shape[1]+1,1))[:H,:W]
yy,xx=np.mgrid[0:H,0:W];top=yy<190;hid=~have;pl[hid&~top]=(base+tx*.8)[hid&~top];lt=have&top;pl[hid&top]=np.median(pl[lt],0)
ARM1=[(-60,440),(0,424),(80,390),(152,358),(228,311),(350,279),(373,300),(361,333),(268,379),(225,433),(148,489),(78,560),(0,655),(-60,700)]
ARM2=[(-60,560),(0,545),(13,543),(79,534),(150,561),(172,594),(264,620),(356,665),(405,703),(455,742),(465,772),(431,793),(400,762),(377,754),(367,787),(298,802),(263,789),(245,751),(216,735),(139,719),(90,741),(0,742),(-60,742)]
def rot(img,pv,deg,dx=0,dy=0):
    M=cv2.getRotationMatrix2D(pv,-deg,1);M[:,2]+=(dx,dy);return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC)
def over(d,sr): a=np.clip(sr[...,3:],0,1);return np.dstack([d[...,:3]*(1-a)+np.clip(sr[...,:3],0,255),np.maximum(d[...,3],a[...,0])]) if d.shape[2]==4 else d*(1-a)+np.clip(sr[...,:3],0,255)

AM=[(-60,470),(0,465),(50,459),(113,437),(155,421),(198,411),(335,422),(370,452),(431,514),(424,544),(400,541),(366,509),(346,541),(297,552),(254,541),(222,524),(202,538),(160,569),(129,588),(91,620),(0,671),(-60,683)]
def clone(base,src,mk):
    y,x=np.where(mk>0);return cv2.seamlessClone(np.clip(src,0,255).astype(np.uint8),np.clip(base,0,255).astype(np.uint8),mk,(int((x.min()+x.max())//2),int((y.min()+y.max())//2)),cv2.NORMAL_CLONE).astype(np.float32)
def build():
    os.makedirs('cache',exist_ok=True);np.save('cache/plate.npy',pl)
    p1,pm,p2=poly(ARM1),poly(AM),poly(ARM2);dil=lambda p,k:cv2.dilate(p,np.ones((k,k)))
    arm={'a1':rgba('a1',A['a1']*p1),'am':rgba('am',A['am']*pm),'a2':rgba('a2',A['a2']*p2)}
    # bodies without the moving arm: what is behind the arm is taken from the neighbouring pose, warped onto this one
    f0=warp(rgba('am'),wmap(P[:,2],QM));mk=((dil(p2,31)>.05)&nd.binary_erosion(A['a2']>.9,iterations=4)).astype(np.uint8);mk[:,:150]=0;mk[:592]=0;mk[815:]=0;mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((25,25)))*255
    q=np.clip(cv2.GaussianBlur(dil(p2,21),(0,0),4),0,1)[...,None];b2=rgba('a2')*(1-q)+f0*q;c=clone(I['a2'],f0[...,:3],mk);k=np.clip(cv2.GaussianBlur((mk>0).astype(np.float32),(0,0),2),0,1)[...,None]*A['a2'][...,None];b2[...,:3]=b2[...,:3]*(1-k)+c*k;b2[...,3]=np.maximum(b2[...,3],k[...,0])
    fm=warp(b2,wmap(QM,P[:,2]));q=np.clip(cv2.GaussianBlur(dil(pm,17),(0,0),3),0,1)[...,None];bm=rgba('am')*(1-q)+fm*q
    f1=warp(bm,wmap(P[:,1],QM));q=np.clip(cv2.GaussianBlur(dil(p1,11),(0,0),2),0,1)[...,None];b1=rgba('a1')*(1-q)+f1*q
    for n,v in dict(b1=b1,bm=bm,b2=b2,h1=arm['a1'],hm=arm['am'],h2=arm['a2'],a0=rgba('a0'),a05=rgba('a05'),a1=rgba('a1')).items(): np.save(f'cache/{n}.npy',np.clip(v,0,255).astype(np.float32))
    sh=lambda o:cv2.resize((o[...,:3]+pl*(1-np.clip(o[...,3:],0,1))),(376,669));cv2.imwrite('/tmp/m1.jpg',np.hstack([sh(x) for x in(b1,bm,b2,over(b1,arm['a1']),over(bm,arm['am']),over(b2,arm['a2']))]))
if __name__=='__main__': build()
