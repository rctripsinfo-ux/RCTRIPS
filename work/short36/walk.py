# articulated front walk: every limb is its own layer with its own mesh; 2 drawings (contact, passing) + their mirror = full cycle
from dense import *
from morph import poly
s2=lambda q,o:[((60+(x-o)/.95),y/.95) for x,y in q]
PG=[dict(al=[(270,250),(225,295),(205,350),(210,390),(222,440),(215,500),(192,560),(192,700),(189,745),(0,760),(0,245)],
 ar=[(530,245),(560,290),(584,350),(578,395),(592,500),(625,545),(655,640),(690,700),(690,880),(815,880),(815,245)],
 ll=[(180,890),(385,900),(392,1000),(407,1080),(404,1120),(420,1250),(434,1350),(432,1430),(425,1482),(250,1484),(180,1000)],
 lr=[(395,900),(395,1000),(408,1090),(410,1130),(423,1250),(436,1330),(433,1400),(432,1550),(600,1552),(650,1000),(650,880)],
 sh=[(180,690),(222,722),(385,742),(560,722),(612,680),(630,745),(660,850),(660,935),(590,905),(520,890),(440,910),(392,960),(385,974),(300,965),(180,945)]),
 dict(al=[(265,250),(222,295),(203,350),(207,395),(218,430),(212,500),(195,550),(183,610),(171,690),(169,900),(167,930),(0,930),(0,245)],
 ar=[(525,245),(560,290),(581,350),(574,400),(566,470),(590,550),(602,600),(613,680),(614,900),(614,935),(760,935),(760,245)],
 ll=[(165,850),(385,850),(392,930),(385,990),(368,1050),(372,1100),(385,1300),(372,1325),(250,1325),(150,1100)],
 lr=[(385,900),(392,960),(388,1000),(400,1100),(385,1250),(400,1350),(395,1532),(560,1532),(640,1000),(640,880)],
 sh=[(165,680),(205,706),(385,722),(570,706),(608,670),(618,750),(618,925),(500,930),(400,925),(385,900),(350,870),(270,850),(190,870),(165,890)])]
AI=[0,1,5,6,7,8,9,10,11];LI=[12,13,14,15,16,17,18,19];SI=[4,12]
from scipy import ndimage as nd
def big(a):
    l,k=nd.label(nd.binary_opening(a>.3,iterations=3));z=nd.sum(a,l,range(1,k+1));return a*cv2.GaussianBlur(nd.binary_dilation(l==1+np.argmax(z),iterations=4).astype(np.float32),(0,0),1)
SM=[([(270,250),(205,350),(210,395)],[(530,250),(584,350),(578,395)]),([(265,250),(203,350),(207,395)],[(525,250),(581,350),(574,395)])]
def build():
    src=[]
    for i,n in enumerate(('w0','w1')):
        im=RD(n).astype(np.float32);a=matte(im);sm=cv2.GaussianBlur(im,(0,0),1.5);a=a*(1-cv2.GaussianBlur(((yy>1470)&(sm[...,0]>sm[...,2]+9)&(sm.max(2)>95)).astype(np.float32),(0,0),.8));h,l,r,c=[wc(q,i) for q in WP];P={k:big(poly(s2(v,0),.8)*a) for k,v in PG[i].items()}
        hem=np.array(s2([(195,940),(385,968),(620,900)] if i==0 else [(178,880),(385,935),(603,900)],0))
        pt=dict(al=np.r_[l[AI],s2(SM[i][0],0)],ar=np.r_[r[AI],s2(SM[i][1],0)],ll=l[LI],lr=r[LI],sh=np.r_[l[SI],r[SI],c[1:],hem])
        parts={k:(layer(im,P[k]),pt[k]) for k in P};src.append(parts)
        if i==0:
            er=lambda q:cv2.GaussianBlur(cv2.erode(q,np.ones((23,23))),(0,0),1);cut=np.maximum.reduce([er(P['al']),er(P['ar']),P['ll'],P['lr'],np.roll(P['sh'],20,0)]);cut=np.maximum(cut,(yy>765/.95));cut=np.maximum(cut,(yy>690/.95)&((xx<60+222/.95)|(xx>60+584/.95)));cut=np.maximum(cut,np.maximum(P['al'],P['ar'])*((yy<290/.95)&((xx<60+232/.95)|(xx>60+568/.95))|(xx<60+150/.95)|(xx>60+640/.95)|(yy>470/.95)));tor=layer(im,np.clip(a-cut,0,1))
        off=wc(WP[3],0)[1]-c[1]
        for k in('ll','lr','sh'): parts[k]=(parts[k][0],parts[k][1],off)
    fl=lambda p:{b:((p[a][0][:,::-1].copy(),np.c_[W-1-p[a][1][:,0],p[a][1][:,1]])+(((np.float32([-p[a][2][0],p[a][2][1]])),) if len(p[a])>2 else ())) for a,b in(('al','ar'),('ar','al'),('ll','lr'),('lr','ll'),('sh','sh'))}
    m=[src[0],src[1],fl(src[0]),fl(src[1])]
    cx=wc(WP[3],0)[1][0];sx=2*cx-(W-1)                                  # the mirrored drawing keeps the belt in place
    for q in m[2:]:
        for k in q: q[k]=q[k]+(('m',sx),)
        lg=q['ll'][1],q['lr'][1]
        for g in lg: g[[6,7]]=g[[7,6]]
        s=q['sh'][1];s[:]=s[[2,3,0,1,4,5,8,7,6]]
    return tor,m
SH0=dict(al=np.array(s2(SM[0][0],0)),ar=np.array(s2(SM[0][1],0)))
def pose(tor,m,ph):
    """ph 0..4: contact, passing, mirrored contact, mirrored passing -> RGBA + body bob"""
    k=int(ph)%4;u=ph-int(ph);A,B=m[k],m[(k+1)%4];out=np.zeros((H,W,4),np.float32);ov=lambda d,s:d*(1-np.clip(s[...,3:],0,1))+s
    def pos(e):
        p=e[1].copy();o=[x for x in e[2:] if isinstance(x,np.ndarray)];p=p+(o[0] if o else 0);p[:,0]+=e[-1][1] if isinstance(e[-1],tuple) else 0;return p
    def part(n):
        a,b=A[n],B[n];pa,pb=pos(a),pos(b);v=u if n!='sh' else u;d=pa*(1-v)+pb*v;d=np.r_[d[:-3],SH0[n]] if n in SH0 else d;s=a if u<.5 else b;M=wmap(d,s[1]);return cv2.remap(s[0],M[...,0],M[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    first=('ll','lr') if k in(3,0) else ('lr','ll')
    if k in(1,2): first=('lr','ll') 
    for n in first: out=ov(out,part(n))
    out=ov(ov(out,tor),part('sh'))
    for n in('al','ar'): out=ov(out,part(n))
    al=out[...,3]>.6;ho=nd.binary_fill_holes(al)&~al;l,k_=nd.label(ho)
    if k_:
        z=nd.sum(ho,l,range(1,k_+1));ho=np.isin(l,[i+1 for i in range(k_) if z[i]<700]);ho=nd.binary_dilation(ho,iterations=2);w_=al&~ho;b1=cv2.GaussianBlur(out*w_[...,None],(0,0),4)/np.maximum(cv2.GaussianBlur(w_.astype(np.float32),(0,0),4),1e-3)[...,None];b1[...,3]=1;out=np.where(ho[...,None],b1,out).astype(np.float32)
    bob=-21*np.sin(np.pi*((ph%2)/2));return out,bob
if __name__=='__main__':
    tor,m=build();S='/tmp/claude-0/-home-user-RCTRIPS/f65a6850-013c-516e-9b3b-e864c19f0b00/scratchpad/';o=[];G=np.float32([90,200,90])
    for ph in(0,.3,.49,.51,.75,1,1.25,1.49,1.51,1.75,2,2.5,3,3.5):
        z,b=pose(tor,m,ph);z=z[...,:3]+G*(1-np.clip(z[...,3:],0,1));o.append(cv2.resize(np.clip(z,0,255).astype(np.uint8),(360,640),interpolation=cv2.INTER_AREA))
    cv2.imwrite(S+'tw.jpg',np.vstack([np.hstack(o[:7]),np.hstack(o[7:])]))
