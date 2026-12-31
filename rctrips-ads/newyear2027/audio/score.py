# original orchestral score for the film (62.5 s, 96 bpm, D major), written note by note -> MIDI -> real instrument samples (MuseScore General, MIT licence) -> hall reverb
import mido,subprocess,numpy as np,soundfile as sf,os,random
os.chdir(os.path.dirname(os.path.abspath(__file__)));SR=48000;BPM=96;B=60/BPM;BAR=4*B;DUR=62.5+2.5;SF='/usr/share/sounds/sf2/MuseScore_General_Full.sf2';random.seed(4)
N=lambda s:dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[s[0]]+(1 if '#' in s else -1 if 'b' in s else 0)+12*(int(s[-1])+1)
# harmony per bar (0-24), roots and voicings
CH=dict(D=['D','F#','A'],A=['A','C#','E'],Bm=['B','D','F#'],G=['G','B','D'],Em=['E','G','B'],Fsm=['F#','A','C#'],A7=['A','C#','E','G'],Gm=['G','Bb','D'],DF=['F#','A','D'],Bb=['Bb','D','F'],C=['C','E','G'])
PROG=['D','G', 'Bm','G','D','A', 'Bm','G','D','A', 'Bb','C', 'G','D','Bm','A', 'Em','G','A', 'D','A','Bm','G', 'A','D']
#      A(0-2)     B(2-5.5)          C(5.5-8)   D(8-10)  E(10-14)            F(14-17)       G(17-22.5)          H
T={}
def note(tr,p,t,d,v): T.setdefault(tr,[]).append((p if isinstance(p,int) else N(p),t*B,d*B,int(max(1,min(127,v)))))
def pcs(c): return [dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[x[0]]+(1 if '#' in x else -1 if 'b' in x else 0) for x in CH[c]]
def voic(c,lo,n): # n chord tones upward from midi note lo
    o=[];p=lo
    while len(o)<n:
        if p%12 in pcs(c): o.append(p)
        p+=1
    return o
def root(c,lo): r=pcs(c)[0];p=lo;return p+(r-p)%12
E_=lambda K,b: np.interp(b,[k[0] for k in K],[k[1] for k in K])
dyn=lambda b:E_([(0,.62),(1.6,.8),(2,.62),(5,.80),(5.5,.72),(8,.92),(9.9,1),(10,.40),(12,.46),(14,.55),(15.5,.72),(17,.62),(18,.78),(19,1.0),(22.4,1.08),(22.5,1.0),(25,.9)],b)
for b,c in enumerate(PROG):
    t=b*4;d=dyn(b);low=root(c,34);emo=10<=b<14
    # sustained strings, horns, basses
    for p in voic(c,50,3): note('strl',p,t,4.05,d*78)
    for p in voic(c,62,3): note('strh',p,t,4.05,d*70)
    note('bass',low if low<44 else low-12,t,4,d*88);note('cello',low+12,t,4.02,d*80)
    if b in(0,1,5,6,7,8,9,17,18,19,20,21,22,23,24):
        for p in voic(c,53,2): note('horn',p,t,4,d*74)
    if b>=8 and b<10 or b>=19:
        for p in voic(c,58,3): note('brass',p,t,3.9,d*84)
        note('tuba',low if low<44 else low-12,t,3.9,d*84)
    if 14<=b<17 or b>=19:
        for p in voic(c,60,3): note('choir',p,t,4.05,d*66)
    # ostinato: spiccato strings, the engine of the journey
    if (2<=b<10) or 18<=b<23:
        v=voic(c,57,5);pat=[0,2,1,2,3,2,1,2] if b%2==0 else [0,2,3,2,4,2,3,2]
        for i in range(16):
            p=v[pat[i%8]]+(12 if i>=8 and b>=6 else 0);note('spic',p,t+i*.25,.2,d*(92 if i%4==0 else 70)+random.randint(-5,5))
        for i in range(8): note('spicl',root(c,45)+(0 if i%4<3 else 7),t+i*.5,.35,d*(94 if i%2==0 else 72))
    # piano
    if b<2 or emo or b in(14,15,16,17):
        v=voic(c,62,5);seq=[0,2,4,3,1,2,4,2]
        for i in range(8): note('piano',v[seq[i]],t+i*.5,.9,(64 if emo else 72)*(.9+.2*(i%4==0))+random.randint(-4,4))
        note('piano',low+12,t,3.8,64);note('piano',low,t,3.8,56)
    if b in(0,1,16,18,22): # harp sweep into the next bar
        for i,p in enumerate(voic(PROG[min(24,b+1)],62,10)): note('harp',p,t+3+i*.1,1.2,58+i*4)
    # percussion
    if 2<=b<10 or 18<=b<23:
        big=b>=8
        for q,vv in((0,110),(1.5,76),(2.5,88),(3.5,70)): note('taiko',[41,43,45,41][int(q)%4],t+q,.6,d*vv)
        for i in range(16): note('shaker',70,t+i*.25,.1,(52 if i%4==0 else 32)*d)
        if big or b>=19:
            for q in(1,3): note('snare',38,t+q,.3,d*74)
            for i in range(8): note('taiko',36,t+i*.5,.3,d*(96 if i%2==0 else 60))
# main theme: rising fourth and stepwise answer = a journey that goes on
TH=[(0,'D5',1.5),(1.5,'A5',.5),(2,'G5',1),(3,'F#5',1),(4,'E5',1.5),(5.5,'F#5',.5),(6,'D5',2)]
def theme(tr,b0,oc,v,notes): 
    for t,p,d in notes: note(tr,N(p)+12*oc,b0*4+t,d*1.03,v)
theme('vln',2,0,78,[(0,'F#5',1.5),(1.5,'B5',.5),(2,'A5',1),(3,'F#5',1),(4,'G5',3),(7,'A5',1),(8,'A5',1.5),(9.5,'D6',.5),(10,'C#6',1),(11,'A5',1),(12,'E5',2)])
theme('hornm',5.5,-1,92,[(0,'E5',2),(2,'B4',1.5),(3.5,'F#5',.5),(4,'F#5',2),(6,'D5',2),(8,'G5',1.5),(9.5,'A5',.5)])
theme('trp',8,0,96,[(0,'D5',.75),(.75,'E5',.25),(1,'F#5',1),(2,'A5',2),(4,'A5',.75),(4.75,'B5',.25),(5,'C#6',1),(6,'E5',2)]);theme('hornm',8,-1,100,[(0,'D5',2),(2,'A5',2),(4,'C#5',2),(6,'E5',2)])
theme('solo',10,-1,84,[(0,'F5',2),(2,'D5',1),(3,'Bb4',1),(4,'G5',2),(6,'E5',2),(8,'D5',1.5),(9.5,'G5',.5),(10,'B5',2),(12,'A5',3),(15,'F#5',1),(16,'D5',2),(18,'C#5',1),(19,'D5',1),(20,'E5',4)])
theme('vln',14,0,76,[(0,'B4',1.5),(1.5,'D5',.5),(2,'F#5',2),(4,'E5',1.5),(5.5,'A5',.5),(6,'C#6',2),(8,'B5',3),(11,'E6',1)])
# finale: theme in full violins, trumpets, horns
FI=[(0,'A5',1.5),(1.5,'D6',.5),(2,'D6',1.5),(3.5,'E6',.5),(4,'C#6',1.5),(5.5,'A5',.5),(6,'E5',2)];FJ=[(0,'D6',1.5),(1.5,'F#6',.5),(2,'F#6',1),(3,'E6',1),(4,'D6',1.5),(5.5,'B5',.5),(6,'G5',2)]
theme('hornm',17,-1,80,[(0,'D5',1.5),(1.5,'G5',.5),(2,'B5',2),(4,'A5',3)])
for tr,o,v in(('vln',0,108),('trp',-1,100),('hornm',-2,108),('vla',-1,96)): theme(tr,19,o,v,FI);theme(tr,21,o,v,FJ)
theme('vln',23,0,104,[(0,'C#6',1),(1,'E6',1),(2,'A6',2)]);theme('trp',23,-1,100,[(0,'E5',1),(1,'A5',1),(2,'C#6',2)])
for p in(38,50,57,62,66,69,74,78,81,86): 
    for tr,v in(('strh' if p>60 else 'strl',92),('brass' if 50<p<75 else 'bass',88)): note(tr,p,96,4.6,v)
for p in(62,66,69,74): note('choir',p,96,5,86)
# cymbals, impacts
for t,v in((0,118),(8,96),(22,100),(32,120),(40,70),(68,96),(76,127),(84,112),(92,120),(96,124)): note('crash',49,t,3,v);note('bd',36,t,2,v)
for t in(6,20,30,64,73.5,90.5): # suspended cymbal and timpani swells
    for i in range(16): note('timp',38 if t not in(20,) else 45,t+i*.125,.2,20+i*5.5)
PRG=dict(strl=48,strh=48,bass=43,cello=42,horn=60,brass=61,tuba=58,choir=52,spic=45,spicl=45,piano=0,harp=46,vln=48,vla=41,hornm=60,trp=56,solo=42,timp=47,taiko=116)
DR=dict(shaker=0,snare=48,crash=48,bd=48);MIX=dict(strl=(-4,-.35),strh=(-4,.25),bass=(-3,.3),cello=(-4,.25),horn=(-6,-.3),brass=(-5,.2),tuba=(-7,.3),choir=(-5,0),spic=(-1,-.35),spicl=(-2,.3),piano=(-3,-.1),harp=(-3,.4),vln=(0,-.2),vla=(-5,.1),hornm=(-3,-.25),trp=(-6,.25),solo=(1,.05),timp=(-3,.1),taiko=(-2,0),shaker=(-15,.3),snare=(-9,0),crash=(-8,0),bd=(-2,0))
os.makedirs('/tmp/stems',exist_ok=True);jobs=[]
for tr,ns in T.items():
    m=mido.MidiFile(ticks_per_beat=960);k=mido.MidiTrack();m.tracks.append(k);k.append(mido.MetaMessage('set_tempo',tempo=int(60e6/BPM)));ch=9 if tr in DR else 0;ev=[]
    k.append(mido.Message('program_change',channel=ch,program=DR.get(tr,PRG.get(tr,0)),time=0))
    for p,t,d,v in ns: j=random.uniform(0,.012);ev+=[(t+j,1,p,v),(t+j+d,0,p,0)]
    ev.sort(key=lambda e:(e[0],e[1]));last=0
    for t,on,p,v in ev: tk=int(t/B*960);k.append(mido.Message('note_on',channel=ch,note=p,velocity=v,time=tk-last));last=tk
    m.save(f'/tmp/stems/{tr}.mid');jobs.append(subprocess.Popen(['fluidsynth','-ni','-q','-r',str(SR),'-R','0','-C','0','-g','.6','-F',f'/tmp/stems/{tr}.wav',SF,f'/tmp/stems/{tr}.mid'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL))
    if len(jobs)>=3: [j.wait() for j in jobs];jobs=[]
[j.wait() for j in jobs]
L=int(DUR*SR);mix=np.zeros((L,2));dry=np.zeros((L,2))
for tr in T:
    a,_=sf.read(f'/tmp/stems/{tr}.wav');a=a[:L];a=np.pad(a,((0,L-len(a)),(0,0)));db,pn=MIX[tr];r=np.sqrt((a**2).mean()+1e-12);a=a*10**(db/20);a=np.stack([a[:,0]*min(1,1-pn),a[:,1]*min(1,1+pn)],1);print(tr,round(20*np.log10(r),1),end=' ')
    # breathing dynamics for sustained groups: swell towards every second bar
    if tr in('strl','strh','choir','horn','cello'): tt=np.arange(L)/SR;a*=(.82+.18*np.sin(np.pi*((tt/(2*BAR))%1)))[:,None]
    mix+=a
from scipy.signal import fftconvolve,butter,sosfilt
g=np.random.default_rng(2);n=int(3.0*SR);t=np.arange(n)/SR;ir=np.stack([g.standard_normal(n),g.standard_normal(n)],1)*np.exp(-t*2.3)[:,None];ir=sosfilt(butter(2,[170/(SR/2),6500/(SR/2)],'band',output='sos'),ir,axis=0);ir[:int(.018*SR)]=0;ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(mix[:,c],ir[:,c])[:L] for c in(0,1)],1);o=mix+.42*wet
lo=sosfilt(butter(1,150/(SR/2),'low',output='sos'),o,axis=0);o=o-lo+lo.mean(1,keepdims=True);o/=np.abs(o).max()/.9;sf.write('music.wav',o,SR);print('\nok',DUR);[print(round(i*BAR,1),round(20*np.log10(np.sqrt((o[int(i*BAR*SR):int((i+1)*BAR*SR)]**2).mean())+1e-9),1),end=' | ') for i in range(25)]
