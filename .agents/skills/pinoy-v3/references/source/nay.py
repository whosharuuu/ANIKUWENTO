from rig import *
import rig as r
from math import *
ink='#201931';cream='#fff2ce';gold='#ffb743';teal='#14665f';rose='#b34a48'
def canvas(c=cream):start(Image.new('RGB',(1080,1920),c))
def scene():
 random.seed(12)
 start(ImageOps.colorize(Image.linear_gradient('L').resize((1080,1920)),'#775381','#ffb269',mid='#ff9c62',midpoint=80))
 el(453,419,86,86,'#fff0ab')
 for x,y in [(45,191),(520,303),(180,388)]:
  for j in range(6):el(x+j*35,y,51,10+18*sin(j*.6),'#ffc285')
 for j in range(14):
  x=j*60;y=random.randint(480,600);rect(x,y,70,225,'#ac5860');pg([(x-10,y),(x+34,y-47),(x+90,y)],'#914858')
 for x,y in [(610,375),(300,465),(465,523)]:
  ln([(x+19,710),(x,y)],'#674052',12)
  for j in range(9):
   a=j*.71;dx,dy=147*cos(a),76*sin(a)
   pg([(x,y),(x+dx*.48-13,y+dy*.52-26),(x+dx,y+dy+15),(x+dx*.53+10,y+dy*.57)],'#464052' if j%2 else '#275150')
 for x,y in [(103,132),(375,350)]:
  ln([(x,y),(x,805)],ink,11);ln([(x-55,y+31),(x+53,y+31)],ink,8)
 for k in range(3):
  ln([(x,163+19*k+.8*(x-103)+57*sin((x-103)/272*pi)) for x in range(-5,380,5)],ink,2)
  ln([(x,381+19*k-0.0009*(x-375)**2) for x in range(375,730,5)],ink,2)
 rect(0,679,720,601,'#a56058');pg([(402,679),(485,679),(1170,1280),(-530,1280)],'#cc8360')
 for x in [-840,-380,0,640,1090]:ln([(438,679),(x,1280)],'#a36152',2)
 for y in [725,789,935,1215]:ln([(0,y),(720,y-38)],'#a36152',2)
 for x,y,s in [(240,528,.56),(-57,366,1.15),(576,478,.86)]:
  def P(q,c):pg([(x+i*s,y+j*s) for i,j in q],c)
  P([(0,0),(190,0),(190,414),(0,414)],'#95463f');P([(190,0),(306,82),(306,345),(190,414)],'#e99854')
  for j in range(7):ln([(x+191*s,y+(94+j*50)*s),(x+305*s,y+(148+j*32)*s)],'#a15a42',2)
  P([(-26,0),(80,-95),(206,-57),(335,91),(191,32)],'#4b3547')
  P([(-26,0),(69,-76),(204,0)],'#783748')
  rect(x+18*s,y+86*s,142*s,187*s,'#39263b',K)
  for j in range(3):rect(x+(28+42*j)*s,y+101*s,34*s,152*s,'#ffb452')
  P([(220,148),(287,162),(287,272),(220,288)],'#462a3c')
  for j in range(3):P([(226+j*20,159),(240+j*20,162),(240+j*20,267),(226+j*20,270)],'#ffda81')
  P([(0,414),(190,414),(306,345),(190,464),(-300,577)],'#814550')
 for x in [5,54,673,709]:
  for j in range(10):
   a=random.random()*pi;pg([(x,930),(x+76*cos(a),865-86*sin(a)),(x+27*cos(a),898)],'#29434a' if j%2 else '#47604d')
 wash(448,415,222,'#ffcf64',93)
 return r.im.copy()
street=scene()
def kid(x,y,s,exp='calm',mouth='closed',phase=None,gaze=1,tilt=0,ma=False,hand=False):
 def p(a,b):return (x+s*a,y+s*b)
 def l(q,c=ink,w=8):ln([p(*z) for z in q],c,max(1,round(w*s)))
 def e(a,b,u,v,c,o=None,w=6):el(*p(a,b),u*s,v*s,c,o,max(1,round(w*s)))
 def q(z,c):pg([p(*u) for u in z],c)
 swing=0;bounce=0
 if phase!=None:
  swing=cos(pi*phase);bounce=5*sin(2*pi*phase)
 q([(-31,0),(33,0),(-112,45),(-211,49)],'#804650')
 e(0,-2,83,8,'#493343')
 for j in (-1,1):
  if phase==None:dx=j*33;lift=0
  else:
   f=(phase+(j<0))%2
   dx=(.5-f)*94 if f<=1 else -47*cos(pi*(f-1))-94*(f-1-.5)*.0
   lift=0 if f<=1 else 35*sin(pi*(f-1))
  hip=j*33 if phase==None else 0
  l([(hip,-99+bounce),((dx+hip)*.5+lift*.86,-54-lift*.6+bounce/2),(dx,-8-lift)],ink,11)
  e(dx+6,-8-lift,20,8,ink)
 y+=bounce*s
 if ma:e(0,-348,111,128,ink);e(-62,-458,46,46,ink)
 else:
  e(-58,-173,47,72,teal,ink,8);l([(-99,-179),(-98,-145)],gold,6)
 body=[(-53,-253),(-70,-218),(-70,-112),(-55,-92),(54,-92),(71,-112),(67,-220),(52,-253)]
 q(body,ink);q([(a*.88,(b+170)*.89-170) for a,b in body],rose if ma else '#e7a036')
 q([(36,-238),(60,-218),(62,-114),(47,-102),(17,-102),(39,-122)],'#81374a' if ma else '#bc602c')
 if ma:
  q([(-37,-217),(36,-217),(55,-104),(-55,-104)],'#ffdfad');l([(-29,-247),(-28,-201)],cream,7);l([(29,-247),(29,-201)],cream,7)
 else:
  l([(-42,-233),(-37,-182),(-43,-116)],teal,12);l([(35,-233),(41,-182),(39,-116)],teal,12)
  l([(-21,-232),(0,-214),(19,-232)],cream,6)
 for j in [-1,1]:
  a=j*83 if phase==None else j*64-j*swing*33;b=-110-abs(swing)*14
  if ma:a=j*63;b=-145
  if hand and j==1:a=58;b=-204
  l([(j*54,-219),(j*74-j*swing*16,-168),(a,b)],ink,10);e(a,b,13,13,ink)
 if ma:
  q([(-84,-163),(85,-163),(57,-76),(-57,-76)],'#965335');l([(-84,-163),(85,-163)],ink,8)
  for j in range(3):l([(-71+5*j,-146+23*j),(72-5*j,-146+23*j)],gold,4)
  for j in range(4):e(-50+j*33,-173,21,17,[cream,teal,'#d77859',cream][j],ink,3)
 def p(a,b):return(x+s*(a*cos(tilt)-(b+248)*sin(tilt)),y+s*(a*sin(tilt)+(b+248)*cos(tilt)-248))
 e(0,-337,115,108,ink);e(0,-329,105,94,'#bb724f');e(5,-333,100,88,'#eba571' if not ma else '#da9467')
 q([(-105,-339),(-95,-389),(-68,-423),(0,-444),(81,-407),(105,-349),(61,-365),(30,-390),(-6,-367),(-10,-386),(-78,-364)],ink)
 if not ma:
  q([(-50,-421),(-69,-461),(-13,-443),(26,-464),(25,-412)],ink)
  l([(-73,-396),(-48,-414),(-24,-417)],'#493049',5)
 for j in (-1,1):
  a=39*j+gaze*13;h=10 if exp in ['sad','tear'] else 3
  e(a,-296,17,7,'#de7b66');l([(a-14*j,-352-h),(a+14*j,-352+h)],ink,6)
  if exp=='blink':l([(a-10,-319),(a+10,-319)],ink,5)
  else:
   if exp=='shock':e(a,-319,19,21,cream,ink,5)
   e(a+gaze*4,-319,9,13,ink);e(a+gaze*4+2,-324,2.5,3,cream)
  if exp=='tear' and j==1:l([(a,-307),(a,-266)],'#95dbf5',6);e(a,-264,7,10,'#a5eaff',ink,2)
 a=gaze*13
 if mouth=='closed':l([(a-14,-273),(a,-279 if exp in ['sad','tear'] else -273),(a+14,-273)],ink,5)
 else:
  w,h={'A':(20,17),'I':(22,8),'O':(12,15),'N':(16,6)}[mouth];e(a,-274,w,h,'#672039',ink,4);e(a,-274+h*.39,w*.45,h*.25,'#f48475')
def shot(i):
 start(street.copy())
 if i in (0,1):
  kid(553,835,.82,'sad',ma=True,gaze=-1,tilt=-.12)
  kid(208 if i==0 else 245,1085,1.2,'calm' if i==0 else 'sad',phase=.21 if i==0 else None,tilt=.11 if i else 0)
 elif i==2:
  kid(417,1060,1.42,'sad',ma=True,gaze=-1,tilt=-.15);el(-81,723,269,279,ink);el(-44,1110,211,207,teal,ink);ln([(31,950),(74,1094),(69,1260)],gold,14)
 else:
  kid(339,[1330,1430,1660][i-3],[2.12,2.29,3.06][i-3],'sad' if i<5 else 'tear','A' if i==3 else 'closed',gaze=1 if i==3 else 0,tilt=.06 if i==3 else -.1,hand=True)
 return r.im.copy()
frames=[shot(i) for i in range(6)]
def sheet(w,h,title,sub):
 global page,D
 page=Image.new('RGB',(w,h),'#faf1e0');D=ImageDraw.Draw(page);D.rectangle((0,0,w,173),ink);label(56,31,title,48,cream);label(59,104,sub,27,gold)
def label(x,y,s,n,c=ink):D.text((x,y),s,c,font(n))
def stick(a,x,y,w,h):page.paste(a.resize((w,h),Image.Resampling.LANCZOS),(x,y))
def save(n):page.save(O/(n+'.jpg'),quality=95);page.thumbnail((800,1050));page.save(n+'.jpg')
sheet(1560,2180,'Nay, pahinga muna','01     /     STORYBOARD     •     15 segundo     •     9:16     •     Walang caption')
for i,(s,desc) in enumerate([('00–03   Pauwi','Sundan ang mga hakbang.'),('03–05   Paghinto','Pakanan sa paglingon.'),('05–07   Si Nanay','Mula sa likod ni Nico.'),('07–12   “Nay…”','Lumapit habang nagsasalita.'),('12–13   Pagyuko','Ibaba ang camera kasabay niya.'),('13–15   Ang luha','Close-up, saka manatili.')]):
 x=57+496*(i%3);y=211+(i//3)*982;stick(frames[i],x,y,450,800);label(x,y+811,s,31,teal);label(x,y+864,desc,24)
save('Nay-Storyboard')
sheet(1560,1210,'Nico at Nanay','02     /     TAUHAN AT TAGPUAN     •     Barangay sa dapithapon')
for i,name in enumerate(['Nico   /   Pauwi mula sa klase','Nanay   /   May dalang labahin','Daan pauwi   /   Dapithapon']):
 canvas('#f5dba9');kid(360,1058,1.82,'sad' if i else 'calm',ma=i==1,gaze=-1 if i else 1)
 x=57+i*496;stick(r.im if i<2 else street,x,235,450,800);label(x,1063,name,25,teal)
save('Nay-Design')
sheet(1750,1750,'Hakbang at ekspresyon','03     /     POSE GUIDE     •     30 fps     •     Isang hakbang sa 16 frame')
for j in range(5):
 canvas('#f3d8aa');rect(0,957,720,323,'#cd8760')
 x=235+94*j/4*1.51;kid(x,1057,1.51,phase=j/4)
 rect(265,1064,106,10,cream);stick(r.im,44+336*j,216,318,565);label(55+336*j,799,['00   Lapag','04   Bigat','08   Daan','12   Angat','16   Lipat'][j],29,teal)
label(44,878,'Sa puting marka mananatili ang paa hanggang makalapag ang kabila.',28)
for j,m in enumerate(['closed','N','A','I','O']):
 canvas('#f3d8aa');kid(356,1177,2.29,'sad',m,gaze=0);stick(r.im.crop((117,240,957,1080)),44+336*j,996,318,318)
 label(52+336*j,1336,['M   /   mag','N   /   Nay','A   /   ba','I   /   rin','O   /   ko'][j],30,teal)
label(46,1454,'Linya ni Nico',32,rose)
label(46,1519,'“Nay… bakit nagtatrabaho ka pa rin? Akala ko ba magpapahinga ka na?”',38)
label(46,1612,'Gabay pa lang ang mga hugis ng bibig. Ang recording ang pagbabatayan ng eksaktong timing.',26)
save('Nay-Galaw')
