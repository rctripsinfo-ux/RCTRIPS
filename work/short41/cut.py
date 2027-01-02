# sprites for short41: white background out (also enclosed white gaps larger than 150 px), thin light rim; nothing bent. Pictures keep their own frame (+10 px).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../short37'))
from rig import *
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('cache',exist_ok=True)
for n in [x for x in('curl_a','curl_m','curl_b','strain','tired','prep','seat','look') if os.path.exists(f'art/{x}.png')]:
    raw=cv2.imread(f'art/{n}.png')[...,:3];w=(raw.min(2)>246).astype(np.uint8);k,lab,st,ce=cv2.connectedComponentsWithStats(w);H=raw.shape[0]
    # enclosed gaps: pure white, flat and not the letter H on the forehead
    seeds=[]
    for i in range(1,k):
        x,y,ww,hh,a=st[i]
        if a<150 or (x==0 or y==0): continue
        ys,xs=np.where(lab==i);j=np.argmax(cv2.distanceTransform((lab==i).astype(np.uint8),2,3)[ys,xs]);print(n,'gap',(int(xs[j]),int(ys[j])),a);seeds.append((int(xs[j]),int(ys[j])))
    seeds=[s for s in seeds if not(s[1]<H*.30 and raw[max(0,s[1]-45):s[1]+45,max(0,s[0]-45):s[0]+45].reshape(-1,3).mean(0)[2]>150 and n!='x')]
    if n=='curl_b': seeds.append((646,413)) # small gap beside the far wrist
    if n=='tired': seeds.append((578,594)) # gap between waist and far arm
    b=matte(n,seeds);b[...,:3]*=b[...,3:]/255;o=np.clip(cv2.resize(rim(cv2.copyMakeBorder(b,10,10,10,10,cv2.BORDER_CONSTANT),px=1,col=(92,84,78)),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),0,255);o[...,:3]=np.clip(o[...,:3]+.7*(o[...,:3]-cv2.GaussianBlur(o[...,:3],(0,0),2)),0,o[...,3:]);save(n,o) # stored at 2x for close-ups

# biceps of the strain drawing as muscle: the light and shade of the skin drawing are kept and only recoloured, two heads with fibre lines along the arm. The body itself is not touched.
g=cv2.imread('art/strain.png').astype(np.float32);K=8;x0,y0,w,h=255,395,125,115
def smooth(P,N,closed=False):
    P=np.float32(P);n=len(P);c=[]
    for i in range(n if closed else n-1):
        a,b,d,e=(P[(i+k)%n] for k in(-1,0,1,2)) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)])
        for j in range(N): u=j/N;c.append(.5*(2*b+(d-a)*u+(2*a-5*b+4*d-e)*u*u+(3*b-a-3*d+e)*u**3))
    if not closed: c.append(P[-1])
    return np.array(c)
px=lambda c:np.round((c-[x0,y0])*K*16).astype(np.int32)
O=smooth([[281,426],[300,418],[325,412],[345,409],[361,407],[367,420],[368,440],[365,460],[360,477],[348,496],[334,486],[320,481],[304,481],[286,487],[276,489],[271,474],[273,455]],12,True)
m=np.zeros((h*K,w*K),np.float32);cv2.fillPoly(m,[px(O)],1.,cv2.LINE_8,4);m=cv2.GaussianBlur(m,(0,0),2.2)
L=cv2.resize(g[y0:y0+h,x0:x0+w],(w*K,h*K),interpolation=cv2.INTER_CUBIC).mean(2);a,b=np.percentile(L[m>.9],[3,98]);v=np.clip((cv2.GaussianBlur(L,(0,0),3)-a)/(b-a),0,1)
pal=np.float32([[12,10,62],[22,26,128],[30,44,186],[62,96,232],[140,178,255]]);o=np.dstack([np.interp(v,[0,.3,.6,.85,1],pal[:,k]) for k in range(3)])
E0,E1,E2=(smooth(q,20) for q in([[283,420],[272,448],[270,472],[280,496]],[[337,404],[335,432],[323,458],[303,486]],[[362,402],[370,436],[363,474],[340,502]]))
dk=np.zeros(m.shape,np.float32);lt=dk.copy();R=np.random.default_rng(3)
for A,B in((E0,E1),(E1,E2)):
    for f in np.linspace(.05,.95,15):
        t_=np.linspace(0,1,len(A))[:,None];q=f+(.5-f)*.35*(np.abs(2*t_-1)**2.2);c=A*(1-q)+B*q;cv2.polylines(dk,[px(c)],False,float(R.uniform(.35,.75)),2 if R.random()<.7 else 3,cv2.LINE_AA,4);cv2.polylines(lt,[px(c+[.55,0])],False,float(R.uniform(.2,.5)),2,cv2.LINE_AA,4)
gr=np.zeros(m.shape,np.float32);cv2.polylines(gr,[px(E1)],False,1.,9,cv2.LINE_AA,4);gr=cv2.GaussianBlur(gr,(0,0),3)
o=o*(1-.55*dk[...,None]);o=o+(np.float32([150,190,255])-o)*(.38*lt*v)[...,None];o=o*(1-.75*np.clip(gr,0,1)[...,None])
ed=np.clip(m-cv2.GaussianBlur(cv2.erode(m,np.ones((13,13))),(0,0),2),0,1);o=o*(1-.7*ed[...,None])
cv2.imwrite('cache/bic.webp',np.dstack([o,m*255]).clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])

# biceps of the curl_m drawing as muscle: the light and shade of the skin drawing are kept and only recoloured, two heads with fibre lines along the arm. The body itself is not touched.
g=cv2.imread('art/curl_m.png').astype(np.float32);K=8;x0,y0,w,h=270,395,120,135
def smooth(P,N,closed=False):
    P=np.float32(P);n=len(P);c=[]
    for i in range(n if closed else n-1):
        a,b,d,e=(P[(i+k)%n] for k in(-1,0,1,2)) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)])
        for j in range(N): u=j/N;c.append(.5*(2*b+(d-a)*u+(2*a-5*b+4*d-e)*u*u+(3*b-a-3*d+e)*u**3))
    if not closed: c.append(P[-1])
    return np.array(c)
px=lambda c:np.round((c-[x0,y0])*K*16).astype(np.int32)
O=smooth([[299,441],[313,429],[335,418],[350,412],[363,408],[369,425],[369,450],[364,475],[353,499],[338,517],[325,512],[308,509],[294,510],[288,497],[289,475],[295,455]],12,True)
m=np.zeros((h*K,w*K),np.float32);cv2.fillPoly(m,[px(O)],1.,cv2.LINE_8,4);m=cv2.GaussianBlur(m,(0,0),2.2)
L=cv2.resize(g[y0:y0+h,x0:x0+w],(w*K,h*K),interpolation=cv2.INTER_CUBIC).mean(2);a,b=np.percentile(L[m>.9],[3,98]);v=np.clip((cv2.GaussianBlur(L,(0,0),3)-a)/(b-a),0,1)
pal=np.float32([[12,10,62],[22,26,128],[30,44,186],[62,96,232],[140,178,255]]);o=np.dstack([np.interp(v,[0,.3,.6,.85,1],pal[:,k]) for k in range(3)])
E0,E1,E2=(smooth(q,20) for q in([[303,432],[291,462],[286,490],[292,516]],[[340,410],[337,440],[326,472],[304,508]],[[364,404],[371,440],[364,478],[338,522]]))
dk=np.zeros(m.shape,np.float32);lt=dk.copy();R=np.random.default_rng(3)
for A,B in((E0,E1),(E1,E2)):
    for f in np.linspace(.05,.95,15):
        t_=np.linspace(0,1,len(A))[:,None];q=f+(.5-f)*.35*(np.abs(2*t_-1)**2.2);c=A*(1-q)+B*q;cv2.polylines(dk,[px(c)],False,float(R.uniform(.35,.75)),2 if R.random()<.7 else 3,cv2.LINE_AA,4);cv2.polylines(lt,[px(c+[.55,0])],False,float(R.uniform(.2,.5)),2,cv2.LINE_AA,4)
gr=np.zeros(m.shape,np.float32);cv2.polylines(gr,[px(E1)],False,1.,9,cv2.LINE_AA,4);gr=cv2.GaussianBlur(gr,(0,0),3)
o=o*(1-.55*dk[...,None]);o=o+(np.float32([150,190,255])-o)*(.38*lt*v)[...,None];o=o*(1-.75*np.clip(gr,0,1)[...,None])
ed=np.clip(m-cv2.GaussianBlur(cv2.erode(m,np.ones((13,13))),(0,0),2),0,1);o=o*(1-.7*ed[...,None])
cv2.imwrite('cache/bic_m.webp',np.dstack([o,m*255]).clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
