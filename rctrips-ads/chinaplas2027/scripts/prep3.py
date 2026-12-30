# v3 pictures: gen3 -> public/img3 (1080x1920), the lifting gripper as its own layer, the upper tie bar as foreground, depth maps
import cv2,numpy as np,onnxruntime as ort,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def load(n):
    i=cv2.imread(f'gen3/{n}.png');k=max(1080/i.shape[1],1920/i.shape[0]);i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);y=(i.shape[0]-1920)//2;x=(i.shape[1]-1080)//2;return i[y:y+1920,x:x+1080]
for n in('k5','k6','k7a','k7b','k1p','k1b','k1a','k3','k4','k2b'):
    if os.path.exists(f'gen3/{n}.png'): cv2.imwrite(f'public/img3/{n}.jpg',load(n),[1,95])
a,p=load('k1b').astype(np.float32),load('k1p').astype(np.float32)
P=np.zeros((1920,1080),np.uint8);cv2.fillPoly(P,[np.int32([(585,520),(830,515),(815,700),(775,745),(752,800),(752,1040),(660,1185),(498,1150),(500,1060),(560,930),(590,830)])],255)
d=cv2.GaussianBlur(np.abs(a-p).max(2),(0,0),1.5);m=((d>16)&(P>0)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((23,23)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));l,lab,st,_=cv2.connectedComponentsWithStats(m);m=(lab==1+np.argmax(st[1:,4])).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),1.3)
cv2.imwrite('public/img3/arm.png',np.dstack([a,m*255]).astype(np.uint8))
B=np.zeros((1920,1080),np.uint8);cv2.fillPoly(B,[np.int32([(0,424),(540,388),(1080,360),(1080,0),(0,0)])],255);U=np.zeros_like(B);cv2.fillPoly(U,[np.int32([(-5,0),(1085,0),(1085,526),(540,546),(-5,570)])],255);cv2.imwrite('public/img3/bar.png',np.dstack([p,cv2.GaussianBlur(U,(0,0),1.1)]).astype(np.uint8))
S=ort.InferenceSession(os.path.expanduser('~/.cache/depth/m.onnx'));IN=S.get_inputs()[0].name
for n in('k1a','k5','k7a','k6','k3','k4'):
    if not os.path.exists(f'public/img3/{n}.jpg'): continue
    i=cv2.imread(f'public/img3/{n}.jpg');x=cv2.resize(i,(518,924),interpolation=cv2.INTER_CUBIC)[...,::-1].astype(np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None];q=np.squeeze(S.run(None,{IN:x})[0]);q=np.clip((q-np.percentile(q,1))/(np.percentile(q,99)-np.percentile(q,1)),0,1);q=cv2.dilate(cv2.resize(q.astype(np.float32),(540,960)),np.ones((5,5)));cv2.imwrite(f'public/img3/{n}_d.png',(cv2.GaussianBlur(q,(0,0),2.4)*255).astype(np.uint8))
S='/tmp/claude-0/-home-user-RCTRIPS/f65a6850-013c-516e-9b3b-e864c19f0b00/scratchpad/';T=np.float32([[1,0,0],[0,1,-130]]);L=cv2.imread('public/img3/arm.png',-1).astype(np.float32);L=cv2.warpAffine(L,T,(1080,1920));q=L[...,3:]/255;o=p*(1-q)+L[...,:3]*q;b=cv2.imread('public/img3/bar.png',-1).astype(np.float32);q=b[...,3:]/255;o=o*(1-q)+b[...,:3]*q;cv2.imwrite(S+'lift.jpg',np.hstack([a,o])[300:1300:1,::1].astype(np.uint8))
