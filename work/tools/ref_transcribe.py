import sys, glob, os, json
from faster_whisper import WhisperModel
m = WhisperModel("base.en", device="cpu", compute_type="int8", cpu_threads=2)
D = sys.argv[1]
for f in sorted(glob.glob(f"{D}/raw/Y*.mp4")):
    n = os.path.basename(f)[:-4]; out = f"{D}/tx/{n}.json"
    if os.path.exists(out): continue
    import subprocess, numpy as np
    a = np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, word_timestamps=False, vad_filter=True)
    json.dump([dict(s=round(s.start, 1), e=round(s.end, 1), t=s.text.strip()) for s in segs], open(out, "w"))
    print(n, flush=True)
print("TX DONE")
