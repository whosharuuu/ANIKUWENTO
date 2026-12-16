import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from anikuwento_assets import music_path

import wave,subprocess as sp,imageio_ffmpeg as ff,numpy as np,json
R=24000
def read(f):return np.frombuffer(wave.open(f).readframes(R*100),'<i2')/32768.
def save(f,x):
 with wave.open(f,'wb') as a:a.setparams((1,2,R,0,'NONE','NONE'));a.writeframes((x.clip(-1,1)*32767).astype('<i2').tobytes())
v=read('voice.wav')
s=np.zeros(R*90)
s[:len(read('fast.wav'))]=read('fast.wav')
s[round(3.22*R):round(3.22*R)+len(v[103200:])]=v[103200:]
def tm(t):return (t-min(.36,max(0,t-1.82)))/1.24 if t<4.25 else t-1.08
np.random.seed(56)
music=s*0
def sound(t,f,d,a,mode='p',sweep=0):
 i=int(tm(t)*R);z=music[i:i+int(R*d)];x=np.arange(len(z))/R
 y=2*np.pi*(f*x+sweep*x*x/2)
 if mode=='n':
  q=np.random.randn(len(z));q=np.convolve(q,np.ones(int(f))/f**.5,'same')
 elif mode=='b':q=np.sin(y+2*np.sin(x*95))
 else:q=np.sin(y)+.29*np.sin(2.003*y)+.13*np.sin(3.01*y)+.055*np.sin(5*y)
 z+=a*q*np.minimum(1,x/(.004 if mode!='s' else .35))*np.exp(-4*x/d)*np.minimum(1,(d-x)*12)
for t in [0,16.7,33.06,33.23,45.86,46.29]:
 sound(t,105,1,.077,'p',-65);sound(t,19,.26,.041,'n')
for t in [1.2,5.4,11.7,21,38.8,43.35,45.55,55.45,57.3,65.5,66.4,82.2,84.4]:
 for i in range(3):sound(t+i*.075,4+i,.21,.011,'n')
for t in [34.4,45.3]:sound(t,340,.76,.012,'b',-175)
for t in [39.5,40.0,41.8,42.3,85.5,86,86.5,87,87.5,88]:
 sound(t,130,.18,.029);sound(t,12,.13,.021,'n')
for t in [81.2,81.43,83.45,85.8,88.5,89.85]:sound(t,1800,.25,.008,'b',3700)
music[-R:]*=np.linspace(1,0,R)

song=music_path()
ffx=ff.get_ffmpeg_exe()
z=sp.check_output([ffx,'-v','error','-i',str(song),'-t','90','-ac','2','-ar','48000','-f','f32le','-'])
a=np.frombuffer(z,'<f4').reshape(-1,2)
assert len(a)==4320000
def rms(x):return np.mean(x*x)**.5
def db(x):return 20*np.log10(rms(x)+1e-9)
x=np.arange(900)/10
def smooth(v,n):
 u=np.hanning(n);return np.convolve(np.pad(v,n//2,mode='edge'),u/u.sum(),'valid')
energy=smooth(np.mean(a.reshape(900,-1)**2,1),35)**.5
target=np.interp(x,[0,16,27,30,63,68,90],[.016,.016,.015,.011,.011,.0095,.0095])
gain=smooth(np.clip(target/(energy+.01),.022,.19),17)
duck=smooth(np.minimum(1,np.std(s.reshape(900,-1),1)/.028),7)
gain*=1.16-.27*duck
lift=np.interp(x,[0,3,12,19,28,31,51,56,63,67,71,77,79,82,87,89],[6,7,8,7,7,8,8,10,11,12,11,12,14,11,10,9])
gain*=10**((lift+2.5*(1-duck))/20)
tmx=np.arange(len(a))/48000
a=a*np.interp(tmx,x,gain)[:,None]*np.clip((90-tmx)/2,0,1)[:,None]
v=np.tanh(1.58*s+.79*music)
v=np.interp(tmx*24000,np.arange(len(v)),v)[:,None]
mix=v+a
mix=np.sign(mix)*np.where(abs(mix)>.75,.75+.125*np.tanh((abs(mix)-.75)/.125),abs(mix))
for j,k in [(0,30),(30,66),(66,90)]:
 seg=slice(j*48000,k*48000);print(j,k,db(v[seg]),db(a[seg]),abs(mix[seg]).max())
with wave.open('Panaginip-V3.wav','wb') as f:
 f.setparams((2,2,48000,0,'NONE','NONE'));f.writeframes((mix*32767).astype('<i2').tobytes())

