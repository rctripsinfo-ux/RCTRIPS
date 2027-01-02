"""Score for Short 41 "The Missing Reps", written as code for this film (112 bpm, E minor to G major). python3 score.py -> ../music/library/s41b_training_day.mp3
Bars 1-7 training groove, lighter in bars 6-7, 8-12 brighter, 13-14 resolve, last chord rings. Played by MuseScore General (MIT)."""
import mido,subprocess,random,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));SF=next(f for p in("/usr/share/sounds/sf3/MuseScore_General*","/usr/share/sounds/sf2/MuseScore_General*","/usr/share/sounds/sf2/FluidR3_GM.sf2") for f in sorted(glob.glob(p)))
BPM=112;K=480;ev=[];rnd=random.Random(412)
def n(c,p,b,d,v): t=int(max(0,b*K+rnd.uniform(-6,6)));ev.extend([(t,1,c,p,int(max(1,min(120,v+rnd.uniform(-5,5))))),(t+int(d*K),0,c,p,0)])
PR={0:28,1:33,2:4,3:12,4:48,9:0} # muted guitar, finger bass, electric piano, marimba, strings, drums
Em,C,G,D,Am=(52,55,59),(48,52,55),(55,59,62),(50,54,57),(57,60,64)
def gtr(b,t,v): [n(0,t[i],b+h,.22,v+(12 if h in(0,2.5) else 0)) for h,i in((0,0),(.75,1),(1.5,2),(2,0),(2.5,1),(3.25,2),(3.5,1))]
def bas(b,t,v): r=t[0]-12 if t[0]>49 else t[0]; r=r-12 if r>45 else r; [n(1,p,b+h,d,v) for h,d,p in((0,.9,r),(1.5,.45,r),(2.5,.8,r+7 if r<40 else r),(3.5,.4,r))]
def key(b,t,v): [n(2,p+12,b+h,.7,v) for h in(.5,2.5) for p in t]
def drm(b,lv,fill=0):
    for h in(0,2.5): n(9,36,b+h,.2,88*lv)
    for h in(1,3): n(9,38 if lv>.8 else 37,b+h,.2,70*lv)
    for i in range(8): n(9,70,b+i*.5,.1,(46 if i%2 else 34)*lv)
    if fill: [n(9,p,b+3+i*.25,.2,60+i*7) for i,p in enumerate((45,45,43,43))]
M=[Em,Em,C,D,Em,Am,D, G,D,Em,C,D, C,G]
for i,t in enumerate(M):
    b=i*4;li=i in(5,6);gtr(b,t,50 if li else 62);bas(b,t,70 if li else 84);drm(b,.6 if i==0 or li else 1,i in(6,11))
    if i>1 and not li: key(b,t,46 if i<7 else 54)
    if i>6: [n(4,p+12,b,3.9,44) for p in t]
    if li: [n(4,p,b,3.9,40) for p in t]
for p,b,d in((76,8,.5),(74,8.75,.5),(71,9.5,1),(72,12,.5),(74,12.75,.5),(69,13.5,1),(79,28,.5),(78,28.75,.5),(74,29.5,1.2),(78,32,.5),(74,32.75,.5),(69,33.5,1.2),(79,36,.5),(76,36.75,.5),(71,37.5,1.2),(76,40,.5),(79,40.75,.5),(72,41.5,1),(74,44,.5),(78,44.75,.5),(81,45.5,1.4),(76,48,.75),(79,49,.75),(83,50,1.8),(79,52,2)): n(3,p,b,d,64)
[n(4,p+12,54,5,58) for p in G];[n(2,p+12,54,5,58) for p in G];n(1,43,54,4,84);n(3,83,54,2,60);n(9,36,54,.3,70)
mf=mido.MidiFile(ticks_per_beat=K);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
for c,p in PR.items(): tr.append(mido.Message('program_change',channel=c,program=p))
for c,v,pan in((0,92,40),(1,100,64),(2,84,84),(3,86,74),(4,74,50),(9,84,64)): tr.append(mido.Message('control_change',channel=c,control=7,value=v));tr.append(mido.Message('control_change',channel=c,control=10,value=pan));tr.append(mido.Message('control_change',channel=c,control=91,value=6 if c==1 else 30))
last=0
for t,on,c,p,v in sorted(ev,key=lambda e:(e[0],e[1])): tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=p,velocity=v,time=t-last));last=t
O='../music/library/s41b_training_day';mf.save(O+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','0.6','-r','48000','-F','/tmp/s41b.wav',SF,O+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/s41b.wav','-af','highpass=f=35,equalizer=f=2200:t=q:w=.7:g=-3,acompressor=threshold=-20dB:ratio=2:attack=15:release=200,loudnorm=I=-16:TP=-2:LRA=12','-ar','48000','-b:a','192k',O+'.mp3'],check=True)
