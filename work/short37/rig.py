# articulated exercise frames from 2 key drawings each (no crossfade): bones bend one drawing, hard swap to the other where the arm shapes match
# python3 rig.py h_pull|b_pull|h_bench|b_bench [N] [i i i]  -> cache/<name>_%02d.webp (phase i/(N-1): pull 0 hang..1 chin over bar, bench 0 locked out..1 bar on chest)
import cv2,numpy as np,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True);V=lambda *a:np.array(a,np.float32)
HAIR=dict(b_hang=(380,175,560,275),b_top=(370,10,565,115),b_bench_a=(140,405,262,640),b_bench_b=(140,405,262,640),b_stand=(375,40,555,135))
def matte(n,seeds=()):
    a=cv2.imread(f'art/{n}.png')[...,:3];x0,y0,x1,y1=HAIR.get(n,(0,0,0,0));hb=np.zeros(a.shape[:2],bool);hb[y0:y1,x0:x1]=True;h,w=a.shape[:2];wh=(a.min(2)>232).astype(np.uint8);l,lab,st,_=cv2.connectedComponentsWithStats(wh,connectivity=4);bg=np.zeros((h,w),bool)
    for i in set(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])|{i for i in range(1,l) if st[i,4]>2500}|{lab[y,x] for x,y in seeds}|({i for i in range(1,l) if st[i,4]>90 and 600<st[i,1]<740 and 300<st[i,0]<1100} if 'bench' in n else set())|({i for i in range(1,l) if st[i,4]>25 and 190<st[i,1]<262} if n=='h_top' else set())|({i for i in range(1,l) if st[i,4]>60 and 780<st[i,1]<930} if n=='b_stand' else set()):
        if i: bg|=lab==i
    if 'bench' in n: z=np.zeros_like(bg);z[(slice(676,708) if n[0]=='c' else slice(606,634)),540:1000]=True;a=a.copy();z&=a.min(2)>150;a[cv2.dilate(z.astype(np.uint8),np.ones((3,3)))>0]=(20,17,16);bg&=~z;lab[z]=0
    fl=hb&(a.min(2)>175)&~bg;a=a.copy();a[fl]=(22,28,38)
    near=cv2.dilate(bg.astype(np.uint8),np.ones((5,5)))>0;al=np.ones((h,w),np.float32);al[near]=1-a.min(2)[near]/255.;al[bg]=0;al=np.where(al<.06,0,al);c=a.astype(np.float32);e=near&~bg;c[e]=np.clip((c[e]-255*(1-al[e][:,None]))/np.maximum(al[e][:,None],.15),0,255);c[bg]=0
    return np.dstack([c,al*255]).astype(np.float32)
def poly(sh,P,soft=0):
    m=np.zeros(sh[:2],np.uint8);cv2.fillPoly(m,[np.int32(P)],255);return cv2.GaussianBlur(m,(0,0),soft).astype(np.float32)/255 if soft else m/255.
def inpaint(im,m,r=9): # only colours, alpha becomes solid there
    k=im[...,3]>200;c=cv2.inpaint(np.clip(im[...,:3],0,255).astype(np.uint8),((m>0)).astype(np.uint8),r,cv2.INPAINT_TELEA);o=im.copy();o[m>0,:3]=c[m>0];o[m>0,3]=255;return o
def sm(x): x=np.clip(x,0,1);return x*x*(3-2*x)
def segd(p,a,b): t=np.clip(((p-a)@(b-a))/((b-a)@(b-a)),0,1);return np.linalg.norm(p-(a+t[:,None]*(b-a)),axis=1)
def bone(p,a,b,A,B): # move bone a-b onto A-B: turn, stretch along the bone only
    u=(b-a)/np.linalg.norm(b-a);s=np.linalg.norm(B-A)/np.linalg.norm(b-a);U=(B-A)/np.linalg.norm(B-A);d=p-a;x=d@u;y=d@V(-u[1],u[0]);return A+(x*s)[:,None]*U+y[:,None]*V(-U[1],U[0])
def mesh(src,mask,step=12):
    h,w=src.shape[:2];ys=np.arange(0,h+step,step);xs=np.arange(0,w+step,step);X,Y=np.meshgrid(xs,ys);P=np.stack([X.ravel(),Y.ravel()],1).astype(np.float32);m=cv2.dilate((mask>.02).astype(np.uint8),np.ones((3,3)));T=[];nx=len(xs)
    for j in range(len(ys)-1):
        for i in range(nx-1):
            if m[ys[j]:ys[j+1]+1,xs[i]:xs[i+1]+1].any(): a=j*nx+i;T+=[(a,a+1,a+nx),(a+1,a+nx+1,a+nx)]
    return P,np.array(T)
def warp(src,mask,P,T,Q,size,order=None,off=(0,0)):
    W,H=size;mp=np.full((H,W,2),-1,np.float32)
    if order is not None: T=T[np.argsort(order[T].mean(1),kind='stable')]
    q=Q+V(*off)
    for t in T:
        a,b,c=q[t];x0,y0=np.floor(np.minimum(np.minimum(a,b),c)).astype(int);x1,y1=np.ceil(np.maximum(np.maximum(a,b),c)).astype(int)+1;x0=max(x0,0);y0=max(y0,0);x1=min(x1,W);y1=min(y1,H)
        if x1<=x0 or y1<=y0: continue
        d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if d<1e-3: continue
        X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));u=((X-a[0])*(c[1]-a[1])-(Y-a[1])*(c[0]-a[0]))/d;v=((b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0]))/d;k=(u>=-.02)&(v>=-.02)&(u+v<=1.02)
        s=P[t];g=mp[y0:y1,x0:x1];g[k]=s[0]+u[k][:,None]*(s[1]-s[0])+v[k][:,None]*(s[2]-s[0])
    im=src.copy();im[...,3]*=mask;im[...,:3]*=im[...,3:]/255;o=cv2.remap(im,mp[...,0],mp[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0);o[mp[...,0]<0]=0;return np.clip(o,0,255) # premultiplied
def over(d,s): a=s[...,3:]/255;return d*(1-a)+s
def ik(S,H,u,f,side):
    d=H-S;L=np.linalg.norm(d);L=min(L,(u+f)*.9995);a=np.arccos(np.clip((u*u+L*L-f*f)/(2*u*L),-1,1));t=np.arctan2(d[1],d[0]);return min((S+u*V(np.cos(t+s*a),np.sin(t+s*a)) for s in(1,-1)),key=lambda e:-side*e[0])
def rim(o,px=3,col=(214,206,200)):
    a=o[...,3]/255;k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*px+1,)*2);r=cv2.GaussianBlur(cv2.dilate(a,k),(0,0),.7);r=np.dstack([np.full(a.shape,v,np.float32)*r for v in col]+[r*255]);return over(r,o)
def save(n,o):
    a=o[...,3:]/255;c=np.where(a>.003,o[...,:3]/np.maximum(a,.003),0);im=np.dstack([np.clip(c,0,255),o[...,3]]).astype(np.uint8);cv2.imwrite(f'cache/{n}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,92])
def bar(H,W,y,r):
    o=np.zeros((H,W,4),np.float32);g=np.interp(np.arange(-r,r+1)/r,[-1,-.8,-.35,-.1,.3,.8,1],[60,120,235,250,150,70,40]);o[y-r:y+r+1,:,:3]=g[:,None,None];o[y-r:y+r+1,:,3]=255;return o
# ---------- pull-up
PULL=dict(
 h=dict(cx=(470,468),A=dict(n='h_hang',top=247,by=55,S=V(335,440),E=V(308,290),H=V(285,55),hand=(238,335),band=(38,70)),B=dict(n='h_top',top=16,by=216,seeds=[(465,960),(465,1100)],S=V(325,300),E=V(208,425),H=V(236,216),band=(201,232),
   fa=[(225,175),(330,175),(332,235),(300,268),(292,322),(278,345),(272,400),(255,440),(215,478),(165,470),(160,390),(190,330),(205,262),(222,230)],ua=[(262,300),(296,247),(345,238),(346,330),(332,400),(322,442),(270,446),(215,470),(200,430)],skin=[(385,198),(550,198),(602,236),(334,236)],cut=[(0,230),(314,230),(322,330),(326,452),(0,700)])),
 b=dict(cx=(468,468),A=dict(n='b_hang',top=183,by=55,S=V(320,420),E=V(258,282),H=V(200,55),hand=(152,250),band=(42,69)),B=dict(n='b_top',top=18,by=274,S=V(305,335),E=V(207,470),H=V(200,274),band=(259,289),
   fa=[(150,235),(250,235),(250,300),(222,330),(224,380),(243,420),(240,470),(215,520),(170,515),(150,450),(160,330),(150,300)],ua=[(258,340),(285,288),(332,284),(338,350),(326,430),(235,507),(200,480),(236,400)],skin=[(388,256),(546,256),(594,292),(342,292)],cut=[(0,288),(302,288),(319,360),(328,442),(300,470),(0,700)])))
W,HH,B0,SW,SB=941,1840,300,.93,.995
def prep_pull(c):
    D=PULL[c];o={}
    for k in 'AB':
        d=D[k];cx=D['cx'][k=='B'];im=matte(d['n'],d.get('seeds',()));mir=lambda p:V(2*cx-p[0],p[1]);y0,y1=d['band'];J=[(d['S'],d['E'],d['H']),tuple(mir(p) for p in(d['S'],d['E'],d['H']))]
        if k=='A':
            m=np.ones(im.shape[:2],np.float32);x0,x1=d['hand'];b=np.zeros_like(m);b[y0:y1]=1
            for a,z in((x0,x1),(2*cx-x1,2*cx-x0)): b[y0:y1,a:z]=0
            im[b>0,3]=0
            for a,z in((x0,x1),(2*cx-x1,2*cx-x0)):
                for y in range(y0-3,y1+3):
                    for X in(range(a-12,z),range(z+11,a,-1)):
                        for x in X:
                            if im[y,x,2]-im[y,x,0]>45 and im[y,x,3]>200: break
                            im[y,x,3]=0
            L=[(im,m)];hm=np.zeros_like(m);hm[:int(d['E'][1])]=1;hm=np.ones_like(m)*hm
            for a,z in((0,cx-100),(cx+100,W)): pass
            hm[:,int(cx-120):int(cx+120)]=0;o[k]=dict(im=im,body=m,fa=hm,J=J)
        else:
            two=lambda P:np.maximum(poly(im.shape,P),poly(im.shape,[mir(p) for p in P]));fa,ua,cut=two(d['fa']),two(d['ua']),two(d['cut'])>.5;skin=poly(im.shape,d['skin'])>.5;Y=np.mgrid[:im.shape[0],:im.shape[1]][0];b=(Y>=y0)&(Y<y1)
            med=np.median(im[330:380,440:500,:3].reshape(-1,3),0);body=im.copy();body[(Y<y1)&~skin&~((Y<y0)&(np.abs(np.mgrid[:im.shape[0],:im.shape[1]][1]-cx)<100)),3]=0;t=(fa>.5)&~cut&(Y>=y1);body=inpaint(body,t.astype(np.uint8));body[cut&(Y>=y1),3]=0
            lo=cv2.GaussianBlur(im[y1+8:y1+20].mean(0)[None],(9,1),0)[0];up=im[y0-10:y0-3].mean(0);up=np.where(up[:,3:]>250,up,lo);z=np.linspace(0,1,y1-y0+12)[:,None,None];f=up*(1-z)+lo*z;R=slice(y0-4,y1+8);sk=cv2.dilate(skin.astype(np.uint8),np.ones((5,1)))[R]>0;body[R][sk]=np.dstack([f[...,:3],np.full(f.shape[:2],255)])[sk]
            H=(im[...,3]>8)&(Y<y0)&((fa>.5));body[H,3]=0
            u=im.copy();t=(ua>.5)&(fa>.5);u[t,3]=0;u=inpaint(u,cv2.dilate(t.astype(np.uint8),np.ones((3,3)))*(ua>.5));o[k]=dict(im=body,ua=u,uam=ua.astype(np.float32),fim=im.copy(),fa=fa.astype(np.float32),J=J)
    return D,o
def key(n,seeds,off,sz):
    b=matte(n,seeds);b[...,:3]*=b[...,3:]/255;return cv2.warpAffine(b,np.float32([[1,0,off[0]],[0,1,off[1]]]),sz)
def pull(c,p,D,o):
    if p>=SW: # the second drawing itself, untouched; only the bar is replaced (hands and bar pixels repainted)
        d=D['B'];off=(468-D['cx'][1],B0-d['by']);b=matte(d['n'],d.get('seeds',()));cx=D['cx'][1];y0,y1=d['band'];o2=b.copy();im=b
        X=np.arange(W);out=(np.abs(X-cx)>abs(cx-d['H'][0])+(52 if c=='h' else 48));o2[y0:y1][:,out,3]=0;o2[...,:3]*=o2[...,3:]/255;r=cv2.warpAffine(o2,np.float32([[1,0,off[0]],[0,1,off[1]]]),(W,HH));B1=bar(HH,W,B0,14);h=cv2.warpAffine((((b[...,2]-b[...,0]>45)&((lambda q:(q<52)&(q>-(100 if c=='h' else 52)))(np.abs(np.arange(W)-cx)-abs(cx-d['H'][0])))[None]).astype(np.uint8)*255),np.float32([[1,0,off[0]],[0,1,off[1]]]),(W,HH));h=cv2.morphologyEx(h,cv2.MORPH_CLOSE,np.ones((9,9)));f=r*(h[...,None]/255.);return over(over(r,B1),f)
    k='A' if p<SW else 'B';d=D[k];s=o[k];A,B=D['A'],D['B'];sh=lambda q:q['S']-V(0,q['by']);S=sh(A)*(1-p)+sh(B)*p+V(0,B0);H=V(A['H'][0]*(1-p)+B['H'][0]*p,B0)
    ln=lambda q:(np.linalg.norm(q['S']-q['E']),np.linalg.norm(q['E']-q['H']));u,f=[a*(1-p)+b*p for a,b in zip(ln(A),ln(B))];E=ik(S,H,u,f,-1);cx=D['cx'][k=='B'];mir=lambda q:V(2*468-q[0],q[1]);dst=[(S,E,H),(mir(S),mir(E),mir(H))]
    im=s['im'];off=V(468-cx,0)+V(0,B0+(A['top']-A['by'])*(1-p)+(B['top']-B['by'])*p-d['top'])
    def bend(src,mask,mode):
        P,T=mesh(src,mask*(src[...,3]>8));Q=P+off;Q=Q.copy();ordr=np.zeros(len(P))
        for (a,e,h),(A1,E1,H1),sd in zip(s['J'],dst,(-1,1)):
            half=(P[:,0]<cx) if sd<0 else (P[:,0]>=cx);du,df=segd(P,a,e),segd(P,e,h);along=(P-a)@((e-a)/np.linalg.norm(e-a));al2=(P-e)@((h-e)/np.linalg.norm(h-e))
            if mode=='A': wa=np.maximum(sm((along+28)/85)*sm(1-(du-75)/45),sm(1-(df-70)/30)*(along>40))*sm((np.abs(P[:,0]-cx)-82)/28);wf=sm(.5+(du-df)/110)
            elif mode=='U': wa=np.ones(len(P));wf=0*wa
            else: wa=np.ones(len(P));wf=sm((al2+30)/55)
            tgt=bone(P,a,e,A1,E1)*(1-wf)[:,None]+bone(P,e,h,E1,H1)*wf[:,None];wh=sm(1-(np.linalg.norm(P-h,axis=1)-48)/55);tgt=tgt*(1-wh)[:,None]+(P-h+H1)*wh[:,None];n=Q*(1-wa)[:,None]+tgt*wa[:,None];Q[half]=n[half];ordr[half]=(wa*(1+wf))[half]
        return warp(src,mask,P,T,Q.astype(np.float32),(W,HH),ordr)
    B1=bar(HH,W,B0,12)
    if k=='A': return over(over(bend(im,s['body'],'A'),B1),bend(im,s['fa'],'A'))
    b=im.copy();b[...,:3]*=b[...,3:]/255;r=cv2.warpAffine(b,np.float32([[1,0,off[0]],[0,1,off[1]]]),(W,HH));return over(over(over(r,bend(s['ua'],s['uam'],'U')),B1),bend(s['fim'],s['fa'],'F'))
# ---------- bench press
q=lambda P,ox=0,oy=0:[((x-ox)/.95+100,(y-oy)/.95) for x,y in P]
BEN=dict(
 h=dict(size=(1536,1024),A=dict(n='c_bench_a',S=V(432,640),E=V(489,479),H=V(469,166),plate=(368,180,175),seeds=[(408+0,400)],
   fj=(V(398,600),V(405,475),V(440,166)),far=q([(278,285),(332,285),(326,330),(306,400),(300,480),(296,560),(262,560),(262,500),(264,400)]),arm=q([(330,285),(418,285),(418,380),(410,450),(405,560),(390,598),(378,630),(362,662),(335,686),(290,684),(248,650),(243,600),(262,555),(290,525),(303,470),(306,400),(326,330)])),
  B=dict(n='c_bench_b',S=V(395,680),E=V(488,765),H=V(463,499),plate=(463,506,170),seeds=[],
   arm=q([(1000,600),(1060,610),(1095,600),(1170,600),(1172,640),(1185,700),(1170,755),(1140,772),(1070,755),(1025,730),(1000,690),(985,650)],765))),
 b=dict(size=(1672,941),A=dict(n='b_bench_a',S=V(465,580),E=V(521,421),H=V(510,129),plate=(511,130,72),seeds=[(497,235)],
   fj=(V(452,545),V(462,405),V(482,129)),far=q([(314,1025),(340,1005),(388,1005),(381,1070),(377,1130),(366,1180),(352,1250),(336,1320),(320,1370),(305,1370),(309,1280),(312,1180),(332,1100),(312,1055)],0,860),arm=q([(388,1005),(440,1005),(462,1030),(460,1060),(437,1100),(448,1190),(435,1250),(430,1330),(424,1385),(405,1430),(390,1462),(350,1472),(310,1455),(288,1410),(293,1365),(320,1330),(334,1318),(352,1250),(366,1180),(377,1130),(381,1070)],0,860)),
  B=dict(n='b_bench_b',S=V(450,570),E=V(535,625),H=V(508,374),plate=(509,374,73),seeds=[(507,470)],
   arm=q([(1080,1255),(1100,1235),(1210,1235),(1232,1260),(1228,1300),(1218,1340),(1230,1420),(1225,1480),(1195,1506),(1150,1500),(1100,1475),(1055,1450),(1036,1410),(1050,1370),(1110,1340),(1108,1300),(1083,1290)],765,860))))
def prep_bench(c):
    D=BEN[c];o={};R={}
    for k in 'AB':
        d=D[k];im=matte(d['n'],d['seeds']);R[k]=im
        x,y,r=d['plate'];Y,X=np.mgrid[:im.shape[0],:im.shape[1]];pl=np.hypot(X-x,Y-y)<=r
        if c=='h': pl=(np.hypot(X-468,Y-180)<=168)|((np.hypot(X-453,Y-190)<=166)&(Y<322))|((Y<306)&(X>290)&(X<645)&(im[...,3]>8)) if k=='A' else np.hypot(X-463,Y-494)<=167
        o[k]=dict(im=im,plate=pl.astype(np.float32),arm=poly(im.shape,d['arm'])*(~pl),far=poly(im.shape,d['far'])*(~pl) if 'far' in d else np.zeros(im.shape[:2]))
    a,b=R['A'],R['B'];Y,X=np.mgrid[:a.shape[0],:a.shape[1]]
    com=(a[...,3]>250)&(b[...,3]>250)&(X>(640 if c=='h' else 680))&(X<740 if c=='h' else X<800)&(Y<690 if c=='h' else Y<630)&(a[...,2]>150)
    for ch in range(3): # same skin tone in both drawings
        s=a[com,ch].std()/max(b[com,ch].std(),1);t=np.clip(s,.85,1.15);g=(b[...,2]-b[...,0]>25);b[g,ch]=np.clip((b[g,ch]-b[com,ch].mean())*t+a[com,ch].mean(),0,255)
    for k,l in(('A','B'),('B','A')):
        m=cv2.dilate(((o[k]['arm']+o[k]['far']>0)|(o[k]['plate']>0)).astype(np.uint8),np.ones((7,7)))>0;m2=cv2.dilate(((o[l]['arm']+o[l]['far']>0)|(o[l]['plate']>0)).astype(np.uint8),np.ones((7,7)))>0
        body=o[k]['im'].copy();t=m&~m2;body[t]=o[l]['im'][t];h=m&m2;tp=500+(np.clip(450-X,0,200)/130)**1.6*75 if c=='h' else 468+(np.clip(520-X,0,200)/120)**1.6*80;T=h&(Y>tp);body[h&~T]=0;med=np.array([95,150,205] if c=='h' else [105,165,240],np.float32);sh=np.clip(1.02-(Y-tp)/420,.72,1)[...,None];body[...,:3]=np.where(T[...,None],med*sh,body[...,:3]);body[T,3]=255;ln=h&(np.abs(Y-tp)<2.5);body[ln]=(12,14,20,255);l,lab,st,_=cv2.connectedComponentsWithStats((body[...,3]>8).astype(np.uint8));body[(lab!=1+np.argmax(st[1:,4])),3]=0;o[k]['body']=body
    return D,o
def bench(c,p,D,o,drift=0):
    if p>=SB: return key(D['B']['n'],D['B']['seeds'],(0,0),D['size'])
    k='A';d=D[k];s=o[k];A,B=D['A'],D['B'];S,H=[A[j]*(1-p)+B[j]*p for j in 'SH'];ln=lambda q:(np.linalg.norm(q['S']-q['E']),np.linalg.norm(q['E']-q['H']));u,f=[a*(1-p)+b*p for a,b in zip(ln(A),ln(B))];S,H=(S,H) if not drift else (V(*A['S']),V(A['H'][0]+drift,A['S'][1]-np.sqrt((sum(ln(A))*.985)**2-(A['H'][0]+drift-A['S'][0])**2)));E=ik(S,H,u,f,1);sz=D['size']
    im=s['im']
    def limb(m,a,e,h,A1,E1,H1,hr=(195,75) if c=='h' else (105,65)):
        P,T=mesh(im,m);wf=sm(.5+(segd(P,a,e)-segd(P,e,h))/90);Q=bone(P,a,e,A1,E1)*(1-wf)[:,None]+bone(P,e,h,E1,H1)*wf[:,None];ws=1-sm(((P-a)@((e-a)/np.linalg.norm(e-a))+45)/95);Q=Q*(1-ws)[:,None]+(P-a+A1)*ws[:,None];wh=sm(1-(np.linalg.norm(P-h,axis=1)-hr[0])/hr[1]);Q=Q*(1-wh)[:,None]+(P-h+H1)*wh[:,None];return warp(im,m,P,T,Q.astype(np.float32),sz,wf)
    b=s['body'].copy();b[...,:3]*=b[...,3:]/255;r=over(b,limb(s['arm'],d['S'],d['E'],d['H'],S,E,H))
    if drift: a,e,h=d['fj'];P,T=mesh(im,s['far']);r=over(warp(im,s['far'],P,T,bone(P,a,h,a,H+(h-d['H'])).astype(np.float32),sz),r)
    elif 'far' in d: v=H-d['H'];FA=cv2.warpAffine((lambda f:np.dstack([f[...,:3]*(f[...,3:]*s['far'][...,None]/255),f[...,3]*s['far']]))(im),np.float32([[1,0,v[0]],[0,1,v[1]]]),sz);FA[(650 if c=='h' else 600):]=0;r=over(FA,r)
    s=o['A'];d=D['A'];pl=s['im'].copy();pl[...,3]*=s['plate'];pl[...,:3]*=pl[...,3:]/255;v=H-d['H'];return over(r,cv2.warpAffine(pl,np.float32([[1,0,v[0]],[0,1,v[1]]]),sz))
if __name__=='__main__' and sys.argv[1]=='still':
    for n,o in(('ref_h','h_stand'),('h_cross','h_cross'),('b_stand','b_stand'),('arm_skin','arm_skin'),('arm_mus','arm_mus')):
        b=matte(n);b[...,:3]*=b[...,3:]/255;b=cv2.copyMakeBorder(b,8,8,8,8,cv2.BORDER_CONSTANT);save(o,rim(b) if 'arm' not in o else b)
elif __name__=='__main__' and sys.argv[1]=='lever': # bar drifts from over the shoulder towards the belly
    D,o=prep_bench('h');[save(f'h_lever_{i:02d}',rim(bench('h',0,D,o,1+8.5*i))) for i in range(21)]
elif __name__=='__main__':
    n=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 41;I=[int(x) for x in sys.argv[3:]] or range(N);c,kind=n.split('_');D,o=(prep_pull if kind=='pull' else prep_bench)(c)
    if kind=='bench': [cv2.imwrite(f'cache/dbg_{n}_{k}.png',o[k]['body']) for k in 'AB']
    if kind=='x': pass
    for i in I: save(f'{n}_{i:02d}',rim((pull if kind=='pull' else bench)(c,i/(N-1),D,o)))
