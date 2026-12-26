# puts every spoken sentence at the reference video's own start time (pauses absorb differences) -> voice.wav + words.json
import json,wave,numpy as np
L=json.load(open('ren_test/lines.json')); sent=[]; rate=None
for i in range(1,9):
    w=json.load(open(f'voice/ren{i}_cut.words.json'))['words']; f=wave.open(f'voice/ren{i}_cut.wav'); rate=f.getframerate()
    a=np.frombuffer(f.readframes(f.getnframes()),np.int16); p=0
    for l in open(f'ren_test/p{i}.txt').read().strip().split('\n'):
        n=len(l[3:].split()); g=w[p:p+n]; p+=n; s0=g[0]['start']-.04; s1=g[-1]['end']+.06; sent.append((a[int(s0*rate):int(s1*rate)],[(x['text'],x['start']-s0,x['end']-s0) for x in g]))
    assert p==len(w),i
assert len(sent)==len(L); t=0; words=[]; out=[]; drift=[]
out=np.zeros(int(400*rate),np.int16)
for l,(x,g) in zip(L,sent):
    s=max(l['s'],t+.12) if t else l['s']+.05
    out[int(s*rate):int(s*rate)+len(x)]=x; drift.append((round(s-l['s'],2),l['s'],l['t'][:30]))
    words+=[dict(text=a,start=round(s+b,3),end=round(s+c,3)) for a,b,c in g]; t=s+len(x)/rate
out=out[:int((t+2.6)*rate)]
f=wave.open('ren_test/voice.wav','w'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(rate); f.writeframes(out.tobytes()); f.close()
json.dump(dict(words=words,dur=t+2.6),open('ren_test/words.json','w'))
print('end',round(t,1),'max drift',sorted(drift)[-6:],'mean',np.mean([d[0] for d in drift]))
