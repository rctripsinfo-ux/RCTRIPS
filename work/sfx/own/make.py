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
# empty gym, far away: low room tone, slow air, two distant plates
t=T(9.0);n=R.standard_normal(len(t));x=band(n,50,160)*2.2+band(R.standard_normal(len(t)),220,900)*.5*(1+.3*np.sin(2*np.pi*.19*t))
for at,v in((2.9,.5),(6.6,.35)):
    k=int(at*SR);q=T(1.6);h=modes(q,[(520,.9,5),(1110,.6,6),(1740,.35,8)])*v;h=sum(np.pad(h,(int(d*SR),0))[:len(q)]*g for d,g in((0,1),(.05,.6),(.11,.45),(.19,.3)));x[k:k+len(q)]+=h*.10*np.std(x)*6
save('gym_room',x*np.minimum(1,t/.3)*np.minimum(1,(9-t)/.5))
# hand closing around a steel handle: short skin and knurl friction, then a small plate touch
t=T(.42);g=band(R.standard_normal(len(t)),1200,5200)*np.exp(-((t-.055)/.035)**2)*2.2+band(R.standard_normal(len(t)),250,900)*np.exp(-((t-.10)/.03)**2)*2
g+=np.where(t>.12,modes(np.maximum(t-.12,0),[(640,.5,20),(1290,.35,24),(2380,.2,34)])*.55,0);save('grip',g)
# ---- Short 41 "The Missing Reps": cable, plates, pencil, journal
def env(t,a,d): return np.clip(t/a,0,1)*np.exp(-np.maximum(t-a,0)/d)
t=T(.62);sp=np.clip(t/.12,0,1)*np.clip((.62-t)/.2,0,1);ph=2*np.pi*np.cumsum(38+46*sp)/SR;wh=band(R.standard_normal(len(t)),900,3600)*(.55+.45*np.sin(ph))+.6*band(R.standard_normal(len(t)),180,520)
save('cable',wh*sp);save('cable_back',wh[::-1]*sp*(.75+.25*np.cos(2*np.pi*5*t)))
t=T(.5);save('plates',modes(t,[(298,1,17),(611,.6,19),(1043,.45,24),(1795,.22,34),(2710,.12,42)])+1.5*np.sin(2*np.pi*88*t)*np.exp(-t*26)+.35*band(R.standard_normal(len(t)),300,1800)*np.exp(-t*60))
t=T(.20);save('pencil',band(R.standard_normal(len(t)),2200,6800)*np.sin(np.pi*np.clip(t/.16,0,1))**.7*(.75+.25*np.sin(2*np.pi*61*t))+.25*band(R.standard_normal(len(t)),400,900)*env(t,.01,.03))
t=T(.60);a=np.sin(np.pi*np.clip(t/.5,0,1))**1.6;save('page',band(R.standard_normal(len(t)),900,5200)*a*(.6+.4*np.abs(np.sin(2*np.pi*(9*t+10*t*t))))+.8*band(R.standard_normal(len(t)),300,900)*np.exp(-((t-.46)/.03)**2))
t=T(.45);save('journal',1.3*np.sin(2*np.pi*(118*t-30*t*t))*env(t,.004,.055)+1.5*band(R.standard_normal(len(t)),200,1300)*env(t,.004,.035)+.25*band(R.standard_normal(len(t)),1500,4500)*np.exp(-((t-.01)/.02)**2))
