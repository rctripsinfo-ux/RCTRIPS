# 7 takes of the locked voice (no pitch change, no tempo change) -> voice.wav, words.json, map.js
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
P=[src(f'abs{i}') for i in range(1,8)];ln=[len(open(f'p{i}.txt').read().strip().split('\n')) for i in range(1,8)];own=[j for j,q in enumerate(ln) for _ in range(q)];pp=[0]*7
PA=.62;out=[];words=[];L=[];t=.3;CARD=[]
for i,s in enumerate(T):
    m=len(s.split());j=own[i];w,a,r=P[j];g=w[pp[j]:pp[j]+m];pp[j]+=m
    s0=max(0,g[0]['start']-.04);s1=g[-1]['end']+.08;x=a[int(s0*r):int(s1*r)];wpm=m/(s1-s0)*60
    # the voice itself is untouched; the pause after every sentence is at least PA s (as in voice 5)
    k=1;xs=[];add=[0]*m;p=0;ac=0
    for q in range(m-1):
        add[q]=ac
        if g[q]['text'][-1] in '.?!':
            gap=g[q+1]['start']-g[q]['end'];d=max(0,PA-gap)
            if d>0: c=int((g[q]['end']+gap/2-s0)*r);xs+=[x[p:c],np.zeros(int(d*r),np.int16)];p=c;ac+=int(d*r)/r
    add[m-1]=ac;xs.append(x[p:]);y=np.concatenate(xs);v=np.abs(y.astype(np.float32));y=np.clip(y*(2700/np.sqrt((v[v>500]**2).mean())),-32000,32000).astype(np.int16)
    if i in first and i:
        if i<max(first): CARD.append(round(t,2));t+=2.1  # section card, no voice
        else: t+=.5
    W=[dict(text=q['text'],start=round(q['start']-s0+d+t,3),end=round(q['end']-s0+d+t,3)) for q,d in zip(g,add)];words+=W;L.append([[q['text'],q['start']] for q in W]+[['$',W[-1]['end']]]);out.append((t,y));t+=len(y)/r+.42
dur=t+2.4;b=np.zeros(int(dur*r),np.int16)
for s,y in out: b[int(s*r):int(s*r)+len(y)]=y
f=wave.open('voice.wav','w');f.setnchannels(1);f.setsampwidth(2);f.setframerate(r);f.writeframes(b.tobytes());f.close()
json.dump(dict(words=words,dur=dur),open('words.json','w'))
art=[os.path.basename(x)[:-4] for x in glob.glob('art/*.png') if 'ref_h' not in x]
open('map.js','w').write('const LINES='+json.dumps(L)+';const ART='+json.dumps(sorted(art))+';const DUR='+str(dur)+';const CARD='+json.dumps(CARD))
print(round(dur,1),'s',round(len(words)/dur*60),'wpm');print('\n'.join(f"{i+1} {l[0][1]:.1f}-{l[-1][1]:.1f} {' '.join(q[0] for q in l[:7])}" for i,l in enumerate(L)))
