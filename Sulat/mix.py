import wave,subprocess as sp,imageio_ffmpeg as ff,numpy as np,json
from pathlib import Path
R=24000
def read(f):return np.frombuffer(wave.open(f).readframes(R*100),'<i2')/32768.
def save(f,x):
 with wave.open(f,'wb') as a:a.setparams((1,2,R,0,'NONE','NONE'));a.writeframes((x.clip(-1,1)*32767).astype('<i2').tobytes())
v=read('voice.wav')
save('start.wav',np.r_[v[:43680],v[52320:98400]])
sp.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-i','start.wav','-af','atempo=1.24','fast.wav'],check=True)
s=np.zeros(R*90)
s[:len(read('fast.wav'))]=read('fast.wav')
s[round(3.22*R):round(3.22*R)+len(v[103200:])]=v[103200:]
def tm(t):return (t-min(.36,max(0,t-1.82)))/1.24 if t<4.25 else t-1.08
w=json.loads(Path('words.json').read_text('utf-8-sig'))
def stamp(t):
 n=round(100*t);return '0:%02d:%02d.%02d'%(n//6000,n//100%60,n%100)
template = Path(__file__).resolve().parents[1] / '.agents/skills/pinoy-v3/references/highlight.ass'
if not template.is_file():
 template = Path.home()/'.codex/skills/pinoy-v3/references/highlight.ass'
h=template.read_text('utf-8-sig').split('Dialogue:')[0]
g=[0,3,6,10,12,16,19,23,25,28,31,32,37,39,43,44,46,50,53,55,59,61,66,71,72,75,77,80,84,86,90,93,97,101,105,109,113,115,117,122,125,128,131,134,138,142,147,151,154,157,160,162,167,169,173,174,179,184,188,190,193,198,203,206,207,210,214,219,222,226,228]
for a,b in zip(g,g[1:]):
 words=[x['text'] for x in w[a:b]]
 if len(' '.join(words))>24:
  k=min(range(1,len(words)),key=lambda j:abs(len(' '.join(words[:j]))-len(' '.join(words[j:]))));words[k]=r'\N'+words[k]
 def add(t,u,m):
  global h
  phrase=' '.join((r'{\1c&H00E0FF&}'+x+r'{\1c&HFFFFFF&}') if j+a==m else x for j,x in enumerate(words)).replace(' '+chr(92)+'N',chr(92)+'N')
  if stamp(t)!=stamp(u) and u>t:h+=f'Dialogue: 0,{stamp(t)},{stamp(u)},Main,,0,0,0,,{phrase}\n'
 for i in range(a,b):
  t=tm(w[i]['start']);end=tm(w[i]['end']);nxt=tm(w[i+1]['start']) if i<227 else 89.9
  add(t,min(end,nxt),i);add(end,nxt if i<b-1 else min(nxt,end+.21),-1)
Path('Sulat.ass').write_text(h,'utf-8-sig')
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
for i in range(31):
 t=1.4+2.94*i
 chord=([[45,52,60,71],[41,48,57,64],[38,45,53,64],[40,47,56,65]] if t<56 else [[48,55,64,71],[43,50,59,67],[45,52,60,67],[41,48,57,64]])[i%4]
 if 31<t<37 or 44<t<48:continue
 for j,k in enumerate(chord):
  sound(t+j*.08,440*2**((k-69)/12),5,.006,'s')
 for j in range(2 if t<56 else 4):
  k=chord[[2,3,1,2][j]]+(12 if j==2 else 0)
  sound(t+j*.735,440*2**((k-69)/12),2.9,.012 if j==0 else .008)
for t in [0,16.7,33.06,33.23,45.86,46.29]:
 sound(t,105,1,.077,'p',-65);sound(t,19,.26,.041,'n')
for t in [1.2,5.4,11.7,21,38.8,43.35,45.55,55.45,57.3,65.5,66.4,82.2,84.4]:
 for i in range(3):sound(t+i*.075,4+i,.21,.011,'n')
for t in [34.4,45.3]:sound(t,340,.76,.012,'b',-175)
for t in [39.5,40.0,41.8,42.3,85.5,86,86.5,87,87.5,88]:
 sound(t,130,.18,.029);sound(t,12,.13,.021,'n')
for t in [81.2,81.43,83.45,85.8,88.5,89.85]:sound(t,1800,.25,.008,'b',3700)
music[-R:]*=np.linspace(1,0,R)
mix=np.tanh(1.38*s+music)
print(len(mix)/R,max(abs(mix)),np.std(mix),np.std(music))
save('mix.wav',mix)
np.save('amp.npy',np.std(s.reshape(-1,800),1))

