# full video: 0-11.78 s = the approved sample (render.py), then every sentence gets its own acted scene. Same rules: one drawing per body part per frame, mesh deformation, no crossfades.
# usage: render2.py snap out.jpg t1 t2 .. | render2.py a b out.mp4 (seconds)
import render as R,sys,json,subprocess,wave
from render import *
import dense as D, walk as WK
from dense import RD,tween,layer,matte,samp
WF=json.load(open('words_full.json'));V=WF['words'];END2=55.53
def v(x,n=1): return [q['start'] for q in V if q['text'].lower().strip('.,?!')==x][n-1]
def vi(x,n=1): return [q['end'] for q in V if q['text'].lower().strip('.,?!')==x][n-1]
A=lambda n:RD(n).astype(np.float32)
_w=wave.open('voice_full.wav');_a=np.frombuffer(_w.readframes(_w.getnframes()),np.int16).astype(np.float32)[::_w.getnchannels()];_sr=_w.getframerate()
def env(t): i=int(t*_sr);q=_a[max(0,i-900):i+900];return cl((np.sqrt((q**2).mean()+1)-250)/3200) if len(q) else 0
_c={}
def memo(k,f):
    if k not in _c: _c[k]=f()
    return _c[k]
def kf(KF,t,geo=False):
    if t<=KF[0][0]: return KF[0][1:]
    for a,b in zip(KF,KF[1:]):
        if t<=b[0]: q=ss((t-a[0])/(b[0]-a[0]));return tuple(lerp(x,y,q) for x,y in zip(a[1:-1],b[1:-1]))+(a[-1]*(b[-1]/a[-1])**q,)
    return KF[-1][1:]
def label(d,s,cx,cy,t,r,r1,size,col=(255,255,255)):
    z=eo((t-r)/.18)
    if z>0 and t<r1: put(d,txt(s,size,col,max(.05,z)),cx,cy+16*(1-z),z)
INK=(20,24,34);BG_=np.float32(BGC)
def rowf(ks,y=None): return np.interp(np.arange(H),[k[0] for k in ks],[k[1] for k in ks]).astype(np.float32)
# ------------------------------------------------ C / F: side view, the real thickness of muscle and fat
def prof(t,grow,lean,glow=0,jig=0):
    im=memo('n0',lambda:A('n0'));al=memo('n0a',lambda:matte(im))
    def pre():
        XS=np.array([np.where(r>.5)[0].max() if (r>.5).any() else 600 for r in al],np.float32);XS=cv2.GaussianBlur(XS[:,None],(0,0),2)[:,0]
        XL=rowf([(600,470),(640,455),(740,441),(900,446),(1070,462),(1110,470)]);XB=rowf([(600,515),(640,520),(700,535),(800,551),(900,561),(980,554),(1050,532),(1080,522),(1120,515)]);return XS,XL,XB
    XS,XL,XB=memo('n0x',pre);y=np.arange(H,dtype=np.float32)
    wy=np.clip(np.sin(np.pi*np.clip((y-606)/(1112-606),0,1)),0,1)**.6;wl=np.clip(np.sin(np.pi*np.clip((y-612)/(1128-612),0,1)),0,1)**.95
    nB=XB+grow*wy;nS=XS+(.45*grow*wy-lean*wl)+jig*wl;rim=np.minimum(30,(XS-XB)*.3);c=lambda a:a[:,None]
    x=xx;m=np.where(x<=c(XL),x,np.where(x<c(nB),c(XL)+(x-c(XL))*c((XB-XL)/np.maximum(nB-XL,1)),np.where(x<c(nS-rim),c(XB)+(x-c(nB))*c((XS-rim-XB)/np.maximum(nS-rim-nB,1)),x+c(XS-nS))))
    act=c((y>600)&(y<1132));m=np.where(act,m,x);F=[]
    br=np.sin(t*2.3);F.append(field(330,480,300,230,.006*br,.007*br));nod=1.6*np.sin(t*2.1);F.append(field(410,150,230,190,0,0,.6*nod,2.0*nod))
    o=rem(im,F,np.dstack([m.astype(np.float32),yy]))
    if glow>.01:
        mk=np.clip((o[...,2:]-o[...,1:2]-86)/40,0,1)*((yy>600)&(yy<1115)&(xx>420)&(xx<660))[...,None];o=o*(1+np.float32([.03,.10,.30])*glow*mk)
    return blink(o,[(498,133)],max(bl(t,v('strong')+.1),bl(t,v('lose')+.35)),16,26)
C0,C1=11.78,15.62
def sceneC(t):
    p=0
    for r in(v('strong')-.05,v('abs',3)-.02,v('get')-.02): p=max(p,ss((t-r)/.16)*(1-.62*ss((t-r-.2)/.25)))
    g=46*max(p,.42*ss((t-v('strong'))/.3));j=damp(t,v('fat',2)-.02,26,5)*16+damp(t,v('covering',2),26,5)*9
    d=prof(t,g*(1-.0),0,p,j);label(d,'STRONG ABS',455,1262,t,v('strong')-.03,v('if')-.04,50);label(d,'FAT ON TOP',470,1262,t,v('fat',2)-.04,C1,50);return d
def camC(t): return kf([(C0,470,800,1580),(v('strong')-.15,470,810,1520),(v('get')+.1,565,950,1130),(v('if')+.1,565,950,1130),(v('fat',2)+.15,562,950,1110),(v('them',2)+.2,560,900,1200),(C1,520,860,1330)],t)
# ------------------------------------------------ N: the magnifying glass finds nothing
LN=(462.,760.)
def prepN():
    n1=A('n1');th=np.linspace(0,2*np.pi,60);ring=np.zeros((H,W),np.float32);cv2.circle(ring,(462,760),153,1,-1,cv2.LINE_AA)
    pm=np.maximum.reduce([poly([(-60,692),(0,690),(60,712),(100,735),(140,738),(154,765),(157,815),(163,858),(188,900),(225,893),(264,902),(330,834),(362,872),(287,944),(299,975),(287,1012),(262,1014),(215,1048),(182,1044),(184,1054),(155,1071),(128,1044),(132,1012),(118,1002),(70,945),(62,905),(24,880),(-60,770)]),cv2.GaussianBlur(ring,(0,0),.8)])
    pm=pm*np.maximum(matte(n1),(xx>185).astype(np.float32));lay=layer(n1,pm)
    mk=cv2.GaussianBlur((yy>np.where(np.abs(xx-462)<175,597,655)).astype(np.float32),(0,0),3);bs=n1*(1-mk[...,None])+R.BASE2*mk[...,None]
    return bs.astype(np.float32),lay
Nk=[(C1,-60,150),(C1+.28,34,-6),(v('might',2)+.02,34,-6),(v('might',2)+.30,-52,66),(v('never')+.02,-52,66),(v('never')+.27,96,96),(v('see',2)+.0,96,96),(v('see',2)+.25,8,30),(17.4,6,34)]
def sceneN(t):
    bs,lay=memo('N',prepN);k=[(a,b+200,c+400,1) for a,b,c in Nk];dx,dy,_=kf(k,t);dx-=200;dy-=400
    F=[];hs=0
    for r in(v('never')+.0,): q=cl((t-r)/.75);hs=9*np.sin(q*np.pi*4)*(1-q) if 0<q<1 else 0
    F.append(field(440,240,170,230,0,0,hs,0));F.append(field(502,297,17,15,0,0,dx*.07,dy*.04));F.append(field(440,250,220,230,0,0,dx*.06,3*np.sin(t*3)));br=np.sin(t*2.4);F.append(field(472,520,330,120,.008*br,.008*br))
    j=damp(t,C1+.28,28,5);F.append(field(470,840,300,200,.03*j,-.03*j));d=rem(bs,F)
    cx,cy=LN[0]+dx,LN[1]+dy;r=np.sqrt((xx-cx)**2+(yy-cy)**2);z=1.55;ln=RM(d,cx+(xx-cx)/z*(1+.12*(r/140)**2),cy+(yy-cy)/z*(1+.12*(r/140)**2),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    ln=ln*1.05+6;an=np.degrees(np.arctan2(yy-cy,xx-cx));gl=np.exp(-((r-118)/7)**2)*np.exp(-((an+145)/26)**2)*.75;ln=ln*(1-gl[...,None])+250*gl[...,None];ed=np.clip((r-105)/36,0,1)[...,None]*.18;ln=ln*(1-ed)
    ww=np.clip(np.maximum((yy-745)/130,(xx-150)/70),0,1);ww=ww*ww*(3-2*ww)                       # the forearm follows the hand, the elbow stays
    s=RM(lay,xx-dx*ww,yy-dy*ww,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);d=ov(d,s);k=np.clip(140.5-r,0,1)[...,None];return d*(1-k)+ln*k
def camN(t): return kf([(C1,470,790,1230),(v('never')+.1,470,770,1130),(17.4,470,680,1330)],t)
# ------------------------------------------------ D: two things
D0,D1_=17.32,v('first')-.06
def prepD():
    d1=A('d1');pa=poly([(-60,430),(0,462),(44,396),(52,335),(56,300),(54,240),(78,212),(110,200),(124,205),(120,95),(140,83),(162,95),(166,205),(196,120),(220,102),(238,118),(208,235),(204,312),(162,356),(160,395),(146,425),(131,440),(146,545),(132,612),(76,676),(20,672),(-60,640)]);pa=pa*matte(d1);bs=d1*1;k=cv2.GaussianBlur(cv2.dilate(pa,np.ones((9,9))),(0,0),.8)[...,None];bs=bs*(1-k)+BG_*k
    for y in range(430,664):                                                                  # the upper arm goes on a little under the forearm
        q=np.where(pa[y,:200]>.4)[0]
        if len(q) and d1[y,q.max()+16,2]>120: x=q.max()+11;c=bs[y,x+2:x+8].mean(0);bs[y,x-46:x+2]=c;bs[y,x-52:x-46]=(18,14,12)
    return bs.astype(np.float32),layer(d1,pa)
def sceneD(t):
    q=cl((t-D0)/.20);o=1-(1-q)**3;an=-20*(1-o)+0*np.sin(min(1,max(0,(t-D0-.30)/.3))*np.pi*2)*(1-cl((t-D0-.3)/.3))
    b=0
    for r in(v('two'),v('things')): x=cl((t-r+.04)/.26);b+=np.sin(np.pi*x)
    F=[];tl=env(t);F.append(field(464,300,70,46,0,0,0,11*tl));F.append(field(464,262,46,20,0,-.16*tl));br=np.sin(t*2.4);F.append(field(472,520,330,190,.008*br,.009*br));F.append(field(455,180,240,220,0,0,3.5*np.sin(t*2.6),2.6*np.sin(t*5.1)+5*b))
    F.append(field(500,128,60,24,0,0,0,-7*b));F.append(field(402,138,60,24,0,0,0,-7*b));j=damp(t,D0+.28,26,6);F.append(field(470,850,300,200,.028*j,-.03*j))
    pu=(1-o)*150-16*np.sin(np.pi*cl((t-D0-.16)/.26));F.append(field(120,200,135,300,0,0,2*np.sin(t*4)-.25*pu,-17*b+pu));d=rem(memo('d1',lambda:A('d1')),F)   # the hand shoots up and overshoots a little
    d=blink(d,[(407,171),(494,164)],max(bl(t,v('need')+.1),bl(t,v('things')+.3)),20,32);
    label(d,'2 THINGS',472,1196,t,v('two')-.05,D1_,84);return d
def camD(t): return kf([(D0,455,810,1660),(D0+.4,450,800,1610),(v('two')-.1,445,795,1590),(v('two')+.2,440,775,1530),(D1_,440,770,1510)],t)
# ------------------------------------------------ S: the six-pack, both sides open, muscles get bigger
S1=v('lie')-.10;Cx=471.
def flipc(i): return RM(i,2*Cx-xx,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def halfopen(base,mus,o,WMS_=None):
    WMS_=R.WMS if WMS_ is None else WMS_;rowR=R.rowR;X=C0x+o*(rowR-C0x);sk=C0x+(xx-X)*(rowR-C0x)/np.maximum(rowR-X,1);inn=(xx>=X)&(xx<rowR)&(o<.97)&(yy>Y0-8)&(yy<Y1+8);skin=RM(base,np.where(inn,sk,xx).astype(np.float32),yy,cv2.INTER_CUBIC)
    win=WMS_[...,None]*np.clip((X-xx)/1.4+.5+30*(o>=.985),0,1)[...,None]*np.clip(o*25,0,1)[...,None];d=np.where(inn[...,None],skin,base);dd=X-xx;lip=((dd>0)&(dd<11)&(o<.985)&(o>.02))[...,None];shd=np.exp(-np.clip(dd,0,None)/16)[...,None]*.5*(o<.985)[...,None]
    mus=mus*(1-shd);mus=np.where(lip,np.float32([172,198,246])*(1-.25*(dd[...,None]/11)),mus);d=d*(1-win)+mus*win;ln=np.exp(-((dd)/1.7)**2)[...,None]*((o<.985)&(o>.02))[...,None]*WMS_[...,None];return (d*(1-.6*ln)).astype(np.float32)
C0x,Y0,Y1=R.C0x,R.Y0,R.Y1
def oprow(t,a,dur=.40,dl=.30):
    y=np.arange(H,dtype=np.float32);s=a+dl*np.clip(np.abs(y-820)/220,0,1);q=np.clip((t-s)/dur,0,1);o=1-(1-q)**3;return np.where(o<.045,0,o).astype(np.float32)[:,None]
WMX=np.maximum(R.WMS,np.roll(R.WMS,-9,1))
def sceneS(t):
    a=v('first')+.12;b0=B['b0'];o=oprow(t,a);ex=1.*ss((t-v('bigger')+.02)/.30)+.7*ss((t-v('stronger')+.02)/.30);p=0
    for r in(v('bigger'),v('stronger')): p=max(p,np.exp(-((t-r-.16)/.15)**2))
    mus=memo('musc',lambda:RM(B['c1'],np.clip(xx,476,None),yy,cv2.INTER_LINEAR));F=[]
    for cy in(690,820,945): F.append(field(560,cy,112,64,.085*ex,.10*ex))
    if ex>0: m2=(xx.copy(),yy.copy());[(m2[0].__iadd__(f[0]),m2[1].__iadd__(f[1])) for f in F];mus=RM(mus,np.clip(m2[0],474,None),m2[1],cv2.INTER_CUBIC)
    g=np.clip((mus[...,2:]-mus[...,1:2]-70)/60,0,1);mus=mus*(1+np.float32([.0,.03,.10])*ex*g+np.float32([.04,.10,.26])*p*g)
    c=(mus-cv2.GaussianBlur(mus,(0,0),5))*.35*ex*g;mus=mus+c                                          # fibres stand out more
    r=halfopen(b0,mus,o,WMX);l=flipc(halfopen(memo('b0f',lambda:flipc(b0)),mus,o,memo('wmf',lambda:WMX*(1-np.clip(cv2.dilate(flipc(np.dstack([np.load('cache/arm1.npy')[...,3]]*3))[...,0],np.ones((5,5))),0,1)))));k=np.clip((xx-Cx)/1.5+.5,0,1)[...,None];d=l*(1-k)+r*k
    la=np.exp(-((xx-Cx)/4.2)**2)*WMX*np.clip((o[:,0][:,None]-.5)*3,0,1)*(yy>606)*(yy<1040)*.85;la=la[...,None];d=d*(1-la)+np.float32([176,196,232])*la                 # the pale tendon in the middle
    q=B['b1'];d=d*(1-R.hd)+blink(q,[(408,224),(495,215)],bl(t,v('stronger')+.38))*R.hd
    br=np.sin(t*2.4);F=[field(472,520,330,190,.009*br+.012*ex,.010*br)];F.append(field(472,820,300,260,.012*ex+.02*p,0));d=rem(d,F)
    label(d,'BUILD ABS',472,1196,t,v('make')-.04,S1,82);return d
def camS(t): return kf([(D1_,472,880,900),(v('make'),472,900,1010),(v('bigger')-.05,472,905,970),(v('stronger')+.1,472,935,890),(v('stronger')+.35,472,935,890),(S1,472,790,1560)],t)
# ------------------------------------------------ E: the crunch, seen from above
def prepE():
    IM=[A(n) for n in('e0','e05','e1')];AL=[matte(i,True) for i in IM]
    st=np.clip(cv2.GaussianBlur(((yy+.0*xx)>905).astype(np.float32),(0,0),6),0,1)                         # legs, mat edge below the belt: always the first drawing
    have=np.zeros((H,W),bool);pl=np.zeros((H,W,3),np.float32);from_=[0,2,1]
    for i in from_: q=(cv2.dilate(AL[i],np.ones((13,13)))<.02)&~have;pl[q]=IM[i][q];have|=q
    mt=have&(pl[...,0]-pl[...,2]>12)&(pl.max(2)<200);wt=mt.astype(np.float32);base=cv2.GaussianBlur(pl*wt[...,None],(0,0),40)/np.maximum(cv2.GaussianBlur(wt,(0,0),40),1e-4)[...,None]
    g=cv2.erode(mt.astype(np.uint8),np.ones((61,61)));ys,xs=np.where(g>0);k=len(ys)//2;y,x=ys[k],xs[k];ti=pl[y-28:y+28,x-28:x+28]-cv2.GaussianBlur(pl[y-28:y+28,x-28:x+28],(0,0),6);ti=np.vstack([np.hstack([ti,ti[:,::-1]]),np.hstack([ti,ti[:,::-1]])[::-1]]);tx=np.tile(ti,(H//112+1,W//112+1,1))[:H,:W]
    pl[~have]=(base*.93+tx*.8)[~have]
    L=[layer(i,np.maximum(a*(1-st),0)) for i,a in zip(IM,AL)];leg=layer(IM[0],np.clip(AL[0]*st,0,1));pl=pl.astype(np.float32)
    M=[D.dense(IM[0],IM[1],D.Epts[0],D.Epts[1],8,11,still=(0,250,330,500)),D.dense(IM[1],IM[2],D.Epts[1],D.Epts[2],12,7)]
    return IM,L,leg,pl,M
def uE(t):
    k=[(23.0,0),(v('lift')+.05,0),(v('shoulders')+.35,.5),(v('bring')+.05,.5),(v('hips')-.02,1),(v('slowly')-.05,1),(v('down')+.22,0),(v('ten')-.10,0),(v('reps')+.12,1),(v('reps')+.24,1),(v('three')-.18,0),(v('three')-.08,0),(v('sets')+.12,1),(v("don't")-.12,1),(E1+.05,.02)]
    for (a,x),(b,y) in zip(k,k[1:]):
        if t<=b: return x+(y-x)*ss((t-a)/(b-a))
    return 0
E1=v('second')-.07
PR={}
def prop(n,h):
    bx=dict(snail=(30,75,450,365),sprout=(570,45,840,380),bush=(80,430,395,815),flower=(565,412,840,820),tree=(40,845,440,1245),lamp=(650,832,762,1250),bench=(478,1318,936,1622))[n]
    def f(): i=A('props');a=matte1(i);x0,y0,x1,y1=bx;return layer(i,a)[y0:y1,x0:x1]
    s=memo('p'+n,f);k=h/s.shape[0];kk=(n,int(h));
    if kk not in PR: PR[kk]=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    return PR[kk]
def matte1(i):
    m=cv2.medianBlur(i.astype(np.uint8),3).astype(np.float32);w_=(m.min(2)>205)&(m[...,0]>=m[...,2]+2);l,k=nd.label(w_);z=nd.sum(w_,l,range(1,k+1));bg=np.isin(l,[j+1 for j in range(k) if z[j]>60]);f=nd.binary_erosion(~bg,iterations=1);return cv2.GaussianBlur(f.astype(np.float32),(0,0),.8)
def putb(d,s,cx,yb,sq=1,al=1):
    """sprite standing on yb; sq = squash"""
    if abs(sq-1)>.01: s=cv2.resize(s,(max(2,int(s.shape[1]*(2-sq)**.5)),max(2,int(s.shape[0]*sq))))
    put(d,s,cx,yb-s.shape[0]/2,al)
def shadow(d,cx,cy,rx,ry,a=.22):
    q=np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2)**1.4)*a;d*=(1-q[...,None]*np.float32([.75,.85,.95]))
def sceneE(t):
    IM,L,leg,pl,M=memo('E',prepE);u=uE(t);d=pl.copy();k=0 if u<.5 else 1;q=(u-.5*k)*2;s=tween(L[k],L[k+1],M[k],q,.5,.5001)
    F=[];br=np.sin(t*2.6);F.append(field(360,740,190,130,.010*br,.012*br))
    for r,a in((23.24,1.2),(v('down')+.2,.6),(v('three')-.2,.5)): j=damp(t,r,30,5)*a;F.append(field(350,740,200,140,.05*j,-.05*j))
    if .6<u and (v('hips')<t<v('slowly')): F.append(field(300,480,300,200,0,0,1.1*np.sin(t*80),.8*np.sin(t*80)))
    s=rem(s,F)
    if u>.02: mk=np.clip((s[...,2:3]-s[...,1:2]-92)/40,0,1)*((yy>580)&(yy<880)&(xx>330))[...,None];s[...,:3]*=1+np.float32([.03,.10,.24])*u*mk
    full=s+leg;full[...,3]=np.clip(full[...,3],0,1)
    q=cl((t-S1)/.17)
    if q<1:                                                                                  # he drops onto the mat
        z=1.38-.38*q*q;M_=np.float32([[z,0,(1-z)*420],[0,z,(1-z)*800-150*(1-q*q)]]);full=cv2.warpAffine(full,M_,(W,H),flags=cv2.INTER_CUBIC);sh=cv2.GaussianBlur(np.clip(leg[...,3]+L[0][...,3],0,1),(0,0),26)*(.25+.3*q);d=d*(1-sh[...,None]*np.float32([.7,.8,.9]))
    d=ov(d,full)
    label(d,'10 REPS',712,372,t,v('ten')-.04,E1,80,INK);label(d,'3 SETS',712,474,t,v('three')-.04,E1,80,INK)
    if t>v('and',3)-.1:                                                                       # nobody is in a hurry here
        q=(t-v('and',3)+.1);wv=np.sin(q*7);x=20+118*q;s_=prop('snail',196);w_=int(s_.shape[1]*(1+.05*wv));s2=cv2.resize(s_,(w_,int(196*(1-.03*wv))));shadow(d,x,1290,110,16,.25);putb(d,s2,x,1296)
    return d
def camE(t): return kf([(S1,470,840,1640),(23.6,470,840,1600),(v('lift'),430,800,1400),(v('shoulders')+.3,380,730,1150),(v('bring')+.1,390,740,1120),(v('hips')+.1,420,690,950),(v('slowly'),420,700,950),(v('down')+.1,440,790,1350),(v('ten')-.1,500,760,1480),(v("don't")-.1,490,770,1500),(v("don't")+.35,468,800,1560),(E1,468,800,1550)],t)
# ------------------------------------------------ F: the fat layer gets thinner
F1=v('and',4)-.10
def sceneF(t):
    q=ss((t-v('lose')-.05)/(vi('fat',3)-v('lose')+.25));d=prof(t,20,112*q,.5*np.exp(-((t-vi('fat',3)-.2)/.2)**2)+.25*q,damp(t,E1+.02,26,5)*10)
    label(d,'LOSE FAT',470,1262,t,v('lose')-.04,F1,56);return d
def camF(t): return kf([(E1,590,930,980),(v('lose'),566,940,1090),(vi('fat',3),540,900,1200),(F1,480,800,1520)],t)
# ------------------------------------------------ G: burger, pea, plate
G1=v('or')-.06;G2=v('just',2)-.10
def headg(cx,cy,dx,dy,rx=190,ry=230): return field(cx,cy,rx,ry,0,0,dx,dy)
def sceneG(t):
    F=[]
    if t<G1:
        im=memo('g0',lambda:A('g0'));no=0
        for r,n in((v('no',2),2),(v("don't",2),2)): q=cl((t-r+.03)/.62);no+=np.sin(q*np.pi*2*n)*(1-q*.6)*(0<q<1)
        F.append(headg(455,190,15*no,0));sq=0
        for r in(v('give'),v('favourite'),v('food')): sq=max(sq,np.exp(-((t-r-.13)/.13)**2))
        F.append(field(440,560,230,170,-.055*sq,.02*sq));F.append(field(440,600,420,190,-.012*sq,0,0,-8*sq));F.append(field(440,170,150,40,0,0,0,-6*sq));br=np.sin(t*3);F.append(field(470,960,330,230,.010*br,.010*br));F.append(field(420,440,150,60,0,0,1.6*np.sin(t*31)*sq,0))
        return blink(rem(im,F),[(414,225),(519,214)],0,30,38)
    def pg():
        im=A('g1');m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(471,1354),(44,32),0,0,360,255,-1);g_=np.clip(cv2.GaussianBlur((m>0).astype(np.float32),(0,0),4),0,1)[...,None];w_=(m==0).astype(np.float32);cl_=im*(1-g_)+g_*cv2.GaussianBlur(im*w_[...,None],(0,0),26)/np.maximum(cv2.GaussianBlur(w_,(0,0),26),1e-3)[...,None];a=np.zeros((H,W),np.float32);cv2.circle(a,(470,1348),17,1,-1,cv2.LINE_AA);return cl_,layer(im,a)[1320:1376,440:500]
    im,pea=memo('g1',pg);tl=np.sin(t*52);so=np.sin(t*8.5);F.append(field(470,358,70,34,0,0,1.6*tl,1.4*tl));F.append(headg(470,220,0,4*so));F.append(field(470,470,360,130,0,.012*so,0,3*so));r=v('starve');ru=np.exp(-((t-r-.22)/.26)**2)*np.sin(t*60);F.append(field(470,950,230,190,.022*ru,.02*ru,2.5*ru,0));q=ss((t-G1)/.2);F.append(field(410,205,60,28,0,0,0,-5*q*(1+.3*so)));F.append(field(530,205,60,28,0,0,0,-5*q*(1+.3*so)))
    d=rem(im,F);d=blink(d,[(416,258),(516,258)],bl(t,v('starve')+.30),20,34)
    for i,(x,dl) in enumerate(((397,0),(541,.30),(397,.55),(541,.82))):                          # tears
        q=t-G1-.05-dl
        if 0<q<.62: y=300+250*q+900*q*q*.9;put(d,tear(),x+(-1 if x<470 else 1)*26*q,min(y,1300),cl(q/.06)*cl((.62-q)/.06))
    q=t-G1-.02;hh=0                                                                          # the pea drops and bounces twice
    for a,b_,h_ in((0,.20,1300),(.20,.44,70),(.44,.60,24)):
        if a<=q<b_: x=(q-a)/(b_-a);hh=(1-x*x)*h_ if a==0 else 4*x*(1-x)*h_
    put(d,pea,470,1348-hh);return d
def tear():
    def f():
        n=44;Y,X=np.mgrid[0:n*2,0:n].astype(np.float32);x=(X-n/2)/n*2;y=(Y-n*1.25)/n*1.35;r=np.where(y>0,np.sqrt(x*x+y*y)/.62,np.abs(x)/(.62*np.clip(1+y/1.25,0.001,1)**1.1)+(y<-1.2)*9);a=np.clip((1.0-r)*9,0,1);ins=np.clip((.78-r)*9,0,1);c=np.float32([60,50,40])*(1-ins[...,None])+np.float32([250,232,205])*ins[...,None];hl=np.exp(-(((x+.22)/.12)**2+((y-.15)/.2)**2))[...,None];c=c*(1-hl)+255*hl;i=np.dstack([c*a[...,None],a]);return cv2.resize(i,(22,44),interpolation=cv2.INTER_AREA)
    return memo('tear',f)
def camG(t):
    if t<G1: return kf([(F1,470,850,1640),(v('give')-.1,470,800,1500),(v('favourite')+.1,460,480,980),(G1,460,480,960)],t)
    return kf([(G1,470,1130,1010),(G1+.35,470,1100,1030),(v('starve')+.25,470,830,1640),(G2,470,830,1600)],t)
# ------------------------------------------------ P: a little less, enough protein
P1=v('and',5)-.05
def food(n,w):
    def f():
        i=cv2.imread(f'../short35/art/{n}.png',-1).astype(np.float32);a=i[...,3]/255;s=np.dstack([i[...,:3]*a[...,None],a]);k=w/s.shape[1];return cv2.resize(s,None,fx=k,fy=k*(.56 if n=='food' else 1),interpolation=cv2.INTER_AREA)
    return memo(('fd',n,w),f)
def sceneP(t):
    im=memo('g2',lambda:A('g2'));F=[];le=v('little');pr=v('enough');h=[pr-.02,v('protein')-.06,v('protein')+.14,v('protein')+.34]
    q=ss((t-le+.02)/.14);cu=np.sin(np.pi*cl((t-le+.02)/.36));F.append(headg(460,220,6*cu+2*np.sin(t*3),4*np.sin(t*5)));F.append(field(462,330,80,40,0,0,0,7*np.sin(t*9)*(t>le)));up=max([np.exp(-((t-x-.05)/.08)**2) for x in h]);F.append(field(455,165,150,40,0,0,0,-9*up));br=np.sin(t*3);F.append(field(470,960,330,230,.010*br,.010*br));F.append(field(300,640,110,190,0,0,0,-12*up))
    d=rem(im,F);d=blink(d,[(421,236),(515,230)],bl(t,v('less')+.22),18,34)
    if t<h[0]:                                                                               # same plate, a bit less on it
        z=lerp(1.0,.76,ss((t-le)/.13)*.55+ss((t-v('less')+.02)/.13)*.45);a=cl((t-G2)/.16);dr=0 if a>=1 else -420*(1-a)**1.2;sq=1-.12*damp(t,G2+.16,32,8);f=food('food',520);f2=cv2.resize(f,None,fx=z*(2-sq),fy=z*sq,interpolation=cv2.INTER_AREA);shadow(d,466,1428,250*z,62*z,.30*a);put(d,f2,464,1390+22*(1-z)+dr)
    else:
        for (n,w_,x,yb),r in zip((('chick',235,352,1425),('egg',190,575,1400),('dal',215,400,1530),('paneer',215,600,1522)),h):
            a=(t-r)/.15
            if a>0: a=cl(a);dy=-380*(1-a)**1.3 if a<1 else 0;sq=1-.16*damp(t,r+.15,34,8);shadow(d,x,yb-8,w_*.48,22,.28*a);putb(d,food(n,w_),x,yb+dy,sq)
    label(d,'A LITTLE',158,156,t,le-.05,pr-.05,50,INK);label(d,'LESS',158,216,t,v('less')-.05,pr-.05,50,INK);label(d,'ENOUGH',786,156,t,pr-.03,P1,50,INK);label(d,'PROTEIN',786,216,t,v('protein')-.05,P1,50,INK);return d
def camP(t): return kf([(G2,470,850,1600),(v('less')+.1,470,840,1640),(P1,470,842,1660)],t)
# ------------------------------------------------ W: move more, from morning to evening
W1=v('give',2)-.10;STEP=.50
def rig(ph):
    tor,m=memo('rig',WK.build);k=round(ph*8)/8%4;return memo(('rg',k),lambda:WK.pose(tor,m,k))
OB=[('tree',-1,0.0),('lamp',1,.35),('bench',-1,.75),('tree',1,1.05),('lamp',-1,1.5),('tree',-1,2.05),('bench',1,1.9),('tree',1,2.6),('lamp',1,2.9)]
SKY=[(0,(243,232,226)),(.30,(246,236,224)),(.62,(196,214,250)),(1,(150,112,92))]
def ground():   # lowest boot point over the cycle, smoothed: the feet stay on the ground
    y=np.array([np.where((rig(k/8)[0][...,3]>.5).any(1))[0].max() for k in range(16)],np.float32);p=np.arange(16);w_=[[np.exp(-(((i-j+8)%16-8)/1.5)**2) for j in p] for i in p];z=np.array([(np.array(a)*y).sum()/sum(a) for a in w_]);z=np.r_[z,z[:1]];return lambda ph:float(np.interp((ph%2)*8,np.arange(17),z))
def sceneW(t):
    q=cl((t-P1)/(W1-P1));tc=np.array([np.interp(q,[a for a,_ in SKY],[c[i] for _,c in SKY]) for i in range(3)],np.float32);hor=770;g=np.clip((yy-hor)/(H-hor),0,1)[...,None]
    d=np.ones((H,W,3),np.float32)*tc;d=d*(1-(yy>hor)[...,None]*(.10-.05*g))
    e=np.exp(-((yy-hor)/1.6)**2)[...,None]*.35;d=d*(1-e)
    side=np.abs(xx-470)/np.maximum(yy-hor,1);pa=((side<.62)&(yy>hor))[...,None];d=np.where(pa,d*1.045+4,d);ed=np.exp(-((side-.62)*np.maximum(yy-hor,1)/3.2)**2)[...,None]*(yy>hor)[...,None]*.45;d=d*(1-ed)
    z0=(t-P1)*1.25
    for n,s_,o in sorted(OB,key=lambda b:b[2]):
        z=z0-o+1.0+.0
        if z<.72 or z>9: continue
    items=[(z0-o+.72,n,s_) for n,s_,o in OB];items=[i for i in items if .72<=i[0]<9]
    for z,n,s_ in sorted(items,reverse=True):
        h0=dict(tree=1050,lamp=1080,bench=430)[n];h=max(8,int(h0/z/3)*3);yb=hor+(1560-hor)/z;x=470+s_*(dict(tree=690,lamp=560,bench=600)[n])/z;sp=prop(n,h);nt=1-.45*ss((q-.6)/.4)
        s2=sp.copy();s2[...,:3]*=nt*np.float32([1.06,1,.97]) if q>.6 else 1
        shadow(d,x,yb,sp.shape[1]*.42,max(5,26/z),.22);putb(d,s2,x,yb+3)
        if n=='lamp' and q>.55: k=ss((q-.55)/.2);gy=yb-h*.86;gl=np.exp(-(((xx-x)**2+(yy-gy)**2)/(150/z+22)**2))[...,None]*.75*k;d=d*(1-gl)+np.float32([150,225,255])*gl
    ph=(t-P1)/STEP*2+.25;r,_=rig(ph);bob=1650-memo('gnd',ground)(ph);kz=.775;yf=1530;M_=np.float32([[kz,0,470-466*kz],[0,kz,yf-1650*kz+bob*kz]]);s=cv2.warpAffine(r,M_,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_CUBIC);s=s.copy()
    li=np.array([np.interp(q,[0,.4,.65,1],c) for c in((1.0,1.0,.86,.80),(1.0,1.0,.94,.76),(1.03,1.0,1.04,.80))],np.float32);s[...,:3]*=li
    shadow(d,470,yf-5,215,24,.46);d=ov(d,s);label(d,'MOVE MORE',470,196,t,v('move')-.05,W1,92,INK if q<.77 else (255,255,255));return d
def camW(t): return kf([(P1,470,836,1672),(W1,470,836,1610)],t)
# ------------------------------------------------ T: give it time
T1_=v('because')-.12
def sceneT(t):
    im=memo('p0',lambda:A('p0'));al=memo('p0a',lambda:matte(im)*(1-cv2.GaussianBlur(((yy>1010)&(lambda g:(g[...,0]>g[...,2]+9)&(g.max(2)>92))(cv2.GaussianBlur(im,(0,0),1.5))).astype(np.float32),(0,0),.8)));F=[];br=np.sin(t*2.6);F.append(field(560,700,260,200,.010*br,.012*br));F.append(field(500,390,150,150,0,0,0,3.4*br));cy=(t-W1)*.93;lt=.5+.5*np.cos(2*np.pi*cy)       # days go by
    st=[(W1,'sprout',330),(v('time')-.04,'bush',520),(v('time')+.62,'flower',600)];g3=ss((t-st[2][0])/.25);F.append(field(505,470,80,40,.0,.0,0,-3*g3));F.append(field(480,375,110,26,0,0,0,-9*g3));F.append(headg(500,400,-7*g3,5*g3,170,170))
    s=rem(layer(im,al),F);s=blink(s,[(463,423),(520,403)],max(bl(t,W1+.42),bl(t,v('time')+.45),bl(t,st[2][0]+.55)),16,26)
    day=np.float32([243,232,226]);nig=np.float32([172,140,122]);d=np.ones((H,W,3),np.float32)*(nig+(day-nig)*lt);fl=(yy>1010)[...,None];d=np.where(fl,d*.955,d);e=np.exp(-((yy-1010)/1.7)**2)[...,None]*.3;d=d*(1-e)
    a=2*np.pi*cy;sx,sy=470-560*np.sin(a+0),560-420*np.cos(a);                                     # sun, then moon, on one arc
    for k,(c,R_) in enumerate((((120,214,255),64),((236,236,240),52))):
        an=2*np.pi*cy+np.pi*k;x,y=470+520*np.sin(an),900-690*np.cos(an);r=np.sqrt((xx-x)**2+(yy-y)**2);m=(np.clip(R_-r,0,1)*(yy<1008))[...,None];o=(np.clip(R_+5-r,0,1)*(yy<1008))[...,None]
        d=d*(1-o)+np.float32(INK[::-1])*o;d=d*(1-m)+np.float32(c)*m
        if k==1: r2=np.sqrt((xx-x-24)**2+(yy-y+10)**2);m2=m*np.clip(48-r2,0,1)[...,None];d=d*(1-m2)+(nig+(day-nig)*lt)*m2
    li=np.float32([.90,.80,.76])+(1-np.float32([.90,.80,.76]))*lt;s[...,:3]*=li;shadow(d,560,1150,400,38,.36);d=ov(d,s);j=[i for i,x in enumerate(st) if t>=x[0]][-1];r,n,h=st[j];pw=dict(sprout=330,bush=520,flower=600)[n]
    a=(t-r)/.30;gr=1 if j==0 and t<r else 1-.42*(1-cl(a))**3*(j>0)+.07*damp(t,r+.12,22,6);sp=prop(n,pw).copy();sp[...,:3]*=li;ph_=dict(sprout=.60,bush=.42,flower=.36)[n];cut=int(sp.shape[0]*(1-ph_));top,pot=sp[:cut],sp[cut:];sway=np.sin(t*3)*5
    tp=cv2.resize(top,(top.shape[1],max(4,int(top.shape[0]*gr))),interpolation=cv2.INTER_AREA);sx_=np.linspace(1,0,tp.shape[0])[:,None]**1.5*sway;Yt,Xt=np.mgrid[0:tp.shape[0],0:tp.shape[1]].astype(np.float32);tp=RM(tp,Xt-sx_,Yt,cv2.INTER_LINEAR)
    x,yb=205,1500;shadow(d,x+10,yb-6,150,24,.34);full=np.vstack([tp,pot]);putb(d,full,x,yb);return d
def camT(t): return kf([(W1,470,850,1672),(T1_,470,858,1610)],t)
# ------------------------------------------------ K: training hard, belly still covered
K1=v("it's")-.10
def uK(t):
    a=v('how',2)-.05;b=v('hard')-.05
    if t<a: q=(t-T1_)/.62;return .5-.5*np.cos(2*np.pi*q)
    n=(a-T1_)/.62;u0=.5-.5*np.cos(2*np.pi*n)
    if t<b: return lerp(u0,1,ss((t-a)/(b-a)))
    r=v('them',4)-.08;return 1 if t<r else 1-ss((t-r)/.24)
def sceneK(t):
    u=uK(t);n='a0' if u<.25 else 'a05' if u<.76 else 'a1';uu=u*.35 if n=='a0' else u;m=wmap(R.tri(uu,K['a0'],K['a05'],K['a1']),K[n]);F=[];st=cl((t-v('hard'))/.3)*(t<v('them',4)-.08)
    if st: z=(1.3+1.6*cl((t-v('hard'))/.8))*np.sin(t*88);F.append(field(470,380,260,330,0,0,z,z*.6))
    r=v('them',4)+.14;j=damp(t,r,24,4.2);F.append(field(470,820,330,180,.075*j,-.06*j,0,-14*j));d=ov(PL.copy(),rem(T[n],F,m))
    for i in range(12):                                                                       # sweat flies off
        t0=T1_+.31+.31*i;q=t-t0
        if 0<q<.42 and t0<v('them',4): s=-1 if i%2 else 1;x=470+s*(110+300*q);y=250-260*q+1100*q*q-30*(i%3);tt=memo('tear2',lambda:cv2.resize(tear(),None,fx=1.5,fy=1.5));put(d,tt,x,y,cl((.42-q)/.08))
    return d
def camK(t): return kf([(T1_,470,560,900),(v('visible'),470,560,940),(v('how',2),470,500,860),(v('them',4)-.12,470,450,700),(v('them',4)+.16,470,760,1050),(K1,470,790,960)],t)
# ------------------------------------------------ L: less fat on top, then the skin closes over visible abs
fA,fB=v('reducing')+.02,vi('fat',4)+.10;Zp,Zd=v('them',5)+.02,.50;Lv=Zp+Zd+.04
def prepL():
    k1,b0=A('k1'),B['b0'];pb=[(470,90),(330,370),(600,370),(205,560),(735,560),(255,690),(690,690),(205,790),(733,790),(196,880),(740,880),(214,980),(726,980),(470,640),(470,886),(205,1060),(735,1060),(470,1085),(170,1150),(770,1150),(150,1330),(800,1330),(470,1310),(60,560),(890,560),(100,900),(850,900),(20,760),(925,760),(470,1500),(200,1500),(750,1500)]
    pk=[(470,90),(330,370),(600,370),(205,560),(735,560),(240,690),(705,690),(252,790),(688,790),(256,880),(690,880),(240,980),(700,980),(470,640),(470,881),(212,1060),(728,1060),(470,1090),(178,1150),(766,1150),(150,1330),(800,1330),(470,1310),(60,560),(890,560),(100,900),(850,900),(20,760),(925,760),(470,1500),(200,1500),(750,1500)]
    M=D.dense(b0,k1,np.float32(pb),np.float32(pk),refine=False);X_=np.dstack([D.hx*2+.5,D.hy*2+.5]);wy_=np.clip((1135-X_[...,1:])/70,0,1);wx_=np.clip((316-np.abs(X_[...,:1]-470))/38,0,1);M=(X_+(M-X_)*wy_*wx_).astype(np.float32);a,b=D.between(M,1.0);up=lambda m:cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR);k1b=samp(k1,up(M))            # k1 drawn in the shape of b0
    a1=np.load('cache/arm1.npy');hm=np.clip(cv2.GaussianBlur(cv2.dilate(a1[...,3],np.ones((17,17))),(0,0),3)*1.5,0,1)*((yy>745)|(xx<150))*(yy>694);sl=samp(R.BASE2,a);k1n=k1*(1-hm[...,None])+sl*hm[...,None]  # without the left hand
    ar=np.maximum(np.clip(flipc(np.dstack([a1[...,3]]*3))[...,0],0,1),poly([(722,640),(716,690),(728,735),(755,762),(762,850),(960,850),(960,636)]))*matte(k1);hf=cv2.GaussianBlur(((xx>722)&(yy>742)&(yy<1048)|(xx>694)&(yy>845)&(yy<1048)).astype(np.float32),(0,0),2)[...,None];BR=(R.BASE*(1-hf)+flipc(R.BASE2)*hf).astype(np.float32);a1x=a[...,0];RK=np.array([np.argmin(np.abs(a1x[y_,470:900]-R.rowR[y_,0]))+470 for y_ in range(H)],np.float32);RK=cv2.GaussianBlur(RK[:,None],(0,0),2);WK_=samp(R.WMS,a);return M,a,k1b,k1.astype(np.float32),k1n.astype(np.float32),hm,layer(k1,ar),BR,RK,WK_
def sceneL(t):
    M,a1,k1b,k1,k1n,hm,arR,BR,RK,WK_=memo('L',prepL);u=ss((t-fA)/(fB-fA+.15));hn='c3' if t>v('fat',4) else 'b2';eyes=[(409,197),(495,194)] if hn=='c3' else [(406,226),(495,215)]
    if t<Zp+Zd+.1:
        y=np.arange(H,dtype=np.float32);rowR=R.rowR;wv=4.5*np.abs(np.sin(yy/17+.6))+3*np.sin(yy/41);e=ss((t-fA)/(fB-fA));Xf=C0x-24+(rowR-14-C0x+24)*e+wv*np.clip(e*8,0,1)
        g=.6*np.exp(-((t-fB-.05)/.2)**2);mus=B['c1']*(1+np.float32([.03,.08,.22])*g*np.clip((B['c1'][...,2:]-B['c1'][...,1:2]-70)/60,0,1));sh=np.exp(-np.clip(Xf-xx,0,None)/20)*(xx<Xf)*.55;mus=mus*(1-sh[...,None]);dd=xx-Xf;ed=np.clip(dd/1.6+.5,0,1)[...,None]
        kx=np.clip((rowR-C0x)/np.maximum(rowR-Xf,60),1,1.6);ft=RM(B['c2'],np.clip(rowR-(rowR-xx)*kx,474,None),yy,cv2.INTER_CUBIC);ft=ft*(1-.42*np.exp(-np.clip(dd,0,None)/4.5)[...,None]);mus=mus*(1-ed)+ft*ed
        w1=R.WMS[...,None]*np.clip((xx-C0x)/1.4+.5,0,1)[...,None];d=BR*(1-w1)+mus*w1;kq=np.linspace(0,1,56)[:,None,None];kx_=np.clip((np.arange(676,772)-676)/14,0,1)[None,:,None];kx_=kx_*np.clip((752-np.arange(676,772))/8,0,1)[None,:,None];d[872:928,676:772]=d[872:928,676:772]*(1-kx_)+(d[870:871,676:772]*(1-kq)+d[929:930,676:772]*kq)*kx_   # where the thumb was
        if u>0: d=samp(d.astype(np.float32),a1 if u>=.999 else D.between(M,u)[0])
        d=ov(d,arR)                                                                          # his other hand is its own layer, the belly shrinks behind it
        if t>Zp:                                                                             # the finger closes the skin: below it the skin already belongs to the leaner belly
            s_=Zp+Zd*.8*np.clip((Y1-y)/(Y1-Y0),0,1);q=np.clip((t-s_)/.24,0,1);o=1-q*q*(3-2*q);o=np.where(o<.045,0,o).astype(np.float32)[:,None];X=C0x+o*(RK-C0x);yf=R_tip(t)
            sk=C0x+(xx-X)*(RK-C0x)/np.maximum(RK-X,1);fl=(xx>=X)&(xx<RK)&(o<.97);flap=RM(k1n,np.where(fl,sk,xx),yy,cv2.INTER_CUBIC);cv_=np.clip((.985-o)*12,0,1)*(y[:,None]>598)
            m_=np.where(xx<C0x,np.clip((yy-yf)/16+.5,0,1),np.where(xx>RK,cv_*np.clip((yy-640)/14,0,1),cv_*np.clip((xx-X)/1.4+.5,0,1)));m_=cv2.GaussianBlur(m_.astype(np.float32),(0,0),.7)[...,None]
            dx_=X-xx;op=(o<.985)&(o>.02)&(yy>Y0)&(yy<Y1);shd=np.exp(-np.clip(dx_,0,None)/16)*.5*op*(dx_>0)*WK_;d=d*(1-shd[...,None]);lip=(op&(dx_>0)&(dx_<9)&(WK_>.5))[...,None];d=np.where(lip,np.float32([172,198,246])*(1-.03*dx_[...,None]),d);d=d*(1-m_)+flap*m_
    else: d=(k1n if t<Lv+.5 else k1).copy()
    q=B[hn];bq=max(bl(t,v('fat',4)),bl(t,Lv+.62));q=blink(q,eyes,bq) if bq else q
    d=d*(1-R.hd)+q*R.hd;F=[];br=np.sin(t*2.4);F.append(field(472,520,330,190,.009*br,.010*br));F.append(headg(472,200,0,2.4*br));z=ss((t-Lv-.05)/.2);F.append(field(518,152,52,28,0,0,z,-11*z));F.append(field(520,300,46,34,0,0,5*z,-7*z));F.append(field(425,300,40,30,0,0,-3*z,-3*z));j=damp(t,Zp+Zd,26,6)*.4;F.append(field(470,850,240,200,.03*j,-.03*j));F.append(field(472,790,250,260,.014*z*np.sin(np.pi*cl((t-Lv)/.8)),0));d=rem(d,F)
    y=R_tip(t);an=np.degrees(np.arcsin(np.clip((y-770)/465,-.9,.9)));tx=470-465*np.cos(np.radians(an))-6;lv=ss((t-Lv)/.16)
    if lv<1: d=ov(d,rot(R.ARM,(0,770),an-8.1-34*lv,tx-10-330*lv,120*lv))
    elif t<Lv+.5: q=1-eo((t-Lv-.16)/.30);ww=np.clip((yy-700)/210,0,1);ww=ww*ww*(3-2*ww);d=ov(d,RM(R.ARM_,xx+270*q*ww,yy-30*q*ww,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT))   # the forearm swings in, the elbow stays joined
    label(d,'BUILD ABS',472,1196,t,Lv+.12,99,76);label(d,'LOSE FAT',472,1288,t,Lv+.36,99,76);return d
def R_tip(t):
    k=[(K1,1000),(Zp,1000),(Zp+Zd*.85,618),(Zp+Zd+.3,820)]
    for (a,ya),(b,yb) in zip(k,k[1:]):
        if t<=b: return ya+(yb-ya)*ss((t-a)/(b-a))
    return 820.
def camL(t): return kf([(K1,540,860,900),(fA,540,860,880),(fB,540,860,930),(Zp,520,860,1000),(Lv,472,800,1560),(Lv+.5,472,812,1640),(END2,472,818,1600)],t)
SC=[(0,None,None),(C0,sceneC,camC),(C1,sceneN,camN),(D0,sceneD,camD),(D1_,sceneS,camS),(S1,sceneE,camE),(E1,sceneF,camF),(F1,sceneG,camG),(G2,sceneP,camP),(P1,sceneW,camW),(W1,sceneT,camT),(T1_,sceneK,camK),(K1,sceneL,camL)]
def cam2(img,cx,cy,h):
    k=1920/h;o=cv2.warpAffine(img.astype(np.float32),np.float32([[k,0,540-cx*k],[0,k,960-cy*k]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return np.clip(o*1.4-cv2.GaussianBlur(o,(0,0),1.7)*.4,0,255)
def frame2(t):
    r,s,c=[q for q in SC if t>=q[0]-1e-6][-1]
    return R.frame(t) if s is None else cam2(s(t),*c(t)).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='cuts': print([(round(r,2),s.__name__ if s else 'sample') for r,s,_ in SC])
    elif sys.argv[1]=='snap':
        I=[]
        for t in map(float,sys.argv[3:]): i=cv2.resize(frame2(t),(324,576),interpolation=cv2.INTER_AREA);cv2.putText(i,f'{t:.2f}',(6,568),0,.55,(0,0,255),2);I.append(i)
        while len(I)%8: I.append(np.zeros_like(I[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+8]) for k in range(0,len(I),8)]))
    else:
        a,b=round(float(sys.argv[1])*30),round(float(sys.argv[2])*30)
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame2(i/30).tobytes())
        p.stdin.close();p.wait();print('done',a,b)
