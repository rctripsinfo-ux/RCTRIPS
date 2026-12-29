# 12 s sample v2. RULE: every frame shows ONE drawing per body part (no cross-fade between poses): warps + hard texture swaps at matched shapes.
# usage: render.py w n out.mp4 | render.py snap out.jpg t1 t2 ...
import numpy as np,cv2,json,sys,subprocess,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import morph as M
from morph import P,K,B_,QM,wmap,warp,rot,poly,W,H
from scipy import ndimage as nd
from PIL import Image,ImageDraw,ImageFont
FPS=30;END=11.9
WD=json.load(open('words.json'))['words'];w=lambda t,n=1:[x['start'] for x in WD if x['text'].lower().strip('.,?')==t][n-1]
PL=np.load('cache/plate.npy');T={n:np.load(f'cache/{n}.npy') for n in('a0','a05','a1','b1','bm','b2','h1','hm','h2')}
B={n:cv2.imread(f'art/{n}.png').astype(np.float32) for n in('b0','b1','b2','c0','c1','c2','c3')}
cl=lambda x:float(np.clip(x,0,1));RM=lambda i,a,b,*k,**q:cv2.remap(i,np.asarray(a,np.float32),np.asarray(b,np.float32),*k,**q);ss=lambda x:(lambda t:t*t*(3-2*t))(cl(x));eo=lambda x:1-(1-cl(x))**3;lerp=lambda a,b,q:a+(b-a)*q
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def ov(d,s): a=np.clip(s[...,3:],0,1);return d*(1-a)+s[...,:3]
damp=lambda t,r,f,k:0 if t<r else np.exp(-(t-r)*k)*np.sin((t-r)*f)
def field(cx,cy,rx,ry,sx,sy,dx=0,dy=0):
    q=np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2));return -q*((xx-cx)*sx+dx),-q*((yy-cy)*sy+dy)
def rem(img,F,extra=None):
    mx,my=(xx.copy(),yy.copy()) if extra is None else (extra[...,0].copy(),extra[...,1].copy())
    for a,b in F: mx+=a;my+=b
    return RM(img,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def blink(img,eyes,q,D=30,rx=34):   # the lids really close: skin above and below is pulled over the eye
    if q<=.02:return img
    y0,y1=int(min(e[1] for e in eyes)-D-2),int(max(e[1] for e in eyes)+D+2);my=yy.copy()
    for cx,cy in eyes:
        d=yy-cy;a=np.abs(d);n=np.where(a<2,a*6,12+(a-2)*(D-12)/(D-2));g=np.where(a<D,np.sign(d)*n,d);k=np.clip(1-((xx-cx)/rx)**4,0,1)*q;my=np.where(a<D,my+(g-d)*k,my)
    o=img.copy();o[y0:y1]=RM(img,xx[y0:y1],my[y0:y1],cv2.INTER_CUBIC);return o
bl=lambda t,r:1. if abs(t-r)<.052 else 0.
_f={}
def FT(s):
    if s not in _f: f=ImageFont.truetype('../fonts/cap/Montserrat.ttf',s);f.set_variation_by_axes([800]);_f[s]=f
    return _f[s]
def txt(s,size,col,sq=1):
    f=FT(size*2);b=f.getbbox(s);im=Image.new('RGBA',(b[2]-b[0]+40,b[3]-b[1]+40));ImageDraw.Draw(im).text((20-b[0],20-b[1]),s,font=f,fill=col+(255,));a=np.array(im).astype(np.float32);a=cv2.resize(a,(im.width//2,max(2,int(im.height/2*sq))),interpolation=cv2.INTER_AREA);r=a[...,3:]/255;return np.dstack([a[...,2::-1]*r,r])
def put(d,s,cx,cy,al=1):
    h,ww=s.shape[:2];x,y=int(round(cx-ww/2)),int(round(cy-h/2));x0,y0=max(0,x),max(0,y);x1,y1=min(d.shape[1],x+ww),min(d.shape[0],y+h)
    if x1>x0 and y1>y0: q=s[y0-y:y1-y,x0-x:x1-x]*al;d[y0:y1,x0:x1]=d[y0:y1,x0:x1]*(1-q[...,3:])+q[...,:3]
BGC=tuple(float(v) for v in np.median(PL[20:140,60:880].reshape(-1,3),0));PL[:172]=np.where((PL[:172].min(2)>205)[...,None],np.float32(BGC),PL[:172])
def cam(img,cx,cy,h):
    k=1920/h;o=cv2.warpAffine(img,np.float32([[k,0,540-cx*k],[0,k,960-cy*k]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=BGC);return np.clip(o*1.4-cv2.GaussianBlur(o,(0,0),1.7)*.4,0,255)
# ------------------------------------------------ A: lying H. every day the same crunch, still no abs
POKE=[w("can't")+.05,w('see')+.12];CUT=w('abs',1)+.05                      # the third poke = the cut to standing H (same finger, same belly, same place on the screen)
T1=w("can't")-.50;D1=.46
DAY=[(-1,'DAY 1'),(.60,'DAY 30'),(1.36,'DAY 90')]
def u_(t):
    if t<.58: return .80+.20*eo(t/.14) if t<.18 else 1-ss((t-.18)/.38)
    if t<1.32: q=t-.58;return ss(q/.32) if q<.38 else 1-ss((q-.38)/.36)
    return ss((t-1.32)/.40)
def tri(u,a,b,c): return a*(1-u)*(1-2*u)+b*4*u*(1-u)+c*u*(2*u-1)           # smooth path through the three drawn key poses
def sceneA(t):
    d=PL.copy();i=[k for k,(r,_) in enumerate(DAY) if t>=r][-1];r,s=DAY[i];q=eo((t-r)/.2);out=ss((t-T1)/.28)
    if out<1:
        col=(20,24,34);put(d,txt(s,150,col,max(.05,q)),470,92-60*out,1-out)
    if t<T1:
        u=u_(t);n='a0' if u<.25 else 'a05' if u<.76 else 'a1';u=u*.35 if n=='a0' else u;dst=tri(u,K['a0'],K['a05'],K['a1']);m=wmap(dst,K[n]);F=[]
        if t>1.8: z=1.5*np.sin(t*88)*cl((t-1.8)/.15);F.append(field(470,380,260,330,0,0,z,z*.6))      # shaking with effort
        d=ov(d,rem(T[n],F,m) if F else warp(T[n],m))
    elif t<T1+D1:
        v=ss((t-T1)/D1);n,h,Q,off=('b1','h1',B_['a1'],-41) if v<.34 else ('bm','hm',B_['am'],-6) if v<.72 else ('b2','h2',B_['a2'],15)
        dst=B_['a1']+(B_['am']-B_['a1'])*(v/.5) if v<.5 else B_['am']+(B_['a2']-B_['am'])*((v-.5)/.5)
        n,Q=('b1',B_['a1']) if v<.2 else ('bm',B_['am']) if v<.97 else ('b2',B_['a2'])      # body: the finger's dent only appears when the finger lands
        d=ov(d,warp(T[n],wmap(dst,Q)));an=-41+56*v;pv={'h1':(-40,650),'hm':(-40,585),'h2':(-40,645)}[h];tr=np.interp(v,[0,.5,1],[650,585,645])-pv[1]
        side={'h1':-60*np.sin(np.pi*v),'hm':-60*np.sin(np.pi*v)+60*np.sin(np.pi*.53),'h2':-60*np.sin(np.pi*v)}[h]
        d=ov(d,rot(T[h],pv,an-off,side,tr))
    else:
        F=[];press=0
        for r in POKE+[CUT-.0]:
            p=cl((t-r+.10)/.10)*(1-cl((t-r-.07)/.13));press=max(press,p);j=damp(t,r+.03,30,5.4);F.append(field(470,800,330,170,.05*j,-.035*j,0,-9*j));F.append(field(468,850,240,110,-.03*j,.05*j))
        F.append(field(452,790,85,70,0,0,10*press,13*press))
        br=eo((t-POKE[0])/.12);F+= [field(405,300,60,34,0,0,-2*br,-9*br),field(538,300,60,34,0,0,2*br,-9*br),field(469,436,46,34,.10*br,.28*br)]   # eyebrows up, jaw drops
        F.append(field(700,360,170,130,0,0,4*np.sin(t*5),5*np.sin(t*5)));b=blink(T['b2'],[(433,349),(506,349)],bl(t,w('see')+.32))
        d=ov(d,rem(b,F));o=-22*(1-press);d=ov(d,cv2.warpAffine(T['h2'],np.float32([[1,0,o+4*press],[0,1,o*.75+5*press]]),(W,H),flags=cv2.INTER_CUBIC))
    return d
def camA(t): q=ss((t-T1)/(CUT-T1));return 470,lerp(505,652,q),lerp(1240-60*cl(t/T1),1010,q)
# ------------------------------------------------ B: standing H opens his own belly
bx,by=472,842
WIN=np.load('cache/win.npy') if os.path.exists('cache/win.npy') else None
def prepB():
    d=(np.abs(B['c1']-B['b0']).max(2)>38)|(np.abs(B['c2']-B['b0']).max(2)>38);d[:,:462]=0;d[:596]=0;d[1052:]=0;d[:,745:]=0;d=nd.binary_opening(nd.binary_closing(d,iterations=4),iterations=4);l,k=nd.label(d);d=nd.binary_fill_holes(l==1+np.argmax(nd.sum(d,l,range(1,k+1))))
    d=cv2.GaussianBlur(d.astype(np.float32),(0,0),4)>.5
    R=np.array([np.where(q)[0].max() if q.any() else 470 for q in d],np.float32);R=cv2.GaussianBlur(R[:,None],(0,0),3)[:,0]
    red=(B['b2'][...,2]-B['b2'][...,1]>88)&d;E=np.array([np.where(q)[0].max() if q.sum()>8 else np.nan for q in red],np.float32);ys=np.where(~np.isnan(E)&(np.arange(H)>640)&(np.arange(H)<1035))[0];c=np.polyfit(ys-835.,E[ys],4);E=np.polyval(c,np.arange(H)-835.).astype(np.float32);E=np.clip(E,470,R)
    # belly without the poking arm. b0 is the same drawing without the poke
    po=lambda q,k=0:(lambda m:cv2.dilate(m,np.ones((k,k))) if k else m)(poly(q))
    pm=po([(-60,692),(0,690),(80,683),(118,696),(141,720),(156,741),(178,757),(233,773),(288,772),(343,791),(398,805),(454,818),(467,836),(453,854),(375,844),(347,852),(350,880),(323,915),(288,934),(253,921),(227,910),(188,903),(137,880),(90,886),(0,884),(-60,884)]);c0,b0=B['c0'],B['b0'];flat=np.median(c0[20:90,20:200].reshape(-1,3),0).astype(np.float32);X=np.arange(W,dtype=np.float32)
    big=cv2.dilate(pm,np.ones((13,13)))>.02;base=c0.copy();base[big&(xx<178)]=flat
    k=((yy>724)&(yy<866)&(xx>=178)&(xx<560)).astype(np.float32);k=np.maximum(k,((yy>=700)&(yy<960)&(xx>=272)&(xx<560)).astype(np.float32));k=cv2.GaussianBlur(k,(0,0),4)*(xx>=172);k=np.clip(k,0,1)[...,None];base=base*(1-k)+b0*k
    ya,yb=858,954;edge=lambda im,y:178+int(np.argmax(np.abs(im[y,178:300]-flat).max(1)>70));ra,rb=np.median(b0[ya-3:ya+1],0),np.median(c0[yb:yb+4],0);ea,eb=edge(b0,ya),edge(c0,yb);f=lambda row,sh:np.stack([np.interp(X+sh,X,row[:,c]) for c in range(3)],1);print('edge',ea,eb)
    Y_=np.r_[np.arange(780,ya),np.arange(yb,yb+5)];cf=np.polyfit(Y_-860.,[edge(b0 if y<ya+1 else c0,y) for y in Y_],3)
    for y in range(ya,yb+1):                                                     # the few rows hidden in both drawings: outline and shading move from one to the other
        q=(y-ya)/(yb-ya);e=np.polyval(cf,y-860.);row=f(ra,ea-e)*(1-q)+f(rb,eb-e)*q;k=(np.clip((290-X)/26,0,1)*(X>=178))[:,None];base[y]=base[y]*(1-k)+row*k
        base[y,130:178]=flat
    arm=np.dstack([c0*pm[...,None],pm])
    p1=po([(-60,690),(0,690),(60,712),(100,735),(140,738),(155,770),(156,815),(143,850),(146,868),(182,864),(238,876),(249,895),(243,914),(203,922),(182,918),(174,950),(182,974),(207,992),(252,1008),(272,1013),(287,1033),(278,1048),(242,1064),(200,1072),(168,1066),(126,1044),(94,1002),(62,962),(24,880),(-60,770)]);np.save('cache/arm1.npy',np.dstack([b0*p1[...,None],p1]))
    for y in range(748,955):                                                     # nothing but wall between the arm and the torso outline
        g=np.abs(base[y,186:300]-flat).max(1)>70;e=186+int(np.argmax(g)) if y>=757 else 0
        if e>192: base[y,140:e-5]=flat
    x0,x1=248,296;u=((np.arange(x0,x1)-x0)/(x1-x0))[None,:,None];l_=cv2.GaussianBlur(base,(0,0),2);pt=base[868:950,x0:x1].copy();fl=l_[868:950,x0:x0+1]*(1-u)+l_[868:950,x1:x1+1]*u;g=np.zeros(pt.shape[:2],np.float32);g[8:-8,6:-6]=1;g=cv2.GaussianBlur(g,(0,0),3)[...,None];base[868:950,x0:x1]=pt*(1-g)+fl*g
    aa=((yy>330)&((yy<750)|(xx>296)|(yy>1090))).astype(np.float32);aa=cv2.GaussianBlur(aa,(0,0),4)[...,None];base2=base*(1-aa)+b0*aa
    cr=np.interp(X,[0,60,100,140,155,186],[690,712,735,738,770,775])[None]+16;g=(cv2.dilate(p1,np.ones((9,9)))>.02)&(xx<186)&(yy>cr);base2[g]=flat;g=(xx<140)&(yy>800)&(yy<1075);base2[g]=flat;np.save('cache/base2.npy',base2)
    np.save('cache/base.npy',base);np.save('cache/arm0.npy',arm);np.save('cache/win.npy',np.array([R,E]));np.save('cache/winm.npy',d);return base,arm,R,E,d
if not os.path.exists('cache/base.npy'): prepB()
BASE,ARM,ARM_=np.load('cache/base.npy'),np.load('cache/arm0.npy'),np.load('cache/arm1.npy');BASE2=np.load('cache/base2.npy');XR,_=np.load('cache/win.npy');XE=np.clip(604-116*((np.arange(H,dtype=np.float32)-835)/190)**2,472,None);XE=np.minimum(XE,XR-26);WM=np.load('cache/winm.npy');WMS=cv2.GaussianBlur(WM.astype(np.float32),(0,0),1.2)
rowR=XR[:,None];rowE=XE[:,None];C0x=470.;Y0,Y1=600.,1046.
tUp=w("here's")+.05;tOp=w('already')-.10;tA=w('abs',2);tL=w('layer')-.10;tFa=w('fat');tC=w('covering')-.02;tT=w('them');OPD=.62;ZIP=tT+.12;ZPD=.50
LV=ZIP+ZPD+.06
def tipY(t):   # what the finger is doing: poke -> goes to the top of the belly -> draws the line -> rests -> closes the skin -> leaves
    k=[(CUT,836),(tUp+.35,836),(tOp-.12,618),(tOp,612),(tOp+OPD*.8,1000),(ZIP-.25,1000),(ZIP,1000),(ZIP+ZPD*.8,618),(ZIP+ZPD+.35,836)]
    for (a,ya),(b,yb) in zip(k,k[1:]):
        if t<=b: return ya+(yb-ya)*ss((t-a)/(b-a))
    return 836.
def opened(t):  # opening width 0..1 per row, follows the finger with a small delay
    if t<tOp: return np.zeros(H,np.float32)
    y=np.arange(H,dtype=np.float32)
    if t<ZIP: s=tOp+OPD*.8*np.clip((y-Y0)/(Y1-Y0),0,1);q=np.clip((t-s)/.36,0,1);return 1-(1-q)**3
    s=ZIP+ZPD*.8*np.clip((Y1-y)/(Y1-Y0),0,1);q=np.clip((t-s)/.26,0,1);return 1-q*q*(3-2*q)
HEAD=[(CUT,'c0',[(414,240),(498,222)]),(tOp+.42,'b1',[(408,224),(495,215)]),(tL+.3,'b2',[(406,226),(495,215)]),(ZIP+.25,'c3',[(409,197),(495,194)])]
hd=np.clip((486-yy)/26,0,1)[...,None]
def sceneB(t):
    i=[k for k,(r,_,_) in enumerate(HEAD) if t>=r][-1];r,hn,eyes=HEAD[i];o=opened(t)[:,None];o=np.where(o<.045,0,o).astype(np.float32);d=(BASE if t<LV+.22 else BASE2 if t<LV+.5 else B['b0']).copy()   # at rest it is simply the original drawing
   
    if o.max()>0:
        X=C0x+o*(rowR-C0x);sk=C0x+(xx-X)*(rowR-C0x)/np.maximum(rowR-X,1);inn=(xx>=X)&(xx<rowR)&(o<.97)&(yy>Y0-8)&(yy<Y1+8);skin=RM(BASE,np.where(inn,sk,xx).astype(np.float32),yy,cv2.INTER_CUBIC)   # the skin is pulled to the side, not faded
        mus=B['c1'];p=max(np.exp(-((t-tA-.08)/.11)**2),.75*np.exp(-((t-tA-.50)/.12)**2))
        if p>.02: a,b=field(600,830,190,250,.055*p,-.06*p);mus=RM(mus,np.clip(xx+a,466,None).astype(np.float32),yy+b,cv2.INTER_CUBIC);g=np.clip((mus[...,2:]-mus[...,1:2]-70)/60,0,1);mus=mus*(1+np.float32([.02,.06,.26])*p*g)
        s=ss((t-tL)/(tFa+.05-tL))+ss((t-tC)/.46)                       # 0 = pulled away, 1 = drawn cutaway, 2 = covers everything
        if s>0:
            wv=4.5*np.abs(np.sin(yy/17+.6))+3*np.sin(yy/41);sq=damp(t,tFa+.04,26,5)*9
            Xf=(rowR+30-(rowR+30-rowE)*min(1,s)) if s<=1 else rowE+(C0x-24-rowE)*(s-1);Xf=Xf+wv*(1 if s<1.8 else max(0,(2-s)/.2))-sq
            k_=np.clip((rowR-C0x)/np.maximum(rowR-Xf,30),1,1.55);ft=RM(B['c2'],np.clip(rowR-(rowR-xx)*k_,474,None).astype(np.float32),yy,cv2.INTER_CUBIC)
            sh=np.exp(-np.clip(Xf-xx,0,None)/20)*(xx<Xf)*.55;mus=mus*(1-sh[...,None]);dd=xx-Xf;ed=np.clip(dd/1.6+.5,0,1)[...,None]
            ft=ft*(1-.42*np.exp(-np.clip(dd,0,None)/4.5)[...,None])+np.float32([225,235,255])*.12*np.exp(-((dd-14)/8)**2)[...,None];mus=mus*(1-ed)+ft*ed
        win=WMS[...,None]*np.clip((X-xx)/1.4+.5+30*(o>=.985),0,1)[...,None]*np.clip(o*25,0,1)[...,None];d=np.where(inn[...,None],skin,d);dd=X-xx;lip=((dd>0)&(dd<11)&(o<.985)&(o>.02))[...,None];shd=np.exp(-np.clip(dd,0,None)/16)[...,None]*.5*(o<.985)[...,None]
        mus=mus*(1-shd);mus=np.where(lip,np.float32([172,198,246])*(1-.25*(dd[...,None]/11)),mus);d=d*(1-win)+mus*win;ln=np.exp(-((dd)/1.7)**2)[...,None]*((o<.985)&(o>.02))[...,None]*WMS[...,None];d=d*(1-.6*ln)
    q=B[hn];bq=max(bl(t,r),bl(t,w('what')+.1) if i==0 else 0,bl(t,w('about')+.42) if i==3 else 0);d=d*(1-hd)+(blink(q,eyes,bq) if bq else q)*hd
    d=rem(d,[f for f in FB(t)])
    y=tipY(t);an=np.degrees(np.arcsin(np.clip((y-770)/465,-.9,.9)));tx=470-465*np.cos(np.radians(an))-6-(16*(1-cl((t-tOp+.1)/.1)) if t<tOp and t>tUp+.2 else 0);pr=cl(1-(t-CUT)/.13) if t<CUT+.13 else 0
    lv=ss((t-LV)/.22)
    if lv<1: d=ov(d,rot(ARM,(0,770),an-8.1-34*lv,tx-10+7*pr-330*lv,4*pr+120*lv))
    elif t>=LV+.5: pass
    else: q=1-eo((t-LV-.2)/.30);d=ov(d,rot(ARM_,(40,705),42*q,-70*q,20*q))        # the hand comes back to the side of the belly
    def tag(s,cx,cy,r,r1,size):
        z=eo((t-r)/.18)
        if z>0 and t<r1: put(d,txt(s,size,(255,255,255),max(.05,z)),cx,cy+16*(1-z),z)
    tag('ABS',472,1196,tA-.04,tL-.05,112);tag('BODY FAT',560,1196,tFa-.05,tT,72);return d
def FB(t):
    F=[];br=np.sin((t-4.5)*2.4);F.append(field(472,520,330,190,.009*br,.010*br));F.append(field(472,200,260,250,0,0,0,2.6*br))
    for r,a in((CUT-.02,1.0),(ZIP+ZPD+.05,.7)): j=damp(t,r,28,4.8)*a;F.append(field(bx,by+20,330,230,.045*j,-.04*j,0,-10*j));F.append(field(bx,by+90,260,120,-.03*j,.05*j))
    if t<CUT+.2: p=cl(1-(t-CUT)/.16);F.append(field(462,840,70,60,0,0,9*p,5*p))
    if t<tOp+.42: q=ss((t-w('missing')+.05)/.18)*(1-ss((t-tOp)/.2));F.append(field(536,176,50,30,0,0,0,-9*q));F.append(field(470,330,60,40,.08*q,.2*q))       # brow up, "oh"
    if t>ZIP+.6: q=ss((t-w('think')-.02)/.16)*(1-.55*ss((t-w('about')-.62)/.25));F.append(field(518,152,52,28,0,0,1*q,-10*q));F.append(field(400,166,50,26,0,0,0,4*q));F.append(field(520,300,46,34,0,0,4*q,-5*q))   # one eyebrow up, half smile
    return F
def camB(t):
    KF=[(CUT,474,714,808),(CUT+.12,474,714,808),(CUT+.80,472,692,1370),(tOp-.05,472,692,1350),(tA-.05,472,704,1350),(tA+.55,490,930,960),(tL,505,930,945),(tFa,560,930,905),(tC+.4,556,930,905),(ZIP+.1,520,880,1040),(w('think')+.05,472,640,1230),(END,472,600,1130)]
    for a,b in zip(KF,KF[1:]):
        if t<=b[0]: q=ss((t-a[0])/(b[0]-a[0]));return lerp(a[1],b[1],q),lerp(a[2],b[2],q),a[3]*(b[3]/a[3])**q
    return KF[-1][1:]
def frame(t): return (cam(sceneA(t),*camA(t)) if t<CUT else cam(sceneB(t),*camB(t))).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='snap':
        I=[]
        for t in map(float,sys.argv[3:]): i=cv2.resize(frame(t),(324,576),interpolation=cv2.INTER_AREA);cv2.putText(i,f'{t:.2f}',(6,568),0,.55,(0,0,255),2);I.append(i)
        while len(I)%8: I.append(np.zeros_like(I[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+8]) for k in range(0,len(I),8)]))
    else:
        k,n,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];N=int(END*FPS);a,b=N*k//n,N*(k+1)//n
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();print('done',k)
