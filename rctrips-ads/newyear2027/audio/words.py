import json,subprocess,numpy as np,wave,sys
from faster_whisper import WhisperModel
f=sys.argv[1];a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
s,_=WhisperModel('small.en',compute_type='int8').transcribe(a,word_timestamps=True);W=[(w.word.strip(),round(w.start,2),round(w.end,2)) for q in s for w in q.words];json.dump(W,open('audio/words_raw.json','w'));print(' '.join(f'{w}@{b}' for w,b,e in W))
x=np.sqrt(np.convolve(a**2,np.ones(800)/800,'same'));q=x<.006;i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        if j-i>5000:print('silence',round(i/16000,2),round(j/16000,2))
        i=j
    else:i+=1
