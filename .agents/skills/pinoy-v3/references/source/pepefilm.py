from village import *
import village as V,sys,wave,imageio_ffmpeg as ff,subprocess as sp
src=Path('v3.py').read_text().split("if 'test'")[0]
src=src[:src.index(' stride=')]+''' X,Y,s,ph,yaw,body,look,hold=n
 stop=1 if ph is None else 0;lean=1-stop;ph=ph or 0
 walk=sin(pi*ph);bounce=lean*(4.6*sin(2*pi*ph)+3*(1-abs(walk)))+1.7*sin(t*3.2)
 swing=cos(pi*ph)*lean;waveup=0
'''+src[src.index(' def l(p'):]
src=src.replace('t=n/30','t=now').replace('dx=stride*(.5-f)','dx=83*(.5-f)').replace('dx=stride*','dx=83*').replace('  line([(ax,ay)', '''  if hold:
   bx,by,amount=hold
   wx+=((bx+70*j-X)/s-wx)*amount;wy+=((by+12-Y)/s-wy)*amount
   kx=(ax+wx)/2+j*23;ky=(ay+wy)/2+24
  line([(ax,ay)''').replace("if body>.55:arm(1)","if body>.55 and not hold:arm(1)").replace("if body<=.55:arm(1)","if body<=.55 or hold:arm(1)")
src=src[:src.index(' tilt=')]+''' tilt=.025*sin(2*pi*ph)*lean+look
'''+src[src.index(' def p(a,b):return(X+s*(a*cos'):]
src=src.replace('grin=E(6.42,7.1)','grin=E(12.85,14.05)').replace('1.23,3.29,4.68,6.22,8.83','1.23,3.29,4.68,6.22,8.83,10.84,12.93').replace('b=-352-9*E(4.12,4.5)*(1-E(5.65,6.19))','b=-352-6*E(2.65,3.15)*(1-E(12.4,13.4))').replace('b-3*j','b-(3+6*E(3,4)*(1-grin))*j').replace('b+3*j','b+(3+6*E(3,4)*(1-grin))*j')
src=src[:src.index(' line([(a+k')]+''' if amp>.04:
  w=12+amp*8;h=4+amp*15;o(a,-274,w,h,'#71223b',ink,3);o(a,-274+h*.43,w*.45,h*.24,'#f28278')
 else:line([(a+k,-274+grin*10*(1-(k/15)**2)) for k in range(-15,16,3)],ink,5)
'''
src=src[:src.index(' stop=E(')]+src[src.index(' q([(-16,0)'):] if ' stop=E(' in src else src;exec(src)
mom=Path('nay.py').read_text(encoding='utf8').split('def shot')[0]
mom=mom[mom.index('def kid'):].replace('def kid','def mother').replace('bounce=0','bounce=2*sin(now*3.6)').replace("  q([(-84,-163)","  if False:q([(-84,-163)").replace("for j in range(3):l([(-71","for j in range(0):l([(-71").replace('for j in range(4):e(-50','for j in range(0):e(-50').replace('if ma:a=j*63;b=-145','''if ma:
   a=j*86+( (mx+70*j-x)/s-j*86)*carry;b=-112+((my+12-y)/s+112)*carry''').replace('if exp==\'blink\'','if exp=="happy":l([(a-10,-316),(a,-324),(a+10,-316)],ink,5)\n  elif exp==\'blink\'').replace("else -273","else -263")
rose='#b34a48';exec(mom)
def basket(x,y,s):
 for i in range(5):el(x+(i-2)*30*s,y-9*s,24*s,(18+9*sin(i))*s,[teal,cream,'#ba5943',cream,'#779397'][i],ink,4)
 pg([(x-84*s,y),(x+84*s,y),(x+56*s,y+86*s),(x-56*s,y+86*s)],'#9b5638')
 for j in range(4):
  dx=(82-7*j)*s;ln([(x-dx,y+j*21*s),(x+dx,y+j*21*s)],ink if j==0 else gold,6 if j==0 else 3)
 for j in [-1,1]:el(x+j*71*s,y+10*s,12*s,12*s,ink)
R=44100
voice=np.frombuffer(sp.check_output([ff.get_ffmpeg_exe(),'-loglevel','error','-i','pepe.mp3','-af','atempo=0.89','-ar',str(R),'-ac','1','-f','s16le','-']),'<i2').astype(float)/32768
a=np.zeros(15*R);i=int(.9*R);a[i:i+len(voice)]=voice*.81/max(abs(voice))
def shot(n):
 global now,amp,mx,my,carry
 now=t=n/30
 def E(x,y):return smooth(t,x,y)
 amp=0;carry=1
 if t>=10.21 and t<13.03:
  c=int(t*R);amp=min(1,max(0,(np.mean(a[c-1100:c+1100]**2)**.5-.008)*6.4))
 if t<3.8:
  ph=min(6,n/16);x=ph*83
  cam=x+46+56*E(2.66,3.68)
  draw(t,cam)
  s=V.F/750;X,Y=project(x,0,0)
  mx=project(748,0,30)[0];my=Y-310
  mother(mx,Y-15,1.75,'sad',ma=True,gaze=-1,tilt=-.13);basket(mx,my,1.52)
  drawframe((X,Y,s,ph,1-.27*E(3,3.55),1,-.1*E(2.76,3.63),None))
 elif t<8.1:
  v=E(3.8,8.1);draw(t,685+42*v)
  mx=411-42*v;my=741+9*sin(t*2)
  mother(mx,1145,2.14,'blink' if 4.43<t<4.58 or 7.32<t<7.48 else 'sad',ma=True,gaze=-1,tilt=-.13+.06*sin(t*2))
  basket(mx,my,1.88)
  el(-140-75*v,771,258,264,ink);el(-80-75*v,1160,196,236,teal,ink)
 elif t<10.17:
  ph=min(2,(n-243)/23);x=610+83*ph
  draw(t,726+136*E(8.1,9.78));V.F=1030
  X,Y=project(x,0,0);mx=project(980,0,0)[0];my=Y-305
  mother(mx,Y,1.7,'sad',ma=True,gaze=-1,tilt=-.12);basket(mx,my,1.48)
  drawframe((X,Y,V.F/750,ph,.91,1,-.07,None))
 elif t<13:
  v=E(10.17,12.99);draw(t,838+27*v)
  s=2.11+.44*v;drawframe((320,609+337*s,s,None,.55-.22*v,.33,-.095+.025*sin(9*t),None))
 else:
  v=E(13.36,14.68);draw(t,870)
  mx=449-214*v;my=738+79*v+23*sin(v*pi);carry=1-E(13.83,14.47)
  mother(520,1053,1.85,'happy' if t>14.04 else 'sad',ma=True,gaze=-1,tilt=-.13+.08*v)
  drawframe((188,1053,1.41,None,.45-.21*v,.35,-.11+.17*sin(v*pi),(mx,my,E(13,13.48))))
  basket(mx,my,1.35)
 if n<12 or n>430:return Image.blend(r.im,Image.new('RGB',r.im.size,ink),max(1-E(0,.4),E(14.36,15)))
 return r.im
if 'test' in sys.argv:
 out=Image.new('RGB',(900,960))
 for i,j in enumerate([23,71,109,123,203,248,269,295,315,351,378,391,411,425,435]):out.paste(shot(j).resize((180,320)),(180*(i%5),320*(i//5)))
 out.save('pp.jpg',quality=95)
else:
 rng=np.random.default_rng(45)
 for i,f in enumerate([146.83,116.54,130.81,110,146.83,130.81,174.61]):
  for j,m in enumerate([1,1.5,2,2.5]):
   b=int((i*2+j*.39)*R);v=a[b:b+R*3];u=np.arange(len(v))/R;v+=.037*np.sin(u*2*pi*f*m)*np.exp(-u*1.9)*(1-np.exp(-u*48))
 for t in [j*16/30 for j in range(1,7)]+[8.1+j*23/30 for j in range(1,3)]:
  b=int(t*R);u=np.arange(7500)/R;a[b:b+7500]+=.12*np.convolve(rng.normal(size=7500),np.ones(10)/10,'same')*np.exp(-u*26)
 a[-R:]*=np.linspace(1,0,R)
 with wave.open('pepe-final.wav','wb') as w:
  w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(a,-.98,.98)*32000).astype('<i2').tobytes())
 p=sp.Popen([ff.get_ffmpeg_exe(),'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','pepe-final.wav','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','../outputs/Nay-Pahinga-Muna-V3-Pepe.mp4'],stdin=sp.PIPE)
 for j in range(450):p.stdin.write(shot(j).tobytes())
 p.stdin.close();sys.exit(p.wait())

