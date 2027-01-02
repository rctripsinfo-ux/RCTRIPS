"""Own sounds, computed from formulas (no recordings, no samples): python3 make.py"""
import numpy as np, wave, os
SR=48000; D=os.path.dirname(os.path.abspath(__file__)); R=np.random.default_rng(41)
def save(n,x):
    x=x/np.abs(x).max()*.9; w=wave.open(f'{D}/{n}.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
T=lambda d: np.arange(int(d*SR))/SR
def band(x,f0,f1): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=np.exp(-((np.log(np.maximum(f,1))-np.log((f0*f1)**.5))/np.log(f1/f0))**2*2); return np.fft.irfft(X,len(x))
def modes(t,F): return sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t*d) for i,(f,a,d) in enumerate(F))
# dumbbell plates touching: inharmonic steel modes and a short dull knock
t=T(.7); save('iron',modes(t,[(412,.9,13),(873,.8,11),(1391,.7,12),(2217,.5,16),(3307,.35,21),(4690,.2,28)])+1.3*np.sin(2*np.pi*95*t)*np.exp(-t*30)+.5*R.standard_normal(len(t))*np.exp(-t*170))
# dumbbell put on the ground: heavier, deeper
t=T(.8); save('iron_floor',2.2*np.sin(2*np.pi*(62*t-9*t*t))*np.exp(-t*13)+.45*modes(t,[(388,.9,20),(811,.7,18),(1290,.5,22)])+.7*band(R.standard_normal(len(t)),80,500)*np.exp(-t*28)*4)
# low cinematic hit
t=T(1.5); save('hit_low',np.sin(2*np.pi*(44*t+5*(1-np.exp(-t*16))))*np.exp(-t*3.6)+.5*band(R.standard_normal(len(t)),60,260)*np.exp(-t*9)*3+.12*R.standard_normal(len(t))*np.exp(-t*90))
# tape rewind: chattering band noise with a falling and rising squeal
t=T(.95); f=900+1500*np.abs(np.sin(2*np.pi*1.15*t))+120*np.sin(2*np.pi*23*t); e=np.minimum(1,t/.05)*np.minimum(1,(.95-t)/.10); ch=.55+.45*np.sign(np.sin(2*np.pi*(17*t+9*t*t)))
save('rewind',e*(.5*np.sin(2*np.pi*np.cumsum(f)/SR)*ch+1.6*band(R.standard_normal(len(t)),900,4200)*ch+.5*band(R.standard_normal(len(t)),200,700)))
# panel stop: short paper-like clap with a low body
t=T(.35); save('panel',1.2*np.sin(2*np.pi*110*t)*np.exp(-t*34)+2*band(R.standard_normal(len(t)),500,2600)*np.exp(-t*55))
