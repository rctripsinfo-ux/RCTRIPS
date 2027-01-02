# plates for "The Missing Reps": the four pictures at the machine share one machine, one pair of legs and one floor (taken from row_a), so only the upper body, the handle and the plates change.
# The weight stack (equipment, not the man) is lifted as one rigid block. No part of H is bent, stretched or turned.
import cv2,numpy as np,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
rd=lambda n:cv2.imread(f'art/{n}.png').astype(np.float32);A,M,B,PR=[rd(n) for n in('row_a','row_m','row_b','prep')]
def reg(a,b,box,p=14):
    x0,y0,x1,y1=box;t=cv2.cvtColor(a[y0:y1,x0:x1].astype(np.uint8),6);f=cv2.cvtColor(b.astype(np.uint8),6);X,Y=max(0,x0-p),max(0,y0-p);r=cv2.matchTemplate(f[Y:y1+p,X:x1+p],t,5);_,v,_,l=cv2.minMaxLoc(r);return l[0]+X-x0,l[1]+Y-y0,round(v,3)
for n,i in(('m',M),('b',B),('prep',PR)): print(n,'shoe',reg(A,i,(560,1290,740,1440)),'belt',reg(A,i,(45,1085,250,1290)),'tower',reg(A,i,(730,350,930,460)),'seat',reg(A,i,(15,1280,380,1590)))
soft=lambda m,s=4:cv2.GaussianBlur(m,(0,0),s)[...,None]
def box(x0,y0,x1,y1):
    m=np.zeros(A.shape[:2],np.float32);m[y0:y1,x0:x1]=1;return m
# tower without plates
T=A.copy();x0,x1=772,900;rods=A[500:664,x0:x1].copy();rep=np.concatenate([rods,rods[::-1],rods,rods[::-1]])
T[664:925,x0:x1]=rep[:261];T[925:932,x0:x1]=A[931:938,x0:x1]
stk=A[680:928,x0:x1].copy();# collars + twelve plates
ma=np.ones(stk.shape[:2],np.float32);ma[:34]=(stk[:34].max(2)>20) # the dark air beside the collars stays see-through
def scene(I,dy,lowstack=False):
    R=I.copy();# legs, seat, floor, base from picture one
    low=box(0,1290,941,1672);low=np.maximum(low,box(390,1180,941,1672));R=A*soft(low)+R*(1-soft(low))
    if lowstack: tw=box(0,0,0,0)
    else:
        tw=box(722,330,941,958);k=soft(tw,2);t=T.copy();y=680+dy;t[y:y+248,x0:x1]=stk*ma[...,None]+t[y:y+248,x0:x1]*(1-ma[...,None]);R=t*k+R*(1-k)
    return R
P=dict(row_a=scene(A,0),row_m=scene(M,-62),row_b=scene(B,-128),prep=scene(PR,0,True),rest=rd('rest'),rear=rd('rear'),stack=rd('stack'),final=rd('final'))
# rear view shows the end of the pull: the plates there are lifted too
r=P['rear'];a0,a1=748,884;rr=r[548:640,a0:a1].copy();st=r[640:862,a0:a1].copy();r[640:862,a0:a1]=np.concatenate([rr,rr[::-1],rr])[:222];mk=np.ones(st.shape[:2],np.float32);mk[:26]=st[:26].max(2)>20;r[555:777,a0:a1]=st*mk[...,None]+r[555:777,a0:a1]*(1-mk[...,None])
y,x=np.mgrid[0:1920,0:1080].astype(np.float32);f=lambda v,lo,hi:np.clip((v-lo)/(hi-lo),0,1)
for n,a in P.items():
    a=cv2.resize(a,(1080,1919),interpolation=cv2.INTER_LANCZOS4);a=cv2.copyMakeBorder(a,0,1,0,0,cv2.BORDER_REPLICATE);a=a+.45*(a-cv2.GaussianBlur(a,(0,0),2.2));a=np.clip((a-9)*255/246,0,255)
    if n not in('final',):
        l=a.max(2);fl=(1-f(l,58,92))*f(y,1330,1460);e=1-(1-f(y,1740,1900))*f(x,0,110)*(1-f(x,970,1080));e=e*e*(3-2*e);a=a*(1-fl*e)[...,None]
        if n!='rear': a=a*(1-f(y,1880,1919)*.6)[...,None]
    cv2.imwrite(f'cache/{n}.webp',a.clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
j=rd('journal');j=cv2.resize(j,None,fx=1.25,fy=1.25,interpolation=cv2.INTER_CUBIC);cv2.imwrite('cache/journal.webp',j.clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95]);print('journal',j.shape)
h=rd('hand');g=h[...,1]-np.maximum(h[...,0],h[...,2]);al=1-np.clip((g-14)/90,0,1);h[...,1]=np.minimum(h[...,1],np.maximum(h[...,0],h[...,2])+6);al=cv2.GaussianBlur(al,(0,0),.8);ys,xs=np.where(al>.6);i=np.argmin(xs+ys*.9);print('hand',h.shape,'tip',xs[i],ys[i]);cv2.imwrite('cache/hand.webp',np.dstack([h,al*255]).clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
C=[cv2.imread(f'cache/{n}.webp') for n in('prep','row_a','row_m','row_b')];cv2.imwrite('/tmp/claude-0/s/284045664494/scratchpad/pl.jpg',cv2.resize(np.hstack(C),None,fx=.6,fy=.6,interpolation=3))
R=cv2.imread('cache/rear.webp')[600:1500,0:620]
for k in range(0,900,50): cv2.line(R,(0,k),(620,k),(255,255,0),1);cv2.putText(R,str(k+600),(0,k+12),0,.4,(0,255,0),1)
for k in range(0,620,50): cv2.line(R,(k,0),(k,900),(255,255,0),1);cv2.putText(R,str(k),(k,10),0,.4,(0,255,0),1)
cv2.imwrite('/tmp/claude-0/s/284045664494/scratchpad/re.png',cv2.resize(R,None,fx=1.5,fy=1.5))
