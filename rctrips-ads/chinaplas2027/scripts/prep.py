# gen/*.png -> public/img: green-screen cut-outs (alpha, despill), laptop screen hole + corners, depth maps (Depth Anything V2 small) for the real 2.5D camera
import cv2,numpy as np,onnxruntime as ort,os,json,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S=ort.InferenceSession(os.path.expanduser('~/.cache/depth/m.onnx'));IN=S.get_inputs()[0].name
def depth(i):
    h,w=i.shape[:2];x=cv2.resize(i,(518,924),interpolation=cv2.INTER_CUBIC)[...,::-1].astype(np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
    d=np.squeeze(S.run(None,{IN:x})[0]);d=(d-np.percentile(d,1))/(np.percentile(d,99)-np.percentile(d,1));d=np.clip(d,0,1);d=cv2.resize(d.astype(np.float32),(w//2,h//2));d=cv2.dilate(d,np.ones((5,5)));return (cv2.GaussianBlur(d,(0,0),2.2)*255).astype(np.uint8)
def key(i,erode=1):
    f=i.astype(np.float32);b,g,r=f[...,0],f[...,1],f[...,2];e=g-np.maximum(r,b);a=1-np.clip((e-18)/(95-18),0,1);a=cv2.erode(a,np.ones((2,2))) if erode else a;a=cv2.GaussianBlur(a,(0,0),.6);g2=np.minimum(g,np.maximum(r,b)*1.0+4);o=np.dstack([b,g2,r]);return o,np.clip(a*1.06-.03,0,1)
CUT={'ref','desk','walk','exam','team','plane','coach','back','under','stamp','coachf','up','arm','jaws','thalitop'};meta={}
for n in(sys.argv[1:] or [f[:-4] for f in sorted(os.listdir('gen')) if f.endswith('.png')]):
    i=cv2.imread(f'gen/{n}.png');k=1080/i.shape[1];i=cv2.resize(i,(1080,round(i.shape[0]*k)),interpolation=cv2.INTER_LANCZOS4);y=(i.shape[0]-1920)//2;i=i[max(y,0):max(y,0)+1920];i=cv2.resize(i,(1080,1920)) if i.shape[0]!=1920 else i
    if n in CUT:
        o,a=key(i);o4=np.dstack([np.clip(o,0,255),a*255]).astype(np.uint8);cv2.imwrite(f'public/img/{n}.png',o4)
        if n in('desk','walk','ref'): bg=np.where(a[...,None]>.5,o,o*0+128).astype(np.uint8);cv2.imwrite(f'public/img/{n}_d.png',depth(bg))
        else:
            ys,xs=np.where(a>.5);meta[n]=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())]
    elif n=='laptop':
        o,a=key(i,0);m=(a<.5).astype(np.uint8);l,lab,st,_=cv2.connectedComponentsWithStats(m);q=1+np.argmax(st[1:,4]);m=(lab==q).astype(np.uint8);c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0].astype(float)
        s=c.sum(1);t=c[:,0]-c[:,1];meta['laptop']=[c[s.argmin()].tolist(),c[t.argmax()].tolist(),c[s.argmax()].tolist(),c[t.argmin()].tolist()];cv2.imwrite('public/img/laptop.png',np.dstack([np.clip(o,0,255),a*255]).astype(np.uint8))
    else: cv2.imwrite(f'public/img/{n}.jpg',i,[1,93]);cv2.imwrite(f'public/img/{n}_d.png',depth(i))
    print(n,end=' ',flush=True)
if meta: old=json.load(open('src/boxes.json')) if os.path.exists('src/boxes.json') else {};old.update(meta);json.dump(old,open('src/boxes.json','w'));print(old)
