# 100 % original audio: music and all sound effects are synthesized here (no samples, no licences needed). -> public/audio/{music_demo,sfx_demo,mix_demo}.wav
import numpy as np,subprocess,os,json
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));SR=48000;R=np.random.default_rng(7);DUR=11.0667;N=int(DUR*SR)
W=json.load(open('src/words.json'));at=lambda p,n=1:[w['a'] for w in W if w['t'].lower().startswith(p)][n-1]+.25
F,V,H,D,E,Y,NW=at('flights'),at('visa'),at('hotel'),at('daily'),at('exhibition'),at('you’re'),at('new');LAP=at('who')-.1;HALL=Y-.12;MOULD=NW-.22;ROB=NW+.62
def bp(x,a,b,o=2): return sosfilt(butter(o,[a/(SR/2),min(b,SR/2-100)/(SR/2)],'band',output='sos'),x)
def lp(x,a,o=2): return sosfilt(butter(o,a/(SR/2),'low',output='sos'),x)
def hp(x,a,o=2): return sosfilt(butter(o,a/(SR/2),'high',output='sos'),x)
T=lambda d:np.arange(int(d*SR))/SR;nz=lambda d:R.standard_normal(int(d*SR));hz=lambda m:440*2**((m-69)/12)
def put(b,x,t,g=1,pan=0):
    i=int(max(0,t)*SR);x=x[:max(0,b.shape[1]-i)];b[0,i:i+len(x)]+=x*g*np.sqrt((1-pan)/2)*1.41;b[1,i:i+len(x)]+=x*g*np.sqrt((1+pan)/2)*1.41
ir=np.stack([lp(nz(2.2)*np.exp(-T(2.2)*3.0),5200) for _ in(0,1)]);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
def verb(b,g): return b+g*np.stack([fftconvolve(b[c],ir[c])[:b.shape[1]] for c in(0,1)])
# ---- music, 104 bpm: restrained pulse in D minor for the questions, opens into F major at the exhibition
B=60/104;m=np.zeros((2,N))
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
addp(pad([50,57,62,65],4.3,700),0,1);addp(pad([46,53,58,65],HALL-3.9+.3,900),3.9,1);addp(pad([53,60,65,69,72],DUR-HALL+.6,2600),HALL,1.35)
seq=[62,65,69,65,62,65,70,69]
for i in range(int(HALL/(B/2))): put(m,pluck(seq[i%8]+12,.6),i*B/2,.028+.004*(i%2==0),(-1)**i*.35)
for i in range(int(HALL/B)): put(m,bass(38 if i*B<3.9 else 34,B*.6),i*B,.10);put(m,kick(),i*B,.13)
t0=HALL;q=[65,69,72,77,76,72,69,72]
for i in range(int((DUR-t0)/(B/2))): put(m,pluck(q[i%8]+12,1.4),t0+i*B/2,.05,(-1)**i*.4)
for i in range(int((DUR-t0)/B)+1): put(m,bass(41 if i<3 else 36,B*.8),t0+i*B,.15);put(m,kick(),t0+i*B,.26);put(m,hp(nz(.05)*np.exp(-T(.05)*70),6500),t0+(i+.5)*B,.05,.3)
m=verb(m,.30)
# ---- effects
s=np.zeros((2,N))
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
hum=lp(nz(DUR),190)*.5+.10*np.sin(2*np.pi*50*T(DUR))+.05*np.sin(2*np.pi*100*T(DUR));g=np.interp(T(DUR),[0,.4,LAP,LAP+.1,HALL-.1,HALL+.3,DUR],[.0,.10,.09,.035,.05,.13,.13]);s[0]+=hum*g;s[1]+=np.roll(hum,900)*g
cr=bp(nz(DUR),250,1700)*(.6+.4*lp(nz(DUR),3)*20).clip(0,1.4);s+=np.stack([cr,np.roll(cr,3100)])*np.interp(T(DUR),[0,HALL-.05,HALL+.5,DUR],[0,0,.030,.030])     # hall ambience
for i in range(3): put(s,hiss(.3),.25+i*.85,.030,.5);put(s,lp(nz(.12)*np.exp(-T(.12)*40),300),.2+i*.85,.18,.5)
for i in range(11): put(s,keyt(),LAP+.14+i*.088+R.random()*.03,.10+.05*R.random(),.1)
for i in range(4): put(s,click(1700),LAP+1.07+i*.09,.05)
put(s,paper(),V-.14,.10);put(s,lp(nz(.09)*np.exp(-T(.09)*50),700),V+.18,.35)
for i in range(6): put(s,click(1500+90*i),H-.06+i*.045,.055,-.3+.1*i)
put(s,click(2600),D,.10);put(s,click(1900),D+.62,.12)
for c in(F,V,H,D): put(s,impact(),c-.05,.20)
for c in(LAP,V-.10,H-.10,D-.10): put(s,whoosh(.32,500,5200),c-.18,.15,R.uniform(-.4,.4))
put(s,whoosh(.9,220,6500),HALL-.62,.42);put(s,impact(),HALL,.62)
for i in range(4): put(s,lp(nz(.09)*np.exp(-T(.09)*45),420),HALL+.12+i*.56,.24)
put(s,whoosh(.3,500,5200),MOULD-.16,.16);put(s,servo(.55,210,420),MOULD+.05,.030,-.3);put(s,hiss(),MOULD+.52,.07,-.3);put(s,lp(nz(.15)*np.exp(-T(.15)*30),260),MOULD+.5,.5)
put(s,whoosh(.3,500,5200),ROB-.16,.16);put(s,servo(.7,300,640),ROB+.02,.036,.3)
s=verb(s,.10)
# ---- voice: clean, warm, level; music ducks under it
v=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','public/audio/vo_iapetus.wav','-af','highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2.2,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=140:makeup=2,loudnorm=I=-15.5:TP=-2:LRA=8','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
v=np.r_[np.zeros(int(.25*SR)),v];cut=int((NW+1.17)*SR);v=v[:cut].copy();v[-2400:]*=np.linspace(1,0,2400);v=np.pad(v,(0,N))[:N]
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.05,0,1);duck=np.convolve(duck,np.ones(6000)/6000,'same')
fo=np.interp(T(DUR),[0,.15,DUR-.35,DUR],[0,1,1,0]);m*=duck*fo;s*=fo;mix=v+m*.62+s*.8;mix=np.tanh(mix*1.02)
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('rms dB voice',db(v),'music',db(m*.62),'sfx',db(s*.8),'peak',round(np.abs(mix).max(),2))
for n,x in(('music_demo',m*.62),('sfx_demo',s*.8),('mix_demo',mix)): wavfile.write(f'public/audio/{n}.wav',SR,(np.clip(x.T,-1,1)*32767).astype(np.int16))
