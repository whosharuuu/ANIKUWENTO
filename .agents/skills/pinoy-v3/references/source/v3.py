from village import *
import village as V
import sys,subprocess as sp,imageio_ffmpeg as ff,wave
def drawframe(n):
 t=n/30
 def E(a,b):return smooth(t,a,b)
 stride=83;duration=15
 ph=min(8,n/duration);x=ph*stride
 cam=x+54*(1-E(3.25,5))+37*E(5.8,7)
 draw(t,cam)
 s=V.F/750
 X,Y=project(x,0,0)
 def l(p,c=ink,w=8):ln(p,c,max(1,round(w*s)))
 def p(a,b):return (X+a*s,Y+b*s)
 def line(z,c=ink,w=8):l([p(*a) for a in z],c,w)
 def o(a,b,u,v,c,out=None,w=6):el(*p(a,b),s*u,s*v,c,out,round(s*w))
 def q(z,c):pg([p(*a) for a in z],c)
 # planted feet are defined in street coordinates
 stop=E(3.62,4.24);lean=1-stop
 body=1-.82*E(4.42,5.32)-.63*E(5.25,5.88)+.45*E(6.12,6.9)
 yaw=1-1.98*E(4.1,5.24)+.98*E(5.94,6.81)
 walk=sin(pi*ph);bounce=lean*(4.6*sin(2*pi*ph)+3*(1-abs(walk)))+2*sin(t*3.2)+4*E(4,4.18)*(1-E(4.18,4.52))
 swing=cos(pi*ph)*lean;waveup=E(6.76,7.44)*(1-E(9.21,9.93))
 q([(-16,0),(32,0),(-85,38),(-140,42)],'#84474b')
 o(-4,-1,81,7,'#513341')
 for j in [1,-1]:
  f=(ph+(j<0))%2
  if f<=1:
   dx=stride*(.5-f);lift=0
  else:
   u=f-1;dx=stride*(-.5+2*u*u*(3-2*u)-u);lift=31*sin(pi*u)**1.4
  hip=(1-abs(body))*23*j
  fy=-9-lift;hy=-101+bounce
  vx=dx-hip;vy=fy-hy;dist=hypot(vx,vy)
  bend=sqrt(max(0,51**2-(dist*.5)**2))*(.95-.70*stop)
  knee=((hip+dx)/2+bend*vy/dist,(hy+fy)/2-bend*vx/dist)
  line([(hip,hy),knee,(dx,fy)],ink,11)
  o(dx+6,fy+1,20,8,ink);line([(dx-10,fy+6),(dx+23,fy+6)],'#3e2734',3)
 Y+=s*bounce
 def arm(j):
  ax=55*j*(1-abs(body)*.87)
  ay=-220
  if j==1 and waveup>0:
   a=.23+.49*sin(2*pi*1.63*(t-7.31))*E(7.26,7.59)*(1-E(8.96,9.27))
   kx=79+48*waveup;ky=-168-60*waveup
   wx=kx+waveup*75*sin(a)+(1-waveup)*6;wy=ky+58*(1-waveup)-waveup*75*cos(a)
  else:
   wx=j*(85-80*abs(body)-swing*65)
   wy=-109-20*abs(swing)
   kx=(ax+wx)*.5+(1-abs(body))*j*17-20*abs(body);ky=-161-5*abs(swing)
  line([(ax,ay),(kx,ky),(wx,wy)],ink,10);o(wx,wy,13,13,ink)
  if j==1 and waveup>.85:
   for ang in [-.5,0,.5]:line([(wx,wy),(wx+19*sin(a+ang),wy-19*cos(a+ang))],ink,6)
 if body>.55:arm(1)
 pack=-body*71-29*(1-abs(body));yy=-171+4*sin(2*pi*ph-.78)*lean
 o(pack,yy,42,72,teal,ink,7)
 if abs(body)>.38:
  off=pack-23*body;o(off,yy+20,21,33,'#175051',ink,4)
  line([(off-11,yy+8),(off+12,yy+8)],gold,4)
 w=67-13*abs(body)
 points=[(-w+15,-255),(-w,-221),(-w,-113),(-w+12,-94),(w-13,-94),(w,-110),(w,-216),(w-15,-255)]
 q(points,ink);q([(a*.873,(b+175)*.898-175) for a,b in points],'#f0ab38')
 q([(-w+10,-216),(-w+27,-197),(-w+24,-129),(-w+46,-104),(-w+17,-104),(-w+10,-124)],'#bd622d')
 line([(-14+24*body,-238),(23*body,-219),(14+23*body,-238)],cream,6)
 for j in [-1,1]:
  if j==1 and body>.66:continue
  a=j*38*(1-abs(body))+body*7;line([(a,-239),(a+7*body,-183),(a,-117)],teal,10)
 if body<=.55:arm(1)
 arm(-1)
 # turn head independently
 tilt=.028*sin(2*pi*ph)*lean-.105*E(4.16,5.33)+.16*E(6.12,6.76)+.045*sin(t*5)*waveup
 def p(a,b):return(X+s*(a*cos(tilt)-(b+248)*sin(tilt)),Y+s*(a*sin(tilt)+(b+248)*cos(tilt)-248))
 o(0,-337,115,108,ink)
 shift=23*yaw
 o(shift,-329,105-17*abs(yaw),94,'#bd734f')
 o(shift+4,-333,99-17*abs(yaw),86,'#eba571')
 for j in [-1,1]:
  if j*yaw<.25:
   ear=j*100*(1-abs(yaw)) -yaw*46
   o(ear,-315,15,20,'#de956a',ink,5)
 hair=[(-105,-339),(-95,-389),(-68,-423),(0,-444),(81,-407),(105,-349),(61,-365),(30,-390),(-6,-367),(-10,-386),(-78,-364)]
 q([(a+18*yaw*(1-abs(a)/107),b) for a,b in hair],ink)
 q([(-50+14*yaw,-421),(-69+19*yaw,-461),(-13+17*yaw,-443),(26+25*yaw,-464),(25+23*yaw,-412)],ink)
 line([(-73,-396),(-48,-414),(-24,-417)],'#53354a',5)
 blink=any(abs(t-v)<.064 for v in (1.23,3.29,4.68,6.22,8.83))
 grin=E(6.42,7.1)
 for j in [-1,1]:
  f=max(0,min(1,(.99-j*yaw)*4))
  if f<.12:continue
  a=62*yaw+j*40*(1-.43*abs(yaw))
  o(a,-296,16*f,7,'#df7967')
  b=-352-9*E(4.12,4.5)*(1-E(5.65,6.19))
  line([(a-13*f,b-3*j),(a+13*f,b+3*j)],ink,6)
  if blink:line([(a-9*f,-319),(a+9*f,-319)],ink,5)
  elif grin>.94:line([(a-11,-314),(a-6,-321),(a,-324),(a+6,-321),(a+11,-314)],ink,6)
  else:
   g=3*yaw-5*E(3.85,4.17)*(1-E(4.2,4.72))
   o(a+g,-319,9*f,13,ink);o(a+g+2,-324,2.4*f,3,cream)
 a=64*yaw
 line([(a+k,-274+grin*10*(1-(k/15)**2)) for k in range(-15,16,3)],ink,5)
 return r.im
if 'test' in sys.argv:
 out=Image.new('RGB',(900,960))
 for j,i in enumerate([0,12,24,69,114,120,136,148,163,188,210,225,239,254,299]):out.paste(drawframe(i).resize((180,320)),(180*(j%5),320*(j//5)))
 out.save('grid3.jpg',quality=93)
else:
 rate=44100;m=np.zeros(rate*10);rng=np.random.default_rng(39)
 for i in range(9):
  k=round(i*.5*rate);a=np.arange(10000)/rate
  m[k:k+len(a)]+=(.36*np.convolve(rng.normal(size=len(a)),np.ones(14)/14,'same')+.13*np.sin(2*pi*(109+i%2*13)*a))*np.exp(-32*a)
 for f in [.85,1.08,4.04,4.24,5.83,8.99]:
  k=int(f*rate);u=np.arange(7300)/rate;m[k:k+len(u)]+=.023*np.sin(2*pi*(1800*u+900*u*u))*np.sin(pi*u/u[-1])**2
 with wave.open('v3.wav','wb') as w:
  w.setparams((1,2,rate,0,'NONE',''));w.writeframes((np.tanh(m*1.65)*32000).astype('<i2').tobytes())
 p=sp.Popen([ff.get_ffmpeg_exe(),'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','v3.wav','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','../outputs/Nico-V3.mp4'],stdin=sp.PIPE)
 for i in range(300):p.stdin.write(drawframe(i).tobytes())
 p.stdin.close();sys.exit(p.wait())

