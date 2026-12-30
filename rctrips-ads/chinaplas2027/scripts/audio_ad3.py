# FULL AD (51 s). First 14.7 s = approved opening mix, then the score goes on.
# v3 sound: restrained, close to the picture. Original, synthesized here. -> public/audio/{music,sfx,mix}_v3.wav
import numpy as np,subprocess,os,json
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));SR=48000;R=np.random.default_rng(7);DUR=51.0;N=int(DUR*SR)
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
_pad=pad
def pad(ms,d,cut): p=_pad(ms,d,cut);return .65*p+.35*p[::-1]      # keeps left and right equally loud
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
# ---- score: held breath over the machine, a quiet pulse on the desk, opens when the journey starts
s=np.zeros((2,N));CP=[w['a'] for w in W if w['t'].startswith('CHINAPLAS')][0]+.25;BUT=at('but');WHO=at('who');Y=at('you’re');CN=[w['a'] for w in W if w['t']=='China'][0]+.25;EX=at('explore');NW=at('new');ME=at('meet');SU=at('suppliers');DI=at('discover');OP=at('opportunities');DAY=at('daily');SKY=Y-.42;B=60/92
def piano(k,d=2.4): t=T(d);return sum(np.sin(2*np.pi*hz(k)*n*t*(1+.0004*n*n))*np.exp(-t*(1.5+.9*n))/n**1.5 for n in range(1,7))*np.clip(t/.004,0,1)+.03*lp(nz(d)*np.exp(-t*60),1800)
addp(pad([38,50,57,64],BUT+.6,600),0,.9);addp(pad([34,46,53,62,69],SKY-BUT+.7,750),BUT-.1,.85)
i=0;u=BUT
while u<SKY-.2: put(m,bass(34 if (i//4)%2==0 else 36,.30),u,.055);put(m,bp(nz(.05)*np.exp(-T(.05)*80),1500,6000),u+B/2,.020,.3);u+=B/2*1;i+=1
for u,k in((BUT,62),(WHO+.05,65),(F,69),(V,67),(H,65),(DAY,64),(E,62)): put(m,piano(k+12),u,.085,.15)

CHD=[(41,[65,69,72]),(36,[64,67,72]),(38,[62,65,69]),(34,[62,65,70])]
WI=at('with');AN=at('and',2);AN=[w['a'] for w in W if w['t']=='And'][0]+.25;EN=at('enjoy');IN=at('indian');WD=at('with',2);MO=at('more');CP2=[w['a'] for w in W if w['t'].startswith('CHINAPLAS')][1]+.25;YF=[w['a'] for w in W if w['t']=='You'][1]+.25;WE=[w['a'] for w in W if w['t']=='We'][0]+.25;EQ=at('enquire')
PADS=[[41,53,57,60,65,72],[36,52,55,60,64,72],[38,50,57,62,65,69],[34,53,58,62,65,70]]
bar=0
while Y+bar*4*B<DUR-1:
    u0=Y+bar*4*B;warm=AN-.5<u0<WD-1;addp(pad(PADS[bar%4],min(4*B+.7,DUR-u0),1500 if warm else 2400),u0-.25,.85 if warm else 1.0);bar+=1
END=Y+B*round((49.0-Y)/B)
i=0;u=Y
while u<END-.05:
    b,n=CHD[(i//4)%4];put(m,bass(b,B*.9),u,.14);calm=AN-.2<u<WD-.2;put(m,kick(),u,0 if calm else .15);u>=CP2-.4 and i%2==1 and put(m,bp(nz(.16)*np.exp(-T(.16)*26),900,5200),u,.05,.1);put(m,piano(n[i%3]+12),u,.085,(-1)**i*.35);put(m,piano(n[(i+1)%3]+12,1.6),u+B/2,.045,(-1)**i*-.35);put(m,hp(nz(.05)*np.exp(-T(.05)*70),6500),u+B/2,.022,.2);u+=B;i+=1
put(m,bass(29,1.8),END,.16);[put(m,piano(k,3),END+.02*j,.075,(j-2)*.2) for j,k in enumerate((65,69,72,77,81))]
addp(pad([41,53,57,60,65,72],DUR-END+.1,2200),END-.1,.75)
m=verb(m,.42);_lo=np.stack([lp(m[c],220,1) for c in(0,1)]);m=m-_lo+_lo.mean(0)      # low end in the middle
# ---- what you see is what you hear
hum=lp(nz(DUR),170)*.6+.09*np.sin(2*np.pi*50*T(DUR))+.04*np.sin(2*np.pi*150*T(DUR));g=np.interp(T(DUR),[0,.08,CP+.3,BUT-.1,BUT+.2,SKY,SKY+.5,EX-.2,EX+.2,ME,WI-.2,WI+.2,DUR],[.18,.24,.18,.12,0,0,0,0,.10,.05,.05,0,0]);s[0]+=hum*g;s[1]+=np.roll(hum,800)*g
put(s,servo(1.75,96,205),.08,.085,.15);put(s,servo(1.3,190,330),.25,.030,.2);put(s,hiss(.5),.04,.13,-.2);put(s,lp(nz(.12)*np.exp(-T(.12)*45),900),.05,.55)
put(s,boom(1.8,40),CP-.03,.72);put(s,metal(1.1,250),CP-.02,.17,-.2);put(s,hiss(.5),CP+.62,.08,.4);put(s,click(1500),CP+.64,.16,.2)
put(s,whoosh(.5,260,1800),BUT-.38,.20)
for i in range(9): put(s,hp(nz(.09)*np.sin(np.pi*T(.09)/.09),2200),BUT+.15+i*.115+R.random()*.03,.030,.45)       # pen on paper
def drop(t,g=1,p=0): put(s,paper(),t-.17,.055*g,p);put(s,lp(nz(.10)*np.exp(-T(.10)*48),520),t+.06,.75*g,p);put(s,bp(nz(.03)*np.exp(-T(.03)*150),900,3500),t+.06,.16*g,p)
drop(F,1,.1);put(s,hp(nz(.26)*np.sin(np.pi*T(.26)/.26),2400),V-.02,.05,-.1);drop(H,.9);drop(DAY,1.1)
for u in(F-.45,V-.32,H-.32,DAY-.32,E-.1): put(s,whoosh(.42,220,900),u,.09)
d=2.3;t=T(d);jet=(bp(nz(d),90,700)*.9+bp(nz(d),700,3200)*.22)*np.exp(-((t-1.05)/.62)**2);put(s,jet,SKY-.1,.42,-.25);put(s,np.roll(jet,800),SKY-.05,.34,.35);put(s,whoosh(.7,200,2600),SKY-.05,.26);put(s,boom(1.6,42),CN-.06,.55)
cr=bp(nz(DUR),220,1500)*(.6+.4*lp(nz(DUR),3)*20).clip(0,1.4);s+=np.stack([cr,np.roll(cr,3300)])*np.interp(T(DUR),[0,EX-.25,EX+.2,WI-.2,WI+.3,EN-.2,EN+.2,WD-.2,WD+.3,MO,MO+.3,CP2-.3,CP2,EQ-.2,EQ+.3,DUR],[0,0,.040,.040,.010,.010,.030,.030,.022,.022,.034,.034,0,0,.022,0])
put(s,servo(1.1,120,240),EX-.05,.045,.35);put(s,hiss(.4),NW+.45,.06,.4);put(s,lp(nz(.1)*np.exp(-T(.1)*40),420),NW-.02,.5)
for u in(EX-.22,ME-.16,DI-.18): put(s,whoosh(.5,240,1900),u-.04,.19)
put(s,lp(nz(.1)*np.exp(-T(.1)*40),420),SU-.02,.5);put(s,boom(1.5,42),OP-.06,.55)
for u in(WI-.24,AN-.22,EN-.24,IN-.20,WD-.22,MO-.26,CP2-.30,YF-.24,WE-.20,EQ-.26): put(s,whoosh(.5,240,1900),u-.04,.17)
def tick(): t=T(.5);return (np.sin(2*np.pi*hz(84)*t)+.5*np.sin(2*np.pi*hz(91)*t))*np.exp(-t*11)*np.clip(t/.003,0,1)
for j,u in enumerate((at('flights',2),at('visa',2),at('4-star'),at('luxury'))): put(s,hp(nz(.14)*np.sin(np.pi*T(.14)/.14),2200),u+.10,.06,.2);put(s,tick(),u+.34,.055,-.1+.1*j);put(s,lp(nz(.09)*np.exp(-T(.09)*50),600),u+.30,.40)
for u,c in((AN+.40,330),(at('dinner')-.05,420),(at('tour')-.05,420),(at('focusing')-.05,420),(at('fair')-.28,420),(at('journey')-.24,420)): put(s,lp(nz(.1)*np.exp(-T(.1)*40),c),u,.5)
for j in range(5): put(s,metal(.5,1500+230*j),IN+.35+j*.52+.1*R.random(),.012,-.4+.2*j)      # cutlery, far away
put(s,rise(1.0),CP2-1.05,.10);put(s,boom(1.8,40),CP2-.05,.70);put(s,boom(1.5,42),[w['a'] for w in W if w['t'].startswith('2027')][0]+.20,.40);put(s,whoosh(.45,500,2600),at('13th')-.12,.14);put(s,whoosh(.45,500,2600),EQ+.55,.13);put(s,boom(1.6,42),EQ-.05,.45)
s=verb(s,.12)
v=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','public/audio/vo_iapetus.wav','-af','highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2.2,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=140:makeup=2,loudnorm=I=-15.5:TP=-2:LRA=8','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
v=np.r_[np.zeros(int(.25*SR)),v];v=np.pad(v,(0,N))[:N]
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');k=np.convolve(1-.45*np.clip(e/.05,0,1),np.ones(6000)/6000,'same');fo=np.interp(T(DUR),[0,.04,DUR-.9,DUR],[0,1,1,0])
m=m*k*fo*.80;s=s*fo*.40*(1-.25*np.clip(e/.05,0,1));mix=np.tanh((v+m+s)*1.02);db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',db(v),'music',db(m),'sfx',db(s),'peak',round(np.abs(mix).max(),2))
for n,x in(('music_ad_v3',m),('sfx_ad_v3',s),('mix_ad_v3',mix)): wavfile.write(f'public/audio/{n}.wav',SR,(np.clip(x.T,-1,1)*32767).astype(np.int16))
