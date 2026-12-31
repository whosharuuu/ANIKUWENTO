import bpy, math, random, sys,os
from math import pi,sin,cos,radians as rad
from mathutils import Vector
from pathlib import Path
B=bpy; D=B.data; S=B.context.scene
root=Path(__file__).resolve().parent
target=root.parent
B.ops.wm.read_factory_settings(use_empty=True)
S=B.context.scene
def smooth(v):
 v=max(0,min(1,v));return v*v*(3-2*v)
def mat(c):
 if c in D.materials:return D.materials[c]
 m=D.materials.new(c)
 m.diffuse_color=tuple(((v/255+.055)/1.055)**2.4 for v in bytes.fromhex(c))+(1,)
 m.roughness=.74
 return m
def obj(n,data=None,at=(0,0,0),p=None):
 o=D.objects.new(n,data); S.collection.objects.link(o);o.parent=p;o.location=at;return o
def mesh(n,vs,faces,c,p=None,at=(0,0,0),bev=0):
 m=D.meshes.new(n);m.from_pydata(vs,[],faces);m.update();o=obj(n,m,at,p);m.materials.append(mat(c))
 if bev:
  b=o.modifiers.new('Rolled edges','BEVEL');b.width=bev;b.segments=3;b.harden_normals=True
  o.modifiers.new('Silk normals','WEIGHTED_NORMAL')
 return o
def box(n,at,sz,c,p=None,b=0):
 a,h,z=[v/2 for v in sz];return mesh(n,[(x,y,k) for k in (-z,z) for x,y in [(-a,-h),(a,-h),(a,h),(-a,h)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c,p,at,b)
def cyl(n,at,r,h,c,p=None,N=48,b=0,axis='Y'):
 vs=[(r*cos(i*2*pi/N),r*sin(i*2*pi/N),z) for z in [-h/2,h/2] for i in range(N)]
 o=mesh(n,vs,[tuple(reversed(range(N))),tuple(range(N,N*2))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)],c,p,at,b)
 o.rotation_euler=(pi/2,0,0) if axis=='Y' else (0,pi/2,0) if axis=='X' else (0,0,0)
 return o
def paper(n,p,pts,y,col):
 return mesh(n,[(x,y,z) for x,z in pts],[tuple(range(len(pts)))],col,p)
def rod(n,a,b,r,c,p=None):
 v=Vector(b)-Vector(a);o=cyl(n,(Vector(a)+Vector(b))*.5,r,v.length,c,p,8,axis='Z');o.rotation_euler=v.to_track_quat('Z','Y').to_euler();return o
def key(o,t,prop,v):
 setattr(o,prop,v);o.keyframe_insert(data_path=prop,frame=round(t*24)+1)
def move(o,t,v):key(o,t,'location',v)
def size(o,t,v):key(o,t,'scale',(v,v,v))
def spin(o,t,v):key(o,t,'rotation_euler',(0,rad(v),0))
ink='17233b';cream='fff3cd';gold='ffb932';aqua='20bda8';blue='0c6877';pink='f44635';silver='b4d4db';glass='255575'
S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=100;S.render.fps=24;S.frame_start=1;S.frame_end=1046;S.render.film_transparent=False
S.world=D.worlds.new('Honey sky');S.world.color=(1,.65,.32)
S.view_settings.view_transform='Standard'
S.view_settings.exposure=.71
S.render.engine='BLENDER_WORKBENCH'
sh=S.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_cavity=True;sh.cavity_type='SCREEN';sh.cavity_ridge_factor=1.35;sh.cavity_valley_factor=1.55;sh.show_specular_highlight=True;sh.show_object_outline=False;sh.show_shadows=True;sh.shadow_intensity=.23
S.display.render_aa='FXAA';S.display.light_direction=(.36,-.62,.69)
S.display.matcap_ssao_distance=.24
bus=obj('01 • Rolling studio'); cab=obj('Jeepney • body bounce',p=bus)
def car(n,x,y,z,w,h,d,c,b=.02):return box(n,(x,y,z),(w,h,d),c,cab,b)
car('Chassis',-.34,0,.54,4.9,1.54,.26,ink,.07)
car('Turquoise enamel',-.85,0,.96,3.88,1.89,.78,aqua,.1)
car('Bonnet',1.55,0,.98,1.55,1.66,.75,aqua,.14)
car('Cabin',-.91,0,1.69,3.71,1.7,1.01,blue,.08)
car('Roof',-.85,0,2.24,4.14,2.08,.17,'ee5239',.08)
car('Roof rim',-.85,0,2.166,4.18,2.1,.055,cream)
car('Lower bumper',2.38,0,.56,.22,2.06,.21,silver,.06)
car('Bumper stripe',2.47,0,.58,.06,1.96,.067,cream)
car('Windshield',.975,0,1.76,.058,1.64,.69,glass).rotation_euler.y=-.11
car('Windscreen split',1.013,0,1.76,.08,.042,.80,cream).rotation_euler.y=-.11
car('Air intake',2.32,0,.976,.07,.78,.56,ink)
for i in range(7):car('Chrome fin',2.362,(i-3)*.104,.982,.04,.048,.515,silver)
for i in [-1,1]:
 car('Step',-.36,i*1.01,.438,1.95,.25,.115,silver)
 car('Coachline',-.85,i*.948,1.20,3.75,.025,.119,cream)
 car('Gold pinstripe',-.85,i*.966,1.15,3.76,.018,.048,gold)
 car('Hood line',1.681,i*.839,1.203,1.23,.035,.1,cream)
 car('Window trim',-.921,i*.871,1.719,3.70,.066,.857,cream,.032)
 for j in range(4):
  x=.421-j*.892
  car('Open window',x,i*.923,1.73,.817,.05,.719,ink,.022)
  car('Interior',x,i*.955,1.74,.747,.022,.646,glass)
  car('Sky reflection',x-.21,i*.971,1.77,.098,.01,.56,'41819a',0).rotation_euler.y=.19
  car('Window ledge',x,i*.996,1.38,.91,.132,.062,cream)
 for k in range(5):car('Air vent',1.05+k*.103,i*.854,1.047,.047,.025,.119,blue,.01)
 car('Mirror mount',1.127,i*1.004,1.659,.071,.403,.065,ink)
 car('Mirror',1.127,i*1.219,1.736,.114,.153,.262,silver,.05)
 for r,v,col in [(.221,2.288,ink),(.194,2.332,cream),(.162,2.377,gold),(.117,2.39,'fffce3')]:
  cyl('Headlight',(v,i*.617,1.043),r,.069,col,cab,32,.016,'X')
 for x in [-1.902,1.538]:
  car('Fender',x,i*.97,.985,1.206,.27,.156,blue,.069)
  car('Chrome fender',x,i*1.102,1.015,1.193,.04,.064,cream,.014)
  for k in (-1,1):car('Flare',x+k*.598,i*.991,.843,.163,.242,.385,blue,.04).rotation_euler.y=-k*.49
for j in range(3):
 car('Rack',-.91,0,2.35+j*.119,3.52,1.806,.028,silver,.01)
for x in [-2.55,-1.38,-.21,.755]:
 for i in [-1,1]:car('Roof rail',x,i*.89,2.443,.035,.035,.32,silver,.01)
for j,col in enumerate(['d65040','ff9b35','247277']):
 car('Travel case',-2+j*.71,0,2.53,.664,1.37,.427,col,.075)
 for k in [-1,1]:car('Strap',-2+j*.71+.209*k,0,2.53,.046,1.389,.435,ink,.015)
# Adult passenger, layered cel rig in the window.
passenger=obj('Mara • passenger',at=(.414,-1.015,1.445),p=cab)
passenger.scale=(.00327,.00327,.00327)
head=obj('Mara • head pivot',at=(0,0,101),p=passenger)
def part(n,pts,z,c,p=head):
 return paper(n,p,pts,-z,c)
def oval(n,x,z,w,h,y,c,p=head,ang=0):
 return part(n,[(x+w*cos(a)*cos(ang)-h*sin(a)*sin(ang),z+h*sin(a)*cos(ang)+w*cos(a)*sin(ang)) for a in [i*pi/24 for i in range(48)]],y,c,p)
def arc(n,pts,z,c,w,p=head):
 for a,b in zip(pts,pts[1:]):
  dx=b[0]-a[0];dz=b[1]-a[1];f=w*.5/max(.0001,math.hypot(dx,dz))
  part(n,[(x+i*dz*f,v-i*dx*f) for (x,v),i in [(a,-1),(a,1),(b,1),(b,-1)]],z,c,p)
skin='f3ac78';lit='ffc68f';shadow='c97054';hair='291c32';hi='573040';outline='432131'
oval('High bun',-45,40,28,29,0,hair)
oval('Bun highlight',-51,47,19,16,.3,hi)
oval('Bun shade',-47,44,18,16,.5,hair)
part('Ribbon',[(-61,22),(-44,49),(-35,52),(-47,19)],1,pink)
part('Rear locks',[(-26,10),(-57,34),(-72,12),(-68,-22),(-78,-75),(-56,-60),(-36,-74),(-12,-18)],1,hair)
# jacket and blouse
part('Shoulder silhouette',[(-99,-24),(-94,25),(-87,42),(-68,51),(-29,66),(18,68),(68,49),(78,39),(91,-24)],3,ink,passenger)
part('Saffron jacket',[(-96,-23),(-90,29),(-80,43),(-29,63),(12,65),(66,47),(74,38),(86,-23)],3.5,'f59429',passenger)
part('Jacket light',[(-95,7),(-88,32),(-77,41),(-31,60),(-56,31),(-70,31)],3.9,'ffc449',passenger)
part('Fold',[(-81,-19),(-66,29),(-67,7),(-55,-21)],4,'ca542b',passenger)
part('Blouse',[(-27,54),(21,55),(34,29),(25,-21),(-5,-21)],4,'fff1cd',passenger)
part('Neck',[(-22,107),(14,85),(14,65),(26,51),(14,26),(-21,46),(-33,57),(-21,75)],5,shadow,passenger)
part('Neck light',[(-15,79),(14,65),(24,50),(15,35),(-16,52)],6,skin,passenger)
part('Collar',[(-39,74),(-18,49),(0,-17),(-50,25),(-39,36),(-57,43)],7,'ffca45',passenger)
part('Collar',[(12,72),(34,56),(47,46),(40,33),(48,26),(25,-16),(28,38)],7,'ffba45',passenger)
arc('Strap',[(-72,44),(-62,14),(-57,-21)],7.5,ink,10,passenger)
oval('Pin',-35,29,6,6,8,aqua,passenger)
# features in 3/4 view
oval('Hair',-5,14,53,61,8,hair)
part('Jawline',[(-42,17),(-28,48),(9,58),(39,42),(43,22),(41,12),(45,0),(40,-18),(31,-33),(17,-43),(8,-44),(-9,-37),(-29,-22),(-43,1)],9,outline)
part('Skin',[(-41,15),(-25,46),(10,56),(37,42),(42,22),(40,13),(44,0),(39,-17),(29,-33),(15,-41),(7,-42),(-12,-33),(-30,-18)],10,skin)
part('Lit cheek',[(-12,23),(8,43),(34,39),(41,23),(37,15),(42,2),(37,-17),(25,-32),(11,-39),(-6,-28),(-15,-8)],10.5,lit)
part('Cheek plane',[(-38,9),(-14,23),(-17,-8),(-9,-25),(12,-42),(-10,-34),(-30,-18)],11,'db8158')
part('Nose',[(19,18),(19,5),(26,-6),(19,-10),(12,-6),(16,-4)],12,'d57c55')
part('Nose tip',[(19,10),(19,0),(24,-5),(17,-5)],12.5,'ffe1a9')
part('Nostril',[(13,-7),(19,-9),(15,-9)],13,outline)
oval('Ear',-34,-2,10,14,12,skin,head,.4)
oval('Ear shadow',-34,-3,5,8,13,shadow,head,.4)
oval('Gold stud',-32,-14,3,3,15,gold)
part('Drop earring',[(-32,-16),(-26,-23),(-33,-33),(-38,-23)],16,'29cfbf')
part('Drop reflection',[(-32,-17),(-32,-30),(-36,-23)],17,'bbfff2')
part('Hairline',[(-52,9),(-40,46),(-20,65),(3,70),(27,56),(42,40),(33,35),(19,41),(5,52),(-8,34),(-25,18),(-29,-3),(-36,13),(-43,6)],17,hair)
part('Bang',[(-51,6),(-41,42),(-9,61),(9,58),(3,42),(-25,18),(-32,-12),(-36,9)],18,hair)
part('Shine',[(-45,29),(-31,49),(-9,61),(5,60),(-21,48),(-32,36),(-28,45)],19,hi)
part('Shine',[(9,59),(28,53),(40,34),(30,40),(23,48)],19,hi)
part('Flyaway',[(2,56),(-3,37),(-12,29),(-8,37)],19,hair)
part('Loose lock',[(-25,24),(-19,21),(-23,5),(-20,-13),(-26,2)],19,hair)
for side,x,w in [(-1,-4,1),(1,32,.7)]:
 e=obj('Eye blink',at=(x,0,8),p=head)
 e.scale.x=w
 part('Lash',[(-14,5),(-10,4),(-6,8),(3,8),(8,5),(11,0),(6,-4),(-3,-6),(-10,-2)],21,outline,e)
 part('Sclera',[(-10,1),(-5,5),(2,6),(8,3),(10,0),(4,-4),(-4,-4)],22,'fff6e9',e)
 look=obj('Gaze',at=(0,0,0),p=e)
 oval('Iris',0,.6,4.9,5.3,23,'6d3b35',look)
 oval('Pupil',0,.9,3.55,4.29,24,ink,look)
 oval('Catchlight',1.2,2.3,1.5,1.5,25,'ffffff',look)
 for t,v,z in [(0,3,0),(1.8,3,0),(2.1,1,-1),(4.95,1,-1),(5.21,-2,0),(5.77,3,-1),(7.3,2,-1),(29.1,2,-1),(29.8,-1,0),(30.45,3,-1),(43,3,0)]:
  move(look,t,(v,0,z))
 brow=part('Brow',[(x-13*w,23),(x-6*w,26),(x+10*w,22),(x+11*w,18),(x-6*w,22)],24,hair)
 for t in [0,1.43,5.37,7.35,29.63,40.33]:
  for u,j in [(-.08,1),(0,.08 if t else 1),(.115,1)]:key(e,t+u,'scale',(w,1,j))
 for t,v in [(0,0),(5,1),(5.7,6),(6.2,5),(7,1),(29.1,0),(30,4),(31,2)]:move(brow,t,(0,0,v if side==-1 else -v*.3))
mouth=obj('Expression',at=(14,0,-20),p=head)
part('Upper lip',[(-12,2),(-4,3),(1,2),(5,3),(10,1),(4,-2),(-4,-2)],22,'b13c39',mouth)
part('Smile',[(-13,3),(-4,0),(4,0),(10,1),(4,-3),(-6,-2)],23,'712d37',mouth)
part('Lower lip',[(-6,-2),(4,-3),(8,0),(4,-5),(-3,-5)],24,'e4725e',mouth)
for t,v in [(0,.7),(4.95,.9),(5.5,1.65),(6,.8),(6.55,1.5),(6.66,.55),(6.82,1.55),(7,.7),(29,.7),(30.3,1.2),(31,.7)]:key(mouth,t,'scale',(1,1,v))
for t,a,z in [(0,1,0),(1.8,2,0),(2.8,18,-9),(4.94,12,-3),(5.31,-6,3),(5.85,18,-5),(6.35,16,-4),(7.3,22,-6),(10,2,0),(28.8,12,-4),(29.64,4,-1),(30.67,-5,3),(31.76,12,-6),(39,12,-5),(40,-4,0),(43.6,2,0)]:
 spin(head,t,a);move(head,t,(a*.51,0,101+z))
for j in range(176):move(cab,j*.25,(0,0,.009*sin(j*2.6)))

# Frame sampling is animated explicitly to preserve the optical effect.
for side in (-1,1):
 for x in [-1.902,1.538]:
  hub=obj('Twelve spokes',(None),(x,side*.91,.46),bus)
  for r,y,h,c,b in [(.46,0,.34,'141b2a',.04),(.42,.152,.065,'293244',.017),(.365,.18,.035,silver,.009),(.341,.2,.024,cream,.006),(.319,.209,.024,ink,.005),(.118,.229,.06,silver,.009),(.089,.258,.018,blue,.004),(.046,.27,.021,gold,.009)]:
   cyl('Turned rim',(0,side*y,0),r,h,c,hub,72,b)
  for j in range(12):
   a=pi*j/6
   box('Spoke %02d'%(j+1),(.214*sin(a),side*.23,.214*cos(a)),(.032,.03,.225),cream,hub,.006).rotation_euler.y=a
   cyl('Bolt',(.071*sin(a),side*.274,.071*cos(a)),.009,.008,cream,hub,8)
  if x>0 and side<0:
   tag=obj('Reveal • follow the red dot',at=(0,-.257,.261),p=hub)
   cyl('Ivory keyline',(0,0,0),.041,.015,'ffffff',tag)
   cyl('Crimson dot',(0,-.012,0),.033,.014,'ff171c',tag)
   for t,z in [(0,.0001),(12.61,.0001),(12.88,1.24),(13.1,1),(24.32,1),(24.54,.0001),(40.74,.0001),(40.99,1.18),(41.15,1),(43.6,1)]:size(tag,t,z)
  for j in range(0,1047,2):
   t=j/24
   if t<7.5:a=(j//2-90)*26
   elif t<15:a=0
   elif t<24.5:a=26*smooth((t-15.42)/2.81)
   elif t<31.5:a=26+round((t-24.5)*12)*26
   elif t<36:a=2210+30*smooth((t-32)/2.5)
   else:a=2240+round((t-36)*12)*30
   spin(hub,t,a)
  for fc in hub.animation_data.action.fcurves:
   for k in fc.keyframe_points:k.interpolation='CONSTANT'
# Tropical streetscape
box('Asphalt',(0,0,-.087),(150,40,.16),'444357')
box('Sidewalk',(0,3,.10),(155,1.73,.23),'e7a477')
box('Sky backdrop',(0,21,5),(220,.1,90),'ffbc79')
for j in range(2):
 o=cyl('Contact shadow',(-.31,0,.001+j*.002),1,.002,['373448','242638'][j],bus,64,axis='Z');o.scale=(3.2-j*.4,1.29-j*.15,1)
for x in [-1.902,1.538]:
 o=cyl('Tyre shadow',(x,0,.006),1,.002,ink,bus,48,axis='Z');o.scale=(.44,1.23,1)
town=obj('Moving street')
rng=random.Random(312)
for j in range(-3,12):
 x=j*6
 for st in range(3):box('Street streak',(x+2*st,-1.36,.004),(.67,.035,.006),'867571',town)
 box('Lane marker',(x,-1.64,.002),(2.45,.157,.008),cream,town)
 for k in range(4):box('Kerb',(x+k*1.5,2.138,.143),(1.46,.15,.22),cream if k%2 else gold,town,.018)
 for k in [0,1]:
  h=rng.uniform(4,13)
  box('High rise',(x+3*k,12+k*2,h/2),(2.94,4,h),rng.choice(['d58777','be7073','bc8188']),town)
  for g in range(int(h)-1):box('Windows',(x+3*k,9.97+2*k,g+1),(2.17,.05,.18),'ffc181',town)
 h=rng.uniform(3.8,6.1)
 box('Shop',(x,5.83,h/2),(5.92,3.98,h),rng.choice(['e9744c','e7ad5c','4a988f','e89779']),town)
 box('Cornice',(x,3.81,h-.11),(6,.4,.18),cream,town)
 for k in (-2,0,2):
  box('Shopfront',(x+k,3.809,1.5),(1.76,.08,2.32),glass,town)
  box('Timber',(x+k,3.75,1.51),(.057,.06,2.32),cream,town)
  if h>4.4:box('Shutter',(x+k,3.782,3.86),(1.45,.155,.82),blue,town)
 for k in range(14):
  box('Striped awning',(x-2.79+k*.43,3.36,2.78),(.429,1.32,.16),cream if k%2 else 'cc4341',town).rotation_euler.x=.27
 if j%2==0:
  rod('Pole',(x,2.51,.17),(x,2.51,5.23),.074,ink,town)
  for h2 in [4.7,5.1]:
   for m in range(6):
    def cord(k):return (x+2*k,2.51,h2-.67*sin(pi*k/6))
    rod('Cable',cord(m),cord(m+1),.016,ink,town)
 else:
  rod('Coconut trunk',(x,2.83,.13),(x+.36,2.83,4.22),.109,'854945',town)
  for m in range(11):
   a=m*2.4
   def leaf(r,u,z):return (x+.36+r*cos(a)-u*sin(a),2.83+r*sin(a)+u*cos(a),z)
   mesh('Palm leaf',[leaf(0,0,4.22),leaf(1,-.29,4.51),leaf(1.96,0,3.68+.44*cos(m)),leaf(1,.29,4.51),leaf(.89,0,4.71)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'20746a' if m%2 else '439867',town)
for t,dx in [(0,10),(7.5,-8.787),(15,-8.787),(18.25,-8.996),(24.5,-8.996),(31.5,-26.531),(32,-26.531),(34.5,-26.77),(36,-26.77),(43.6,-48.736)]:move(town,t,(dx,0,0))
for fc in town.animation_data.action.fcurves:
 for k in fc.keyframe_points:k.interpolation='LINEAR'
# Camera, focal pulls, freeze-frame and parallel tracking shots
cam=obj('Camera • Pip Unfolds',D.cameras.new('Portrait prime'));S.camera=cam;cam.data.clip_start=.012
cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36
aim=obj('Camera target');tr=cam.constraints.new('TRACK_TO');tr.target=aim;tr.track_axis='TRACK_NEGATIVE_Z';tr.up_axis='UP_Y'
def shot(t,loc,look,lens):
 move(cam,t,loc);move(aim,t,look);key(cam.data,t,'lens',lens)
def wheel(t,x,y,z,f,look=.51):shot(t,(x,y,z),(1.538,-1.16,look),f)
def portrait(t,x,y,z,lens):shot(t,(x,y,z),(.439,-1.1,1.753),lens)
shot(0,(5.98,-5.11,1.36),(.55,0,1.1),41)
shot(1.62,(2.82,-4.42,1.25),(.86,-.6,1.15),37)
shot(2,(2.34,-3.77,1.11),(1.1,-.76,1.04),36)
wheel(3.03,2.1,-2.8,.62,33)
wheel(4.87,1.48,-2.71,.42,33)
portrait(4.917,.8,-2.91,1.58,42);portrait(6.28,.232,-2.15,1.73,43)
wheel(6.333,.81,-3.56,.989,42)
wheel(7.76,1.53,-2.66,.51,32)
wheel(11.75,1.538,-2.66,.51,32)
wheel(12.29,1.538,-2.47,.555,34,.6)
wheel(14.875,1.538,-2.21,.687,37,.663)
wheel(14.917,1.538,-2.65,.45,31)
wheel(18.9,1.538,-2.51,.55,31)
wheel(20.02,1.538,-1.98,.702,37,.682)
wheel(23.95,1.538,-1.82,.707,38,.703)
wheel(24.67,1.538,-2.73,.51,34)
wheel(27.83,1.57,-2.83,.55,34)
wheel(29.08,2.63,-3.91,.88,40,.83)
shot(29.125,(1.12,-3.5,2.15),(.41,-.96,1.64),38)
portrait(31.33,.55,-2.41,1.8,39)
wheel(31.375,1.538,-2.74,.51,32)
wheel(35.89,1.538,-2.74,.51,32)
shot(35.917,(3.92,-4.95,1.84),(.91,-.72,1.08),42)
wheel(39.48,2.06,-3,.67,39)
wheel(40.93,1.538,-2.76,.51,34)
wheel(42.44,1.538,-2.78,.51,32)
shot(43.59,(5.98,-5.11,1.36),(.55,0,1.1),41)
for t,n in [(0,'On the road'),(2,'Push in'),(4.917,'Mara notices'),(6.33,'Stop time'),(12,'Reveal'),(15,'One frame'),(20,'Macro'),(24.5,'Unmarked'),(29.125,'Reaction'),(31.375,'30 degree test'),(36,'Back on road'),(41,'See the spot')]:
 S.timeline_markers.new(n,frame=round(t*24)+1)
sun=obj('Sun',D.lights.new('Golden hour','SUN'),at=(4,-3,6));sun.data.energy=3;sun.rotation_euler=(.36,.52,-.3)
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95;S.render.filepath='//frames/jeep_'
for ar in B.context.screen.areas:
 if ar.type=='VIEW_3D':ar.spaces.active.region_3d.view_perspective='CAMERA';ar.spaces.active.overlay.show_overlays=False;ar.spaces.active.shading.color_type='MATERIAL'
S.frame_set(1)
ed=S.sequence_editor_create()
aud=ed.strips.new_sound('Pip • original English VO',str(root/'dialogue.wav'),1,1)
B.ops.file.pack_all()
S.render.use_sequencer=False
B.context.preferences.filepaths.save_version=0
B.ops.wm.save_as_mainfile(filepath=str(target/'Pip-Unfolds-01.blend'),compress=True)
S.render.resolution_percentage=75
frames=Path(__file__).resolve().parent/'frames'
frames.mkdir(exist_ok=True)
for i in range(1,1047):
 t=(i-1)/24
 if i%2==0 and not (0<=t<3.12 or 4.90<t<7.45 or 23.9<t<24.8 or 28.3<t<29.25 or 42.4<t<43.6):continue
 if 7.9<t<11.55 or 20.4<t<23.8 or 12.5<t<14.7 or 15.05<t<18.7 or 31.6<t<35.8:
  if i%4!=1:continue
 S.frame_set(i);S.render.filepath=str(frames/('f%04d.jpg'%i))
 if not Path(S.render.filepath).exists():B.ops.render.render(write_still=True)

