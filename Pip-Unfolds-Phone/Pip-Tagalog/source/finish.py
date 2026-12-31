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

frames=Path(__file__).resolve().parent/'frames'
script=[
(0,.51,'Teka!'),(.51,2.45,'Kailan ka huling|kumurap?'),
(2.5,3.04,'Ayan!'),(3.04,4.78,'Kumurap ka tuloy!'),
(4.91,6.95,'Kapag tutok ka|sa cellphone,'),
(6.95,9.39,'puwedeng madalang|kang kumurap.'),
(9.48,10.46,'Kaya minsan,'),
(10.46,12.34,'nanunuyo|ang mata mo.'),
(12.48,13.45,'Subukan mo ’tong'),
(13.45,15.74,'20-20-20.'),
(15.98,18.14,'Kada 20 minuto,'),
(18.14,20.54,'tumingin ka muna|sa malayo.'),
(20.75,23.09,'Mga 20 talampakan,'),
(23.09,24.99,'o mga 6 na metro.'),
(25.13,27.11,'Gaya ng punong ’yon|sa labas.'),
(27.35,28.72,'Gaano katagal?'),
(28.94,31.27,'20 segundo.'),
(31.44,32.14,'Sige,'),
(32.14,34.57,'ibaba mo muna|’yang cellphone mo.'),
(34.78,35.53,'Ako rin,'),
(35.53,36.96,'pahinga muna.')]
def tc(t):
 n=round(1000*t);return f'00:00:{n//1000:02},{n%1000:03}'
with (out/'Tagalog.srt').open('w',encoding='utf-8') as f:
 for i,(a,b,s) in enumerate(script):
  print(i+1,tc(a)+' --> '+tc(b),s.replace('|','\n'),'',sep='\n',file=f)
gold='#ffda47';mint='#64ffe2';ink='#0d142a'
def sparkle(d,x,y,r):
 pts=[(x+cos(i*pi/4)*r*(.26 if i%2 else 1),y+sin(i*pi/4)*r*(.26 if i%2 else 1)) for i in range(8)]
 poly(d,pts,gold,ink,5)
def lock(d,x,y,s,col,elapsed):
 k=.79+.21*smooth(elapsed*9)+.12*sin(pi*clip(5*elapsed))
 f=ft(round(64*k));w=f.getlength(s)/2+38
 d.rounded_rectangle((x-w,y-52*k,x+w,y+62*k),radius=30,fill=ink)
 d.rounded_rectangle((x-w,y-61*k,x+w,y+50*k),radius=30,fill=col,outline=ink,width=7)
 d.text((x,y-11*k),s,font=f,anchor='mm',fill=ink)
def overlay(im,t,key):
 d=ImageDraw.Draw(im)
 if .51<=t<2.43:
  txt(d,753+22*sin(9*t),446+24*cos(8*t),'?',int(184+19*sin(9*t)),gold,12)
 if 2.78<t<4.31 or 35.18<t<36.95:
  for j,(x,y) in enumerate([(790,489),(860,606),(218,462)]):
   sparkle(d,x,y,29+15*cos(10*t+j*3))
 if 9.49<t<12.38:
  for j in range(3):
   a=4.84+.43*j
   x=630+30*sin(t*4);y=440+28*sin(t*2)
   r=166+23*sin(j+t*11)
   seg=[(x+q*cos(a),y+q*sin(a)) for q in [76,r]]
   d.line(seg,ink,37);d.line(seg,gold,21)
 if 13.45<=t<15.79:
  for j,stamp in enumerate([13.45,14.12,14.84]):
   if t<stamp:continue
   x=247+254*j;y=1360
   if j:txt(d,x-127,y-7,'-',96,cream,9)
   txt(d,x,y,'20',round(161+25*sin(pi*clip((t-stamp)*4))),[gold,mint,cream][j],13)
 if 15.98<=t<18.14 or 20.75<=t<24.99 or 28.94<=t<31.27:
  if t<18.14: stamp=15.98;lbl='MINUTO';col=gold;s='Kada 20'
  elif t<23.09:stamp=20.75;lbl='TALAMPAKAN';col=mint;s='Mga 20'
  elif t<24.99:stamp=23.09;lbl='METRO';col=mint;s='o mga 6 na'
  else:stamp=28.94;lbl='SEGUNDO';col=cream;s='20'
  k=1+.09*sin(pi*clip(4*(t-stamp)))
  txt(d,501,1276,s,int((179 if s=='20' else 125)*k),col,12,'b',810)
  lock(d,501,1440,lbl,col,t-stamp)
 if 20.75<=t<27.13:
  for j in range(4):
   x=525+245*(-1 if j&1 else 1);y=768+216*(-1 if j&2 else 1)
   xy=[(x+62*(1 if j&1 else -1),y),(x,y),(x,y+62*(1 if j&2 else -1))]
   d.line(xy,ink,19);d.line(xy,cream,9)
 if 28.94<=t<31.27:
  x,y=517,360
  cir(d,x,y,118,ink);cir(d,x,y,105,cream);cir(d,x,y,91,ink)
  for j in range(12):
   d.line([pos(x,y,74,j*30),pos(x,y,82,j*30)],cream,5)
  d.line([(x,y),pos(x,y,66,120*smooth((t-28.94)/1.5))],mint,12)
  cir(d,x,y,10,gold)
 for a,b,s in script:
  if a<=t<b:
   if a in (13.45,15.98,20.75,23.09,28.94):break
   lines=s.split('|')
   for k,line in enumerate(lines):
    col=gold if len(lines)==2 and k==1 else cream
    if len(lines)==1:col=mint if a in (3.04,35.53) else gold
    size=113 if a==0 else 95 if a in (.51,2.5,27.35,35.53) else 81
    y=1368+(k-(len(lines)-1)*.5)*105+round(19*(1-smooth((t-a)*10)))
    txt(d,510,y+7,line,size,ink,10,'b',851)
    txt(d,510,y,line,size,col,9,'b',851)
   break
 return im
def loadframe(k):
 im=Image.open(frames/f'f{k:04}.jpg').resize((1080,1920),Image.Resampling.BICUBIC)
 return im.point([min(255,max(0,int((v-27)*1.14+22))) for v in range(256)]*3)
if __name__=='__main__':
 proc=subprocess.Popen([str(ff),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i',str(base/'boses.wav'),'-c:v','libx264','-threads','5','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/'Pip-Tagalog.mp4')],stdin=subprocess.PIPE)
 for i in range(1,889):
  if i%2:
   key=i;raw=loadframe(i)
  im=overlay(raw.copy(),(i-1)/24,key)
  if i in [1,40,82,161,203,249,371,402,475,521,570,655,711,783,819,879]:
   im.resize((540,960)).save(base/f'fin{i}.jpg',quality=93)
  if i==82:im.save(out/'Pip.jpg',quality=95)
  proc.stdin.write(im.tobytes())
 proc.stdin.close();sys.exit(proc.wait())

