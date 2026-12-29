
# 12 s sample: one continuous camera. A = lying H (morph cache), B = standing H (b0 skin, b1 glass, b2 cutaway). usage: render.py w n out.mp4 | render.py snap out.jpg t1 t2 ..
import numpy as np,cv2,json,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)));H,W=1672,941;FPS=30;END=11.9
WD=json.load(open('words.json'))['words'];w=lambda t,n=1:[x['start'] for x in WD if x['text'].lower().strip('.,?')==t][n-1]
PL=np.load('cache/plate.npy');CR=np.load('cache/crunch.npy',mmap_mode='r');TR=np.load('cache/trans.npy',mmap_mode='r');B2=np.load('cache/body2.npy').astype(np.float32);AR=np.load('cache/arm2.npy').astype(np.float32)
B=[cv2.imread(f'art/b{i}.png').astype(np.float32) for i in range(3)]
cl=lambda x:float(np.clip(x,0,1));ss=lambda x:(lambda t:t*t*(3-2*t))(cl(x));eo=lambda x:1-(1-cl(x))**3;lerp=lambda a,b,q:a+(b-a)*q
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def ov(d,s): a=np.clip(s[...,3:],0,1);return d*(1-a)+s[...,:3]
damp=lambda t,r,f,k:0 if t<r else np.exp(-(t-r)*k)*np.sin((t-r)*f)
def field(cx,cy,rx,ry,sx,sy,dx=0,dy=0,p=2):  # smooth local scale / shift around a point (inverse map offsets)
    q=np.exp(-(np.abs((xx-cx)/rx)**p+np.abs((yy-cy)/ry)**p));return -q*((xx-cx)*sx+dx),-q*((yy-cy)*sy+dy)
def rem(img,F):
    mx,my=xx.copy(),yy.copy()
    for a,b in F: mx+=a;my+=b
    return cv2.remap(img,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
FT=lambda s,f='../fonts/cap/Montserrat.ttf':(lambda q:(q.set_variation_by_axes([800]),q)[1])(ImageFont.truetype(f,s))
def txt(str_,size,col,sq=1):
    f=FT(size*2);b=f.getbbox(str_);im=Image.new('RGBA',(b[2]-b[0]+40,b[3]-b[1]+40));ImageDraw.Draw(im).text((20-b[0],20-b[1]),str_,font=f,fill=col+(255,));a=np.array(im).astype(np.float32);a=cv2.resize(a,(im.width//2,max(2,int(im.height/2*sq))),interpolation=cv2.INTER_AREA);r=a[...,3:]/255;return np.dstack([a[...,2::-1]*r,r])
def put(d,s,cx,cy,al=1):
    h,ww=s.shape[:2];x,y=int(round(cx-ww/2)),int(round(cy-h/2));x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+ww),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    q=s[y0-y:y1-y,x0-x:x1-x]*al;d[y0:y1,x0:x1]=d[y0:y1,x0:x1]*(1-q[...,3:])+q[...,:3]
def cam(img,cx,cy,h):
    k=1920/h;return cv2.warpAffine(img,np.float32([[k,0,540-cx*k],[0,k,960-cy*k]]),(1080,1920),flags=cv2.INTER_CUBIC if k<2.4 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# ---- A
UP=[(-.42,.0),(.40,.80),(1.16,1.52)];DAY=[(-1,'DAY 1'),(.62,'DAY 30'),(1.36,'DAY 90')]
T1=w("can't")-.42;POKE=[w("can't")+.06,w('see')+.16,w('abs')+.02];CUT=w("here's")+.02
def crunch_u(t):  # quick lift, short squeeze, controlled lowering
    if t<.58: return .72+.28*eo(t/.16) if t<.2 else 1-ss((t-.2)/.36)*.97
    if t<1.2: q=t-.58;return .03+.97*ss(q/.3) if q<.36 else 1-.97*ss((q-.36)/.36)
    q=t-1.3;return .03+.97*ss(q/.42)
def sceneA(t):
    d=PL.copy();i=[k for k,(r,_) in enumerate(DAY) if t>=r][-1];r,s=DAY[i];q=eo((t-r)/.22);out=ss((t-T1)/.3)
    col=(20,24,34)
    if out<1:
        if q<1 and i: put(d,txt(DAY[i-1][1],150,col,max(.05,1-q)),470,92-48*q,1-q)
        put(d,txt(s,150,col,max(.05,q)),470,92+48*(1-q)-130*out,1)
    if t<T1:
        u=crunch_u(t)*24;a=int(min(23,u));f=u-a;ch=CR[a].astype(np.float32)*(1-f)+CR[a+1].astype(np.float32)*f
        F=[]
        if t>1.75: z=np.sin(t*95)*1.6*cl((t-1.75)/.2);F.append(field(470,380,260,330,0,0,z,z*.6))
        br=.012*np.sin(t*9);F.append(field(470,800,300,120,br,br));d=ov(d,rem(ch,F))
    elif t<T1+.36:
        v=ss((t-T1)/.36)*12;a=int(min(11,v));f=v-a;d=ov(d,TR[a].astype(np.float32)*(1-f)+TR[a+1].astype(np.float32)*f if a<11 else rem(TR[11].astype(np.float32),[]))
    else:
        F=[];press=0
        for r in POKE:
            p=cl((t-r+.10)/.10)*(1-cl((t-r-.07)/.13));press=max(press,p);j=damp(t,r+.05,30,5.2)
            F.append(field(470,800,330,170,.050*j,-.035*j,0,-9*j));F.append(field(468,850,240,110,-.03*j,.05*j))
        F.append(field(452,790,85,70,0,0,10*press,13*press));F.append(field(470,340,170,210,0,0,2.5*np.sin(t*4.1),3*np.sin(t*3.2)))
        d=ov(d,rem(B2,F));o=-20*(1-press);a=cv2.warpAffine(AR,np.float32([[1,0,o+4*press],[0,1,o*.75+5*press]]),(W,H),flags=cv2.INTER_CUBIC);d=ov(d,a)
    return d
def camA(t):
    a=ss((t-T1)/.9);cx=470;cy=lerp(640-30*cl(t/2),720,a);h=lerp(1240-90*ss(t/2.1),1010,a);z=ss((t-(CUT-.62))/.62)**1.6;return cx,lerp(cy,832,ss(z*1.6)),h*(150/h)**z
# ---- B
bx,by=472,842;rad=np.sqrt(((xx-bx)/292)**2+((yy-by)/250)**2);ang=np.arctan2(yy-by,xx-bx)
body=(rad<1.12)&(yy<1052)&(yy>585);inb=cv2.GaussianBlur(body.astype(np.float32),(0,0),9)[...,None]
hd=cv2.GaussianBlur((yy<440).astype(np.float32),(0,0),26)[...,None]
tG=w('already')-.02;tA=w('abs',2);tF=w('layer')-.42;tFa=w('fat');tC=w('covering')-.02;tT=w('them')
def sceneB(t):
    skin,glass,fat=B;k=1.0
    # head: eyebrows / smile change with the reveal
    h1=ss((t-tG-.18)/.16);h2=ss((t-tF-.1)/.16);head=skin*(1-h1)+glass*h1;head=head*(1-h2)+fat*h2;h3=ss((t-tT-.2)/.2)*0;d=skin*(1-hd)+head*hd
    wob=.014*np.sin(ang*3+t*5)
    if t>tG:
        R=1.35*ss((t-tG)/.62);m=np.clip((R+wob*(R<1.2)-rad)/.10,0,1)[...,None]*inb;rim=np.exp(-((rad-R-wob)/.022)**2)[...,None]*inb*(1-cl((t-tG-.55)/.15));g=glass
        p=max(np.exp(-((t-tA-.06)/.10)**2),.8*np.exp(-((t-tA-.44)/.11)**2));g=g*(1+np.float32([.02,.06,.30])*p*np.clip((glass[...,2:]-glass[...,1:2]-70)/60,0,1));d=d*(1-m)+g*m;d=d+rim*np.float32([255,250,240])*.8*(1-d/255)
    if t>tF:
        q=ss((t-tF)/.60);cv=np.sqrt(np.clip(1-((yy-by)/290)**2,0,1));XL=bx-300*(1-q)*cv;XR=bx+300*(1-q)*cv   # skin closes from the left, the fat layer swells in from the right
        m=(np.clip((XL-xx)/9+.5,0,1)*(xx<=bx)+np.clip((xx-XR)/9+.5,0,1)*(xx>bx))[...,None]*inb;m=inb if q>=1 else m;d=d*(1-m)+fat*m
        if q<1: e=(np.exp(-((xx-XL)/6)**2)*(xx<=bx)*.45)[...,None]*inb;d=d*(1-e);e=(np.exp(-((xx-XR)/9)**2)*(xx>bx))[...,None]*inb;d=d+e*np.float32([190,215,250])*.5*(1-d/255)
    if t>tC:
        X=lerp(470,790,ss((t-tC)/.55))+26*np.sin(yy/60);m=(np.clip((X-xx)/9,0,1)*(xx>380)+(xx<=380))[...,None]*inb;m=np.where(t>tC+.55,inb,m);d=d*(1-m)+skin*m;e=np.exp(-((xx-X)/7)**2)[...,None]*inb*(t<tC+.55);d=d*(1-.35*e)
    F=[];br=np.sin((t-4.5)*2.6);F.append(field(472,520,330,200,.010*br,.012*br));F.append(field(472,200,260,260,0,0,2.2*np.sin(t*1.9),3.2*br))
    for r,a in((w('might'),.55),(w('missing'),.8),(tFa,.9),(tT,1.15)):
        j=damp(t,r,27,4.6)*a;F.append(field(bx,by+20,330,230,.045*j,-.04*j,0,-10*j));F.append(field(bx,by+90,260,120,-.03*j,.05*j))
    for r,a in((tA,1),(tA+.38,.8)):
        p=np.exp(-((t-r-.06)/.10)**2)*a;F.append(field(470,830,230,260,.045*p,-.05*p))
    if t>tT+.3: q=ss((t-w('think')-.05)/.2)*(1-ss((t-w('about')-.45)/.25));F.append(field(536,170,46,30,0,0,0,-9*q));F.append(field(470,190,150,170,0,0,4*q,6*q))
    d=rem(d,F)
    def tag(s,cx,cy,r,r1,size=92):
        q=eo((t-r)/.2)*(1-cl((t-r1)/.15))
        if q>0: put(d,txt(s,size,(255,255,255),max(.05,q)),cx,cy+20*(1-q),q)
    tag('ABS',472,1216,tA-.05,tF+.1,120);tag('BODY FAT',588,1216,tFa-.12,tC+.12,62);return d
def camB(t):
    K=[(CUT,477,888,150),(CUT+.95,470,812,1640),(tG,470,816,1590),(tA+.35,470,850,1040),(tF,470,846,1010),(tFa,590,868,840),(tC,580,868,850),(tT,474,840,1080),(w('think')-.1,474,800,1180),(w('about')+.5,472,430,960),(END,472,424,930)]
    for a,b in zip(K,K[1:]):
        if t<=b[0]:
            q=(t-a[0])/max(1e-3,b[0]-a[0]);q=eo(q) if a[0]==CUT else ss(q);h=a[3]*(b[3]/a[3])**q;return lerp(a[1],b[1],q),lerp(a[2],b[2],q if a[0]!=CUT else min(1,q*1.0)),h
    return K[-1][1:]
def frame(t):
    x=ss((t-CUT+.05)/.10);fast=(CUT-.45<t<CUT+.5);acc=0;n=5 if fast else 1
    A=sceneA(min(t,CUT+.05)) if x<1 else None;Bb=sceneB(t) if x>0 else None
    for i in range(n):
        u=t+(i/n-.4)/FPS*.8*(n>1);im=0
        if x<1: im=im+cam(A,*camA(min(u,CUT+.02)))*(1-x)
        if x>0: im=im+cam(Bb,*camB(max(u,CUT)))*x
        acc=acc+im
    o=np.clip(acc/n,0,255).astype(np.uint8)
    if not fast: o=np.clip(o.astype(np.float32)*1.35-cv2.GaussianBlur(o,(0,0),1.6).astype(np.float32)*.35,0,255).astype(np.uint8)
    return o
if __name__=='__main__':
    if sys.argv[1]=='snap':
        T=[float(x) for x in sys.argv[3:]];I=[cv2.resize(frame(t),(324,576),interpolation=cv2.INTER_AREA) for t in T]
        for i,t in zip(I,T): cv2.putText(i,f'{t:.2f}',(6,568),0,.55,(0,0,255),2)
        while len(I)%8: I.append(np.zeros_like(I[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+8]) for k in range(0,len(I),8)]))
    else:
        k,n,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];N=int(END*FPS);a,b=N*k//n,N*(k+1)//n
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();print('done',k)
