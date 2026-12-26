# voice: parts 1-2 = own takes, the rest = one long take (same TTS model) that got faster and louder towards the end:
# every line is slowed to max 200 words/min (atempo keeps the pitch, never sped up) and levelled. -> voice.wav, words.json, map.js
import json,wave,numpy as np,glob,os,subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def src(n):
    w=json.load(open(f'../voice/{n}_cut.words.json'))['words'];f=wave.open(f'../voice/{n}_cut.wav');return w,np.frombuffer(f.readframes(f.getnframes()),np.int16),f.getframerate()
def tempo(x,r,k):
    if k>.985: return x,1.
    b=subprocess.run(['ffmpeg','-loglevel','error','-f','s16le','-ar',str(r),'-ac','1','-i','-','-af',f'atempo={k:.4f}','-f','s16le','-'],input=x.tobytes(),capture_output=True).stdout;y=np.frombuffer(b,np.int16);return y,len(y)/len(x)
first=set();n=0;T=[]
for l in open('script.txt'):
    if l.startswith('['): first.add(n)
    elif l.strip(): T.append(l.strip()[3:]);n+=1
n12=sum(len(open(f'p{i}.txt').read().strip().split('\n')) for i in(1,2));A=src('l15all');P=[src('l15p1'),src('l15p2')];n1=len(open('p1.txt').read().strip().split('\n'))
out=[];words=[];L=[];t=.3;pa=0;pp=[0,0]
for i,s in enumerate(T):
    m=len(s.split())
    if i<n12: j=0 if i<n1 else 1;w,a,r=P[j];g=w[pp[j]:pp[j]+m];pp[j]+=m
    else: w,a,r=A;g=w[pa:pa+m]
    pa+=m;s0=max(0,g[0]['start']-.04);s1=g[-1]['end']+.08;x=a[int(s0*r):int(s1*r)];wpm=m/(s1-s0)*60
    y,k=tempo(x,r,max(.78,min(1,200/wpm)));v=np.abs(y.astype(np.float32));y=np.clip(y*(2700/np.sqrt((v[v>500]**2).mean())),-32000,32000).astype(np.int16)
    if i in first and i: t+=.75
    W=[dict(text=q['text'],start=round((q['start']-s0)*k+t,3),end=round((q['end']-s0)*k+t,3)) for q in g];words+=W;L.append([[q['text'],q['start']] for q in W]+[['$',W[-1]['end']]]);out.append((t,y));t+=len(y)/r+.42
dur=t+2.4;b=np.zeros(int(dur*r),np.int16)
for s,y in out: b[int(s*r):int(s*r)+len(y)]=y
f=wave.open('voice.wav','w');f.setnchannels(1);f.setsampwidth(2);f.setframerate(r);f.writeframes(b.tobytes());f.close()
json.dump(dict(words=words,dur=dur),open('words.json','w'))
art=[os.path.basename(x)[:-4] for x in glob.glob('art/*.png') if 'ref_h' not in x]
open('map.js','w').write('const LINES='+json.dumps(L)+';const ART='+json.dumps(sorted(art))+';const DUR='+str(dur))
print(round(dur,1),'s',round(len(words)/dur*60),'wpm');print('\n'.join(f"{i+1} {l[0][1]:.1f}-{l[-1][1]:.1f} {' '.join(q[0] for q in l[:7])}" for i,l in enumerate(L)))
