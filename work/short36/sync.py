import json,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','../final/short36_upload.mp4','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
s,_=WhisperModel('base.en',compute_type='int8').transcribe(a,word_timestamps=True);W=[(w.word.strip().lower().strip('.,?!'),w.start) for q in s for w in q.words];print(' '.join(w for w,_ in W))
V=[(q['text'].lower().strip('.,?!'),q['start']) for q in json.load(open('words_full.json'))['words']]
d=difflib.SequenceMatcher(None,[x for x,_ in W],[x for x,_ in V]);e=[abs(W[i+k][1]-V[j+k][1]) for i,j,n in d.get_matching_blocks() for k in range(n)];print(len(e),'of',len(V),'words matched; mean offset',round(float(np.mean(e)),3),'max',round(max(e),3))
