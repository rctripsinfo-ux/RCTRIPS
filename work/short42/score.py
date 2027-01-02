"""Score for Short 42 "Two Weights, One Lesson", written as code for this film (124 bpm, A minor pentatonic groove, lifts to C major). python3 score.py -> ../music/library/s42_two_weights.mp3
Played by MuseScore General (MIT). Confident, light funk groove; a small lift at the research scene, a clear end."""
import mido,subprocess,random,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));SF=next(f for p in("/usr/share/sounds/sf3/MuseScore_General*","/usr/share/sounds/sf2/MuseScore_General*","/usr/share/sounds/sf2/FluidR3_GM.sf2") for f in sorted(glob.glob(p)))
BPM=124;K=480;ev=[];rnd=random.Random(42)
def n(c,p,b,d,v): t=int(max(0,b*K+rnd.uniform(-5,5)));ev.extend([(t,1,c,p,int(max(1,min(120,v+rnd.uniform(-5,5))))),(t+int(d*K),0,c,p,0)])
PR={0:27,1:36,2:16,3:7,4:61,9:16} # clean guitar, slap bass, organ, clavinet, brass, drums
Am,F,G,C,Dm=(57,60,64),(53,57,60),(55,59,62),(60,64,67),(50,53,57)
def bass(b,t,v):
    r=t[0]-24 if t[0]>=50 else t[0]-12
    for h,d,o in((0,.4,0),(.75,.2,0),(1.5,.4,12),(2.25,.2,0),(2.75,.3,7),(3.5,.35,10 if t in(Am,Dm) else 12)): n(1,r+o,b+h,d,v)
def gtr(b,t,v):
    for h in(.5,1.25,1.5,2.5,3.25,3.5): [n(0,p+12,b+h,.14,v) for p in t]
def clav(b,t,v): [n(3,(t[i%3])+(12 if i%4==3 else 0),b+h,.18,v) for i,h in enumerate((0,.75,1,1.75,2.5,3))]
def drm(b,lv,hat=1,fill=0):
    for h in(0,1.75,2.5): n(9,36,b+h,.2,96*lv)
    for h in(1,3): n(9,38,b+h,.2,86*lv)
    for i in range(8 if hat else 0): n(9,42 if i!=7 else 46,b+i*.5,.1,(54 if i%2==0 else 38)*lv)
    if fill: [n(9,p,b+3+i*.25,.2,70+i*8) for i,p in enumerate((38,48,45,43))]
P=[Am,Am,F,G, Am,Am,F,G, C,G,Am,F, C,G, Am,F, C,C]
for i,t in enumerate(P):
    b=i*4;q=i in(4,5) # a little thinner while the effort of the last rep is shown
    bass(b,t,92 if not q else 84);drm(b,.72 if i==0 else .62 if q else 1,i not in(0,),i in(3,7,13))
    if i>0 and not q: gtr(b,t,48)
    if i%2==0 or i>7: clav(b,t,50 if i<8 else 56)
    if i>=8: [n(2,p,b,3.8,38) for p in t]
for p,b,d in((76,31.5,.4),(79,32,.75),(76,33,.5),(74,34,1.2),(74,36,.75),(71,37,.5),(72,38,1.2),(76,40,.75),(72,41,.5),(69,42,1.2),(79,48,.75),(84,49,1.5),(83,52,.75),(79,53,1.5),(76,56,.5),(79,56.75,.5),(81,57.5,1.5)): [n(4,p-o,b,d,58) for o in(0,12)]
[n(c,p,64,3.5,v) for c,p,v in((2,60,50),(2,64,50),(2,67,50),(1,36,92),(4,72,64),(4,60,60),(4,67,60),(9,36,96),(9,49,80))]
mf=mido.MidiFile(ticks_per_beat=K);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
for c,p in PR.items(): tr.append(mido.Message('program_change',channel=c,program=p))
for c,v,pan in((0,70,84),(1,100,64),(2,62,50),(3,74,40),(4,66,72),(9,94,64)): tr.append(mido.Message('control_change',channel=c,control=7,value=v));tr.append(mido.Message('control_change',channel=c,control=10,value=pan));tr.append(mido.Message('control_change',channel=c,control=91,value=6 if c==1 else 26))
last=0
for t,on,c,p,v in sorted((e for e in ev if e[0]<68*K),key=lambda e:(e[0],e[1])): tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=p,velocity=v,time=t-last));last=t
O='../music/library/s42_two_weights';mf.save(O+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','0.6','-r','48000','-F','/tmp/s42m.wav',SF,O+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/s42m.wav','-af','highpass=f=35,equalizer=f=2200:t=q:w=.7:g=-3,acompressor=threshold=-20dB:ratio=2:attack=12:release=180,loudnorm=I=-16:TP=-2:LRA=12','-ar','48000','-b:a','192k',O+'.mp3'],check=True)
