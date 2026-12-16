import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anikuwento_assets import font_path

import os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from village import *
import village as V,rig as R,subprocess as sp,imageio_ffmpeg as ff,json
os.chdir(Path(__file__).resolve().parent)
amps=np.load('../amp.npy')
words=json.loads(Path('../words.json').read_text('utf-8-sig'))
skin='#E7A476';cloth='#97677F';paper='#F9E9C6'
def E(a,b):return smooth(t,a,b)
def pulse(a,b,c,d):return E(a,b)-E(c,d)
def edge(q,c,o=ink,w=4):
 pg(q,c);ln(q+[q[0]],o,w)
def env(x,y,s=1,flap=0):
 def p(a,b):return x+s*a,y+s*b
 edge([p(-91,-55),p(91,-55),p(91,55),p(-91,55)],paper,'#663D43',4*s)
 ln([p(-87,52),p(0,-10),p(87,52)],'#C39473',2*s)
 edge([p(-90,-54),p(90,-54),p(0,9-128*flap)],'#ECD3A6','#A97258',2*s)
 el(x,y+(9-128*flap)*s,12*s,12*s,'#A44843','#72323B',3*s)
def sheet(x,y,s=1):
 edge([(x+s*a,y+s*b) for a,b in [(-91,-70),(91,-70),(86,70),(-86,70)]],paper,'#6F4850',4*s)
 ln([(x-86*s,y),(x+86*s,y)],'#DEC4A1',2*s)
def handtext(x,y,st,n,c=ink):
 R.d.text(pt(x,y),st,font=script(round(n*1.5)),fill=c,anchor='mm')
@lru_cache(None)
def script(n):return ImageFont.truetype(font_path('LHANDW.TTF'),n)
def person(who,x,y,s,yaw=0,angle=0,exp='worry',prop='',ph=None,body=None,blink=False,voice=False,gaze=0,down=0,grip=0):
 kid=who=='ben';gran=who=='nena';bert=who=='bert'
 if body is None:body=yaw*.63
 lean=ph!=None;ph=ph or 0
 swing=cos(pi*ph)*lean
 rise=(4.6*sin(2*pi*ph)+3*(1-abs(sin(pi*ph))))*lean+1.7*sin(t*3.2+x*.001)
 X=x;Y=y
 def p(a,b):return X+a*s,Y+b*s
 def line(z,c=ink,w=8):ln([p(*a) for a in z],c,w*s)
 def o(a,b,u,v,c,out=None,w=6):el(*p(a,b),s*u,s*v,c,out,max(1,round(s*w)))
 def q(z,c):pg([p(*a) for a in z],c)
 if exp=='notice':rise=0
 if exp!='portrait':
  q([(-16,0),(32,0),(-115,42),(-194,52)],'#86575B' if t>41 else '#65465A')
  o(-4,-1,81,7,'#513341')
  for j in [1,-1]:
   hip=(1-abs(body))*26*j
   if lean:
    f=(ph+(j<0))%2
    if f<=1:dx=83*(.5-f);lift=0
    else:
     u=f-1;dx=83*(-.5+2*u*u*(3-2*u)-u);lift=31*sin(pi*u)**1.4
   else:dx=hip+j*7;lift=0
   fy=-9-lift;hy=-101+rise
   vx=dx-hip;vy=fy-hy;dist=hypot(vx,vy)
   bend=sqrt(max(0,51**2-(dist*.5)**2))*(.95 if lean else .22)
   knee=((hip+dx)/2+bend*vy/dist,(hy+fy)/2-bend*vx/dist)
   line([(hip,hy),knee,(dx,fy)],ink,11);o(dx+6,fy+1,20,8,ink);line([(dx-10,fy+6),(dx+23,fy+6)],'#3e2734',3)
  Y+=s*rise
  if kid and prop!='box':
   pack=-body*71-29*(1-abs(body));yy=-171+4*sin(2*pi*ph-.78)*lean
   o(pack,yy,42,72,teal,ink,7)
   if abs(body)>.38:
    off=pack-23*body;o(off,yy+20,21,33,'#175051',ink,4);line([(off-11,yy+8),(off+12,yy+8)],gold,4)
  w=67-13*abs(body)
  points=[(-w+15,-255),(-w,-221),(-w,-113),(-w+12,-94),(w-13,-94),(w,-110),(w,-216),(w-15,-255)]
  q(points,ink);q([(a*.873,(b+175)*.898-175) for a,b in points],cloth if gran else '#E6C99D' if bert else '#e3a544')
  q([(-w+10,-216),(-w+27,-197),(-w+24,-129),(-w+46,-104),(-w+17,-104),(-w+10,-124)],'#764760' if gran else '#BA855D' if bert else '#BE6E38')
  line([(-14+24*body,-238),(23*body,-219),(14+23*body,-238)],cream,6)
  if gran:
   for k in range(3):o(5*body,-201+20*k,4,4,cream)
  if kid and prop!='box':
   for j in [-1,1]:
    if j==1 and body>.66:continue
    a=j*38*(1-abs(body))+body*7;line([(a,-239),(a+7*body,-183),(a,-117)],teal,10)
 flat=p
 tilt=.025*sin(2*pi*ph)*lean+angle
 def p(a,b):return(X+s*(a*cos(tilt)-(b+248)*sin(tilt)),Y+s*(a*sin(tilt)+(b+248)*cos(tilt)-248))
 if gran:
  o(-64-28*yaw,-443,49,48,ink);o(-64-28*yaw,-443,41,40,'#ACA1AE')
  line([(-83-28*yaw,-461),(-68-28*yaw,-472),(-55-28*yaw,-473)],'#CEC0BA',5)
 o(0,-337,115,108,ink)
 shift=23*yaw
 o(shift,-329,105-17*abs(yaw),94,'#bd734f')
 o(shift+4,-333,99-17*abs(yaw),86,skin if not bert else '#DA9467')
 for j in [-1,1]:
  if j*yaw<.25:
   ear=j*99 if j*yaw>0 else j*(99-53*abs(yaw))
   o(ear,-315,15,20,'#de956a',ink,5)
   if gran:o(ear,-294,6,6,gold,ink,2)
 hair=[(-105,-339),(-95,-389),(-68,-423),(0,-444),(81,-407),(105,-349),(61,-365),(30,-390),(-6,-367),(-10,-386),(-78,-364)]
 if kid:
  q([(a+18*yaw*(1-abs(a)/107),b) for a,b in hair],ink)
  q([(-50+14*yaw,-421),(-69+19*yaw,-461),(-13+17*yaw,-443),(26+25*yaw,-464),(25+23*yaw,-412)],ink)
  line([(-73,-396),(-48,-414),(-24,-417)],'#53354a',5)
 else:
  cut=[(-105,-331),(-98,-374),(-68,-414),(-36,-432),(5,-438),(48,-429),(82,-406),(100,-370),(105,-336),(58+22*yaw,-364),(24+25*yaw,-392),(-21+21*yaw,-365)]
  if bert:cut=cut[:9]+[(65,-385),(15,-395),(-44,-389)]
  q(cut,'#ACA3AE' if gran else '#857278');line(cut[8:]+cut[:1],ink,6)
  line([(-76,-393),(-56,-411),(-31,-420)],'#D6C7BF' if gran else '#B79D8A',5)
 grin=exp in ('smile','joy','portrait')
 close=blink or exp=='joy' or (exp!='portrait' and abs(((t+(.32 if kid else 0))%3.57)-1.23)<.065)
 if exp=='notice':
  sur=smooth(beat,1.69,2.44)
  hold=smooth(beat,2.5,3.36)
  lid=1-smooth(beat,1.21,1.29)+smooth(beat,1.35,1.47)
  close=lid<.18
 if gran:line([(62*yaw-10,-319),(62*yaw+10,-319)],ink,3)
 for j in [-1,1]:
  f=max(0,min(1,(.99-j*yaw)*4))
  if f<.12:continue
  a=62*yaw+j*40*(1-.43*abs(yaw))
  o(a,-296,16*f,7,'#DA7E6A')
  b=-352-(8 if exp=='shock' else 3)+1.5*sin(4*t)*(exp!='portrait')
  h=9 if exp in ('worry','cry') else 3
  if exp=='notice':
   b=-357-11*sur+2*hold+j*3.7*(1-sur)
   h=7-5*sur+2*hold
  line([(a-13*f,b-h*j),(a+13*f,b+h*j)],ink,6)
  if gran:
   o(a,-319,(31-13*abs(yaw))*f,28,None,ink,3)
   if yaw*j<=0:line([(a+j*(30-13*abs(yaw))*f,-321),(j*98*(1-abs(yaw))-yaw*46,-326)],ink,3)
  if exp=='joy' or exp=='portrait':line([(a-11,-314),(a-6,-321),(a,-324),(a+6,-321),(a+11,-314)],ink,5)
  elif close:line([(a-9*f,-319),(a,-316),(a+9*f,-319)],ink,5)
  else:
   g=3*yaw+gaze*5
   if exp=='notice':
    eye=-319+down*5;eh=(11.6+4.2*sur-1.15*hold)*lid
    o(a+g,eye,9.1+1.1*sur,eh,ink)
    o(a+g+2,eye-.4*eh,2.4+.55*sur,3*lid,cream)
    if sur>.24:o(a+g-3,eye+.36*eh,1.65*sur,1.65*sur,cream)
   else:
    o(a+g,-319+down*5,9*f,14 if exp=='shock' else 13,ink);o(a+g+2,-324+down*5,2.4*f,3,cream)
  if exp=='cry' and j==-1:
   z=E(78.36,80.36);line([(a,-308),(a,-308+52*z)],'#9DDEF0',5);o(a,-308+52*z,6*z+1,8*z+1,'#B5E6EF','#5A8796',1)
 a=64*yaw
 if exp=='notice':
  gap=smooth(beat,2.18,2.59)-.37*smooth(beat,2.84,3.34)
  if gap<.12:line([(a+k,-272-(5-4*sur)*(1-(k/15)**2)) for k in range(-15,16,3)],ink,5)
  else:
   o(a,-272+gap*2,14-2*gap,2+10*gap,'#66213A',ink,3)
   if gap>.5:o(a,-272+gap*7,5.6*gap,2.6*gap,'#DF8576')
 elif voice and amp>.045:
  ww=(12+amp*8)*mouth;hh=4+amp*15
  o(a,-274,ww,hh,'#71223b',ink,3);o(a,-274+hh*.43,ww*.45,hh*.24,'#f28278')
 elif exp=='shock' and not voice:o(a,-274,10,10,'#6D2838',ink,3)
 else:line([(a+k,-274+(10 if grin or exp=='cry' else -5 if exp=='worry' else 0)*(1-(k/15)**2)) for k in range(-15,16,3)],ink,5)
 if bert:
  for j in [-1,1]:o(a+13*j,-287,17,8,'#6D595B',ink,2)
 if exp=='portrait':return
 p=flat
 # Shoulder and wrist targets in torso coordinates. Equal segment lengths.
 def arm(j,u,v):
  ax=55*j*(1-abs(body)*.78);ay=-220
  dx=u-ax;dy=v-ay;dist=hypot(dx,dy);L=61
  assert 1<dist<2*L,(t,who,prop,dist,j,u,v)
  bend=sqrt(L**2-dist**2/4)
  joint=((ax+u)*.5+j*dy*bend/dist,(ay+v)*.5-j*dx*bend/dist)
  line([(ax,ay),joint,(u,v)],ink,10)
  o(*joint,5,5,ink)
 def hold(u,v):o(u,v,13,13,ink)
 if prop in ('env','note','hug','open'):
  by=-154+3*sin(3*t)-29*grip
  if exp=='notice':by=-153
  for j in [-1,1]:arm(j,j*76,by+9)
  if prop=='note':sheet(*p(0,by),.9*s)
  elif prop=='open':
   env(*p(0,by+22),.9*s,.82*E(65.69,66.33))
   if t>66.33:
    amt=E(66.33,67.24)
    sheet(*p(0,by+12-19*amt),.85*s*(.18+.82*amt))
  else:env(*p(0,by),.94*s)
  for j in [-1,1]:hold(j*76,by+9)
 elif prop=='cup':
  cy=-135-48*pulse(25.41,27.66,29.37,30.7)+2*sin(t*4)
  by=-160+12*E(27.45,28.64)
  arm(-1,-105,cy);arm(1,87,by+10)
  o(-99,cy,16,16,None,ink,6);q([(-93,cy-26),(-30,cy-26),(-37,cy+30),(-87,cy+30)],ink)
  q([(-89,cy-25),(-34,cy-25),(-41,cy+25),(-83,cy+25)],'#A4524C')
  o(-61,cy-25,30,7,'#52323C',ink,3)
  for h in [0,1]:line([(-70+16*h+3*sin(k*.19+t*3),cy-36-k) for k in range(25)],cream,2)
  sheet(*p(48,by),s*.56);hold(-1*105,cy);hold(87,by+10)
 elif prop=='box':
  by=-126-41*E(54.93,57.47)+9*E(62.6,63.7)
  for j in [-1,1]:arm(j,77*j,by+16)
  case(*p(0,by),s,E(55.54,57.23))
  for j in [-1,1]:hold(77*j,by+16)
 elif prop=='bread':
  bx=48;by=-155+4*swing
  arm(1,bx+45,by+9);arm(-1,bx-36,by+8)
  env(*p(bx+21,by-31),s*.55)
  for i in range(3):o(bx-30+i*25,by-10-(i%2)*11,17,15,'#EAB577',ink,3);o(bx-34+i*25,by-15-(i%2)*11,7,4,cream)
  q([(bx-49,by),(bx+49,by),(bx+37,by+61),(bx-39,by+61)],ink)
  q([(bx-44,by+4),(bx+44,by+4),(bx+32,by+56),(bx-34,by+56)],'#B37745')
  line([(bx-36,by+32),(bx+35,by+32)],cream,3)
  hold(bx-36,by+8);hold(bx+45,by+9)
 elif prop not in ('pen','curtain'):
  for j in [1,-1]:
   u=j*(83-72*abs(body)-swing*57);v=-107-22*abs(swing)
   arm(j,u,v);hold(u,v)

def case(x,y,s,a):
 def p(i,j):return x+i*s,y+j*s
 h=57*a
 edge([p(-80,-4),p(-80,-4-h),p(80,-4-h),p(80,-4)],'#9B6249',ink,5*s)
 if h>12:
  edge([p(-70,-4),p(-70,4-h),p(70,4-h),p(70,-4)],'#604045',ink,3*s)
  for j in range(4):
   env(*p(-8+5*j,-a*23+j*9),s*.62*a)
 edge([p(-85,0),p(85,0),p(79,62),p(-79,62)],'#985C41',ink,5*s)
 ln([p(-80,11),p(80,11)],'#D89256',4*s);ln([p(-75,52),p(75,52)],'#CE8C56',3*s)
 edge([p(-10,-3),p(10,-3),p(10,18),p(-10,18)],gold,ink,3*s)
def candle(x,y,s=1):
 el(x,y,48*s,10*s,'#663C42')
 rect(x-21*s,y-104*s,42*s,104*s,cream,'#936554',4)
 el(x,y-104*s,20*s,5*s,'#F8CA89')
 ln([(x,y-103*s),(x,y-118*s)],ink,4)
 a=4*sin(t*7);el(x+a*.6,y-135*s,12*s,(23+a)*s,'#E68B47');el(x,y-130*s,7*s,16*s,cream)
 wash(x,y-132*s,120*s,'#FFB854',52+6*a)
def pot(x,y,s):
 for i in range(10):
  a=i*pi/10;u=88*s*cos(a);v=-115*s*sin(a)
  pg([(x,y),(x+.6*u-11*s,y+.72*v-23*s),(x+u,y+v-31*s),(x+.5*u+15*s,y+.6*v)],['#315557','#577265','#305053'][i%3])
 pg([(x-58*s,y),(x+58*s,y),(x+40*s,y+86*s),(x-40*s,y+86*s)],'#924D45')
 rect(x-62*s,y-8*s,124*s,19*s,'#BD7654')
def wood(y):
 rect(0,y,720,1280-y,'#AD7154')
 for j in range(9):
  yy=y+17+j*75
  ln([(0,yy),(720,yy)],'#855049',3)
  for k in range(3):
   u=265*k+39*sin(j+k);ln([(u,yy+24),(u+96,yy+22)],'#BF8660',2)
 ln([(0,y),(720,y)],'#6E4242',7)
@lru_cache(None)
def wall(night):
 start(ImageOps.colorize(Image.linear_gradient('L').resize((1080,1920)),'#4D405A' if night else '#936258','#966157' if night else '#F4CD95'))
 for k in range(18):ln([(0,k*65),(720,k*65)],'#563D4D' if night else '#85554B',2)
 for x in [45,598]:
  rect(x,0,28,1050,'#4B3140' if night else '#744343')
 rect(0,790,720,500,'#70505B' if night else '#BB7D5B')
 for i in range(-4,8):ln([(360+i*77,790),(360+i*184,1280)],'#5A3F4B' if night else '#8F5D52',2)
 for i in [798,846,920,1032,1190]:ln([(0,i),(720,i)],'#5C404D' if night else '#985E50',3)
 return R.im.copy()
def room(night,pan=0):
 start(wall(night).copy())
 a=84-pan*.36
 rect(a-16,91,539,530,'#543644')
 rect(a,109,508,480,'#677998' if night else '#EAB480')
 el(a+362,246,62,62,'#CFD3CE' if night else '#FFE0A3')
 for i in range(4):
  u=a+127*i
  pg([(u,508),(u,389),(u+68,321-33*sin(i)),(u+127,398),(u+127,578),(u,578)],'#48516B' if night else '#C07A59')
  rect(u+46,429,53,88,'#EBA663' if night else '#8B5147')
 for k in range(6):ln([(a+101*k,105),(a+101*k,598)],'#513440',10)
 for k in range(5):ln([(a,110+119*k),(a+509,110+119*k)],'#583642',9)
 for j in [0,1]:
  x=a-34+j*578;g=1-j*2;u=sin(t*1.84+j)*9
  pg([(x,61),(x+g*137,61),(x+g*51+u,447),(x+g*108+u*2,702),(x,716)],'#484359' if night else '#57746C')
  for m in [34,68,103]:ln([(x+g*m,71),(x+g*m*.35+u,442),(x+g*m*.79+u*2,684)],'#5D5369' if night else '#708C7B',8)
  ln([(x,445),(x+g*55+u,450)],gold,9)
 rect(a-42,50,600,24,'#40293A');rect(a-15,594,546,23,'#673B3F')
 pg([(a+10,799),(a+356,799),(a+80,1260),(-260,1260)],'#83606A' if night else '#D1976C')
 pot(684-pan*.86,680,1.31)
def street(x=450):
 V.draw(t,x)
def fence(amount,dx=0):
 for j in [-1,1]:
  a=360+j*342+dx;b=360+j*342*amount+dx
  rect(a-25,284,50,703,'#9B6053',ink);rect(a-37,257,74,43,'#D39768',ink)
  edge([(a,316),(b,316+118*amount),(b,957-89*amount),(a,957)],'#28514F',ink,6)
  for k in range(7):
   v=k/7;u=a+(b-a)*v
   ln([(u,317+118*amount*v),(u,956-89*amount*v)],'#183C42',4)
   ln([(u+3,318+118*amount*v),(u+3,956-89*amount*v)],'#486F62',2)
  for y in [355,538,898]:
   ln([(a,y),(b,y+amount*(.32*(682-y)))],'#53786B',15)
  el(b+j*31*(1-amount),677,12,14,'#D09256',ink,4)
def nightyard(pan=0):
 start(ImageOps.colorize(Image.linear_gradient('L').resize((1080,1920)),'#3E405F','#BA7F7B',mid='#746988',midpoint=117))
 el(490-pan*.2,190,57,57,'#EAD9B7')
 for i in range(21):el((i*133)%720,22+(i*91)%259,1.6,1.6,cream)
 for j in [0,1]:
  x=61+j*590-0.5*pan
  ln([(x,678),(x-24,235)],'#47314A',12)
  for i in range(9):
   ang=i*.71;u=157*cos(ang);v=70*sin(ang)
   pg([(x-25,235),(x+u*.5-26,191+v*.45),(x+u,260+v+8*sin(t*2+i)),(x+u*.4,233+v*.6)],'#2F394E' if i%2 else '#334953')
  ln([(x,177),(x,768)],ink,8)
 ln([(64+i*30-pan*.5,185+58*sin(i*pi/20)) for i in range(21)],ink,2)
 rect(0,814,720,500,'#775563')
 for i in range(4):ln([(0,870+i*113),(720,870+i*113)],'#604456',3)
 pg([(0,956),(671,956),(221,1280),(0,1280)],'#64465B')
 fence(0,-pan)
 pot(678-1.3*pan,899,1.36);pot(26-1.3*pan,908,1.58)
def card(title,lines,sign='',zoom=1,lift=0):
 wood(0)
 x=355+4*sin(t*2);y=535+lift
 def p(i,j):return x+zoom*i,y+zoom*j
 edge([p(-279,-319),p(283,-319),p(283,333),p(-279,333)],'#7F4A40','#7F4A40')
 edge([p(-282,-334),p(269,-334),p(269,319),p(-282,319)],paper,'#805145')
 for j in range(11):ln([p(-254,-249+j*51),p(240,-249+j*51)],'#E8CEAB',1.6)
 handtext(*p(-24,-228),title,40*zoom,'#814544')
 for i,v in enumerate(lines):handtext(*p(0,-102+64*i),v,30*zoom)
 if sign:handtext(*p(103,212),sign,43*zoom,teal)
 for j in [-1,1]:
  ln([(360+j*406,868),p(j*268,104)],ink,22)
  el(*p(j*268,104),31,31,ink)
def over(x,y,s,gran):
 el(x,y+263*s,108*s,158*s,cloth if gran else teal,ink,10)
 el(x,y,147*s,146*s,ink)
 if gran:
  el(x,y,136*s,134*s,'#AEA0AF');el(x-50*s,y-133*s,64*s,64*s,'#AEA0AF',ink,10)
  el(x+128*s,y+14*s,22*s,29*s,skin,ink,7)
 else:pg([(x-114*s,y-102*s),(x-140*s,y-168*s),(x-60*s,y-146*s),(x+12*s,y-177*s),(x+26*s,y-90*s)],ink)
def insert(tuesday=False):
 amt=E(81.58,83.32) if tuesday else E(42.87,44.16)
 wood(0);y=519+267*amt
 pg([(0,567),(720,567),(720,775),(0,644)],'#80504E')
 env(345,y,2.33)
 if not tuesday:
  u=474+98*E(44.11,44.8);v=y-61-245*E(44.11,44.8)
  ln([(598,401),(u,v)],ink,34);el(u,v,44,42,ink)
 rect(-6,0,740,594,'#85514A' if tuesday else '#25514F',ink)
 for j in range(7):ln([(j*122,0),(j*122,594)],'#56363C' if tuesday else '#173541',7)
 rect(-5,465,739,84,'#704045' if tuesday else '#41675D',ink)
 for x in [44,670]:el(x,508,11,11,'#B98756',ink,3)

def shot(n):
 global t,amp,mouth
 t=n/30+1.08 if n>=93 else n/30*1.24+(.36 if n>=45 else 0)
 amp=min(1,max(0,(amps[n]-.007)*7.9))
 syll=next((z for z in words if z['start']<=t<z['end']),None)
 if syll:
  st=syll['text'].lower();pos=(t-syll['start'])/max(.01,syll['end']-syll['start'])
  c=st[min(len(st)-1,round(pos*(len(st)-1)))]
  mouth=.68 if c in 'ou' else 1.15 if c in 'ie' else 1
  if c in 'mbp' and pos<.14:amp=0
 else:amp=0;mouth=1
 if n<109:
  # One uninterrupted shot. The hands and prop stay fixed in world coordinates.
  global beat
  beat=n/30
  look=smooth(beat,1.7,2.05)
  lift=smooth(beat,1.87,2.43)
  room(True,0)
  person('nena',360,448+337*2.34,2.34,.035-.035*lift,-.068+.084*lift-.016*smooth(beat,2.65,3.45),'notice','env',body=0,gaze=-.68+1.2*smooth(beat,.14,.55)-.9*smooth(beat,.8,1.07)+.38*look,down=1.6-1.95*look)
  z=1+.094*smooth(beat,0,2.27)+.245*smooth(beat,1.89,2.95)
  w=1080/z;h=1920/z;cx=540;top=(1920-h)*.256
  return R.im.resize((1080,1920),Image.Resampling.BICUBIC,box=(cx-w/2,top,cx+w/2,top+h))
 elif t<7.68:
  u=E(4.7,7.68);nightyard(40*u);env(370-40*u,923+119*E(4.91,5.88),1.09)
  if u>.001:
   w=720-340*u;h=w*16/9;left=170*u;top=1280-h
   return R.im.resize((1080,1920),Image.Resampling.BILINEAR,box=(left*1.5,top*1.5,(left+w)*1.5,1920))
 elif t<10.69:
  room(True);wood(407);u=E(7.68,10.69)
  env(413-104*u,626-46*u,2.99,E(9.46,10.6))
  for j in [-1,1]:
   a=413-104*u+j*245;b=640-46*u
   ln([(360+411*j,905),(a,b)],ink,32);el(a,b,39,39,ink)
 elif t<13.12:
  room(False,45*E(10.69,13.12));wood(456);pot(611,451,1.01)
  for j in range(5):
   m=E(10.46+.34*j,11.09+.34*j)
   env(332+34*sin(3*j)+622*(1-m),735-39*j-101*sin(m*pi),2.06)
 elif t<16.53:
  card('Nagmamahal,',['ang asawa mong'],'Bert',.92+.25*E(13.12,16.53),49-105*E(13.12,16.53))
 elif t<20:
  u=E(16.53,19.68);room(True,101*u);wood(802)
  x=456-85*u;y=553-74*u
  rect(x-205,y-223,410,484,'#754438',ink,7);rect(x-179,y-197,358,433,'#E7B580','#C58555')
  pg([(x-108,y+228),(x-68,y+68),(x+63,y+68),(x+105,y+228)],paper)
  person('bert',x,y+337*1.31,1.31,.04,0,'portrait')
  candle(184-107*u,826,1.57);env(469,818,1.6)
 elif t<22.66:
  u=E(20,22.6);room(False,-90+100*u)
  person('nena',429-82*u,1180,1.86,.11-.3*u,-.09+.1*u,'worry','note',down=1,gaze=sin(6*t))
  wood(982)
 elif t<25.1:
  card('Nena,',['Huwag mong','kalimutang kumain.'],'',1.01+.14*E(22.66,25.1),23)
 elif t<34.28:
  u=E(25.12,29);h=E(29.43,30.4);v=E(32.97,33.42);z=E(28.1,28.68)
  room(False,-80+171*u-99*h-81*v)
  s=1.91+.29*u+.4*h
  a=.21-.53*z+.58*h+.14*v
  person('nena',291+111*u-114*h-20*v,452+337*s-38*u+48*h,s,a,.055-.19*z+.066*h-.061*v,'shock' if t>32.97 else 'worry','cup',body=.07-.19*z+.36*E(29.8,30.66)+.22*E(33.2,33.9),voice=30.36<t<31.94,gaze=1-2*E(27.83,28.1)+2*E(29.25,29.52),down=1-E(29.1,29.4))
  wood(1060)
 elif t<37.12:
  u=E(34.28,35.46);v=E(35,37.1);nightyard(21*v)
  x=702-678*u
  rect(x-738,-10,738,1310,'#7B4944',ink);rect(x-190,138,152,785,'#884F45','#583641',7)
  el(x-60,712,31,31,gold,ink)
  over(47-220*v,542,2.46,True)
 elif t<42.5:
  u=E(37.7,40.19);z=E(40.4,42.48);room(True,-81*u)
  person('nena',440-88*u+72*z,547+(2.47+.82*z)*337,2.47+.82*z,-.13+.29*E(40.96,41.45),-.07+.12*z,'worry','curtain',gaze=-1+2*E(40.56,40.91),down=E(41.43,42.35))
  for j in [-1,1]:
   a=360+j*(16+107*u+28*z+3*sin(3*t))
   pg([(a-26,0),(a+450*j,0),(a+450*j,1280),(a+45*j,1280),(a,591)],'#48415B')
   for k in [0,1,2,3]:ln([(a+j*(k*95+22)-26,0),(a+j*(k*67+18),591),(a+j*(k*89+64),1280)],'#61546C',19)
   if j>0:
    ln([(a-2,948),(a-52,885),(a+6,777)],ink,21);el(a+5,777,34,34,ink)
 elif t<44.85:insert()
 elif t<46.22:
  u=E(45.35,46.14);street(673+54*u)
  person('ben',359-50*u,963,1.4,.56-.4*u,.08-.12*u,'shock')
  fence(1-cos(1.53*u))
 elif t<47.03:
  street(660+42*E(46.22,47.03))
  person('nena',291,508+337*2.54,2.54,.39,-.13+.17*E(46.23,46.72),'shock',voice=True)
 elif t<49.98:
  u=E(47.04,47.56);v=E(47.52,49.94);street(601+86*v)
  s=1.58+.48*v
  person('ben',358+93*u-46*v,487+337*s-40*sin(pi*u),s,-.1-.29*u,.055+.12*u,'shock' if t<48.23 else 'worry',ph=(t-47.03)*1.9 if t<47.56 else None,body=-.12-.27*E(47.29,47.86),voice=47.07<t<48.22,down=-1)
  over(-58-121*v,477,1.57,True)
 elif t<52:
  u=E(49.98,51.99);street(813+34*u)
  person('nena',318-45*u,520+337*(2.05+.33*u),2.05+.33*u,.28+.13*u,-.16+.12*u,'worry',voice=True,down=1)
  over(828+33*u,816,1.58,False)
 elif t<54.64:
  u=E(52,54.63);street(631-36*u)
  person('ben',428-61*u,533+337*(2.17+.36*u),2.17+.36*u,-.38+.31*sin(14*(t-52))*pulse(52,52.24,52.84,53.13),.07+.05*sin(13*t)*(1-E(52.8,53.1)),'worry',voice=53.14<t<54.4,down=-1+2*E(54,54.57))
 elif t<57.64:
  u=E(54.68,56.77);street(653+53*u)
  x=385-52*u;y=834-237*u
  el(361,915,272,298,teal,ink,10)
  el(361,756,251,112,'#25343B',ink,8)
  case(x,y,2.39,E(56.46,57.64))
  for j in [-1,1]:
   a=x+j*184;b=y+43
   ln([(360+431*j,412),(a+122*j,566),(a,b)],ink,25);el(a,b,34,34,ink)
  rect(101,839,520,317,teal,ink,46);ln([(138,866),(577,866)],gold,7);rect(204,938,310,150,'#23514F',ink,18)
 elif t<60.06 or 62.4<=t<64.83:
  u=E(57.64,60);v=E(62.4,64.8);street(680+42*u+37*v)
  s=1.79+.18*u+.17*v
  person('ben',426-55*u,471+337*s,s,-.22-.19*E(58.41,59.1)+.24*v,.09+.035*sin(4*t),'worry','box',voice=t>58.94,down=1-2*E(58.12,58.79)+2*v)
  over(-121-33*u,509,1.47,True)
 elif t<62.4 or 67.54<=t<70 or 71.9<=t<74.51:
  a=60.06 if t<62.4 else 67.54 if t<70 else 71.9
  u=E(a,a+2.35);v=u if a==60.06 else 1-u if a<70 else .82
  room(True,95*v);x=476-136*v;y=295+136*v
  person('bert',x,y+337*1.96,1.96,-.1-.17*v,-.09+.03*sin(3*t),'smile','pen',down=1,gaze=sin(4*t))
  wood(y+266);sheet(x-18,y+373,1.58)
  xx=x-104+138*u;yy=y+381+4*sin(32*t)
  ln([(x-125+j,y+381+4*sin(.51*j)) for j in range(round(21+138*u))],'#765552',2)
  ln([(xx-72,yy-151),(xx,yy)],ink,13)
  for j,hx,hy in [(-1,xx-32,yy-65),(1,x+123,y+391)]:
   ax=x+j*105;ay=y+219;dx=hx-ax;dy=hy-ay;D=hypot(dx,dy);L=sqrt(120**2-D**2*.25)
   ln([(ax,ay),((ax+hx)/2+j*dy*L/D,(ay+hy)/2-j*dx*L/D),(hx,hy)],ink,20);el(hx,hy,25,25,ink)
  candle(105-69*v,y+405,1.47);env(656-34*v,y+492,1.42)
 elif t<65.68:
  street(744+38*E(64.83,65.68));m=E(64.83,65.66)
  x=482-242*m;y=631-67*sin(pi*m);env(x,y,1.94)
  for j in [1,-1]:
   b=E(64.83,65.17) if j<0 else 1-E(65.32,65.68)
   a=x+j*(151+278*(1-b));h=y+34+116*(1-b)
   ln([(360+j*411,893),(a,h)],ink,29);el(a,h,32,32,ink)
 elif t<67.54:
  u=E(65.68,67.53);room(False,51*u)
  s=2.13+.27*u
  person('nena',369,292+337*s+165*u,s,-.16+.22*u,-.06+.12*u,'worry','open',down=1)
 elif t<71.9:
  u=E(70,71.9);street(688+88*u)
  person('ben',440-37*u,1144,1.62,-.43,.12-.06*u,'smile','box',down=-1)
  over(-61-49*u,497,1.66,True)
 elif t<81:
  u=E(74.51,79.85);v=E(77.1,78.32);room(False,120*u)
  s=1.68+1.26*u
  person('nena',420-67*u,498+337*s+23*u,s,.24-.22*u,.08-.16*u,'cry' if t>78.33 else 'worry','note',grip=v,down=1-v,blink=t>78.48)
 elif t<84.54:insert(True)
 elif t<85.46:card('La,',['Kumain ka na ba?'],'',1+.04*E(84.54,85.46),0)
 elif t<88.55:
  ph=(t-85.46)*30/16;x=391+83*ph;u=E(85.46,88.55);cam=x+56-46*u
  street(cam);a,b=project(x,0,0)
  person('ben',a,b,V.F/750,.99-.34*E(86.9,88.39),-.046,'smile','bread',ph,1)
  pot(967-188*ph,1126,1.65)
 else:
  u=E(88.55,90.78);card('La,',['Kumain ka na ba?','Papunta na ako.','May dala akong','pandesal.'],'Ben' if t>=89.68 else '',.99+.09*u,-55*u)
  handtext(328,690-42*u,'Nagmamahal,',32,'#8E4246')
 return R.im

if __name__=='__main__':
 out=Image.new('RGB',(1120,498))
 for j,i in enumerate([0,29,39,49,60,72,81,106]):out.paste(shot(i).resize((140,249)),(140*j,0))
 for j,i in enumerate([1,10,38,40,58,77,88,108]):out.paste(shot(i).resize((140,249)),(140*j,249))
 out.save('v5test.jpg',quality=94)
