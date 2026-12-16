from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
import numpy as np,math,random
from pathlib import Path
from functools import lru_cache
O=Path('../outputs')
K='#21182c';H='#151223';C='#fff1d1';G='#285b57';Y='#f6bd5c';R='#b64d39';B='#293a51'
@lru_cache(None)
def font(n):return ImageFont.truetype('C:/Windows/Fonts/seguibl.ttf',n)
from math import sin,cos,pi,sqrt
S=1.5
def pt(x,y):return(round(x*S),round(y*S))
def rect(x,y,w,h,c,o=None,r=0):d.rounded_rectangle((*pt(x,y),*pt(x+w,y+h)),round(r*S),c,o,7)
def el(x,y,a,b,c,o=None,w=6):d.ellipse((*pt(x-a,y-b),*pt(x+a,y+b)),c,o,round(w*S))
def ln(p,c=K,w=6):
 d.line([pt(*z) for z in p],c,round(w*S),joint='curve')
 for x,y in [p[0],p[-1]]:el(x,y,w/2,w/2,c)
def pg(p,c):d.polygon([pt(*z) for z in p],c)
def tx(x,y,s,n,c=C,w=0):d.text(pt(x,y),s,c,font(round(n*S)),anchor='mm',stroke_width=w,stroke_fill=K)
def start(a):
 global im,d
 im=a;d=ImageDraw.Draw(a)
def wash(x,y,r,color,power):
 yy,xx=np.mgrid[:128,:72];mask=np.clip(power*np.exp(-((xx*10-x)**2+(yy*10-y)**2)/r**2),0,255).astype('uint8')
 im.paste(color,(0,0,1080,1920),Image.fromarray(mask).resize(im.size))
def floor(y,c1,c2):
 rect(0,y,720,1280-y,c1)
 for j in range(-8,9):ln([(285+j*72,y),(285+j*235,1280)],c2,3)
 for a in [35,90,180,310,490]:ln([(0,y+a),(720,y+a)],c2,3)
def book(x,y,s=1):
 rect(x,y,148*s,184*s,K,None,9);rect(x+5,y+6,140*s,171*s,C,None,7);rect(x,y,148*s,162*s,G,K,6)
 ln([(x+20*s,y+7),(x+20*s,y+153*s)],Y,3)
 rect(x+39*s,y+25*s,87*s,25*s,C)
def bg(k):
 random.seed(8)
 start(ImageOps.colorize(Image.linear_gradient('L').resize((1080,1920)),'#497ca7','#f9d583').convert('RGB'))
 if k=='house':
  for j in range(19):
   x=j*49-65;rect(x,0,49,960,'#814120' if j%2 else '#73351e');ln([(x,0),(x,960)],'#3e2220',3)
   for i in range(4):
    y=random.randrange(800);ln([(x+11,y),(x+12,y+random.randrange(30,140))],'#652f19',1)
  floor(864,'#573023','#2e1920')
  pg([(0,0),(720,0),(720,76),(0,159)],'#271623')
  rect(0,232,296,417,'#422420',K);rect(0,251,274,366,'#182846')
  el(167,351,50,50,'#ffeabb');el(148,337,46,46,'#182846')
  for j in range(15):el(random.randrange(251),random.randrange(390,590),2,2,C)
  rect(119,246,17,389,'#442128');rect(0,475,282,15,'#422627')
  rect(420,516,300,26,'#251522');rect(463,424,57,92,'#dfb66c');el(491,411,9,21,'#fff7cf')
  wash(495,421,209,'#ffb23f',176)
  rect(35,741,262,30,'#432022');rect(56,770,24,190,'#281721');rect(255,770,24,190,'#281721')
  rect(49,681,72,61,'#b6d4ca',K,9)
 elif k in ['gate','road']:
  wash(102,356,470,'#ffdf9e',234);el(120,364,63,63,'#ffecc8')
  for j in range(9):el(95*j,629,140,125,'#536852')
  for x,y in [(-112,537),(347,459)]:
   pg([(x,y),(x+300,y+30),(x+300,840),(x,870)],'#b0724a')
   pg([(x+300,y+30),(x+423,y-44),(x+423,809),(x+300,840)],'#664137')
   pg([(x-39,y),(x+27,y-106),(x+362,y-57),(x+319,y+47)],'#623339')
   for a in range(6):ln([(x,y+65+44*a),(x+298,y+96+37*a)],'#754330',3)
   for a in [28,156]:
    rect(x+a,y+86,98,132,'#182f34');rect(x+a+45,y+86,9,132,'#94603a')
  for x in (66,613):
   ln([(x,875),(x-17,276)],'#403431',22)
   for j in range(8):
    a=math.pi*j/4;u=191*math.cos(a);v=100*math.sin(a)
    pg([(x-17,276),(x-48+u*.6,220+v*.6),(x+u,291+v),(x+u*.5,259+v*.6)],'#214b43' if j%2 else '#36543a')
  for b in (0,23):ln([(x,169+77*math.sin(x/220)+b) for x in range(0,730,8)],K,3)
  rect(0,826,720,454,'#85715d');pg([(0,926),(720,855),(720,1280),(0,1280)],'#645c58')
  if k=='gate':
   for x in range(15,720,42):rect(x,365,10,517,'#273435')
   for y in (481,799):rect(0,y,720,17,'#242e32')
   for x in [0,603]:rect(x,351,116,550,'#c8a36e');rect(x,365,24,536,'#876443')
   rect(0,248,720,132,G,K);tx(360,312,'PAARALANG BAYAN',53)
  else:
   rect(-50,457,399,383,'#215b54',K,27);rect(332,546,220,286,'#ce8d40',K,24);rect(352,567,167,119,B,K,6)
   rect(0,737,334,19,Y);tx(156,646,'LINIS BAYAN',36)
   for x in (88,442):el(x,819,70,70,K);el(x,819,35,35,'#8a827e')
 elif k=='hall':
  rect(0,0,720,1280,'#c9ab79');floor(745,'#af8460','#805c4c')
  rect(0,174,720,218,'#134340');tx(360,285,'PAGTATAPOS',59,Y)
  for x in [-20,591]:
   for j in range(5):rect(x+j*31,0,33,757,['#621d31','#883244'][j%2])
  for j in range(8):el(46+j*91,121,9,9,C)
  for j in range(3):rect(0,690+j*59,720,53,'#623635');rect(0,684+j*59,720,8,'#d29155')
 else:
  rect(0,0,720,1280,'#ac7751');floor(884,'#73412c','#50271f')
  for j in range(3):
   x=j*265-40;rect(x,188,260,681,'#553029',K)
   for a in range(5):
    y=207+a*130;rect(x+14,y,230,115,'#301e27')
    for b in range(10):
     h=random.randint(60,111);z=x+18+22*b;rect(z,y+112-h,19,h,random.choice([G,R,'#4c647c','#a37339','#657653']));rect(z+2,y+126-h,15,4,C)
  rect(95,93,530,108,G,K);tx(360,142,'SILID-AKLATAN',49)
  wash(280,264,324,'#ffbc66',90)
 return im
def actor(x,foot,s,dad=False,face='sad',mouth=0,suit='shirt',reach=0,side=1,walk=None,tilt=0,down=0,goal=None,other=None,look=0):
 phase=t+dad*.77
 bob=2.1*sin(3.7*phase)+down
 legs=[]
 swing=0
 if walk:
  startx,pace,count=walk
  pace=max(0,min(count,pace));n=min(int(pace),count-1);f=pace-n
  length=88*s
  x=startx+length*pace
  bob+=5*sin(2*pi*f);swing=(-1)**n*sin(pi*f)*35
  for j in [-1,1]:
   if j==(-1)**(n+count):
    z=n+.5;lift=0
   else:
    left=n-.5 if n else -.22
    right=n+1.5 if n<count-1 else n+1.40
    z=left+(right-left)*(.5-.5*cos(pi*f));lift=34*sin(pi*f)**1.5
   legs.append((j,(startx+length*z-x)/s,lift))
 else:legs=[(j,36*j,0) for j in [-1,1]]
 head=False
 angle=tilt+.017*sin(phase*3);ca=cos(angle);sa=sin(angle)
 def p(a,b):
  if head:a,b=ca*a-sa*(b+277),sa*a+ca*(b+277)-277
  return (x+a*s*side,foot+(b+bob)*s)
 def l(q,c=K,w=10):ln([p(*z) for z in q],c,max(1,round(w*s)))
 def e(a,b,u,v,c,o=None,w=7):el(*p(a,b),s*u,s*v,c,o,max(1,round(s*w)))
 def shape(q,c):pg([p(*z) for z in q],c)
 skin='#bc7d50' if dad else '#ecad7a';shirt={'work':'#32817b','grad':'#ede8d7','shirt':'#e8cca0' if dad else '#c75c4b'}[suit]
 el(x-8*s,foot-3*s,106*s,11*s,'#403038')
 for j,dx,lift in legs:
  leg=j*(9+24*max(0,1-(count-pace)*3) if walk else 33)
  knee=(leg+dx)*.5+lift*.91+max(0,down)*.44
  l([(leg,-110),(knee,-56-lift*.6-bob*.5),(dx,-11-lift-bob)])
  e(dx+5,-8-lift-bob,22,8,K)
 if not dad:e(-6,-326,128,111,K)
 outline=[(-54,-285),(-71,-251),(-78,-142),(-71,-100),(67,-100),(78,-144),(70,-250),(54,-285)]
 shape(outline,K);shape([(a*.87,(b+190)*.91-190) for a,b in outline],shirt)
 shape([(38,-271),(59,-244),(68,-141),(58,-109),(21,-109),(45,-135),(49,-236)],'#aa987a' if suit=='grad' or dad and suit!='work' else '#265656' if dad else '#a14040')
 if suit=='grad':l([(-48,-274),(0,-220),(48,-274)],B,12);e(0,-215,10,10,Y)
 if suit=='work':
  for j in [-1,1]:l([(39*j,-273),(45*j,-118)],Y,11)
  l([(-64,-161),(62,-161)],Y,11)
 if dad and suit=='shirt':
  for y in [-236,-207,-178]:e(0,y,4,4,K)
 for j in [-1,1]:
  u=reach if j>0 else 0;z=(j*(94+68*u)+swing*j,-119-121*u-abs(swing)*.6)
  target=goal if j==1 else other
  if target:z=((target[0]-x)*side/s,(target[1]-foot)/s-bob)
  ax,ay=j*61,-248
  vx,vy=z[0]-ax,z[1]-ay
  dist=max(1,sqrt(vx**2+vy**2));bend=min(49,sqrt(max(60,74**2-(dist/2)**2)))
  l([(ax,ay),(ax+vx/2+j*vy*bend/dist,ay+vy/2-j*vx*bend/dist),z]);e(*z,14,14,K)
 head=True
 e(0,-388,129,119,K);e(0,-379,117,101,'#97583c' if dad else '#c78560');e(6,-384,109,102,skin)
 shape([(-120,-384),(-122,-436),(-84,-479),(-6,-506),(87,-482),(121,-429),(117,-382),(84,-421),(43,-416),(24,-437),(-79,-414)],K)
 if dad and suit=='work':
  e(0,-471,122,64,G,K);l([(-112,-449),(149,-449)],K,19);l([(-106,-450),(142,-450)],G,8);e(14,-491,12,12,Y)
 elif suit=='grad':
  shape([(-154,-510),(0,-561),(154,-510),(0,-461)],K);shape([(-128,-510),(0,-551),(128,-510),(0,-471)],B);l([(0,-511),(-104,-486),(-104,-418)],Y,5);e(-104,-413,6,12,Y)
 elif not dad:
  e(-105,-443,19,13,Y,K,4);e(-79,-448,15,12,Y,K,4)
 for j in [-1,1]:
  a=44*j+6;e(a,-340,19,8,'#cf735d' if dad else '#ed8e73')
  v=10 if face in ('sad','tear') else 0
  l([(a-j*17,-395-v),(a+j*17,-395+v)],K,7)
  if phase%3.17<.107:l([(a-10,-364),(a+10,-364)],K,6)
  elif face=='happy':l([(a-12,-359),(a-7,-367),(a,-370),(a+7,-367),(a+12,-359)],K,7)
  else:
   if face=='shock':e(a,-364,22,24,'#fff6e4',K,5)
   e(a+2+look,-363,10,14,K)
  if face=='tear':
   h=-332+28*((phase+j*.17)%1.3)/1.3;l([(a,-350),(a,h)],'#9cd4ef',7);e(a,h,8,10,'#9cd4ef',K,2)
 if mouth>.04:
  u,v=12+9*mouth,4+17*mouth;e(6,-318,u,v,'#6e2235',K,4);e(6,-318+v*.36,u*.49,v*.24,'#c55a60')
 else:
  z=9 if face=='happy' else -6 if face in ('sad','tear') else 0
  l([(-14,-317),(0,-317+z),(12,-317+z),(25,-317)],K,6)
 if dad:
  for j in range(-3,4):e(j*11,-293-abs(j)*2,2,3,K)
