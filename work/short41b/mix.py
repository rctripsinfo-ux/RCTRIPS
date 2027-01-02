import json,subprocess,glob,os,numpy as np,wave
SR=48000;D=os.path.expanduser('~/reel-engine-tool/public/library/sfx')
def load(f,x=()):
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,*x,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).copy()
dur=json.load(open('words.json'))['dur'];N=int(dur*SR)
v=load('voice.wav',['-af','loudnorm=I=-15:TP=-1.5:LRA=11'])[:N];v=np.pad(v,(0,N-len(v)))
s=np.zeros(N+SR*4,np.float32);C={};last={}
for n,t,vol in json.load(open('cues.json')):
    if t-last.get(n,-9)<.12: continue
    t=max(t,0)
    if t>=dur-.1: continue
    last[n]=t
    if n not in C:
        f=(glob.glob(f'../sfx/es/{n}.*')+glob.glob(f'../sfx/own/{n}.*')+glob.glob(f'../sfx/{n}.*'))[0];a=load(f);a=a/max(1e-4,np.abs(a).max())
        m=int({'typing':.9,'typing_04':.9,'fire':1.4,'riser':1.0,'counter':1.4,'magic':1.6,'shiver':1.6,'hammer':.45,'click_soft':.25,'pop':.5,'strain_grunt':1.2,'stretch':.8}.get(n,2.0)*SR);a=a[:m].copy();k=min(len(a),int(.12*SR));a[-k:]*=np.linspace(1,0,k);C[n]=a
    i=int(t*SR);a=C[n];e=min(len(s),i+len(a));s[i:e]+=a[:e-i]*vol*.3
s=np.clip(s[:N],-.3,.3)
M='../music/library/s41b_training_day.mp3' # written in code for this film, score.py
m=load(M);m=np.tile(m,int(np.ceil(N/len(m))))[:N];m=m/np.sqrt((m**2).mean())
# the music steps back while somebody speaks (about -21 dB under the voice) and comes up a little in the pauses
w=int(.05*SR);e=np.sqrt(np.convolve(v**2,np.ones(w)/w,'same'));g=np.where(e>.02,.022,.040);k=int(.30*SR);g=np.convolve(np.pad(g,k,'edge'),np.hanning(2*k+1)/np.hanning(2*k+1).sum(),'valid')[:N];m=m*g
f=int(.5*SR);m[:f]*=np.linspace(0,1,f);m[-f:]*=np.linspace(1,0,f)
r=load('../sfx/own/gym_room.wav');r=np.tile(r,int(np.ceil(N/len(r))))[:N];r=r/np.sqrt((r**2).mean())*.010;f=int(.25*SR);r[int(3.5*SR):]*=.35 # quiet gym air, own sound; lower after the bench scene
o=v+s+m+r
w=wave.open('mix.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes());w.close();print(dur,np.abs(v).max(),np.abs(s).max(),len(m)/SR)
