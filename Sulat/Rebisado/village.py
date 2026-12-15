from rig import *
import rig as r
from math import *
import random
ink='#251b30';cream='#ffedc3';gold='#ffb939';teal='#1c6258'
def smooth(t,a,b):
 u=max(0,min(1,(t-a)/(b-a)));return u*u*(3-2*u)
sky=ImageOps.colorize(Image.linear_gradient('L').resize((1080,1920)),'#78859f','#ffd592',mid='#e8b38d',midpoint=97)
start(sky);el(533,373,76,76,'#ffeda8')
for a,b in [(34,244),(301,315),(602,177)]:
 for j in range(6):el(a+j*31,b,57,12+17*sin(j*.6),'#efd1ab')
def project(x,y,z):
 return (360+(x-cam)*F/(750+z),horizon+(245-y)*F/(750+z))
def plane(c,*points):pg([project(*a) for a in points],c)
def front(x,y,z,w,h,c):plane(c,(x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z))
def block(x,y,z,w,h,d,c,side,top):
 X=x+w;Z=z+d;Y=y+h
 if y+h<245:plane(top,(x,Y,z),(X,Y,z),(X,Y,Z),(x,Y,Z))
 if cam<x or cam>X:
  u=x if cam<x else X;plane(side,(u,y,z),(u,y,Z),(u,Y,Z),(u,Y,z))
 front(x,y,z,w,h,c)
def cord(c,w,*ps):ln([project(*a) for a in ps],c,w)
def palm(x,z,h):
 cord('#473142',11,(x,0,z),(x-52,h,z))
 for j in range(10):
  a=j*.628;u=245*cos(a);v=190*sin(a);b=x-52;w=14*sin(2*t+j)
  plane(['#30504e','#3f6860','#223d45'][j%3],(b,h,z),(b+u*.53-30,h+64+w,z+v*.52),(b+u,h-68+w,z+v),(b+u*.6+17,h+9,z+v*.54))
def house(x,z,c,roof,shop):
 block(x,0,z,460,348,276,c,'#784245','#84413b')
 for j in range(11):front(x,15+j*31,z,460,2,'#8e4a41')
 front(x,289,z,460,59,'#804047')
 plane(roof,(x-36,333,z-40),(x+497,333,z-40),(x+472,473,z+137),(x-13,473,z+137))
 for i in range(15):cord('#ac5351',2,(x-25+36*i,333,z-40),(x+34*i,473,z+137))
 block(x-35,316,z-45,530,18,330,'#4f303c','#372733','#854444')
 front(x+293,0,z-2,116,252,'#563147');front(x+306,0,z-3,91,239,'#29615b')
 front(x+318,117,z-4,9,10,gold)
 front(x+28,87,z-3,228,159,'#452736')
 if shop:
  for j in range(3):
   for a in range(10):
    front(x+36+21*a,99+j*43,z-6,16,20+6*(a%3),[gold,'#cd5349',teal,cream][(a+j)%4])
   front(x+28,91+j*43,z-7,224,7,'#894431')
  for j in range(10):
   u=x+9+j*27
   plane(cream if j%2 else '#dc563d',(u,259,z),(u+27,259,z),(u+27,218,z-96),(u,218,z-96))
   front(u,196,z-96,27,23,cream if j%2 else '#dc563d')
  block(x+15,74,z-65,259,16,65,'#642f29','#432733','#d07a4f')
  front(x+15,265,z-3,258,41,teal);a,b=project(x+144,286,z-3);tx(a,b,'TINDAHAN',int(25*F/(750+z)),cream)
 else:
  for j in range(4):
   for k in range(2):front(x+39+j*52,99+68*k,z-4,47,62,'#efbf7f' if k else '#df8753')
  block(x+19,80,z-23,246,11,25,'#563042','#502331','#ce7748')
  for i in range(5):
   u=x+35+i*48
   for j in range(5):
    cord('#31534a',5,(u,95,z-36),(u+22*cos(j*1.3),117+19*sin(j),z-36))
  block(x+25,76,z-42,227,27,26,'#91422f','#642834','#784434')
 block(x+273,0,z-68,160,15,72,'#80504a','#633c39','#cd906b')
def draw(t0,xc):
 global t,F,cam,horizon
 t=t0;cam=xc;F=1090+205*smooth(t,5.7,8.5);horizon=617+16*smooth(t,4,7.4)
 start(sky.copy())
 for j in range(-2,6):
  x=j*465;h=340+132*sin(j*14)
  front(x,0,1880,466,h,'#93616b');plane('#904359',(x-39,h,1880),(x+222,h+174,1880),(x+485,h,1880))
 for x in range(-900,1850,352):palm(x,1090,598+91*sin(x))
 for j in range(-2,3):
  x=77+j*700;cord('#503141',9,(x,0,693),(x,755,693))
  for h in (700,730):cord(ink,2,*[(x+k*35,h-75*sin(pi*k/20),693) for k in range(21)])
 rect(0,project(0,0,455)[1]-4,720,900,'#BF9176')
 for z in [-199,-92,24,152,295]:
  cord('#945750',2,(-980,0,z),(2100,0,z))
 for j in range(-4,10):cord('#92534a',2,(164*j,0,-345),(164*j,0,421))
 for j in [-1,2,0,1]:
  x=-185+j*565;z=380+(j%2)*73
  plane('#844f50',(x,0,z),(x+458,0,z),(x+237,0,z-226),(x-203,0,z-248))
  house(x,z,['#a46250','#c48466','#b17961'][j%3],'#824653',j==0)
 for x in [-292,306,881]:
  for j in range(8):
   u=x+15*j;block(u,0,265,11,96,11,'#653535','#402532','#ffa950')
  for y in (27,73):front(x-8,y,258,135,9,'#573038')
  palm(x+24,236,515)
 for j in range(3):
  a,b=project(320+110*t+j*35,920+19*sin(j*3.7),1920)
  ln([(a-8,b-4*sin(t*9+j)),(a,b),(a+7,b-4*sin(t*9+j))],ink,2)



