# organic motion from key poses: landmark (thin-plate) morph of the cut-out character over a clean mat plate -> cache/*.npy frames
import numpy as np,cv2,os
from scipy import ndimage as nd
from scipy.interpolate import RBFInterpolator
os.chdir(os.path.dirname(os.path.abspath(__file__)));H,W=1672,941
I={n:cv2.imread(f'art/{n}.png').astype(np.float32) for n in('a0','a1','a2','b0','b1','b2')}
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
    f=nd.binary_erosion(f,iterations=1);return cv2.GaussianBlur(f.astype(np.float32),(0,0),.9)
A={n:cut(n) for n in('a0','a1','a2')}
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
LA=np.array([[(186,379),(83,478)],[(296,336),(252,363)],[(389,288),(364,297)],[(93,533),(78,640)],[(153,692),(110,757)],[(0,670),(0,741)],[(0,412),(0,429)]],float)  # left arm, a0 / a1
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
for n in('a0','a2','a1'):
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
if __name__=='__main__':
    os.makedirs('cache',exist_ok=True);np.save('cache/plate.npy',pl)
    P01=np.r_[P[:,[0,1]],LA];out=[]
    for u in np.linspace(0,1,25):
        d=P01[:,0]*(1-u)+P01[:,1]*u;k=ss(.34,.58,u);w0=warp(rgba('a0'),wmap(d,P01[:,0])) if k<1 else 0;w1=warp(rgba('a1'),wmap(d,P01[:,1])) if k>0 else 0;out.append(w0*(1-k)+w1*k)
    np.save('cache/crunch.npy',np.array(out,np.float16))
    p1,p2=poly(ARM1),poly(ARM2);arm1,arm2=rgba('a1',A['a1']*p1),rgba('a2',A['a2']*p2)
    f0=warp(rgba('a0'),wmap(P[:,2],P[:,0]));q=np.clip(cv2.GaussianBlur(cv2.dilate(p2,np.ones((21,21))),(0,0),4),0,1)[...,None]
    q[:, :150]*=1;b2=rgba('a2')*(1-q)+f0*q                      # belly behind the poking hand comes from the other pose
    mk=((cv2.dilate(p2,np.ones((31,31)))>.05)&(nd.binary_erosion(A['a2']>.9,iterations=4))).astype(np.uint8);mk[:,:150]=0;mk[:592]=0;mk[815:]=0;mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((25,25)))*255
    yy,xx=np.where(mk>0);ct=(int((xx.min()+xx.max())//2),int((yy.min()+yy.max())//2))
    cl=cv2.seamlessClone(np.clip(f0[...,:3],0,255).astype(np.uint8),np.clip(I['a2'],0,255).astype(np.uint8),mk,ct,cv2.NORMAL_CLONE).astype(np.float32)
    kk=np.clip(cv2.GaussianBlur((mk>0).astype(np.float32),(0,0),2)*1.0,0,1)[...,None];b2[...,:3]=np.where(xx is None,0,b2[...,:3]*(1-kk)+cl*kk*A['a2'][...,None]);b2[...,3]=np.maximum(b2[...,3],kk[...,0]*A['a2'])
    b1=rgba('a1')*(1-np.clip(cv2.dilate(p1,np.ones((7,7))),0,1)[...,None])
    tr=[]
    for v in np.linspace(0,1,13):
        d=P[:,1]*(1-v)+P[:,2]*v;k=ss(.38,.56,v);w1=warp(b1,wmap(d,P[:,1]));w2=warp(b2,wmap(d,P[:,2]));bd=w1*(1-k)+w2*k if k>0 else over(w2,w1)
        if v<.5: am=rot(arm1,(-40,650),56*v,-150*np.sin(np.pi*min(1,v*1.3)*.5),50*v)
        else: am=rot(arm2,(-40,645),-50*(1-v),-110*(1-v),10*(1-v))
        tr.append(over(bd,am) if v<1 else bd)
    np.save('cache/trans.npy',np.array(tr,np.float16));np.save('cache/body2.npy',b2.astype(np.float16));np.save('cache/arm2.npy',arm2.astype(np.float16))
    sh=lambda o:cv2.resize((o[...,:3]+pl*(1-np.clip(o[...,3:],0,1))),(376,669));cv2.imwrite('/tmp/m1.jpg',np.hstack([sh(tr[i]) for i in(0,2,4,6,8,10,12)]+[sh(over(b2,arm2))]))
