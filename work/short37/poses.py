# TWO-POSE METHOD (owner 31 Dec): each exercise = 2 untouched drawings, hard switch. a = start (hang / arms locked), b = end (chin over bar / bar on chest).
# only the background is removed and the pull-up bar is redrawn in one steel look; the body is never bent, scaled or moved.  -> cache/<w>_<ex>_a|b.webp
from rig import *
def bodybar(im,cx,hx,y0,y1,inn): # repaint the bar: behind the fists, in front of neck and chest
    W_=im.shape[1];d=np.abs(np.arange(W_)-cx)-abs(cx-hx);band=np.zeros(im.shape[:2],bool);band[y0-1:y1+2]=True;o=im.copy()
    skin=(im[...,2]-im[...,0]>45)&(im[...,3]>200);fist=((d<56)&(d>-inn))[None]&skin;fist=cv2.morphologyEx(fist.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0
    o[band&~fist&(d>-inn-8)[None],3]=0;return o,fist
for c,ks in PULL.items():
    for k,sfx in(('A','a'),('B','b')):
        d=ks[k];im=matte(d['n'],d.get('seeds',()));cx=ks['cx'][k=='B'];y0,y1=d['band'];H,W_=im.shape[:2]
        # real fist centre, measured on the drawing
        row=(im[y0:y1,:,2]-im[y0:y1,:,0]>45).sum(0)>6;xs=np.where(row[:int(cx-95)])[0];hx=(xs.min()+xs.max())/2;xr=np.where(row[int(cx+95):])[0]+int(cx+95);print(d['n'],'fists',xs.min(),xs.max(),xr.min(),xr.max())
        o,f=bodybar(im,cx,hx,y0,y1,56)
        if k=='A': o[y0-1:y1+2,int(cx-130):int(cx+130),3]=0
        off=np.float32([[1,0,468-cx],[0,1,B0-(y0+y1)/2]]);pm=lambda q:np.dstack([q[...,:3]*q[...,3:]/255,q[...,3]]);wp=lambda q:cv2.warpAffine(q,off,(941,HH));b=wp(pm(o));hand=im.copy();hand[...,3]*=f
        save(f'{c}_pull_{sfx}',rim(over(over(b,bar(HH,941,B0,14)),wp(pm(hand)))))
for c,ks in BEN.items():
    A,B=[matte(ks[k]['n'],ks[k]['seeds']) for k in 'AB']
    if c=='h': # same skin tone in both drawings
        g=lambda q:(q[...,3]>250)&(q[...,2]-q[...,0]>45)&(np.arange(q.shape[1])>880)[None];a,b=g(A),g(B);sk=B[...,2]-B[...,0]>25
        for ch in range(3): B[sk,ch]=np.clip(B[sk,ch]+A[a,ch].mean()-B[b,ch].mean(),0,255)
    for q,sfx in((A,'a'),(B,'b')): q=q.copy();q[...,:3]*=q[...,3:]/255;save(f'{c}_bench_{sfx}',rim(q))
