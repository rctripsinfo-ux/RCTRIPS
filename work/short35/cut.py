# cuts the poses out of the sheets and builds the anatomy layers -> art/*.png (no AI images here)
import numpy as np,cv2
from PIL import Image,ImageFilter
from scipy import ndimage as nd
L=lambda n:np.array(Image.open(f'src/{n}.png').convert('RGB')).astype(int)
def save(n,m,a):
    al=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8));im=Image.fromarray(m.astype(np.uint8)).convert('RGBA');im.putalpha(al);bb=im.getbbox();im=im.crop(bb);im.save(f'art/{n}.png');print(n,im.size,bb);return bb
def edge(mask):
    l,_=nd.label(mask);e=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0};return np.isin(l,list(e))
def white(m,holes=0,head=.16):
    w=m.min(2)>236;bg=edge(w)
    if holes:
        l,k=nd.label(w&~bg)
        for i in range(1,k+1):
            q=l==i
            if q.sum()>holes and m[q].mean()>251 and np.where(q)[0].mean()>head*m.shape[0]: bg|=q
    fg=~bg;fg=nd.binary_erosion(fg,iterations=1);l,k=nd.label(fg);s=nd.sum(fg,l,range(1,k+1));return np.isin(l,[i+1 for i in range(k) if s[i]>3000])
for s,a,b,ax,h in(('s_crL','crL0','crL1',0,0),('s_crF','crF0','crF1',0,0),('s_stand','stF','stL',1,150),('s_point','ptF','two',1,150),('s_table','sad','glad',1,0),('s_move','walk','stairs',1,150)):
    m=L(s);f=white(m,h);l,k=nd.label(nd.binary_dilation(f,iterations=2));z=nd.sum(f,l,range(1,k+1));o=sorted(np.argsort(-z)[:2]+1,key=lambda i:nd.center_of_mass(l==i)[0 if ax==0 else 1])
    for n,i in zip((a,b),o): save(n,m,f&(l==i))
m=L('s_food');f=white(m);l,k=nd.label(nd.binary_dilation(f,iterations=3));z=nd.sum(f,l,range(1,k+1));o=np.argsort(-z)[:5]+1;o=sorted(o,key=lambda i:(nd.center_of_mass(l==i)[0]>m.shape[0]/2,nd.center_of_mass(l==i)[1]))
for n,i in zip(('egg','chick','dal','paneer','yog'),o): save(n,m,f&(l==i))
def black(m):
    f=~edge(m.max(2)<42);f=nd.binary_opening(f,iterations=3);l,k=nd.label(f);return nd.binary_erosion(l==1+np.argmax(nd.sum(f,l,range(1,k+1))),iterations=2,border_value=1)
save('meal',L('meal'),black(L('meal')))
t0,t1,tm=L('torso0'),L('torso1'),L('torsom');a=nd.binary_fill_holes(nd.binary_closing(np.pad(black(t0)|black(t1),20,mode='edge'),iterations=12))[20:-20,20:-20];a[1262:1375,46:976]=True;a[1365:,32:994]=True
for n,m in(('t0',t0),('t1',t1),('tm',tm)):
    im=Image.fromarray(m.astype(np.uint8)).convert('RGBA');im.putalpha(Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)));im.save(f'art/{n}.png')
d=np.abs(tm-t0).sum(2)>70;d[:300]=0;d=nd.binary_fill_holes(nd.binary_opening(nd.binary_closing(d,iterations=8),iterations=8));l,k=nd.label(d);d=l==1+np.argmax(nd.sum(d,l,range(1,k+1)))
r=(tm[...,0]-tm[...,1]>85)&(tm[...,0]-tm[...,2]>85);r=nd.binary_closing(r&d,iterations=14);r=nd.binary_fill_holes(nd.binary_opening(r,iterations=10));l,k=nd.label(r);r=l==1+np.argmax(nd.sum(r,l,range(1,k+1)))
c,_=cv2.findContours(r.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=cv2.contourArea);h=np.zeros(r.shape,np.uint8);cv2.drawContours(h,[cv2.convexHull(c)],-1,1,-1);r=(h>0)|(h[:,::-1]>0);c=cv2.convexHull(np.argwhere(r)[:,::-1].astype(np.int32));r=cv2.drawContours(np.zeros(r.shape,np.uint8),[c],-1,1,-1);r=cv2.GaussianBlur(r.astype(np.float32),(0,0),22)>.5;c=max(cv2.findContours(r.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
q=tm.copy();cv2.drawContours(q8:=q.astype(np.uint8).copy(),[cv2.convexHull(c)],-1,(70,18,16),5);save('abs',q8,nd.binary_dilation(r,iterations=3))
# fat layer: soft cream lobules in the belly shape
H,Wd=t0.shape[:2];yy,xx=np.mgrid[:H,:Wd];cx,cy=512,840;e=((np.abs(xx-cx)/415)**2.6+(np.abs(yy-cy)/500)**2.6)<1
rng=np.random.default_rng(4);P=[]
while len(P)<620:
    p=rng.uniform((60,300),(970,1380))
    if all(np.hypot(*(p-z))>26 for z in P):P.append(p)
from scipy.spatial import cKDTree
D,I=cKDTree(P).query(np.c_[xx.ravel(),yy.ravel()],k=2);D=D.reshape(H,Wd,2);g=np.clip((D[...,1]-D[...,0])/16,0,1);sh=np.clip(D[...,0]/40,0,1);rd=np.clip(1-(((xx-cx+70)/520)**2+((yy-cy+120)/640)**2),0,1)
col=np.array([247,214,186])*(.90+.10*rd[...,None])*(1.0-.035*sh[...,None])*(.93+.07*g[...,None]);col=np.clip(col,0,255);ed=e&~nd.binary_erosion(e,iterations=5);col[ed]=(150,100,76);save('fat',col,e)

# lean H who points at his abs: arm of ptF on the lean body of "two"
p,t=[np.array(Image.open(f'art/{n}.png')) for n in('ptF','two')]
po=lambda sh,P:cv2.fillPoly(np.zeros(sh[:2],np.uint8),[np.array(P,np.int32)],1)
O=np.zeros((985,560,4),np.uint8);O[:t.shape[0],21:21+t.shape[1]]=t[:,:539]
O[po(O.shape,[(0,100),(146,100),(149,207),(147,300),(147,338),(158,372),(172,410),(178,500),(0,500)])>0]=0
A=po(p.shape,[(0,190),(100,205),(152,206),(149,300),(150,338),(143,352),(118,388),(135,400),(190,399),(214,414),(258,438),(260,458),(240,461),(205,452),(203,470),(180,484),(150,482),(120,470),(0,480)])>0
O[:p.shape[0],:p.shape[1]][A&(p[...,3]>120)]=p[A&(p[...,3]>120)]
Image.fromarray(O).save('art/ptL.png')
from PIL import ImageDraw
im=Image.open('art/ptL.png');ImageDraw.Draw(im).line([(149,338),(158,372),(172,410),(177,440)],fill=(25,14,10,255),width=4);im.save('art/ptL.png')
# side view with the abs lit red; walking legs
m=np.array(Image.open('art/crL0.png')).astype(float);H,Wd=m.shape[:2];yy,xx=np.mgrid[:H,:Wd];k=np.clip(1.25-(((xx-452)/88)**2+((yy-272)/84)**2),0,1)*np.clip((502-xx)/12,0,1);k=np.clip(k*1.6,0,1)[...,None]
g=m[...,:3].mean(2,keepdims=True)/190;m[...,:3]=m[...,:3]*(1-k)+np.clip(g*np.array([226,58,44]),0,255)*k;m[...,3]*=k[...,0];Image.fromarray(m.astype(np.uint8)).save('art/crLr.png')
# food only (no plate) for the portion scene
f=np.array(Image.open('art/meal.png')).astype(int);h,wd=f.shape[:2];sa=(f[...,:3].max(2)-f[...,:3].min(2)>48)&(f[...,3]>200);sa=nd.binary_opening(sa,iterations=2)
c=cv2.convexHull(np.argwhere(sa)[:,::-1].astype(np.int32));q=cv2.drawContours(np.zeros((h,wd),np.uint8),[c],-1,1,-1);yy,xx=np.mgrid[:h,:wd];q=(cv2.dilate(q,np.ones((25,25),np.uint8))>0)&((((xx-wd/2)/(wd*.455))**2+((yy-h/2)/(h*.45))**2)<1)|sa
f[...,3]=np.minimum(f[...,3],(cv2.GaussianBlur(q.astype(np.float32),(0,0),2)*255).astype(int));Image.fromarray(f.astype(np.uint8)).save('art/food.png')
