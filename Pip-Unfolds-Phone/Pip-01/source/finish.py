from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
import math,sys,json,subprocess,random
from pathlib import Path
from functools import lru_cache
from math import sin,cos,pi,radians
import numpy as np
base=Path(__file__).resolve().parent
out=base.parent
import shutil
ff=shutil.which('ffmpeg') or next((out.parent/'.render-tools').rglob('ffmpeg*.exe'))
W,H=1080,1920
ink='#122035';gold='#ffcf56';cream='#fff3ce';mint='#6af3db';red='#fa423d'
def clip(x):return min(1,max(0,x))
def smooth(x):
 x=clip(x);return x*x*(3-2*x)
def gradient(w,h,c1,c2):
 a=np.linspace(tuple(bytes.fromhex(c1)),tuple(bytes.fromhex(c2)),h).astype('uint8')
 return Image.fromarray(a[:,None,:]).resize((w,h))
@lru_cache(220)
def ft(size,kind='b'):
 return ImageFont.truetype('C:/Windows/Fonts/'+dict(b='seguibl',m='segoeuib',t='impact')[kind]+'.ttf',size)
def txt(d,x,y,s,size,col=cream,edge=0,kind='b',maxw=930):
 f=ft(size,kind)
 if f.getlength(s)>maxw:f=ft(int(size*maxw/f.getlength(s)),kind)
 d.text((x,y),s,fill=col,anchor='mm',font=f,stroke_width=edge,stroke_fill=ink)
def cir(d,x,y,r,c,o=None,w=1):d.ellipse((x-r,y-r,x+r,y+r),c,o,w)
def poly(d,p,c,o=None,w=5):
 d.polygon(p,c)
 if o:d.line(p+[p[0]],o,w,joint='curve')
def pos(x,y,r,a):return (x+sin(radians(a))*r,y-cos(radians(a))*r)
def paste(img,obj,x,y):
 img.paste(obj,(int(x-obj.width/2),int(y-obj.height/2)),obj)

from io import BytesIO
frames=Path(__file__).resolve().parent/'frames'
pts=json.loads((base/'projected.json').read_text())
script=[(0,2.1,"This jeepney’s|going forward."),(2.1,3.3,"So why do|its wheels"),(3.3,4.97,"look like they’re|spinning backward?"),(6.65,7.94,"Freeze the video."),(7.96,9.23,"Count the spokes."),(9.24,10,"Twelve."),(10,11.79,"All 30 degrees apart."),(11.94,13.56,"Now, put a red dot"),(13.56,14.89,"on the top one."),(15,16.56,"Between these|two frames,"),(16.56,17.49,"the wheel turns"),(17.49,19.22,"26 degrees forward."),(19.3,21.79,"But look where the|next spoke lands."),(21.91,23.99,"Just 4 degrees|behind the top!"),(24.37,25.53,"Hide the dot,"),(25.53,26.52,"and your brain"),(26.52,28.23,"follows the|closest match."),(28.23,29.2,"Backward."),(29.38,31.14,"That’s the|wagon-wheel effect."),(31.48,33.33,"Now, what if it turns"),(33.33,35.8,"exactly 30 degrees|between frames?"),(35.96,37.91,"Every spoke takes|the place"),(37.91,39.47,"of the one ahead."),(39.6,41.03,"The wheel|looks frozen."),(41.15,42.11,"Watch the dot."),(42.11,43.52,"Still moving!")]
def stamp(n):
 ms=round(n*1000);return f'00:00:{ms//1000:02},{ms%1000:03}'
(out/'English.srt').write_text('\n\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n'+s.replace('|','\n') for i,(a,b,s) in enumerate(script)),encoding='utf8')
def tag(d,x,y,s,c=gold,sz=50):
 w=ft(sz).getlength(s)/2+35
 d.rounded_rectangle((x-w,y-45,x+w,y+47),32,ink)
 txt(d,x,y-3,s,sz,c)
def arrow(d,a,b,col,w=11):
 vx=b[0]-a[0];vy=b[1]-a[1];z=(vx**2+vy**2)**.5
 if z<5:return
 vx/=z;vy/=z
 for k,c in [(5,ink),(0,col)]:
  d.line([a,(b[0]-15*vx,b[1]-15*vy)],c,w+k)
  poly(d,[(b[0]+vx*k,b[1]+vy*k)]+[(b[0]-(33+k)*vx+sign*vy*(20+k),b[1]-(33+k)*vy-sign*vx*(20+k)) for sign in [1,-1]],c)
def overlay(im,t,key):
 d=ImageDraw.Draw(im)
 (x,y),(_,up),(rt,_)=pts[str(key if key%2 else key-1)]
 r=y-up
 def p(ang,ratio=1):return pos(x,y,r*ratio,ang)
 def arc(deg,c,ratio=1.15,start=0):
  ps=[p(start+deg*j/32,ratio) for j in range(33)]
  d.line(ps,ink,18);d.line(ps,c,11)
  for a,b in [ps[0],ps[-1]]:cir(d,a,b,11,c,ink,3)
 if t<2:
  txt(d,513,243,'MOVING',106,cream,9,'t')
  txt(d,513,369,'FORWARD',145,gold,10,'t')
  arrow(d,(270,475),(595+140*smooth(t*1.7),475),mint,16)
 elif t<4.91:
  txt(d,511,269,'SPINNING',100,cream,9,'t')
  txt(d,511,391,'BACKWARD?',132,gold,10,'t')
  if t>3.1:
   ps=[p(26-k*1.3,1.67) for k in range(42)]
   d.line(ps,ink,23);d.line(ps,gold,14);arrow(d,ps[-5],ps[-1],gold,14)
 elif t<6.29:
  txt(d,749,544,'?!',int(100+54*smooth((t-5)*5)),gold,10)
 elif 6.65<t<7.99:tag(d,527,345,'II   PAUSED',cream)
 elif 8<=t<11.71:
  n=min(12,1+int((t-8)*10))
  for k in range(n):
   a,b=p(30*k,.84);cir(d,a,b,30,ink);txt(d,a,b-3,str(k+1),37,mint if k>1 else gold)
  if t>=9.84:arc(30,gold,1.32);tag(d,527,340,'360° ÷ 12 = 30°')
 elif 12.1<t<14.77:
  arrow(d,(336,up-174),(x-48,up-45),cream,9)
 elif 15<t<19.03:
  a=26*smooth((t-15.42)/2.81)
  if a>1:arc(a,mint,1.39)
  tag(d,515,321,'+'+str(round(a))+'°  FORWARD',mint)
 elif 19.2<t<24:
  for k in range(8):d.line([(x,up-230+22*k),(x,up-220+22*k)],cream,6)
  a,b=p(-4,1);cir(d,a,b,37,None,gold,9)
  arrow(d,(245,up-180),(a-36,b-35),gold)
  tag(d,515,349,'NEXT SPOKE' if t<21.88 else '4°  BEHIND')
 elif 24.7<t<28.95:
  tag(d,504,328,'26° − 30° = −4°')
 elif 31.5<t<35.81:
  a=30*smooth((t-32)/2.5);tag(d,515,330,'+'+str(round(a))+'°  PER FRAME',mint)
  if a>1:arc(a,mint,1.37,-10)
 elif 39.48<t<40.97:tag(d,510,349,'FROZEN?',cream)
 elif 41.04<t<42.37:tag(d,510,335,'FOLLOW THE DOT',gold)
 for a,b,s in script:
  if a<=t<b:
   lines=s.split('|')
   for k,line in enumerate(lines):
    shade=gold if any(w in line.lower() for w in ('degrees','frozen','moving','forward','backward','twelve','effect')) else 'ffffff'
    if shade=='ffffff':shade='#ffffff'
    txt(d,510,1420+(k-(len(lines)-1)*.5)*88+round(12*(1-smooth((t-a)*11))),line,78,shade,8,'b',836)
   break
 return im
def loadframe(k):
 im=Image.open(frames/f'f{k:04}.jpg').resize((1080,1920),Image.Resampling.BICUBIC)
 return im.point([min(255,max(0,int((v-27)*1.14+22))) for v in range(256)]*3)
if __name__=='__main__':
 proc=subprocess.Popen([str(ff),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i',str(base/'dialogue.wav'),'-c:v','libx264','-threads','5','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/'Pip-Unfolds-01.mp4')],stdin=subprocess.PIPE)
 for i in range(1,1047):
  if (frames/f'f{i:04}.jpg').is_file():
   key=i;raw=loadframe(i)
  im=overlay(raw.copy(),(i-1)/24,key)
  if i in [1,46,91,141,178,257,331,404,533,621,730,842,921,965,1000,1043]:
   im.resize((540,960)).save(base/f'fin{i}.jpg',quality=93)
  if i==141:im.save(out/'Mara.jpg',quality=95)
  proc.stdin.write(im.tobytes())
 proc.stdin.close();sys.exit(proc.wait())

