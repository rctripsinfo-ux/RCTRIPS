import wave,numpy as np,sys
for p in sys.argv[1:]:
    f=wave.open(p);r=f.getframerate();a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(float);F=[]
    for s in range(0,len(a)-2048,4096):
        x=a[s:s+2048]
        if np.sqrt((x**2).mean())<900: continue
        x=x-x.mean();n=len(x);c=np.fft.irfft(np.abs(np.fft.rfft(x,2*n))**2)[:n];lo,hi=int(r/250),int(r/60);k=lo+np.argmax(c[lo:hi])
        if c[k]>.45*c[0]:F.append(r/k)
    print(p[-16:],round(np.percentile(F,25)),round(np.median(F)),round(np.percentile(F,75)))
