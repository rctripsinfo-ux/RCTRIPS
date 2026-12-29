# generated in-between frames: landmark warp + optical-flow refinement gives ONE dense correspondence between two drawings, so every in-between has a single outline (no ghosting)
import numpy as np,cv2,os
from morph import wmap,H,W
RD=lambda n:cv2.resize(cv2.imread(f'art/{n}.png'),(W,H),interpolation=cv2.INTER_CUBIC) if cv2.imread(f'art/{n}.png').shape[:2]!=(H,W) else cv2.imread(f'art/{n}.png')
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);h2,w2=H//2,W//2;hy,hx=np.mgrid[0:h2,0:w2].astype(np.float32)
def dense(A,B,pa,pb,clip=16,sm=5,refine=True,still=None):
    """map M (half res, full px): where the pixel x of drawing A lies in drawing B"""
    pin=np.float32([(0,0),(W/2,0),(W,0),(0,H),(W/2,H),(W,H),(0,H/2),(W,H/2)])*1.0;k=np.array([(np.hypot(*(np.array(pa)-q).T)).min()>90 for q in pin])
    pa,pb=np.r_[pa,pin[k]],np.r_[pb,pin[k]];M=wmap(pa,pb)
    if refine:
        g=lambda i:cv2.GaussianBlur(cv2.cvtColor(np.clip(i[...,:3],0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),1.2);M0=M;F=np.zeros((H,W,2),np.float32)
        for _ in range(2):
            Bw=cv2.remap(B,M[...,0],M[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setUseSpatialPropagation(True);F=F+cv2.GaussianBlur(d.calc(g(A),g(Bw),None),(0,0),sm);n=np.linalg.norm(F,axis=2,keepdims=True);F=cv2.GaussianBlur(F*np.minimum(1,clip/np.maximum(n,1e-3)),(0,0),sm)
            if still: x0,y0,x1,y1=still;z=np.ones((H,W),np.float32);z[y0:y1,x0:x1]=0;F*=cv2.GaussianBlur(z,(0,0),12)[...,None]
            M=np.dstack([cv2.remap(M0[...,c],xx+F[...,0],yy+F[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for c in(0,1)])
    return cv2.resize(M,(w2,h2),interpolation=cv2.INTER_AREA).astype(np.float32)
def between(M,u):
    """-> (map into A, map into B) for the shape that lies u of the way from A to B"""
    X=np.dstack([hx*2+.5,hy*2+.5]);D=(M-X)*u;p=X.copy();t=X
    for _ in range(14): q=cv2.remap(D,(p[...,0]-.5)/2,(p[...,1]-.5)/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);p=.35*p+.65*(t-q)
    b=cv2.remap(M,(p[...,0]-.5)/2,(p[...,1]-.5)/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);up=lambda m:cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR);return up(p),up(b)
def samp(i,m): return cv2.remap(i,m[...,0],m[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def matte(img,mat=False):
    """alpha of the figure on the flat light wall (and on the navy mat when mat=True)"""
    from scipy import ndimage as nd
    m=cv2.medianBlur(np.clip(img[...,:3],0,255).astype(np.uint8),5).astype(np.float32);b,g,r=m[...,0],m[...,1],m[...,2];wall=(m.min(2)>205)&(b>=r+2);l,k=nd.label(wall);z=nd.sum(wall,l,range(1,k+1));bg=np.isin(l,[i+1 for i in range(k) if z[i]>350])
    if mat:
        q=(b-r>12)&(b<200)&(b>38);q=nd.binary_opening(q,iterations=2);l,k=nd.label(q);z=nd.sum(q,l,range(1,k+1));q=np.isin(l,[i+1 for i in range(k) if z[i]>250]);rim=nd.binary_dilation(q,iterations=12)&nd.binary_dilation(bg,iterations=12)&(m.max(2)<150);skin=nd.binary_dilation(nd.binary_opening((r-b>45)&(r>110),iterations=2),iterations=8);bg=bg|q|(rim&~skin)
    f=~bg;l,k=nd.label(nd.binary_opening(f,iterations=2));z=nd.sum(f,l,range(1,k+1));f=nd.binary_dilation(l==1+np.argmax(z),iterations=2)&f
    f=nd.binary_erosion(f,iterations=1);return cv2.GaussianBlur(f.astype(np.float32),(0,0),.8)
def layer(img,a): return np.dstack([img[...,:3]*a[...,None],a]).astype(np.float32)
def tween(A,B,M,u,lo=.42,hi=.58):
    if u<=.001: return A
    if u>=.999: return B
    a,b=between(M,u);k=np.clip((u-lo)/(hi-lo),0,1);k=k*k*(3-2*k)
    return samp(A,a) if k<=0 else samp(B,b) if k>=1 else samp(A,a)*(1-k)+samp(B,b)*k
# ---- crunch
_e='''213,70 1140,20 2035,15;213,20 1140,-38 2035,-43;168,85 1086,52 1978,45;262,82 1202,52 2100,45;130,60 1035,20 1930,15;310,60 1250,20 2150,15;146,140 1064,110 1952,100;280,105 1226,110 2130,100;178,132 1105,152 2018,172;268,128 1188,198 2090,228;203,138 1138,172 2048,190;252,117 1203,163 2105,180;260,162 1180,228 2085,262;300,205 1190,268 2085,300;165,205 1070,165 1958,165;322,185 1230,215 2125,235
190,250 1070,212 1945,215;105,315 988,305 1855,295;262,295 1160,345 2028,345;340,290 1232,335 2105,335;412,280 1298,330 2160,335;548,208 1425,262 2303,260;470,186 1355,218 2225,215;600,238 1475,290 2350,285;672,335 1525,380 2390,385;600,410 1450,470 2330,465;55,385 906,360 1778,340;160,522 1130,545 2010,555;75,480 930,480 1800,440
450,418 1313,510 2168,528;708,580 1540,605 2368,605;552,700 1395,700 2228,698;508,607 1350,622 2190,649;590,500 1425,545 2262,570;612,588 1450,607 2285,630;512,515 1355,570 2195,585;540,605 1380,628 2218,650;222,640 1052,640 1918,650;240,560 1065,580 1905,590
565,745 1405,745 2245,745;300,760 1140,760 1980,760;380,755 1220,755 2060,755;690,660 1530,660 2370,660;400,790 1240,790 2080,790;810,640 1650,640 2490,640;740,700 1580,700 2420,700;260,730 1100,730 1940,730;450,825 1290,825 2130,825;150,825 990,825 1830,825'''
_q=np.array([[tuple(map(float,q.split(','))) for q in t.split()] for l in _e.split('\n') for t in l.split(';')])
Epts=[np.c_[(_q[:,i,0]-840*i)/1.2,270+_q[:,i,1]/1.2] for i in range(3)]
for i in range(3): Epts[i]=np.r_[Epts[i],[(150,1100),(400,1100),(650,1000),(850,900),(330,1300),(850,1300),(500,1500)]]
# ---- walk (names: L / R = side of the picture)
_w='''403,17 1240,17;400,232 1237,232;337,100 1173,100;472,100 1307,100;372,125 1208,125;432,125 1268,125;400,185 1237,185|220,260 1065,262;113,365 948,370;252,402 1090,392;195,600 1028,590;190,765 1012,745;72,430 918,450;22,520 905,540;165,540 1015,600;42,612 898,750;130,590 980,750;110,718 937,912;187,650 1000,880;192,900 1015,880;325,1110 1112,1040;270,1105 1040,1030;400,1090 1205,1040;340,1265 1150,1130;368,1490 1165,1305;320,1440 1113,1270;418,1400 1208,1270|585,258 1400,262;684,365 1512,370;517,402 1356,392;605,600 1436,590;620,760 1445,730;725,440 1540,455;785,590 1568,610;640,520 1455,580;793,690 1560,750;713,700 1480,750;720,865 1497,912;695,830 1455,880;632,930 1440,900;510,1060 1315,1070;572,1080 1380,1080;412,1080 1240,1085;500,1280 1300,1308;500,1550 1300,1548;440,1470 1247,1500;570,1470 1355,1500|386,627 1225,608;387,768 1225,748;387,925 1228,920'''
WP=[np.array([[tuple(map(float,q.split(','))) for q in t.split()] for t in s.split(';')]) for s in _w.split('|')]
wc=lambda a,i:np.c_[60+(a[:,i,0]-837*i)/.95,a[:,i,1]/.95]

def wpts(i,flip=False):
    h,l,r,c=[wc(q,i) for q in WP]
    if not flip: return np.r_[h,l,r,c]
    f=lambda z:np.c_[W-1-z[:,0],z[:,1]];h,l,r,c=[f(z) for z in(h,l,r,c)];h=h[[0,1,3,2,5,4,6]];return np.r_[h,r,l,c]
