# revision rig: hand, forearm and upper arm are separate RIGID parts (turn only, never stretched); only the skin around the shoulder is soft
# python3 rig2.py h_pull|b_pull N [i i i]
from rig import *
import rig;rig.SW=SW=.90
def cap(r,m,p,a,q,sz,k): # ink line round the outside of a bent elbow, only where nothing else is behind it
    if k<=0: return r
    M=part(np.dstack([np.full(m.shape+(3,),20.,np.float32),np.full(m.shape,255.,np.float32)]),m,p,a,q,sz);free=cv2.GaussianBlur((cv2.erode((r[...,3]<60).astype(np.uint8),np.ones((3,3)))).astype(np.float32),(0,0),1);return M*(free*k)[...,None]
PIV=dict(h=dict(W=V(282,150),rE=44,rW=33,cut=(0,235)),b=dict(W=V(205,112),rE=42,rW=25,cut=(0,205)))
def rot(v,a): c,s=np.cos(a),np.sin(a);return V(c*v[0]-s*v[1],s*v[0]+c*v[1])
def ang(v): return np.arctan2(v[1],v[0])
def part(im,m,p,a,q,size): # premultiplied part turned by a around p, p lands on q
    c,s=np.cos(a),np.sin(a);M=np.float32([[c,-s,q[0]-c*p[0]+s*p[1]],[s,c,q[1]-s*p[0]-c*p[1]]]);b=im.copy();b[...,3]*=m;b[...,:3]*=b[...,3:]/255;return np.clip(cv2.warpAffine(b,M,size,flags=cv2.INTER_CUBIC),0,255)
def solve(S,G,A,W,E0,S0,side):
    "fist grips G and turns a little with the forearm; lengths stay those of the drawing"
    u=np.linalg.norm(S0-E0);f=np.linalg.norm(E0-W);th=0.
    for _ in range(12):
        w=G+rot(W-A,th);E=ik(S,w,u,f,side);fa=(ang(E-w)-ang(E0-W)+np.pi)%(2*np.pi)-np.pi;th=.5*th+.5*np.clip(fa*.45,-.42,.42)
    ua=(ang(E-S)-ang(E0-S0)+np.pi)%(2*np.pi)-np.pi;return w,E,th,fa,ua
def masks(c,s,d):
    im=s['im'];h,w=im.shape[:2];Y,X=np.mgrid[:h,:w].astype(np.float32);P=np.dstack([X,Y]);z=PIV[c];cx=PULL[c]['cx'][0];o=[]
    for sd in(-1,1):
        m=(lambda q:V(q[0],q[1])) if sd<0 else (lambda q:V(2*cx-q[0],q[1]));Sx,E,W=m(d['S']),m(d['E']),m(z['W']);half=(X<cx-60) if sd<0 else (X>cx+60)
        dE,dW=np.hypot(X-E[0],Y-E[1]),np.hypot(X-W[0],Y-W[1]);ax=(E-W)/np.linalg.norm(E-W);t=(P-W)@ax;L=np.linalg.norm(E-W);pr=np.abs((P-W)@V(-ax[1],ax[0]))<(78 if c=='h' else 66);nx=(Sx-E)/np.linalg.norm(Sx-E);tu=(P-E)@nx
        soft=lambda q,r:np.clip((r-q)/6+.5,0,1)
        hand=np.maximum((t<0),soft(dW,z['rW']))*half;fore=np.maximum((t>=0)&(t<=L)&pr,np.maximum(soft(dW,z['rW']),soft(dE,z['rE'])))*half*(Y<E[1]+60);ring=(np.clip((dE-z['rE']+6)/2,0,1)*soft(dE,z['rE'])*(t>L-6)*half).astype(np.float32);o.append(dict(ring=ring,S=Sx,E=E,W=W,G=m(d['H']),hand=hand.astype(np.float32),fore=fore.astype(np.float32),armcut=((t<L)&(pr|(t<-20))&half&(Y<E[1]+40)&(tu<0)&(dE>z['rE'])).astype(np.float32)))
    return o
def pull2(c,p,D,o,M):
    if p>=SW: return pull(c,p,D,o)
    d=D['A'];s=o['A'];A,B=D['A'],D['B'];im=s['im'];cx=D['cx'][0];sz=(W,HH);sh=lambda q:q['S']-V(0,q['by']);S0=sh(A)*(1-p)+sh(B)*p+V(0,B0);G0=V(A['H'][0]*(1-p)+B['H'][0]*p,B0)
    off=V(468-cx,0)+V(0,B0+(A['top']-A['by'])*(1-p)+(B['top']-B['by'])*p-d['top']);mir=lambda q:V(936-q[0],q[1]);sol=[]
    for k,sd in enumerate((-1,1)):
        m=M[k];S1,G=(S0,G0) if sd<0 else (mir(S0),mir(G0));sol.append((S1,G)+solve(S1,G,m['G'],m['W'],m['E'],m['S'],-1 if sd<0 else 1))
    body=np.ones(im.shape[:2],np.float32)
    for m in M: body*=1-np.clip(m['armcut']+0,0,1)
    P,T=mesh(im,body*(im[...,3]>8));Q=(P+off).copy();od=np.zeros(len(P))
    for m,(S1,G,w,E,th,fa,ua),sd in zip(M,sol,(-1,1)):
        half=(P[:,0]<cx) if sd<0 else (P[:,0]>=cx);u=(m['E']-m['S'])/np.linalg.norm(m['E']-m['S']);al=(P-m['S'])@u;wa=sm((al+75)/150)*sm(1-(segd(P,m['S'],m['E'])-78)/45)*sm((np.abs(P[:,0]-cx)-82)/28)
        c_,s_=np.cos(ua*wa),np.sin(ua*wa);v=P-m['S'];turned=np.stack([c_*v[:,0]-s_*v[:,1],s_*v[:,0]+c_*v[:,1]],1)+m['S'];n=turned+off+(S1-(m['S']+off))*wa[:,None];Q[half]=n[half];od[half]=wa[half]
    r=warp(im,body,P,T,Q.astype(np.float32),sz,od);r=over(r,bar(HH,W,B0,12))
    for m,(S1,G,w,E,th,fa,ua) in zip(M,sol): ink=cap(r,m['ring'],m['W'],fa,w,sz,float(np.clip((abs(fa-ua)-.5)/.4,0,1)));r=over(r,part(im,m['fore'],m['W'],fa,w,sz));r=r if ink is r else over(r,ink);r=over(r,part(im,m['hand'],m['G'],th,G,sz))
    return r
# ---------- bench press: plate, fist, forearm and upper arm turn as rigid parts
BP=dict(h=dict(W=V(485,338),rE=46,rW=36,G=V(478,166)),b=dict(W=V(536,238),rE=40,rW=24,G=V(510,129)))
def bench2(c,p,D,o):
    if p>=.97: return bench(c,1.,D,o)
    A,B=D['A'],D['B'];z=BP[c];im=o['A']['im'];sz=D['size'];h,w=im.shape[:2];Y,X=np.mgrid[:h,:w].astype(np.float32);Pt=np.dstack([X,Y]);arm=o['A']['arm'];S0,E0,W0=A['S'],A['E'],z['W'];bv=(B['H']-A['H'])*p
    S1=S0+(B['S']-S0)*p*.6;W1=W0+bv;u,f=np.linalg.norm(S0-E0),np.linalg.norm(E0-W0);E=ik(S1,W1,u,f,1)
    da=lambda a,b:(ang(a)-ang(b)+np.pi)%(2*np.pi)-np.pi;fa,ua=da(E-W1,E0-W0),da(E-S1,E0-S0);ax=(E0-W0)/np.linalg.norm(E0-W0);t=(Pt-W0)@ax;soft=lambda q,r:np.clip((r-q)/6+.5,0,1);dE,dW=np.hypot(X-E0[0],Y-E0[1]),np.hypot(X-W0[0],Y-W0[1])
    hand=arm*np.maximum(t<0,soft(dW,z['rW']));fore=arm*np.maximum((t>=0)&(t<=f),np.maximum(soft(dW,z['rW']),soft(dE,z['rE'])));up=arm*np.maximum(t>f,soft(dE,z['rE']))
    b=o['A']['body'].copy();b[...,:3]*=b[...,3:]/255;r=b
    if 'far' in A: v=bv;F=part(im,o['A']['far'],V(0,0),0.,V(*v),sz);F[(650 if c=='h' else 600):]=0;r=over(F,r)
    r=over(r,part(im,up,S0,ua,S1,sz));ring=(np.clip((dE-z['rE']+6)/2,0,1)*soft(dE,z['rE'])*(t>f-6)).astype(np.float32);ink=cap(r*np.float32([1,1,1,1]) if 0 else over(r*0,part(im,up,S0,ua,S1,sz)),ring,W0,fa,W1,sz,float(np.clip((abs(fa-ua)-.4)/.4,0,1)));r=over(r,part(im,fore,W0,fa,W1,sz));r=over(r,ink) if abs(fa-ua)>.4 else r;r=over(r,part(im,hand,V(0,0),0.,bv,sz));return over(r,part(im,o['A']['plate'],V(0,0),0.,bv,sz))
if __name__=='__main__' and 'bench' in sys.argv[1]:
    n=sys.argv[1];N=int(sys.argv[2]);I=[int(x) for x in sys.argv[3:]] or range(N);D,o=prep_bench(n[0])
    for i in I: save(f'{n}_{i:02d}',rim(bench2(n[0],i/(N-1),D,o)))
elif __name__=='__main__':
    n=sys.argv[1];N=int(sys.argv[2]);I=[int(x) for x in sys.argv[3:]] or range(N);c=n[0];D,o=prep_pull(c);M=masks(c,o['A'],D['A'])
    for i in I: save(f'{n}_{i:02d}',rim(pull2(c,i/(N-1),D,o,M)))
