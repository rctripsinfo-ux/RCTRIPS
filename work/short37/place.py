# original voice untouched (no pitch, no speed); only silences over 0.30 s are shortened
import json,wave,numpy as np,subprocess,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import shutil;shutil.copy('../voice/short37_cut.wav','/tmp/s37.wav')
f=wave.open('/tmp/s37.wav');r=f.getframerate();a=np.frombuffer(f.readframes(f.getnframes()),np.int16);w=json.load(open('../voice/short37_cut.words.json'))['words']
H=int(.02*r);E=np.array([np.sqrt((a[i:i+H].astype(float)**2).mean()) for i in range(0,len(a)-H,H)]);q=E<max(60,.03*np.percentile(E,95))
cuts=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        d=(j-i)*.02;keep=.15 if i==0 else .52
        if d>keep: cuts.append((i*.02+keep/2,j*.02-keep/2))
        i=j
    else: i+=1
def mp(t): return t-sum(min(t,e)-s for s,e in cuts if t>s)
out=[];p=0
for s,e in cuts: out.append(a[int(p*r):int(s*r)]);p=e
out.append(a[int(p*r):]);x=np.concatenate(out);dur=len(x)/r+.95;b=np.zeros(int(dur*r),np.int16);b[:len(x)]=x
o=wave.open('voice.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(r);o.writeframes(b.tobytes());o.close()
W=[dict(text=z['text'],start=round(mp(z['start']),3),end=round(mp(z['end']),3)) for z in w];json.dump(dict(words=W,dur=dur),open('words.json','w'));L=[];k=0
for l in open('script.txt'):
    n=len(l[3:].split());g=W[k:k+n];k+=n;L.append([[z['text'],z['start']] for z in g]+[['$',g[-1]['end']]])
N=81;ART=[f'cache/{n}_{i:02d}.webp' for n in('h_pull','b_pull','h_bench','b_bench') for i in range(N)]+[f'cache/{n}.webp' for n in('h_stand','h_cross','b_stand','arm_skin','arm_in')]+['art/dbl.png']
open('map.js','w').write('const LINES='+json.dumps(L)+';const ART='+json.dumps(ART)+';const NF='+str(N)+';const DUR='+str(dur));print(round(dur,1),'s')
