# voice-over placed phrase by phrase on the film, original sound design, music ducked under the voice -> audio/mix.wav
import numpy as np,soundfile as sf,subprocess,os
from scipy.signal import butter,sosfilt,fftconvolve
os.chdir(os.path.dirname(os.path.abspath(__file__)));SR=48000;DUR=62.5;N=int(DUR*SR);R=np.random.default_rng(3)
v=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','vo_raw.wav','-af','highpass=f=70,equalizer=f=170:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.2:g=2,equalizer=f=9500:t=q:w=1:g=1.5,acompressor=threshold=-21dB:ratio=2.4:attack=9:release=160:makeup=2,loudnorm=I=-16:TP=-2:LRA=9','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
SEG=[(0,3.40,.7),(3.62,14.05,3.94),(14.22,18.30,14.14),(18.30,20.10,18.14),(20.10,22.55,19.88),(22.62,26.3,25.12),(26.50,33.45,28.63),(33.72,39.40,35.4),(39.45,40.70,40.87),(40.95,43.55,42.84),(43.66,49.98,45.4),(50.20,54.80,51.68),(54.95,58.69,56.65)]
vo=np.zeros(N)
for a,b,t in SEG:
    x=v[int(a*SR):int(b*SR)].copy();k=int(.03*SR);x[:k]*=np.linspace(0,1,k);x[-k*2:]*=np.linspace(1,0,k*2);i=int(t*SR);x=x[:N-i];vo[i:i+len(x)]+=x
n=int(1.6*SR);t=np.arange(n)/SR;ir=R.standard_normal(n)*np.exp(-t*5);ir=sosfilt(butter(2,[300/(SR/2),5000/(SR/2)],'band',output='sos'),ir);ir/=np.sqrt((ir**2).sum());vw=fftconvolve(vo,ir)[:N]
bp=lambda x,a,b:sosfilt(butter(2,[a/(SR/2),min(b,SR/2-200)/(SR/2)],'band',output='sos'),x);T=lambda d:np.arange(int(d*SR))/SR;nz=lambda d:R.standard_normal(int(d*SR));s=np.zeros((N,2))
def put(x,t,g=1,p=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:N-i];s[i:i+len(x),0]+=x*g*min(1,1-p);s[i:i+len(x),1]+=x*g*min(1,1+p)
def sweep(d,f0,f1,peak=.6): # air moving past, band travels
    x=nz(d);t=T(d)/d;K=12;o=sum(bp(x,f*.7,f*1.5)*np.exp(-((t-(k+.5)/K)/.11)**2) for k,f in enumerate(f0*(f1/f0)**(np.arange(K)/K)));e=np.where(t<peak,(t/peak)**2.2,np.maximum(0,(1-t)/(1-peak))**1.6);return o*e
def impact(d=2.6,f=38): t=T(d);return np.tanh(1.8*np.sin(2*np.pi*(f*t+40*(1-np.exp(-t*15))/15))*np.exp(-t*2.2))*.8+.12*bp(nz(d),60,900)*np.exp(-t*9)
def jet(d,pk): t=T(d);e=np.exp(-((t-pk)/(d*.24))**2);w=np.sin(2*np.pi*np.cumsum(1500+700*np.tanh((pk-t)*1.4))/SR);return (bp(nz(d),45,420)*1.1+bp(nz(d),420,3200)*.42+.05*w)*e
j=jet(6.2,2.0);put(j,-.6,.42,-.25);put(np.roll(j,900),-.6,.38,.3);put(impact(3,36),.02,.55)
put(sweep(1.5,200,3500,.85),4.5,.30);put(impact(2.6,42),5.62,.45)
for t in(7.6,9.3,11.0,12.0): put(sweep(.9,260,1500,.55),t,.11,(-1)**int(t)*.4)
for t in(14.0,14.95,15.8,16.7,17.6,18.4,19.2): put(sweep(.75,240,1700,.5),t,.10,(-1)**int(t*2)*.5)
put(impact(3,34),20.0,.75);put(sweep(1.1,300,4200,.8),22.4,.20);put(impact(2.4,45),23.27,.5)
put(sweep(1.6,180,1400,.6),24.5,.16)
sea=bp(nz(10.2),180,1300);t=T(10.2);sea*=(.6+.4*np.sin(2*np.pi*t/4.3))*np.clip(t,0,1)*np.clip((10.2-t)/1,0,1);put(sea,24.9,.030,-.3);put(np.roll(sea,5000),24.9,.030,.3)
for i in range(46): c=.05;x=bp(nz(c),900,5200)*np.exp(-T(c)*95);put(x,39.9+i*.041+R.random()*.02,.14*(.6+.4*R.random()),-.8+1.6*(i/46)) # the tiles turn
put(impact(2.4,40),41.05,.35);put(sweep(.8,300,3000,.8),41.8,.22)
rl=bp(nz(7.6),50,300);t=T(7.6);put(rl*(.8+.2*np.sin(2*np.pi*3.1*t))*np.clip(t/.3,0,1)*np.exp(-t*.28),42.5,.09);put(impact(3,34),42.5,.55)
put(sweep(2.4,120,4200,.93),45.1,.22);put(impact(3.2,33),47.5,.8)
j=jet(5.6,2.0);put(j,47.4,.34,.35);put(np.roll(j,1100),47.4,.30,-.3)
put(sweep(1.4,240,4200,.85),55.1,.20);put(impact(3,38),56.27,.5);put(impact(3.4,36),60.0,.35)
m,_=sf.read('music.wav');m=m[:N];e=np.convolve(np.abs(vo),np.ones(9600)/9600,'same');k=np.convolve(1-.50*np.clip(e/.035,0,1),np.ones(14400)/14400,'same');m=m*k[:,None]
fo=np.interp(np.arange(N)/SR,[0,.01,DUR-1.6,DUR],[0,1,1,0])[:,None];o=(np.stack([vo+.10*vw]*2,1)*1.0+m*.62+s*.34)*fo;o=np.tanh(o*1.05)/1.05
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',db(vo[np.abs(vo)>1e-4]),'music',db(m*.62),'fx',db(s*.34),'peak',round(np.abs(o).max(),2));sf.write('mix.wav',o,SR);sf.write('vo_film.wav',vo,SR);sf.write('sfx.wav',s*.34,SR)
