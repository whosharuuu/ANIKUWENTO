import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from anikuwento_assets import font_path

from PIL import Image, ImageDraw, ImageFont,ImageOps
from math import *
from functools import lru_cache
import random,numpy as np,subprocess as sp,imageio_ffmpeg as ff,json
K='#383343';F='#E8B28C';C='#F4E7D2';G='#527B74';Y='#DBAF62';M='#815356';H='#B4AFBA'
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
 for j in [-1,1]:l([(x+j*w*.48,y+h*.47),(x,y-h*.08)],'#BCA184',2)
 poly([(x-w*.49,y-h*.47),(x+w*.49,y-h*.47),(x,y+h*.1)],'#E7CFB0','#9B7867',2)
 el(x,y+h*.06,w*.064,w*.064,'#AC3B42',M,2)
def plant(x,y,s):
 for j in range(-3,4):
  a=x+j*s*24;b=y-(130-abs(j)*20)*s
  poly([(x,y),(a-s*14,b+s*33),(a,b),(a+s*14,b+s*30)],G if j%2 else '#395B56')
 poly([(x-42*s,y),(x+42*s,y),(x+30*s,y+63*s),(x-30*s,y+63*s)],'#986F61',K,3)
 r(x-46*s,y,92*s,13*s,'#C69774',K,2)
def win(x,y,w,h,sky):
 r(x-12,y-12,w+24,h+24,'#776B68',K)
 r(x,y,w,h,sky)
 for i in range(6):l([(x+i*w/5,y),(x+i*w/5,y+h)],'#8B7D72',7)
 for i in range(5):l([(x,y+i*h/4),(x+w,y+i*h/4)],'#8B7D72',7)
def gate(x,y,w,h,op=0):
 for j in [-1,1]:
  a=x+j*w/2;b=x+j*w*op/2
  r(a-11,y-10,22,h+20,'#995948',K);r(a-18,y-20,36,17,'#D18762',K)
  r(min(a,b),y,abs(a-b),h,'#436865',K)
  for k in range(6):
   xx=a+(b-a)*k/6
   l([(xx,y),(xx,y+h)],'#395755',3)
   l([(xx+3,y),(xx+3,y+h)],'#577874',2)
  for yy in [y,y+h*.3,y+h*.9]:l([(a,yy),(b,yy)],'#73918A',9)
  el(b+j*7,y+h*.52,4,6,Y)
@lru_cache(None)
def bg(mode):
 global d
 cam();out=mode in ('yard','road','gate','pink')
 night=mode in ('yard','night')
 top,bot=('#455974','#94A6B7') if night else ('#9DABBC','#F4DBC2') if mode in ('gate','pink') else ('#A9C4C8','#F4E5C9') if out else ('#918779','#E5C69F') if mode=='old' else ('#A9B7AE','#EDDBBD')
 im=ImageOps.colorize(Image.linear_gradient('L').resize((1080,1920)),top,bot)
 d=ImageDraw.Draw(im);random.seed(3)
 if out:
  el(347,236,63,63,'#D0D7DA' if night else '#F9E8C9')
  for i in range(14):
   x=random.randrange(540);y=random.randrange(270)
   if night:el(x,y,1,1,C)
   else:el(x,y,random.randint(33,105),random.randint(1,5),'#E4DFD2')
  for j in range(2):
   poly([(0,550)]+[(i*30,344+45*j+27*sin(i*.6+j*3)) for i in range(20)]+[(560,550)],['#66788A','#58697B'][j] if night else ['#A8B6AE','#8BA49C'][j])
  r(0,500,540,460,'#697489' if night else '#D8C2AD')
  for j in [-1,1]:
   for k in range(4):
    x=270+j*(61+k*83);y=466-k*40;w=42+22*k
    r(x-w,y,w*2,62+k*62,['#C6AA97','#BFAE95','#A5897B','#D8B396'][k] if not night else '#49576C')
    poly([(x-w-10,y),(x,y-w*.64),(x+w+10,y)],'#796B68' if not night else '#3F4A61')
    win(x-w*.6,y+18,w,32+k*12,'#E0BF92' if night else '#B4C4C2')
   x=270+226*j
   l([(x,545),(x,173)],'#525963',7)
   for a in [0,24]:l([(x,174+a),(270+j*126,332+a),(270,466+a)],'#525963',1.6)
   for i in range(8):
    a=i*pi/4
    poly([(x,286),(x+84*cos(a),282+70*sin(a)),(x+155*cos(a),350+118*sin(a)),(x+80*cos(a),325+75*sin(a))],'#384D5B' if night else '#607C72')
   for k in range(3):
    y=629+129*k
    poly([(270+300*j,y),(270+300*j,y+80),(270+48*j,y+101)],'#56677D' if night else '#BBAD9F')
  if mode=='yard':gate(270,389,348,255)
  plant(26,645,1.4);plant(516,659,1.1)
 else:
  for j in range(8):l([(j*82,0),(j*82,960)],'#65798A' if night else '#A99F91',2)
  win(97,65,410,375,'#687F96' if night else '#EFD4AD' if mode=='old' else '#DEE1CC')
  for j in [0,1]:
   x=540*j;z=1-2*j
   poly([(x,0),(x+z*148,0),(x+z*65,392),(x+z*117,588),(x,588)],'#485974' if night else '#879F99')
   for m in [34,74,117]:l([(x+z*m,0),(x+z*m*.42,399),(x+z*m*.72,581)],'#556784' if night else '#9BAD9E',9)
   l([(x,396),(x+z*68,399)],'#CCAA83',12)
  r(0,635,540,330,'#68637A' if night else '#B6A18C')
  for i in range(7):l([(0,646+i*52),(540,646+i*52)],'#55566C' if night else '#A38D7E',2)
  plant(484,546,1)
 return im
def start(mode):
 global im,d
 im=bg(mode).copy();d=ImageDraw.Draw(im);cam()
def table(y):
 r(-40,y,630,960-y,'#AB8A75',K)
 for i in range(6):
  yy=y+14+i*55;l([(0,yy),(540,yy)],'#957463',3)
  for j in range(3):l([(j*188,yy+19),(j*188+99,yy+19)],'#BA9980',2)
def head(who,mood='sad',talk=False,look=0,tilt=0,tear=0):
 # local origin at face
 a=who=='ben';n=who=='nena'
 if n:el(-48,-91,47,44,H,K,5)
 el(0,0,101,98,K)
 el(0,4,96,91,'#C98D73')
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
  el(x+j*10,y+23,15,7,'#D9917F')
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
 el(0,282,91,10,'#766D75')
 for j in [-1,1]:
  dx=j*(26 if walk!=None else 25);lift=0
  if walk!=None:
   f=(phase+(1 if j==1 else 0))%2
   dx+=40*(.5-f if f<1 else ease(f-1)-.5);lift=32*max(0,-sin(f*pi))
  l([(23*j,165+bounce),(dx*.4+16*j+lift*.5,222-lift*.5),(dx,278-lift)],K,8);el(dx+4,280-lift,14,5,K)
 cam(x,y+bounce*s,s)
 if ben:r(-77,65,139,119,G,K,5,30);r(-74,109,27,56,'#257C72',K,3,10)
 poly([(-43,64),(42,64),(64,197),(-64,197)],Y if ben else '#9985A1' if n else '#E9C49C',K,5)
 poly([(-28,84),(0,115),(27,84)],C)
 if ben:
  for j in [-1,1]:l([(41*j,82),(48*j,124),(43*j,165)],G,8)
 if who=='bert':
  for i in range(3):el(0,122+i*22,3,3,M)
 cam(x+shake*s,y+bounce*s,s)
 head(who,mood,talk,look,shake*.35,tear)
 cam(x,y+bounce*s,s)
 def arm(j,u,v):
  ax,ay=46*j,101;dx=u-ax;dy=v-ay;length=hypot(dx,dy)
  assert 0<length<=90,(prop,length,t)
  h=sqrt(45**2-length**2/4)
  ex=(ax+u)/2+j*dy*h/length;ey=(ay+v)/2-j*dx*h/length
  assert abs(hypot(ex-ax,ey-ay)-45)<.001 and abs(hypot(u-ex,v-ey)-45)<.001
  l([(ax,ay),(ex,ey),(u,v)],K,8);el(ex,ey,4,4,K)
  el(u,v,11,11,F,K,3.5)
 a=sin(4*t)*1.6
 if prop in ['env','note','hug']:
  b=146+a+(sin(t*33)*1.6 if t<4 else 0)
  if prop=='hug':b-=12
  for j in [-1,1]:arm(j,j*71,b+5)
  if prop=='note':r(-75,b-37,150,96,C,'#856F65',2,3)
  else:env(0,b,145)
  for j in [-1,1]:el(j*71,b+5,11,11,F,K,3.5)
 elif prop=='cup':
  b=157-15*(E(25,28)-E(29,30))
  arm(-1,-98,b);arm(1,86,149)
  r(6,103,83,80,C,'#897469',2,2)
  el(-91,b,16,14,None,K,5);r(-85,b-24,57,53,'#A26961',K,3,7);el(-57,b-23,27,6,'#64504B',K,2)
  el(-98,b,11,11,F,K,3.5);el(86,149,11,11,F,K,3.5)
  for k in range(2):l([(-66+k*13+3*sin(i*.4+t*5),b-32-i) for i in range(24)],C,1.5)
 elif prop=='box':
  b=149-25*E(55,57.1)
  for j in [-1,1]:arm(j,j*77,b+33)
  r(-76,b-32,152,64,'#916951',K,4,6);r(-62,b-25,124,46,'#654D48',K)
  for i in range(4):env(-9+i*6,b-3+i*10,104)
  r(-79,b+15,158,55,'#B28966',K,4);r(-11,b+16,22,21,Y,K,3)
  for j in [-1,1]:el(j*77,b+33,11,11,F,K,3.5)
 elif prop=='bread':
  yb=140+3*cos(phase*pi)
  arm(-1,-105,yb+12);arm(1,97,147-a)
  for i in range(3):el(-94+i*21,yb-13-10*(i%2),17,15,'#DDA567','#8B6047',2);el(-95+i*21,yb-18-10*(i%2),8,4,'#F2D396')
  poly([(-108,yb-9),(-37,yb-9),(-45,yb+52),(-103,yb+52)],'#CDA279',K,3)
  env(75,131-a,66)
  el(-105,yb+12,11,11,F,K,3.5);el(97,147-a,11,11,F,K,3.5)
 elif prop!='pen':
  for j in [-1,1]:arm(j,j*65,183+a)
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
  cam(270,360,1+.11*E(16.5,20));r(-148,-188,296,395,'#9D543E',K,6,6);r(-130,-168,260,362,'#DEC09F',K)
  poly([(-87,189),(-58,73),(58,73),(87,189)],C,K)
  head('bert','happy');cam();candle(87,640);env(341,647,214)
 elif t<22.65:
  start('room');actor('nena',270,350,1.59,prop='note');table(660)
 elif t<25.12:
  start('room');letter('Nena,',['Huwag mong','kalimutang kumain.'])
 elif t<34.28:
  start('room');actor('nena',270,321,1.75+.15*E(27.9,29.5),'shock' if t>32.97 else 'sad',30.36<t<32.08,1-2*E(28.32,28.78)+2*E(30,30.36),'cup',shake=7*sin(53*t)*(E(33,33.1)-E(33.1,33.5)));table(715)
 elif t<37.12:
  start('yard');r(-10,0,534-500*E(34.28,35.4),960,'#806C63',K)
  cam(77-13*E(34.3,37),458,1.91);r(-58,65,116,223,'#9985A1',K);el(0,0,95,94,H,K);el(-25,-79,45,45,H,K);cam()
 elif t<42.5:
  start('night');actor('nena',387-112*E(38.4,40.3),414,2.26,'sad',False,s)
  for j in [-1,1]:
   x=269+j*(20+77*E(38.3,40.61)+3*s)
   poly([(x,0),(x+j*340,0),(x+j*340,960),(x,960),(x+j*15,600)],'#4B5B72',K)
   for k in range(3):l([(x+j*(15+k*58),0),(x+j*(43+k*58),657),(x+j*(26+k*58),960)],'#667890',14)
  
 elif t<44.85 or 81<=t<84.54:
  start('pink');table(490);b=E(42.8,44.15) if t<50 else E(81.75,83.2)
  env(271,480+146*b,225)
  if t<50:
   v=480+111*b-102*E(44.22,44.82);l([(430,451),(339,v)],K,26);el(338,v,34,24,F,K)
  r(-4,-12,550,535,G if t<50 else '#927664',K,7)
  for j in range(7):l([(j*90,0),(j*90,510)],K,5)
  r(-8,420,558,91,'#486562' if t<50 else '#7C6356',K,6)
 elif 46.22<=t<47.03:
  start('gate');actor('nena',235,359,2.11,'shock',True,1)
 elif t<49.98:
  start('gate');b=E(45.42,46.12)
  actor('ben',276+46*E(46.9,47.35),461-52*E(46.9,47.32),1.13,'shock',47.04<t<48.26,-1)
  gate(270,143,526,675,.97*b)
  if t>47:
   cam(14,467,1.73);r(-57,65,114,219,'#9985A1',K);el(0,0,99,99,H,K);el(-4,-83,43,43,H,K);cam()
 elif t<52:
  start('gate');actor('nena',270,376,2.09,'sad',True,1)
 elif t<60.06 or 62.4<=t<64.83 or 70<=t<71.9:
  start('pink');actor('ben',270,362,1.88-.29*E(54.5,55.4),'happy' if t>69 else 'sad',53.1<t<54.4 or 58.95<t<64.51,-.7,'box' if 54.91<t<69 else '',shake=13*sin(t*16)*(1-E(52.8,53.12)))
 elif t<62.4 or 67.54<=t<70 or 71.9<=t<74.51:
  start('old');actor('bert',279,341,1.64,'happy',False,0,'pen');table(539);candle(460,563);r(132,563,259,120,C,K)
  x=171+68*((t*.62)%1);y=608+4*sin(t*36)
  l([(150+j,608+3*sin(j*.5)) for j in range(int(x)-150)],M,2);l([(x-54,y-112),(x,y)],K,9);l([(190,508),(152,543),(x-27,y-58)],K,13);el(x-27,y-58,19,19,F,K);l([(354,508),(393,531),(384,588)],K,13);el(384,588,20,20,F,K)
 elif t<67.54:
  start('room');actor('nena',270,359,1.75,prop='env' if t<66 else 'note')
 elif t<81:
  start('room');actor('nena',270,350,1.74+.47*E(74.51,80.9),'closed' if t>78.7 else 'sad',False,0,'hug' if t>77.5 else 'note',tear=E(78.8,80.4))
 elif t<85.46 or t>=88.55:
  start('room');letter('La,',['Kumain ka na ba?','Papunta na ako.','May dala akong','pandesal.'],'Ben' if t>=89.69 else '')
  if t>=88.55:tx(270,526,'Nagmamahal,',28,M)
 else:
  start('road');ph=(t-85.46)*2
  actor('ben',187+ph*40*1.13-27*ph,416,1.13,'happy',False,.42,'bread',ph)
 for k in range(13):
  xx=(k*139+17*sin(t*.6+k))%540;yy=(k*53-t*(2+k%4))%700
  if xx<92 or xx>454:el(xx,yy,.6+.45*sin(k+t*2),.7,'#FFE0A4')
 # Storyboard camera coordinates in the 540 x 960 stage
 zoom=1;cx=270;cy=480
 def move(a,b,z1,x1,y1,z2,x2,y2):
  nonlocal zoom,cx,cy
  if a<=t<b:
   m=E(a,b);zoom=z1+(z2-z1)*m;cx=x1+(x2-x1)*m;cy=y1+(y2-y1)*m
 move(0,1.81,1.58,270,549,1.31,270,444)
 move(2.53,4.7,1.19,270,420,1.62,270,306)
 move(4.7,7.68,1.16,292,450,1.75,269,685)
 move(7.68,10.69,1.21,238,457,1.34,299,462)
 move(10.69,13.1,1.26,230,491,1.36,299,387)
 move(13.1,16.5,1.09,261,391,1.39,304,487)
 move(16.5,20,1.6,180,597,1.32,270,382)
 move(20,22.65,1.16,286,474,1.38,245,417)
 move(25.12,29.97,1.31,310,509,1.54,179,492)
 move(29.97,34.28,1.38,221,369,1.24,314,412)
 move(34.28,37.12,1.04,260,474,1.35,250,463)
 move(37.12,42.5,1.08,270,480,2.01,266,419)
 move(42.5,44.85,1.37,312,490,1.76,261,621)
 move(44.85,46.22,1.62,270,552,1.06,270,468)
 move(47.03,49.98,1.07,270,478,1.53,284,462)
 move(49.98,52,1.24,311,398,1.45,334,352)
 move(52,54.91,1.18,234,422,1.46,190,364)
 move(54.91,60.06,1.24,270,414,1.87,270,596)
 move(60.06,62.4,1.69,197,577,1.27,278,393)
 move(62.4,64.83,1.1,270,491,1.35,238,389)
 move(64.83,67.54,1.7,270,569,1.28,270,390)
 move(67.54,70,1.26,296,408,1.75,204,558)
 move(70,71.9,1.28,226,444,1.36,258,372)
 move(71.9,74.51,1.42,280,367,1.28,265,431)
 move(74.51,81,1.15,270,499,1.57,239,359)
 move(81,84.54,1.3,297,468,1.61,259,611)
 move(85.46,88.55,1.06,260,479,1.16,305,522)
 move(88.55,91.08,1.03,270,474,1.35,298,485)
 if 85.46<=t<88.55:
  cam(510-130*(t-85.46),835,1.11);plant(0,0,1.35);cam()
 w=1080/zoom;h=1920/zoom
 u=max(0,min(1080-w,2*cx-w/2));v=max(0,min(1920-h,2*cy-h/2))
 return im.resize((540,960),Image.Resampling.LANCZOS,box=(u,v,u+w,v+h))
pairs=[
(0.05,2.82,'00:00–00:03','Ang unang sulat','Mula sa nanginginig na sobre, angat sa mga mata ni Lola.'),
(3.92,6.42,'00:03–00:10','Tuwing Lunes','Dumaan sa bakuran. Ibaba ang tingin sa sobre sa gate.'),
(14.94,18.76,'00:10–00:19','Ang pirma','Mula sa pangalang Bert, lipat sa litrato sa tabi ng kandila.'),
(24.39,28.6,'00:19–00:29','Ang paalala','Sundan ang tingin ni Lola mula sa sulat papunta sa tasa.'),
(30.28,35.7,'00:29–00:36','“Bert? Nandiyan ka ba?”','Sa kalabog, lipat sa likod ng balikat. Hawakan ang kuha sa bakanteng gate.'),
(37.84,41.18,'00:36–00:41.4','Sa kurtina','Sumilip sa pagitan ng mga kurtina. Lumapit sa mata habang may mga yapak.'),
(41.92,42.98,'00:41.4–00:43.8','Ang kamay','Sa taas ng sahig, sundan ang dulo ng sobre. Itago muna ang mukha ng bata.'),
(45.46,47.92,'00:43.8–00:49','“Huli ka!”','Bumuka ang gate. Mula kay Lola, balik sa gulat ni Ben sa kabilang panig.'),
(49.56,52.32,'00:49–00:53.8','“Hindi po, La…”','Magkasalungat ang tingin nila. Lumapit kay Ben sa pag-iling.'),
(57.63,59.37,'00:53.8–01:03.7','Sino ang sumulat?','Bumaba sa kahon. Itapat ang mga sobre sa papel na sinusulatan ni Lolo.'),
(64.24,79.56,'01:03.7–01:20','Ang huling bilin','Mula sa huling sobre, dahan-dahang lumapit sa pagpatak ng luha.'),
(85.04,89.63,'01:20–01:30','Pandesal','Sabayan ang mga hakbang ni Ben. Padaanin ang halaman sa harap. Tapusin sa pirma.')]
def typeface(n,b=True):
 return ImageFont.truetype(font_path('segoeuib.ttf' if b else 'segoeui.ttf'),n)
def board(k):
 page=Image.new('RGB',(1440,1910),'#F5F2E9');pen=ImageDraw.Draw(page)
 def label(x,y,s,n,col='#313D45',bold=True):
  pen.text((x,y),s,font=typeface(n,bold),fill=col,anchor='lt')
 label(55,42,'Ang Sulat ng Patay',57)
 label(56,121,['01   /   Ang misteryo','02   /   Ang pagbabantay','03   /   Ang huling bilin ni Lolo'][k],30,'#466B67')
 label(1018,56,'ANIKUWENTO    /    9:16',28)
 for j,c in enumerate(['#495E76','#839DA2','#A5B6AA','#D5BB99','#D99E82','#9C88A2']):pen.rounded_rectangle((1020+60*j,115,1074+60*j,145),8,c)
 for q in range(4):
  a,b,span,title,note=pairs[4*k+q];x=56+(q%2)*685;y=197+(q//2)*846
  for j,u in enumerate((a,b)):
   frame=shot(round(u*30))
   page.paste(frame.resize((306,544),Image.Resampling.LANCZOS),(x+332*j,y))
  pen.ellipse((x+296,y+250,x+342,y+296),fill='#F5F2E9')
  pen.line([(x+307,y+273),(x+330,y+273)],'#45645E',4)
  pen.line([(x+322,y+265),(x+330,y+273),(x+322,y+281)],'#45645E',4)
  label(x,y+566,span,26,'#526E69')
  label(x,y+610,title,36)
  line='';dy=0
  for w in note.split():
   if pen.textlength(line+w,font=typeface(27,False))>631:
    label(x,y+670+dy,line,27,'#46535B',False);line='';dy+=36
   line+=w+' '
  label(x,y+670+dy,line,27,'#46535B',False)
  assert dy<=72
  pen.line((x,y+801,x+638,y+801),fill='#CCCBBF',width=2)
 page.save(f'../Sulat-Timeline-R2-{k+1}.jpg',quality=95)
 return page.resize((504,669))
if __name__=='__main__':
 proof=Image.new('RGB',(1512,669))
 for k in range(3):proof.paste(board(k),(504*k,0))
 proof.save('proof2.jpg',quality=93)

 sheet=Image.new('RGB',(1440,1135),'#F5F2E9');labels=ImageDraw.Draw(sheet)
 labels.text((45,20),'Detalye ng galaw',font=typeface(48),fill='#313D45')
 for j,(caption,us) in enumerate([('Hawak sa sulat at tasa',[24.3,26.6,29.12]),('Pag-angat ng kahon',[54.02,54.99,56.27]),('Paglakad na may pandesal',[85.4,85.65,85.9])]):
  labels.text((45,202+335*j),caption,font=typeface(26),fill='#45645E')
  for m,u in enumerate(us):
   t=u+1.08;voice=0;start('room' if j==0 else 'gate' if j==1 else 'road')
   if j<2:actor('nena' if j==0 else 'ben',270,210,1.88,prop='cup' if j==0 else 'box');frame=im.crop((60,423,1020,1249))
   else:actor('ben',215+40*m*.5*1.03,272,1.03,'happy',False,.42,'bread',m*.5);frame=im.crop((60,333,1020,1159))
   sheet.paste(frame.resize((356,306),Image.Resampling.LANCZOS),(315+367*m,98+j*335))
 sheet.save('../Sulat-Poses-R2.jpg',quality=94)
 sheet.resize((720,568)).save('posecheck.jpg',quality=92)

