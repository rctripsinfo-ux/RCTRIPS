# pitch to the channel voice (formants kept), long silences inside the take shortened to 0.30 s (speech itself is never sped up)
import json,wave,numpy as np,subprocess,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K=float(os.environ.get('K','0.84'));subprocess.run(['ffmpeg','-loglevel','error','-y','-i','../voice/short30_cut.wav','-af',f'rubberband=pitch={K}:formant=preserved:pitchq=quality','/tmp/s30.wav'],check=True)
f=wave.open('/tmp/s30.wav');r=f.getframerate();a=np.frombuffer(f.readframes(f.getnframes()),np.int16);w=json.load(open('../voice/short30_cut.words.json'))['words']
H=int(.02*r);E=np.array([np.sqrt((a[i:i+H].astype(float)**2).mean()) for i in range(0,len(a)-H,H)]);q=E<max(60,.03*np.percentile(E,95))
cuts=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        d=(j-i)*.02;keep=.15 if i==0 else .30
        if d>keep: cuts.append((i*.02+keep/2,j*.02-keep/2))
        i=j
    else: i+=1
def mp(t): return t-sum(min(t,e)-s for s,e in cuts if t>s)
out=[];p=0
for s,e in cuts: out.append(a[int(p*r):int(s*r)]);p=e
out.append(a[int(p*r):]);x=np.concatenate(out);dur=len(x)/r+.9;b=np.zeros(int(dur*r),np.int16);b[:len(x)]=x
o=wave.open('voice.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(r);o.writeframes(b.tobytes());o.close()
W=[dict(text=z['text'],start=round(mp(z['start']),3),end=round(mp(z['end']),3)) for z in w];json.dump(dict(words=W,dur=dur),open('words.json','w'));L=[];k=0
for l in open('script.txt'):
    n=len(l[3:].split());g=W[k:k+n];k+=n;L.append([[z['text'],z['start']] for z in g]+[['$',g[-1]['end']]])
art=sorted(os.path.basename(z)[:-4] for z in glob.glob('art/*.png') if 'ref_h' not in z);open('map.js','w').write('const LINES='+json.dumps(L)+';const ART='+json.dumps(art)+';const DUR='+str(dur))
print(round(dur,1),'s, silence removed',round(sum(e-s for s,e in cuts),1));[print(' '.join(f'{t}@{s:.1f}' for t,s in l)) for l in L]
