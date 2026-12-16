import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from anikuwento_assets import font_path, caption_filter

from PIL import Image, ImageDraw, ImageFont,ImageOps
from math import *
from functools import lru_cache
import random,numpy as np,subprocess as sp,imageio_ffmpeg as ff,json
K='#241930';F='#F5AD76';C='#FFEAC1';G='#1C6258';Y='#FFB939';M='#853F48';H='#AFA5BA'
amp=np.load('amp.npy')
def clamp(x):return max(0,min(x,1))
def ease(x):
 x=clamp(x);return x*x*(3-2*x)
def E(a,b):return ease((t-a)/(b-a))
def cam(x=0,y=0,s=1):
 global X,U,S
 X=x;U=y;S=s
def p(x,y):return round(2*(X+x*S)),round(2*(U+y*S))
def box(x,y,w,h):return (*p(x,y),*p(x+w,y+h))
def el(x,y,w,h,c,o=None,b=4):d.ellipse(box(x-w,y-h,w*2,h*2),c,o,max(1,round(2*b*S)))
def r(x,y,w,h,c,o=None,b=4,q=0):d.rounded_rectangle(box(x,y,w,h),round(q*S*2),c,o,max(1,round(b*S*2)))
def l(a,c=K,b=5):d.line([p(*z) for z in a],c,max(1,round(2*S*b)),joint='curve')
def poly(a,c,o=None,b=4):
 d.polygon([p(*z) for z in a],c)
 if o:l(a+[a[0]],o,b)
@lru_cache(None)
def font(n):return ImageFont.truetype(font_path('georgiai.ttf'),n)
def tx(x,y,a,n,c=K):d.text(p(x,y),a,font=font(round(n*S*2)),fill=c,anchor='mm')
def env(x,y,w):
 h=w*.6
 r(x-w/2,y-h/2,w,h,C,K,3,3)
 for j in [-1,1]:l([(x+j*w*.48,y+h*.47),(x,y-h*.08)],'#B8784D',2)
 poly([(x-w*.49,y-h*.47),(x+w*.49,y-h*.47),(x,y+h*.1)],'#FCD399','#94513B',2)
 el(x,y+h*.06,w*.064,w*.064,'#AC3B42',M,2)
def plant(x,y,s):
 for j in range(-3,4):
  a=x+j*s*24;b=y-(130-abs(j)*20)*s
  poly([(x,y),(a-s*14,b+s*33),(a,b),(a+s*14,b+s*30)],G if j%2 else '#123E41')
 poly([(x-42*s,y),(x+42*s,y),(x+30*s,y+63*s),(x-30*s,y+63*s)],'#A64D43',K,3)
 r(x-46*s,y,92*s,13*s,'#D8784D',K,2)
def win(x,y,w,h,sky):
 r(x-12,y-12,w+24,h+24,'#512D34',K)
 r(x,y,w,h,sky)
 for i in range(6):l([(x+i*w/5,y),(x+i*w/5,y+h)],'#422639',7)
 for i in range(5):l([(x,y+i*h/4),(x+w,y+i*h/4)],'#422639',7)
def gate(x,y,w,h,op=0):
 for j in [-1,1]:
  a=x+j*w/2;b=x+j*w*op/2
  r(a-11,y-10,22,h+20,'#995948',K);r(a-18,y-20,36,17,'#D18762',K)
  r(min(a,b),y,abs(a-b),h,'#154546',K)
  for k in range(6):
   xx=a+(b-a)*k/6
   l([(xx,y),(xx,y+h)],'#0E3039',3)
   l([(xx+3,y),(xx+3,y+h)],'#286258',2)
  for yy in [y,y+h*.3,y+h*.9]:l([(a,yy),(b,yy)],'#337160',9)
  el(b+j*7,y+h*.52,4,6,Y)
@lru_cache(None)
def bg(mode):
 global d
 cam();day=mode in ('road','gate','pink')
 top,bt={'night':('#14204C','#91618A'),'road':('#C6646A','#FFDE85'),'gate':('#544978','#FFC187'),'pink':('#554881','#FFBD82'),'yard':('#111A42','#89578A'),'room':('#532D41','#DF894C'),'old':('#442334','#EE9950')}.get(mode,('#382840','#915149'))
 im=ImageOps.colorize(Image.linear_gradient('L').resize((1080,1920)),top,bt)
 d=ImageDraw.Draw(im);random.seed(37)
 if mode in ['road','gate','yard','pink']:
  el(337,276,85,85,'#FFED9C' if day else '#B9CAFF')
  for i in range(19):
   x=random.randrange(540);y=random.randrange(270)
   if day:el(x,y,random.randint(20,90),random.randint(3,10),'#FAB597')
   else:el(x,y,1,1,C)
  r(0,502,540,460,'#E69768' if day else '#564469')
  for i in range(6):l([(270,500),(i*190-200,960)],'#94515B' if day else '#352D50',2)
  for j in [-1,1]:
   for k in range(4):
    x=270+j*(54+k*76);y=455-k*43;w=41+21*k
    r(x-w,y,w*2,75+k*62,['#A85B51','#C9795B','#803E48','#B9604F'][k] if day else '#332844')
    poly([(x-w-10,y),(x,y-w*.72),(x+w+10,y)],'#522C43' if day else '#161931')
    win(x-w*.6,y+16,w,40+k*11,'#FFB955')
   x=270+226*j
   l([(x,545),(x,164)],K,8)
   l([(x-45,183),(x+45,183)],K,7)
   for a in [0,20,53]:l([(x,j*0+174+a),(270+j*126,332+a),(270,466+a)],K,2)
   for i in range(8):
    a=i*pi/4
    poly([(x,306),(x+100*cos(a),302+70*sin(a)),(x+170*cos(a),365+120*sin(a)),(x+80*cos(a),340+75*sin(a))],'#23243A' if not day else '#414537')
  if mode=='yard':gate(270,389,348,255)
  plant(26,645,1.4);plant(516,659,1.1)
 else:
  for i in range(10):l([(i*61,0),(i*61,960)],'#542E3B',3)
  win(35,59,471,376,'#34447C' if mode=='night' else '#FFB755')
  for j in [0,1]:
   x=540*j;z=1-2*j
   poly([(x,0),(x+z*143,0),(x+z*56,403),(x+z*122,622),(x,622)],'#763547',K)
   l([(x+z*91,0),(x+z*29,399),(x+z*82,610)],'#B14E54',13)
  r(0,660,540,300,'#924A3E')
  for i in range(8):l([(0,668+i*47),(540,668+i*47)],'#572C37',3)
  plant(495,559,.95)
 return im
def start(mode):
 global im,d
 im=bg(mode).copy();d=ImageDraw.Draw(im);cam()
def table(y):
 r(-40,y,630,960-y,'#B26043',K)
 for i in range(6):
  yy=y+14+i*55;l([(0,yy),(540,yy)],'#7C3E3C',3)
  for j in range(3):l([(j*188,yy+19),(j*188+99,yy+19)],'#C4774F',2)
def head(who,mood='sad',talk=False,look=0,tilt=0,tear=0):
 # local origin at face
 a=who=='ben';n=who=='nena'
 if n:el(-48,-91,47,44,H,K,5)
 el(0,0,101,98,K)
 el(0,4,96,91,'#BA654C')
 el(0,-1,96,89,F)
 if a:
  poly([(-97,1),(-96,-51),(-67,-81),(-75,-113),(-34,-95),(0,-116),(16,-99),(49,-119),(53,-86),(93,-59),(98,1),(48,-52),(19,-27),(11,-51),(-64,-25)],K)
  l([(-71,-50),(-50,-64),(-26,-68)],'#483047',4)
 elif n:
  el(0,-41,99,70,H,K,5)
  el(0,6,93,78,F)
  poly([(-93,0),(-95,-42),(-59,-80),(51,-86),(92,-40),(92,3),(45,-27),(14,-59),(-18,-32)],H)
  l([(-94,0),(-39,-21),(0,-45),(14,-59),(43,-27),(94,3)],K,4)
  l([(-71,-49),(-50,-66),(-20,-81)],'#D6C8D0',4)
 else:
  el(0,-39,97,64,'#817079',K,4);el(0,7,93,83,F)
  l([(-92,-6),(-70,-53),(-37,-65),(33,-59),(69,-50),(93,-8)],K,4)
 happy=mood=='happy';blink=abs((t+.47)%3.37-1.68)<.071 or mood=='closed'
 for j in [-1,1]:
  x=look*11+j*39;y=12+tilt*j
  el(x+j*10,y+23,15,7,'#E78067')
  if n:
   el(x,y,33,34,None,K,3)
   l([(x+32*j,y-4),(93*j,y-10)],K,3)
  if blink or happy and who=='bert' and t<20:l([(x-9,y),(x,y+4),(x+9,y)],K,3)
  else:
   dy=4 if (who=='bert' or n and t<30) else 0;el(x+look*5,y+dy,7,11,K);el(x+look*5+2,y-4+dy,2,2,'white')
  b=-27-(6 if mood=='shock' else 0)+tilt*j
  l([(x-j*12,b-(6 if not happy else 0)),(x+j*11,b+4)],K,4)
 if n:l([(look*11-7,10),(look*11+7,10)],K,3)
 if tear:
  y=24+56*tear;l([(-38,22),(-40,y)],'#9CEAFF',4);el(-40,y,5,7,'#95E5FF','#39739B',1)
 x=look*16
 if talk and voice>.06:
  h=3+voice*11;w=8+voice*7+4*sin(29*t)
  el(x,55,w,h,'#721C38',K,3);el(x,55+h*.4,w*.49,h*.33,'#FF8981')
 elif mood=='shock' and not talk:el(x,55,9,11,'#84213B',K,3)
 else:l([(x-13,55),(x,55+(6 if happy or mood=='closed' else -5)),(x+13,55)],K,3.5)
 if who=='bert':
  for j in [-1,1]:el(x+j*12,41,16,9,'#786068',K,2)
def actor(who,x,y,s,mood='sad',talk=False,look=0,prop='',walk=None,tear=0,shake=0):
 ben=who=='ben';n=who=='nena'
 phase=0 if walk==None else walk
 bounce=(4*cos(phase*2*pi) if walk!=None else 2*sin(3*t))
 cam(x,y,s)
 el(0,282,91,10,'#55314A')
 for j in [-1,1]:
  dx=j*25;lift=0
  if walk!=None:
   f=(phase+(1 if j==1 else 0))%2
   dx+=49*(.5-f if f<1 else ease(f-1)-.5);lift=32*max(0,-sin(f*pi))
  l([(23*j,165+bounce),(dx*.4+16*j+lift*.5,222-lift*.5),(dx,278-lift)],K,8);el(dx+4,280-lift,14,5,K)
 cam(x,y+bounce*s,s)
 if ben:r(-77,65,139,119,G,K,5,30);r(-74,109,27,56,'#257C72',K,3,10)
 poly([(-43,64),(42,64),(64,197),(-64,197)],Y if ben else '#9C6599' if n else '#E9C49C',K,5)
 poly([(-28,84),(0,115),(27,84)],C)
 if ben:
  for j in [-1,1]:l([(41*j,82),(48*j,124),(43*j,165)],G,8)
 if who=='bert':
  for i in range(3):el(0,122+i*22,3,3,M)
 cam(x+shake*s,y+bounce*s,s)
 head(who,mood,talk,look,shake*.35,tear)
 cam(x,y+bounce*s,s)
 def arm(j,u,v):
  l([(46*j,101),(74*j,136),(u,v)],K,8);el(u,v,11,11,F,K,4)
 a=sin(4*t)*2
 if prop in ['env','note','hug']:
  b=146+a+(sin(t*42)*3 if t<4 else 0)
  if prop=='hug':b-=23
  if prop=='note':r(-75,b-37,150,102,C,K,3)
  else:env(0,b,145)
  for j in [-1,1]:arm(j,j*70,b+5)
 elif prop=='cup':
  r(1,102,91,83,C,K,3);arm(1,84,148)
  b=159-41*(E(25,28)-E(29,30))
  el(-92,b,18,15,None,K,6);r(-88,b-24,57,53,'#AD4140',K,4,7);el(-60,b-23,28,7,'#4C2532',K,3)
  l([(-48,103),(-105,148),(-96,b)],K,7);el(-96,b,10,10,F,K,3)
  for k in range(2):l([(-66+k*13+3*sin(i*.4+t*5),b-32-i) for i in range(24)],C,1.5)
 elif prop=='box':
  b=192-65*E(55,57.1)
  r(-76,b-41,152,69,'#88412F',K,5,6);r(-62,b-30,124,49,'#462638',K)
  for i in range(4):env(-11+i*6,b-12+i*12,104)
  r(-79,b+15,158,61,'#B26540',K,4);r(-11,b+16,22,21,Y,K,3)
  for j in [-1,1]:arm(j,j*77,b+33)
 elif prop=='bread':
  for i in range(4):el(-114+i*20,123-12*(i%2),20,17,'#FBB453','#963F2C',3);el(-115+i*20,115-12*(i%2),9,4,'#FFDA85')
  poly([(-137,128),(-37,128),(-50,206),(-123,206)],'#D68A49',K)
  l([(-48,102),(-147,135),(-132,162)],K,7);el(-132,162,10,10,F,K,3);env(108,88+a*4,75);arm(1,85,108+a*4)
 elif prop!='pen':
  for j in [-1,1]:arm(j,j*65,170+a)
 cam()
def candle(x,y):
 r(x-23,y-84,46,84,C,K,3,5)
 el(x,y-102,12+2*sin(t*14),26,'#FFA82A');el(x,y-100,6,15,'#FFFAD4')
def letter(title,lines,sign=''):
 cam(270,421,1+.03*sin(t*1.6))
 r(-220,-260,450,510,'#482233',None,1,9);r(-225,-270,450,510,C,'#BB754D',5,9)
 for i in range(11):l([(-205,-213+i*39),(205,-213+i*39)],'#EAC49D',1)
 tx(0,-183,title,36,M)
 for i,u in enumerate(lines):tx(0,-95+50*i,u,30)
 tx(78,157,sign,38,G)
 for j in [-1,1]:el(220*j,110,28,32,F,K,5)
 cam()
def shot(i):
 global t,voice,im,d
 t=i/30+1.08 if i>=93 else i/30*1.24+(.36 if i>=45 else 0)
 voice=clamp(amp[i]*8);s=sin(t*3)
 if 1.81<=t<2.53:
  start('night');cam(270,430,1.5);env(0,0,284);el(-140,30,24,24,F,K);el(140,30,24,24,F,K);cam()
 elif t<4.7:
  start('night');q=1.93+.59*E(1.6,2.7)-.52*E(3.25,4.55)
  actor('nena',270,312,q,'shock' if t>2.4 else 'sad',False,0,'env',shake=sin(38*t)*1.1)
 elif t<10.69:
  start('yard')
  env(269,645+48*E(4.7,5.6),119)
  if t>7.68:
   table(430);cam(270,470,1+.25*E(7.7,10.6));env(0,0,338);cam()
 elif t<16.5:
  start('room');table(449)
  if t<13.1:
   for k in range(5):env(259+15*sin(k),530-35*k-150*(1-E(10.68+k*.34,11.3+k*.34)),265)
  else:letter('Nagmamahal,',['ang asawa mong'],'Bert')
 elif t<20:
  start('night');table(623)
  cam(270,360,1+.11*E(16.5,20));r(-148,-188,296,395,'#9D543E',K,6,6);r(-130,-168,260,362,'#FFCA85',K)
  poly([(-87,189),(-58,73),(58,73),(87,189)],C,K)
  head('bert','happy');cam();candle(87,640);env(341,647,214)
 elif t<22.65:
  start('room');actor('nena',270,350,1.59,prop='note');table(660)
 elif t<25.12:
  start('room');letter('Nena,',['Huwag mong','kalimutang kumain.'])
 elif t<34.28:
  start('room');actor('nena',270,321,1.92+.27*E(27.9,29.5),'shock' if t>32.97 else 'sad',30.36<t<32.08,1-2*E(28.32,28.78)+2*E(30,30.36),'cup',shake=7*sin(53*t)*(E(33,33.1)-E(33.1,33.5)));table(715)
 elif t<37.12:
  start('yard');r(-10,0,534-500*E(34.28,35.4),960,'#783D36',K)
  cam(50,512,1.36);r(-47,65,94,143,'#956397',K);el(0,0,95,94,H,K);el(-25,-79,45,45,H,K);cam()
 elif t<42.5:
  start('night');actor('nena',387-112*E(38.4,40.3),414,2.26,'sad',False,s)
  for j in [-1,1]:
   x=269+j*(20+77*E(38.3,40.61)+3*s)
   poly([(x,0),(x+j*340,0),(x+j*340,960),(x,960),(x+j*15,600)],'#84364D',K)
   for k in range(3):l([(x+j*(15+k*58),0),(x+j*(43+k*58),657),(x+j*(26+k*58),960)],'#AF4B5D',14)
  if t<38.35:tx(270,414,'Lunes',54,C)
 elif t<44.85 or 81<=t<84.54:
  start('pink');table(490);b=E(42.8,44.15) if t<50 else E(81.75,83.2)
  env(271,480+146*b,225)
  if t<50:
   v=480+111*b-102*E(44.22,44.82);l([(430,451),(339,v)],K,26);el(338,v,34,24,F,K)
  r(-4,-12,550,535,G if t<50 else '#8C4435',K,7)
  for j in range(7):l([(j*90,0),(j*90,510)],K,5)
  r(-8,420,558,91,'#154646' if t<50 else '#663332',K,6)
 elif 46.22<=t<47.03:
  start('gate');actor('nena',235,359,2.11,'shock',True,1)
 elif t<49.98:
  start('gate');b=E(45.42,46.12)
  actor('ben',276+46*E(46.9,47.35),461-52*E(46.9,47.32),1.13,'shock',47.04<t<48.26,-1)
  gate(270,143,526,675,.97*b)
  if t>47:
   cam(12,489,1.45);el(0,0,99,99,H,K);el(-4,-83,43,43,H,K);cam()
 elif t<52:
  start('gate');actor('nena',270,376,2.09,'sad',True,1)
 elif t<60.06 or 62.4<=t<64.83 or 70<=t<71.9:
  start('pink');actor('ben',270,362,1.88-.29*E(54.5,55.4),'happy' if t>69 else 'sad',53.1<t<54.4 or 58.95<t<64.51,-.7,'box' if 54.91<t<69 else '',shake=13*sin(t*16)*(1-E(52.8,53.12)))
 elif t<62.4 or 67.54<=t<70 or 71.9<=t<74.51:
  start('old');actor('bert',279,341,1.64,'happy',False,0,'pen');table(539);candle(460,563);r(132,563,259,120,C,K)
  x=169+175*((t*.42)%1);y=608+4*sin(t*36)
  l([(150+j,608+3*sin(j*.5)) for j in range(int(x)-150)],M,2);l([(x-54,y-112),(x,y)],K,9);l([(155,506),(x-27,y-58)],K,13);el(x-27,y-58,19,19,F,K);el(384,588,20,20,F,K)
 elif t<67.54:
  start('room');actor('nena',270,359,1.75,prop='env' if t<66 else 'note')
 elif t<81:
  start('room');actor('nena',270,350,1.74+.47*E(74.51,80.9),'closed' if t>78.7 else 'sad',False,0,'hug' if t>77.5 else 'note',tear=E(78.8,80.4))
 elif t<85.46 or t>=88.55:
  start('room');letter('La,',['Kumain ka na ba?','Papunta na ako.','May dala akong','pandesal.'],'Ben' if t>=89.69 else '')
  if t>=88.55:tx(270,526,'Nagmamahal,',28,M)
 else:
  start('road');ph=(t-85.46)*2
  actor('ben',151+ph*49*.85,408,.85,'happy',False,.42,'bread',ph)
 for k in range(13):
  xx=(k*139+17*sin(t*.6+k))%540;yy=(k*53-t*(2+k%4))%700
  if xx<92 or xx>454:el(xx,yy,.6+.45*sin(k+t*2),.7,'#FFE0A4')
 for a,b,z,cx,cy in [(4.7,7.68,.29,269,645),(13.1,16.5,.12,270,480),(34.3,37.1,.17,270,422),(38.4,42.5,.32,270,368),(47.12,49.98,.51,319,401),(52,54.56,.22,270,357),(55,58.92,.21,270,528),(60.06,62.4,.18,274,474),(67.55,70,.27,215,575),(71.9,74.51,.18,270,335),(88.55,91,.15,270,536)]:
  if a<=t<b:
   k=z*E(a,b);u=round(cx*k*2);v=round(cy*k*2)
   if k>.002:im=im.resize((1080,1920),Image.Resampling.BILINEAR,box=(u,v,u+1080*(1-k),v+1920*(1-k)))
 return im
if 'test' in sys.argv:
 a=Image.new('RGB',(900,1600))
 for j,u in enumerate([1,3,6,9,12,15,18,21,24,28,31,36,40,44,45,47,51,53,57,61,64,66.4,68,71,76,80,83,85,87,90]):
  a.paste(shot(max(0,round((u-1.08)*30))).resize((150,266)),(150*(j%6),266*(j//6)))
 a.save('test.jpg',quality=90)
else:
 pipe=sp.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','mix.wav','-vf',caption_filter('Sulat.ass'),'-c:v','libx264','-preset','veryfast','-crf','17','-threads','5','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart','../Ang Sulat ng Patay.mp4'],stdin=sp.PIPE)
 for i in range(2700):
  pipe.stdin.write(shot(i).tobytes())
  if i%300==0:print(i,flush=True)
 pipe.stdin.close();sys.exit(pipe.wait())

