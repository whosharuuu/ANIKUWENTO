from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from math import sin,cos,pi
root=Path(__file__).resolve().parents[2]/'Pip-Unfolds-Brand'
root.mkdir(exist_ok=True)
navy='#091931';ice='#fff6de';gold='#ffca49';mint='#59efd8';red='#ff6d4a'
def brand(target,cx,cy,s):
 d=ImageDraw.Draw(target)
 def pt(x,y):return (cx+s*(x-50-.11*(y-50)),cy+s*(y-50))
 def pg(a,c):d.polygon([pt(*p) for p in a],c)
 cap=[(52+29*cos(pi*i/120),39+29*sin(pi*i/120)) for i in range(-60,61)]
 shape=[(20,10)]+cap+[(43,68),(43,93),(20,83)]
 for j in range(8,0,-1):pg([(x+j*.45,y+j) for x,y in shape],'#056b80')
 pg(shape,mint);pg([(20,10),(52,10),(43,37)],'#aaffeb')
 pg([(20,10),(43,37),(20,83)],'#22c1c0')
 pg([(20,83),(43,68),(43,93)],'#ff9e38')
 pg([(20,83),(20,63),(43,68)],gold)
 pg([(43,21),(43,57),(71,39)],navy)
 pg([(46,25),(46,52),(66,39)],ice)
 pg([(46,25),(46,52),(54,39)],gold)
 pg([(76,11),(84,-1),(87,2),(80,13)],gold)
 pg([(82,17),(96,12),(97,17),(83,21)],red)
def bg(w,h):
 a=Image.new('RGB',(w,h),navy);d=ImageDraw.Draw(a)
 for j in range(144,0,-1):
  q=1-j/145;r=j*w/190
  d.ellipse((w*.45-r,h*.48-r,w*.45+r,h*.48+r),fill=(int(7+7*q),int(17+32*q),int(40+41*q)))
 return a
a=bg(1800,1800);brand(a,896,879,13.05);a=a.resize((900,900),Image.Resampling.LANCZOS);a.save(root/'Pip-Unfolds-Icon.png');a.resize((150,150),Image.Resampling.LANCZOS).save(root/'Pip-Unfolds-Watermark.png')
u=bg(2560,1440);d=ImageDraw.Draw(u)
def pg(p,c):d.polygon(p,c)
for i in range(2):
 def P(x,y):return (2560-x,1440-y) if i else (x,y)
 def fan(p,c):pg([P(x,y) for x,y in p],c)
 fan([(0,0),(1210,0),(0,552)],'#123654')
 fan([(0,0),(630,0),(0,372)],'#144a65')
 fan([(0,0),(406,0),(0,233)],mint)
 fan([(0,0),(406,0),(0,92)],'#1fb7aa')
 fan([(0,1440),(0,716),(890,1440)],'#113455')
 fan([(0,1440),(0,995),(638,1440)],'#15546a')
 fan([(0,1440),(0,1175),(638,1440)],gold)
 fan([(0,1440),(0,1175),(287,1440)],red)
 fan([(0,613),(424,470),(0,668)],'#1a5164')
 for k in range(5):
  x,y=P(212+38*k,767-12*k);d.line([P(199+k*38,791-12*k),P(221+k*38,744-12*k)],mint if k==3 else '#20657d',width=9)
 for x,y,r in [(386,621,23),(184,887,10),(198,426,12),(820,270,17),(1271,1192,14)]:
  fan([(x,y-r),(x+r*.28,y-r*.23),(x+r,y),(x+r*.28,y+r*.23),(x,y+r),(x-r*.28,y+r*.23),(x-r,y),(x-r*.28,y-r*.23)],gold if r==23 else '#3a8498')
 for j in range(8):
  for k in range(6):
   x,y=P(24+j*21,686+k*21);r=1+3*(1-j/8);d.ellipse([x-r,y-r,x+r,y+r],'#2b5b70')
brand(u,735,703,3.46)
f=ImageFont.truetype('C:/Windows/Fonts/seguibli.ttf',186)
x=943
for s,c in [('Pip ',ice),('Unfolds',gold)]:
 d.text((x+4,675+9),s,font=f,fill=navy,anchor='lm',stroke_width=3,stroke_fill=navy)
 d.text((x,675),s,font=f,fill=c,anchor='lm')
 x+=f.getlength(s)
f=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',38)
x=958
for c in 'EVERYDAY MYSTERIES, ANIMATED.':
 d.text((x,835),c,font=f,fill=mint,anchor='lm');x+=f.getlength(c)+6
u.save(root/'Pip-Unfolds-Banner.png')
v=Image.new('RGB',(1040,414),navy);v.paste(u.resize((730,411)),(300,0));v.paste(a.resize((270,270)),(20,69));v.save('brandview.jpg',quality=94)
u.crop((507,508,2053,932)).resize((930,255)).save('safe.jpg',quality=94)
