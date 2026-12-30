import sys,subprocess,json,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('base.en',compute_type='int8')
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(a,word_timestamps=True);W=[(w.word.strip(),round(float(w.start),2),round(float(w.end),2)) for q in s for w in q.words]
    P=[]
    for i in range(0,len(a)-1024,1600):
        x=a[i:i+1024]*np.hanning(1024)
        if np.sqrt((x**2).mean())<.01: continue
        c=np.correlate(x,x,'full')[1023:];l=50+np.argmax(c[50:230]);P.append(16000/l) if c[l]>.4*c[0] else 0
    print('==',f,round(len(a)/16000,1),'s, median pitch',round(float(np.median(P))),'Hz\n',' '.join(w for w,_,_ in W));json.dump(W,open(f.replace('.wav','.asr.json'),'w'))
