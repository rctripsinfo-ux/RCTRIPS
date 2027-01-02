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
    b=matte(n,seeds);b[...,:3]*=b[...,3:]/255;o=np.clip(cv2.resize(rim(cv2.copyMakeBorder(b,10,10,10,10,cv2.BORDER_CONSTANT),px=3),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),0,255);o[...,:3]=np.clip(o[...,:3]+.7*(o[...,:3]-cv2.GaussianBlur(o[...,:3],(0,0),2)),0,o[...,3:]);save(n,o) # stored at 2x for close-ups
