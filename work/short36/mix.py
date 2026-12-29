import json,subprocess,glob,os,numpy as np,wave
SR=48000;D=os.path.expanduser('~/reel-engine-tool/public/library/sfx')
def load(f,x=()):
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,*x,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).copy()
dur=json.load(open('w12.json'))['dur'];N=int(dur*SR)
v=load('voice.wav',['-af','loudnorm=I=-15:TP=-1.5:LRA=11'])[:N];v=np.pad(v,(0,N-len(v)));z=int(11.78*SR);v[z:]*=0;v[z-2400:z]*=np.linspace(1,0,2400)
s=np.zeros(N+SR*4,np.float32);C={};last={}
for n,t,vol in json.load(open('cues.json')):
    if t-last.get(n,-9)<.12: continue
    last[n]=t
    if n not in C:
        f=(glob.glob(f'{D}/{n}.*')+glob.glob(f'../sfx/es/{n}.*')+glob.glob(f'../sfx/{n}.*'))[0];a=load(f);a=a/max(1e-4,np.abs(a).max())
        m=int({'typing':.9,'typing_04':.9,'fire':1.4,'stretch':1.2,'riser':1.0,'counter':1.4,'magic':1.6,'shiver':1.6}.get(n,2.0)*SR);a=a[:m].copy();k=min(len(a),int(.12*SR));a[-k:]*=np.linspace(1,0,k);C[n]=a
    i=int(t*SR);a=C[n];e=min(len(s),i+len(a));s[i:e]+=a[:e-i]*vol*.3
s=np.clip(s[:N],-.3,.3)
m=load('../music/hyper_lillian_thorn.mp3',['-stream_loop','-1'] if 0 else ());m=np.tile(m,int(np.ceil(N/len(m))))[:N];m=m/np.sqrt((m**2).mean())*.0125
f=int(.6*SR);m[:f]*=np.linspace(.4,1,f);m[-f:]*=np.linspace(1,0,f)
o=v+s+m
w=wave.open('mix12.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes());w.close();print(dur,np.abs(v).max(),np.abs(s).max(),len(m)/SR)
