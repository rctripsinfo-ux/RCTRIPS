# joins the voice parts; calm pauses between lines, longer ones before a new chapter -> voice.wav, words.json, map.js (LINES)
import json,wave,numpy as np,glob,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sec=[];first=set();n=0
for l in open('script.txt'):
    if l.startswith('['): first.add(n)
    elif l.strip(): n+=1
out=[];words=[];L=[];t=.35;rate=None;idx=0
P=sorted(glob.glob('p?.txt'))
for i,p in enumerate(P):
    w=json.load(open(f'../voice/l14p{i+1}_cut.words.json'))['words'];f=wave.open(f'../voice/l14p{i+1}_cut.wav');rate=f.getframerate();a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32);v=np.abs(a);a=np.clip(a*(2600/np.sqrt((a[v>500]**2).mean())),-32000,32000).astype(np.int16);k=0
    for l in open(p).read().strip().split('\n'):
        m=len(l[3:].split());g=w[k:k+m];k+=m;s0=max(0,g[0]['start']-.04);s1=g[-1]['end']+.08
        if idx in first and idx: t+=1.1
        x=a[int(s0*rate):int(s1*rate)];out.append((t,x));W=[dict(text=q['text'],start=round(q['start']-s0+t,3),end=round(q['end']-s0+t,3)) for q in g]
        words+=W;L.append([[q['text'],q['start']] for q in W]+[['$',W[-1]['end']]]);t+=len(x)/rate+.5;idx+=1
    assert k==len(w),p
dur=t+2.2;b=np.zeros(int(dur*rate),np.int16)
for s,x in out: b[int(s*rate):int(s*rate)+len(x)]=x
f=wave.open('voice.wav','w');f.setnchannels(1);f.setsampwidth(2);f.setframerate(rate);f.writeframes(b.tobytes());f.close()
json.dump(dict(words=words,dur=dur),open('words.json','w'))
art=[os.path.basename(x)[:-4] for x in glob.glob('art/*.png') if 'ref_h' not in x]
open('map.js','w').write('const LINES='+json.dumps(L)+';const ART='+json.dumps(sorted(art))+';const DUR='+str(dur))
print(round(dur,1));[print(i+1,round(l[0][1],1),' '.join(f"{q[0]}" for q in l)) for i,l in enumerate(L)]
