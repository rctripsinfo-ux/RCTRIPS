# 100 % original audio: music and all sound effects are synthesized here (no samples, no licences needed). -> public/audio/{music_opening,sfx_opening,mix_opening}.wav
import numpy as np,subprocess,os,json
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));SR=48000;R=np.random.default_rng(7);DUR=14.7333;N=int(DUR*SR)
W=json.load(open('src/words.json'));at=lambda p,n=1:[w['a'] for w in W if w['t'].lower().startswith(p)][n-1]+.25
F,V,H,D,E,Y,NW=at('flights'),at('visa'),at('hotel'),at('daily'),at('exhibition'),at('you’re'),at('new');LAP=at('who')-.1;
def bp(x,a,b,o=2): return sosfilt(butter(o,[a/(SR/2),min(b,SR/2-100)/(SR/2)],'band',output='sos'),x)
def lp(x,a,o=2): return sosfilt(butter(o,a/(SR/2),'low',output='sos'),x)
def hp(x,a,o=2): return sosfilt(butter(o,a/(SR/2),'high',output='sos'),x)
T=lambda d:np.arange(int(d*SR))/SR;nz=lambda d:R.standard_normal(int(d*SR));hz=lambda m:440*2**((m-69)/12)
def put(b,x,t,g=1,pan=0):
    i=int(max(0,t)*SR);x=x[:max(0,b.shape[1]-i)];b[0,i:i+len(x)]+=x*g*np.sqrt((1-pan)/2)*1.41;b[1,i:i+len(x)]+=x*g*np.sqrt((1+pan)/2)*1.41
ir=np.stack([lp(nz(2.2)*np.exp(-T(2.2)*3.0),5200) for _ in(0,1)]);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
def verb(b,g): return b+g*np.stack([fftconvolve(b[c],ir[c])[:b.shape[1]] for c in(0,1)])
# ---- music, 100 bpm: metallic pulse while the worries pile up -> silence -> wide open chord on the red carpet
B=.6;m=np.zeros((2,N))
def pad(ms,d,cut):
    t=T(d);x=np.zeros((2,len(t)))
    for k in ms:
        for c in(0,1):
            for det in(-.07,.05,.11): p=hz(k+det*(1 if c else -1))*t+R.random();x[c]+=2*(p%1)-1
    e=np.clip(t/.5,0,1)*np.clip((d-t)/.6,0,1);return np.stack([lp(x[c]*e,cut) for c in(0,1)])/len(ms)*.12
def pluck(k,d=1.1):
    t=T(d);return (np.sin(2*np.pi*hz(k)*t)+.45*np.sin(4*np.pi*hz(k)*t)*np.exp(-t*5)+.2*np.sin(6.01*np.pi*hz(k)*t)*np.exp(-t*9))*np.exp(-t*4.2)*np.clip(t/.004,0,1)
def bass(k,d): t=T(d);return lp(np.tanh(1.6*np.sin(2*np.pi*hz(k)*t)+.5*np.sin(4*np.pi*hz(k)*t)),420)*np.clip(t/.01,0,1)*np.clip((d-t)/.08,0,1)
def kick(): t=T(.32);return np.sin(2*np.pi*(46*t+34*(1-np.exp(-t*26))/26*2.2))*np.exp(-t*12)
def addp(x,t,g): i=int(t*SR);n=min(x.shape[1],N-i);m[:,i:i+n]+=x[:,:n]*g
def whoosh(d,a,b):
    n=nz(d);t=T(d)/d;o=np.zeros_like(n);K=14
    for k in range(K): c=(k+.5)/K;f=a*(b/a)**c;o+=bp(n,f*.7,f*1.5)*np.exp(-((t-c)/.10)**2)
    return o*np.sin(np.pi*t)**1.2
def click(f=2300): return bp(nz(.03)*np.exp(-T(.03)*190),f*.6,f*1.7)
def keyt(): return bp(nz(.05)*np.exp(-T(.05)*110),900,4200)+.5*lp(nz(.05)*np.exp(-T(.05)*90),500)
def impact(): t=T(.7);return np.sin(2*np.pi*(52*t+20*(1-np.exp(-t*20))/20))*np.exp(-t*7)+.18*bp(nz(.7)*np.exp(-t*22),300,3000)
def paper(): d=.42;t=T(d);return hp(nz(d),1800)*(.4+.6*np.abs(lp(nz(d),30)*9).clip(0,1))*np.sin(np.pi*t/d)**.7
def servo(d,a,b): t=T(d);f=a+(b-a)*np.sin(np.pi*t/d/2);p=np.cumsum(f)/SR;return (np.sin(2*np.pi*p)+.4*np.sin(4*np.pi*p)+.25*bp(nz(d),1500,5000))*np.sin(np.pi*t/d)**.4
def hiss(d=.35): return hp(nz(d),2600)*np.exp(-T(d)*11)
CH=at('china.' ) if 0 else [w['a'] for w in W if w['t'].startswith('CHINAPLAS')][0]+.25;BUT=at('but')-.1;S3=F-.2;S4=V-.1;S5=H-.1;S6=D-.14;S7=E+.02;PULL=E+.72;RED=E+1.02;Y0=Y;CN=[w['a'] for w in W if w['t']=='China'][0]+.25;S9=NW-.16;ME=at('meet');SU=at('suppliers');DI=at('discover');OP=at('opportunities');SLAM=CH-.12
def metal(d=1.1,f=310):
    t=T(d);x=sum(np.sin(2*np.pi*f*r*t+i)*np.exp(-t*(5+2.2*i))/(1+i*.5) for i,r in enumerate((1,2.76,5.4,8.93,11.3)));return x*.35+bp(nz(d)*np.exp(-t*45),900,7000)*.7
def boom(d=1.6,f=40): t=T(d);return np.tanh(1.7*np.sin(2*np.pi*(f*t+46*(1-np.exp(-t*17))/17))*np.exp(-t*3.0))+.25*lp(nz(d)*np.exp(-t*16),1400)
def tom(k): t=T(.5);return np.sin(2*np.pi*(hz(k)*t+16*(1-np.exp(-t*24))/24))*np.exp(-t*9)+.12*bp(nz(.5)*np.exp(-t*50),400,2500)
def rise(d): t=T(d)/d;n=nz(d);return sum(bp(n,300*2**(k*.55),520*2**(k*.55))*np.exp(-((t-(k+.6)/8)/.13)**2) for k in range(8))*t**1.6
addp(pad([38,50,57,62],2.2,520),0,.9);addp(pad([38,50,57,62,65],PULL-BUT+.1,820),BUT,.95)
k=0;tt=BUT
while tt<PULL-.05: put(m,tom([38,38,41,38,36,38,43,41][k%8]),tt,.17 if k%2==0 else .10,(-1)**k*.3);put(m,hp(nz(.04)*np.exp(-T(.04)*90),7000),tt+B/4,.035,.4);tt+=B/2;k+=1
for i,q in enumerate([62,65,69,70,69,65,62,61]*3):
    u=BUT+i*B/2
    if u<PULL-.1: put(m,pluck(q+12,.5),u,.030,(-1)**i*.5)
addp(pad([41,53,60,65,69,72],DUR-RED+.8,3000),RED,1.5)
for i in range(int((DUR-RED)/B)+1):
    u=RED+i*B;put(m,kick(),u,.30);put(m,bass([41,41,38,38,34,34,36,36,41,41,41,41][i%12],B*.85),u,.17);put(m,bp(nz(.18)*np.exp(-T(.18)*26),900,6000),u+B/2,.05)
for i in range(int((DUR-RED)/(B/2))): put(m,pluck([77,81,84,81,77,74,77,81,82,81,77,74,79,76,79,84][i%16],1.5),RED+i*B/2,.055,(-1)**i*.45)
m=verb(m,.34)
# ---- effects, one sound idea per picture
s=np.zeros((2,N))
hum=lp(nz(DUR),160)*.6+.12*np.sin(2*np.pi*50*T(DUR));g=np.interp(T(DUR),[0,.05,SLAM,SLAM+.1,BUT,BUT+.2,DUR],[.16,.2,.26,.05,.06,0,0]);s[0]+=hum*g;s[1]+=np.roll(hum,700)*g
put(s,servo(SLAM+.05,120,330),0,.10,-.2);put(s,hiss(.5),.05,.10,.5)
put(s,boom(1.5,38),SLAM,.95);put(s,metal(1.3,290),SLAM,.55,-.15);put(s,metal(.9,435),SLAM+.015,.25,.3);put(s,hiss(.7),CH+.02,.22,-.4);put(s,hiss(.6),CH+.06,.18,.4);put(s,whoosh(.45,300,4200),CH-.05,.25);put(s,boom(.9,48),CH+.18,.42)
for i in range(26): put(s,click(1800+R.random()*2600),CH+.15+i*.035+R.random()*.03,.035,R.uniform(-.8,.8))
put(s,whoosh(.34,500,5200),BUT-.12,.28);put(s,tom(36),at('who')-.03,.45);put(s,tom(41),at('arrange'),.35);put(s,rise(.45),S3-.3,.5)
d=1.35;t=T(d);jet=(bp(nz(d),120,900)*.9+bp(nz(d),900,5200)*.35)*np.exp(-((t-.62)/.27)**2);pn=jet;put(s,pn,F-.42,.62,-.25);put(s,np.roll(pn,500),F-.40,.5,.3)
put(s,whoosh(.16,400,2600),V-.13,.25);put(s,boom(.8,52),V,.75);put(s,lp(nz(.12)*np.exp(-T(.12)*45),900),V,1.0);put(s,paper(),V+.12,.10)
for i in range(6): put(s,whoosh(.22,500,3000),S5-.02+i*.035,.07,-.6+.24*i);put(s,metal(.35,700+i*70),S5+.20+i*.035,.075,-.6+.24*i);put(s,lp(nz(.08)*np.exp(-T(.08)*50),500),S5+.2+i*.035,.4,-.5+.2*i)
d=S7-S6+.25;t=T(d);u=t/(S7-S6);eng=(np.sin(2*np.pi*np.cumsum(58+34*u)/SR)+.6*np.sin(2*np.pi*np.cumsum(116+68*u)/SR)+.9*lp(nz(d),700))*np.clip(u,0,1.02)**3*np.clip((d-t)/.2,0,1);put(s,eng,S6,.42);put(s,whoosh(.5,250,2600),S7-.32,.5);put(s,whoosh(.35,600,4200),S6-.14,.18)
put(s,boom(.8,46),S7,.45);[put(s,whoosh(.2,700,4800),S7+.03+i*.07,.12,(-1)**i*.6) for i in range(5)]
d=PULL-S7;put(s,sum(np.sin(2*np.pi*np.cumsum(f*(1+.10*T(d)/d))/SR) for f in(311,329,466))*(T(d)/d)**2,S7,.045)                 # the knot tightens
put(s,rise(.42),PULL-.08,.9);st=T(.9);put(s,(np.sin(2*np.pi*98*st)+.5*np.sin(2*np.pi*196*st)+.3*np.sin(2*np.pi*294*st))*np.exp(-st*5),RED-.03,.30);put(s,boom(1.8,41),RED,1.0);put(s,whoosh(.75,2600,260),RED,.38)
cr=bp(nz(DUR),250,1700)*(.6+.4*lp(nz(DUR),3)*20).clip(0,1.4);s+=np.stack([cr,np.roll(cr,3100)])*np.interp(T(DUR),[0,RED,RED+.5,S9-.05,S9+.1,ME-.1,ME+.1,DUR],[0,0,.040,.040,.012,.012,.035,.035])
put(s,boom(1.0,46),CN,.55);put(s,servo(.6,170,520),S9-.05,.12,.4);put(s,whoosh(.4,400,4200),S9-.1,.34);put(s,boom(.8,50),NW+.02,.4);put(s,metal(.8,360),NW+.33,.18,-.2);put(s,hiss(),NW+.36,.12,.3)
put(s,whoosh(.36,500,5200),ME-.18,.3,.4);put(s,whoosh(.36,500,5200),ME-.10,.26,-.4);put(s,boom(.7,50),SU,.4)
for i in range(3): put(s,whoosh(.28,600,5200),DI-.14+i*.05,.2,-.5+.5*i)
for i in range(18): put(s,click(1700+R.random()*2500),DI+.05+i*.03,.03,R.uniform(-.6,.6))
put(s,whoosh(.5,300,5200),OP-.38,.36);put(s,boom(1.6,40),OP,.8)
s=verb(s,.13)
# ---- voice: clean, warm, level; music ducks under it
v=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','public/audio/vo_iapetus.wav','-af','highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2.2,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=140:makeup=2,loudnorm=I=-15.5:TP=-2:LRA=8','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
v=np.r_[np.zeros(int(.25*SR)),v];cut=int(14.62*SR);v=v[:cut].copy();v[-2400:]*=np.linspace(1,0,2400);v=np.pad(v,(0,N))[:N]
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.05,0,1);duck=np.convolve(duck,np.ones(6000)/6000,'same')
fo=np.interp(T(DUR),[0,.15,DUR-.45,DUR],[1,1,1,0]);m*=duck*fo;s*=fo;mix=v+m*.72+s*.34;mix=np.tanh(mix*1.02)
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('rms dB voice',db(v),'music',db(m*.72),'sfx',db(s*.34),'peak',round(np.abs(mix).max(),2))
for n,x in(('music_opening',m*.72),('sfx_opening',s*.34),('mix_opening',mix)): wavfile.write(f'public/audio/{n}.wav',SR,(np.clip(x.T,-1,1)*32767).astype(np.int16))
