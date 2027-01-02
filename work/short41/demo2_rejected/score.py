"""Score for Short 41, written as code for this film only (16 bars, 117 bpm, D minor to D major). python3 score.py -> ../music/library/s41_set_that_failed.mp3
Bars 1-2 tension, stop for the rewind, 3-4 explanation groove, 5-6 pressure, 7-8 failed set, 9-16 release into the major key. Played by MuseScore General (MIT)."""
import mido,subprocess,random,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));SF=next(f for p in("/usr/share/sounds/sf3/MuseScore_General*","/usr/share/sounds/sf2/MuseScore_General*","/usr/share/sounds/sf2/FluidR3_GM.sf2") for f in sorted(glob.glob(p)))
BPM=117.07;K=480;ev=[];rnd=random.Random(41)
def n(c,p,b,d,v): t=int(max(0,b*K+rnd.uniform(-4,4)));ev.extend([(t,1,c,p,int(max(1,min(122,v+rnd.uniform(-4,4))))),(t+int(d*K),0,c,p,0)])
# channels: 0 short strings, 1 synth bass, 2 horns, 3 long strings, 4 muted guitar, 5 taiko, 9 drums
PR={0:45,1:38,2:60,3:48,4:28,5:116,9:16}
def ost(b0,beats,root,tri,v,step=.5,acc=(0,3,6)):
    for i in range(int(beats/step)): n(0,tri[[0,1,2,1,0,2,1,2][i%8]]+12,b0+i*step,step*.7,v+(16 if i%8 in acc else 0))
def bass(b0,beats,r,v=92,pat=(0,1.5,2,3.5)):
    for bar in range(int(beats/4)):
        for h in pat: n(1,r,b0+bar*4+h,.45,v)
def drums(b0,bars,k,s,h,v=1):
    for b in range(bars):
        for i in range(16):
            if k[i]=='x': n(9,36,b0+b*4+i*.25,.2,104*v)
            if s[i]=='x': n(9,38,b0+b*4+i*.25,.2,90*v)
            if h[i]=='x': n(9,42,b0+b*4+i*.25,.1,(58 if i%4==0 else 44)*v)
Dm=(50,53,57);Bb=(46,50,53);Gm=(43,46,50);A_=(45,49,52);D_=(50,54,57);G_=(43,47,50);Bm=(47,50,54);A2=(45,49,52)
# 1-2: tension, 5.6 beats only, then the tape stops
for h in(0,1.5,3): n(5,45,h,.8,112-h*6)
n(1,38,0,2.6,100);n(1,37,3,2.0,96);[n(3,p,0,5.1,70+i*4) for i,p in enumerate((50,57,62,63))];ost(0,5,38,Dm,72)
for h in(4,4.5,4.75,5): n(5,50,h,.3,88+h*3)
# 3-4: explanation, groove in
for b0,t,r in((8,Dm,38),(12,Bb,34)): ost(b0,4,r,t,64);bass(b0,4,r);[n(4,x-12 if x>50 else x,b0+i*.5,.3,70 if i%2 else 84) for i in range(8) for x in(t[0],t[0]+7)]
drums(8,2,'x.....x...x.....','....x.......x...','x.x.x.x.x.x.x.x.');n(5,45,8,1,110);n(9,49,8,1,62)
# 5-6: pressure, sixteenth notes and horns
for b0,t,r in((16,Gm,31+12),(20,A_,33)): ost(b0,4,r,t,62,.25,(0,3,6));bass(b0,4,r,96,(0,.5,1,1.5,2,2.5,3,3.5));[n(4,x,b0+i*.5,.3,82) for i in range(8) for x in(t[0],t[0]+7)];[n(3,p+12,b0,3.9,58) for p in t]
drums(16,2,'x..x..x.x..x..x.','....x.......x...','xxxxxxxxxxxxxxxx');n(5,45,16,1,108);[n(2,p,b,d,82) for p,b,d in((62,16,1.5),(65,17.5,.5),(67,18,2),(69,20,1.5),(64,21.5,.5),(61,22,2))];[n(5,45+i,23+i*.25,.2,86+i*8) for i in range(4)]
# 7-8: the failed set, half time
for b0,t,r in((24,Dm,38),(28,Bb,34)): [n(3,p+12,b0,3.9,66) for p in t];n(1,r,b0,3.4,100);n(5,45,b0,1,112);n(5,43,b0+2.5,.6,84);ost(b0,4,r,t,52)
# 9-16: release, D major
for b0,t,r in((32,D_,38),(36,G_,31+12),(40,Bm,35),(44,A2,33),(48,D_,38),(52,G_,31+12),(56,A2,33)):
    ost(b0,4,r,t,66);bass(b0,4,r,94);[n(3,p+12,b0,3.9,64) for p in t];[n(4,x,b0+i*.5,.3,66 if i%2 else 80) for i in range(8) for x in(t[0],t[0]+7)]
drums(32,7,'x.....x...x.....','....x.......x...','x.x.x.x.x.x.x.x.');[n(9,49,b,1,70) for b in(32,48)]
[n(2,p,b,d,80) for p,b,d in((66,32,1.5),(69,33.5,.5),(74,34,2),(71,36,2),(69,38,2),(66,40,1.5),(69,41.5,.5),(74,42,2),(73,44,3),(74,48,1.5),(78,49.5,.5),(81,50,2),(79,52,2),(78,54,2),(76,56,3))]
[n(3,p+12,60,5,80) for p in D_];[n(2,p,60,4,90) for p in(62,69,74)];n(1,38,60,4,104);n(5,45,60,2,118);n(9,49,60,2,86)
mf=mido.MidiFile(ticks_per_beat=K);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
for c,p in PR.items(): tr.append(mido.Message('program_change',channel=c,program=p))
for c,v,pan in((0,98,46),(1,92,64),(2,88,78),(3,80,40),(4,70,86),(5,112,64),(9,92,64)): tr.append(mido.Message('control_change',channel=c,control=7,value=v));tr.append(mido.Message('control_change',channel=c,control=10,value=pan));tr.append(mido.Message('control_change',channel=c,control=91,value=8 if c==1 else 38))
last=0
for t,on,c,p,v in sorted(ev,key=lambda e:(e[0],e[1])): tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=p,velocity=v,time=t-last));last=t
O='../music/library/s41_set_that_failed';mf.save(O+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','0.6','-r','48000','-F','/tmp/s41m.wav',SF,O+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/s41m.wav','-af','highpass=f=35,equalizer=f=2200:t=q:w=.7:g=-3,acompressor=threshold=-20dB:ratio=2:attack=15:release=200,loudnorm=I=-16:TP=-2:LRA=12','-ar','48000','-b:a','192k',O+'.mp3'],check=True)
