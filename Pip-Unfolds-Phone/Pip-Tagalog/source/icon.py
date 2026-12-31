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
S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=100;S.render.fps=24;S.frame_start=1;S.frame_end=888;S.render.film_transparent=False
S.world=D.worlds.new('Honey sky');S.world.color=(1,.65,.32)
S.view_settings.view_transform='Standard'
S.view_settings.exposure=.87
S.render.engine='BLENDER_WORKBENCH'
sh=S.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_cavity=True;sh.cavity_type='SCREEN';sh.cavity_ridge_factor=1.35;sh.cavity_valley_factor=1.55;sh.show_specular_highlight=True;sh.show_object_outline=False;sh.show_shadows=False;sh.shadow_intensity=.23
S.display.render_aa='FXAA';S.display.light_direction=(.36,-.62,.69)
S.display.matcap_ssao_distance=.24

INK='111427';white='fff9e8';sea='06bfbd';lemon='ffbd32';orange='ff6439';blue='263767';aqua='57e6de';navy='192044'
def disk(n,x,y,z,r,h,c,p=None,b=.0):
 return cyl(n,(x,y,z),r,h,c,p,64,b)
def oval(n,x,y,z,r,s,c,p=None):
 o=disk(n,x,y,z,r,.009,c,p);o.scale.y=s/r;return o
def stroke(n,pts,w,c,p=None):
 m=D.curves.new(n,'CURVE');m.dimensions='3D';m.bevel_depth=w;m.bevel_resolution=3;m.use_fill_caps=True
 spl=m.splines.new('POLY');spl.points.add(len(pts)-1)
 for j,v in enumerate(pts):spl.points[j].co=(*v,1)
 m.materials.append(mat(c));return obj(n,m,p=p)
def ball(n,at,r,c,p=None):
 B.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=r);o=B.context.object;o.name=n;o.parent=p;o.location=at;o.data.materials.append(mat(c))
 for f in o.data.polygons:f.use_smooth=True
 return o
def keys(o,rows):
 for t,a in rows:move(o,t,a)
def scale(o,t,x,y,z):key(o,t,'scale',(x,y,z))
def euler(o,t,x=0,y=0,z=0):key(o,t,'rotation_euler',(rad(x),rad(y),rad(z)))
def choose(t,frames):
 for i,(at,vec) in enumerate(frames):
  if t<=at:
   if not i:return Vector(vec)
   prev,p=frames[i-1];return Vector(p).lerp(Vector(vec),smooth((t-prev)/(at-prev)))
 return Vector(frames[-1][1])
# Interior, stacked dimensional paper scenery
box('Parquet',(0,0,-.09),(12,10,.18),'ad6158')
box('Nightshade wall',(0,2.46,2.4),(15,.14,5.7),blue)
box('Ceiling',(0,-.54,4.7),(12,7,.11),'394570')
for i in [-1,1]:box('Alcove',(i*4.6,0,2.5),(.16,8,5),'465584')
box('Accent panel',(0,2.34,1.05),(10,.16,2.1),'353869')
for j in range(-21,21):box('Panel trim',(.22*j,2.23,1.0),(.035,.04,2.06),'55518b')
box('Accent rail',(0,2.21,2.09),(10,.19,.075),'ed8e58',b=.026)
# Wall art
for x,z,w,h,col in [(-1.16,2.94,1.28,1.79,'ff9b42'),(.17,3.3,.83,1.07,'f47865'),(1.55,2.8,1.13,1.32,'1cbcbc')]:
 box('Framed print',(x,2.29,z),(w,.11,h),INK,b=.03)
 box('Mount',(x,2.224,z),(w-.07,.028,h-.07),white)
 box('Poster',(x,2.197,z),(w-.16,.027,h-.16),col)
 disk('Full moon',x,2.16,z+.14,w*.218,.034,'fff4b8')
 for a,c in enumerate([blue,navy]):
  paper('Paper hills',None,[(x-w*.42,z-h*.425),(x-w*.4,z-.03-a*.24),(x+w*.13*(-1)**a,z+.16-a*.24),(x+w*.4,z-.08-a*.24),(x+w*.42,z-h*.425)],2.12-a*.02,c)
# fairy lights
stroke('String',[(x*.1,1.99,3.72+.23*cos(x*.17)) for x in range(-42,43)],.012,navy)
for j in range(-10,11):ball('Bulb',(j*.41,1.99,3.72+.23*cos(j*.697)),.058,'ffdd77')
# Sofa
box('Couch',(0,.01,.404),(3.32,1.49,.72),'352c5d',b=.17)
box('Backrest',(0,.61,1.08),(3.28,.42,1.16),'723964',b=.185)
for i in [-1,1]:
 box('Seat',(i*.683,-.14,.777),(1.36,1.19,.27),'ab5370',b=.11)
 box('Armrest',(i*1.6,0,.925),(.39,1.53,.82),'9c4061',b=.16)
 box('Cushion',(i*1.17,.112,1.36),(.7,.38,.84),lemon if i<0 else sea,b=.165).rotation_euler.y=i*.34
 for k in range(3):box('Seams',(i*1.23,-.088,1.286+.094*k),(.36,.021,.032),white,b=.013).rotation_euler.y=.34*i
box('Shelf',(-2.36,.52,1.01),(.93,.92,2),'cd6446',b=.04)
for i in range(2):
 box('Drawer',(-2.36,.043,.53+.96*i),(.86,.07,.827),'fa8a53',b=.055);disk('Handle',-2.36,-.029,.66+.96*i,.059,.07,lemon)
for i,c in enumerate([aqua,'e44942',lemon]):box('Books',(-2.36,.427,2.05+i*.081),(.65,.48,.078),c,b=.014).rotation_euler.z=.12*i
cyl('Lamp base',(-2.36,.41,2.32),.235,.117,navy,axis='Z',b=.035);rod('Pole',(-2.36,.41,2.32),(-2.36,.41,2.99),.038,lemon)
B.ops.mesh.primitive_cone_add(vertices=48,radius1=.46,radius2=.285,depth=.51,location=(-2.36,.41,3.041));B.context.object.data.materials.append(mat('ffac39'))
cyl('Lamp rim',(-2.36,.41,2.79),.458,.048,'ffed9d',axis='Z')
# Plant
cyl('Clay pot',(2.08,-.31,.44),.36,.88,'d86855',axis='Z',b=.05);cyl('Lip',(2.08,-.31,.83),.39,.176,'ffa05d',axis='Z',b=.025)
for i in range(9):
 v=i*2.39;tip=(2.08+.391*cos(v),-.31+.31*sin(v),1.45+.156*i)
 rod('Stem',(2.08,-.31,.89),tip,.017,'1b958c')
 l=ball('Leaf',tip,.21,['41d6a6','0f887e','8fbf65'][i%3]);l.scale=(.83,.29,1.91);l.rotation_euler=(.09,v*.061+.39*cos(v),.14)
# Window facing the street
box('Window sill',(0,-3,1.15),(10,.25,2.3),'334573')
box('Window base',(0,-3,.745),(10,.64,1.49),'334573')
box('Window glass view',(0,-16,4),(60,.13,80),'83ddfb')
for x in [-3.65,-.96,2.5,4.5]:
 box('Window jamb',(x,-3,2.6),(.1,.16,5.2),'ffdea0',b=.03)
box('Sill',(0,-3,2.295),(10,.47,.12),'eaa462',b=.035)
box('Transom',(0,-3,4.26),(10,.18,.085),'ffdea0')
for x in [-3.05,3.22]:
 for j in range(9):box('Curtain',(x+.129*j,-2.77,2.41),(.174,.23,4.75),['287b9b','229fbb'][j%2],b=.061)
rng=random.Random(17)
for i in range(-9,10):
 h=rng.uniform(3.4,6.8);x=i*1.9
 box('Building',(x,-12.7,h*.5),(1.85,2.37,h),rng.choice(['769fc5','458eb1','c0b2bb','61b3cf']))
 for j in [-.48,0,.48]:
  for k in range(3,int(h*1.56)):box('Window',(x+j,-11.482,.63*k),(.284,.032,.31),'e1fbff')
for i in range(22):
 o=ball('Cloud',(rng.uniform(-8,8),-14,rng.uniform(6.3,9)),rng.uniform(.42,.92),'fffbe1');o.scale.x=2.4
box('Lawn',(0,-7.4,.64),(25,9,.11),'6ab87c')
for x,y in [(.23,-6.63),(-3.6,-8.7),(4.2,-7.8)]:
 rod('Tree trunk',(x,y,.63),(x,y,3.5),.119,'815143')
 for j in range(11):
  a=j*2.4;xo=cos(a)*.82;yo=sin(a)*.79;z=3.14+.126*j
  rod('Bough',(x,y,2.1),(x+xo,y+yo,z),.053,'955644')
  leaf=ball('Crown',(x+xo,y+yo,z),.696,['318b60','58bd74','93d75b','c5e455'][j//3]);leaf.scale.z=1.27
# Stick figure, articulated limbs and expression layers
head=obj('Niko • head');skull='0e1120'
disk('Thick outline',0,0,0,.731,.201,skull,head,.057)
disk('Ivory face',0,-.098,0,.672,.081,'fffdf1',head,.039)
disk('Back',0,.102,0,.663,.061,'fff7de',head,.029)
stroke('Headphones',[(.742*cos(i*pi/40),-.01,.744*sin(i*pi/40)) for i in range(41)],.044,INK,head)
stroke('Mint trim',[(.749*cos(i*pi/40),-.047,.746*sin(i*pi/40)) for i in range(41)],.018,aqua,head)
for i in [-1,1]:
 for q,w,c in [(0,.205,INK),(1,.148,sea),(2,.071,aqua)]:
  box('Ear cup',(i*(.668+.048*q),-.019-.068*q,-.068),(w,.265-q*.047,.411-q*.069),c,head,.05)
 eye=obj('Blink',at=(i*.253,-.151,.002),p=head)
 oval('Eye',0,0,0,.052,.101,skull,eye)
 oval('Glint',-.013,-.014,.037,.013,.017,'ffffff',eye)
 for s in [-1,0,1]:
  stroke('Cheek accent',[(i*.36+.053*s,-.158,-.167),(i*.36+.053*s+.026,-.158,-.11)],.012,'ff8e71',head)
 brow=stroke('Brow',[(u*.015,-.167,.023*cos(u*.22)) for u in range(-7,8)],.022,skull,head)
 for t,b in [(0,-22),(.5,-11),(1.25,13),(2.35,15),(2.8,-12),(4.6,3),(7,12),(9.5,15),(11.4,21),(12.79,-12),(14.1,0),(16,1),(19,2),(33,-1),(34,-11),(36.93,0)]:
  spin(brow,t,i*b);move(brow,t,(i*.253,0,.20+(.045*i if b<0 else .0)))
 for t,h in [(0,.85),(.63,1.16),(1.5,1),(2.37,.85),(2.51,.04),(2.67,1.14),(3.92,1),(4.05,.04),(4.22,.93),(5.69,.54),(8.69,.5),(9.55,.57),(10.19,.096),(10.53,.39),(11.5,.23),(12.33,.06),(12.56,1),(14.75,.88),(14.84,.04),(14.99,.91),(17.76,1),(17.86,.05),(18,1),(19.1,.89),(31.11,.95),(32.1,.95),(32.22,.04),(32.4,.97),(34.34,.94),(34.53,.033),(37,.033)]:
  scale(eye,t,1 if h>.2 else 1.68,1,h)
 for t,x,z in [(0,.068,-.096),(.44,.06,-.092),(.68,0,.005),(4.7,0,.01),(5,.041,-.064),(9.5,.04,-.062),(12.52,.0,.003),(17.83,.036,-.066),(18.16,-.039,.036),(31.1,0,.03),(32.4,.05,-.03),(34.8,.0,0)]:
  move(eye,t,(i*.253+x,-.153,z))
mouth=stroke('Smile',[(v*.014,-.163,-.242+.00065*v*v) for v in range(-11,12)],.019,skull,head)
for t,z in [(0,-.5),(.76,-1),(2.45,-.2),(2.73,1.33),(4.5,1),(5.1,-.46),(10,-.92),(12.43,-.32),(13.01,.68),(17,1),(31.32,.36),(34.09,1.28),(36.98,.85)]:
 scale(mouth,t,1,1,z);move(mouth,t,(0,0,-.249+z*.242))
for j in [-1,1]:
 oval('Joint',j*.21,-.135,.94,.06,.053,INK)
 stroke('Leg',[(j*.14,-.07,.95),(j*.42,-.71,.96),(j*.454,-.81,.84),(j*.48,-.96,.202)],.054,skull)
 box('Trainer',(j*.5,-1.077,.16),(.304,.564,.231),sea,b=.087);box('Sole',(j*.5,-1.077,.06),(.314,.581,.105),cream,b=.047)
stroke('Body',[(0,-.124,.94),(0,-.112,1.38),(0,-.094,1.93)],.082,skull)
stroke('Belt',[(-.221,-.137,.966),(.224,-.137,.966)],.071,skull)
stroke('Scarf',[(-.118,-.137,1.694),(.123,-.137,1.694)],.067,orange)
paper('Scarf tail',None,[(-.062,1.701),(-.208,1.32),(-.116,1.38),(-.079,1.307),(.062,1.692)],-.221,orange)
phone=obj('Phone')
box('Rubber case',(0,0,0),(.377,.078,.674),INK,phone,.038)
box('Back glass',(0,-.041,0),(.337,.031,.628),sea,phone,.015)
box('Screen',(0,.043,0),(.344,.019,.624),'88f0ec',phone,.009)
for j in [-1,1]:
 disk('Camera',-.102,-.067,.192+.056*j,.046,.013,navy,phone)
 disk('Lens',-.108,-.076,.20+.056*j,.019,.008,aqua,phone)
disk('Sticker',0,-.062,-.033,.083,.018,'fff9ce',phone)
paper('Play',phone,[(-.032,-.081),(.049,-.03),(-.032,.014)],-.077,orange)
handPos=[(0,(.29,-.688,2.004)),(.49,(.29,-.69,2.06)),(1,(.47,-.731,1.65)),(2.44,(.466,-.732,1.62)),(3.03,(.55,-.62,1.551)),(4.3,(.53,-.62,1.58)),(5.37,(.193,-.704,2.02)),(7.67,(.252,-.626,2.16)),(8.98,(.25,-.64,2.12)),(10.35,(.41,-.712,1.729)),(12.36,(.42,-.736,1.632)),(14.99,(.54,-.619,1.586)),(16.67,(.312,-.69,1.812)),(17.62,(.266,-.71,1.96)),(18.96,(.63,-.521,1.213)),(29.1,(.63,-.501,1.219)),(31.43,(.479,-.622,1.73)),(32.38,(.478,-.656,1.76)),(34.4,(.813,-.181,1.015)),(37,(.813,-.181,1.015))]
left=[(0,(-.064,-.752,1.91)),(.55,(-.09,-.751,1.961)),(1.16,(-.487,-.51,1.23)),(2.59,(-.447,-.541,1.26)),(3.13,(-.841,-.41,1.999)),(3.36,(-.981,-.44,2.19)),(3.64,(-.839,-.405,2.12)),(3.91,(-.965,-.424,2.18)),(4.56,(-.41,-.603,1.22)),(5.43,(-.01,-.742,1.94)),(8.7,(-.02,-.72,1.99)),(9.82,(-.442,-.403,2.108)),(10.45,(-.426,-.391,2.119)),(10.89,(-.431,-.406,2.122)),(11.3,(-.442,-.419,2.11)),(12.36,(-.584,-.347,1.411)),(13.37,(-.874,-.341,1.923)),(14.36,(-.888,-.324,1.648)),(14.68,(-.936,-.36,1.953)),(15.47,(-.754,-.332,1.78)),(16.16,(-.31,-.611,1.24)),(18.4,(-.529,-.521,1.167)),(32.1,(-.484,-.426,1.25)),(34.47,(-.405,-.516,1.19)),(37,(-.41,-.515,1.202))]
for s in [-1,1]:
 upper=cyl('Line arm',(0,0,0),.046,1,INK,N=16,axis='Z');fore=cyl('Forearm',(0,0,0),.046,1,INK,N=16,axis='Z')
 elbow=ball('Elbow',(0,0,0),.047,INK);hand=ball('Round hand',(0,0,0),.098,INK)
 for j in range(445):
  t=j/12;v=choose(t,handPos);h=choose(t,left) if s==-1 else v+Vector((.142,-.038,-.103))
  if s==1:
   h+=Vector((-.56,-.296,.272))*smooth((t-34.37)/.8)
   move(phone,t,v);euler(phone,t,-14-71*smooth((t-32.56)/1.8),3*sin(t*2),-10)
  a=Vector((.017*s,-.125,1.532));u=h-a
  n=u.normalized();axis=Vector((.65*s,.13,-1));axis=(axis-n*axis.dot(n)).normalized()
  b=a+u*.51+axis*max(.092,max(0,.586**2-(u.length*.5)**2)**.5)
  move(hand,t,h);move(elbow,t,b)
  for o,i,k in [(upper,a,b),(fore,b,h)]:
   move(o,t,(i+k)*.5);scale(o,t,1,1,(k-i).length);o.rotation_mode='QUATERNION';key(o,t,'rotation_quaternion',(k-i).to_track_quat('Z','Y'))
for t,x,y,z in [(0,-7,7,4),(.42,-9,9,6),(.72,3,-7,-2),(1.93,1,-3,0),(2.38,0,-4,0),(2.52,-4,0,0),(2.83,4,-7,-1),(3.66,3,4,0),(4.35,0,2,0),(5.47,-12,5,5),(7.69,-13,6,9),(8.92,-10,3,6),(10.04,-7,-9,-3),(10.8,-6,-12,-4),(12.09,-9,-9,1),(12.65,3,-1,0),(14,1,-7,0),(15.54,2,6,0),(17.21,-8,3,6),(18.23,7,0,-6),(20,5,1,-2),(29,5,-3,0),(31,3,3,2),(32.37,-6,7,5),(33.97,-4,12,11),(34.59,7,0,0),(35.22,5,-8,0),(36.94,5,-9,1)]:
 euler(head,t,x,y,z);move(head,t,(y*.006,-.122+(x*.007),2.40+x*.005))
cam=obj('Camera • 35mm',D.cameras.new('Portrait'));S.camera=cam;cam.data.clip_start=.016
cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36
aim=obj('Look at');tr=cam.constraints.new('TRACK_TO');tr.target=aim;tr.track_axis='TRACK_NEGATIVE_Z';tr.up_axis='UP_Y'
def shot(t,loc,look,lens=28):
 move(cam,t,loc);move(aim,t,look);key(cam.data,t,'lens',lens)
def face(t,x,y,z,k=28):shot(t,(x,y,z),(0,-.164,2.345),k)
shot(0,(.61,-2.51,2.68),(.11,-.19,2.107),31)
face(.83,.018,-2.16,2.477,29);face(2.41,0,-1.62,2.42,32)
face(2.74,0,-1.918,2.46,29)
shot(2.792,(-1,-2.64,2.119),(-.014,-.177,1.901),23)
shot(4.85,(.12,-2.639,2.012),(0,-.19,1.976),22)
shot(4.89,(1.984,-1.96,2.262),(.159,-.238,2.144),31)
shot(7.58,(.32,-1.912,2.16),(.065,-.218,2.229),29)
face(8.49,0,-1.38,2.466,32);face(9.42,-.18,-1.43,2.44,33)
face(9.47,-.798,-2.646,2.56,28);face(12.37,.227,-2.32,2.31,27)
shot(12.416,(.252,-2.716,2.558),(0,-.167,1.65),18)
shot(15.73,(-.431,-2.643,1.762),(0,-.15,1.822),21)
shot(15.792,(1.36,-2.605,2.656),(.01,-.178,1.925),26)
shot(18.89,(-.79,-2.31,2.43),(.01,-.19,2.123),25)
shot(18.934,(-1.115,1.259,2.97),(.183,-3.33,2.78),34)
shot(20.5,(-1.012,.372,3.098),(.126,-5.43,3.211),32)
shot(22.5,(-.38,-1.534,2.87),(.12,-6.46,3.511),30)
shot(24.97,(.05,-2.286,2.995),(.25,-6.611,3.311),29)
shot(25.03,(1.384,-3.68,2.214),(.3,-6.5,3.485),21)
shot(27.09,(-.338,-3.77,2.459),(.268,-6.4,3.387),21)
shot(28.89,(-.801,-3.68,2.101),(.26,-6.66,3.262),21)
shot(28.943,(-1.128,1.25,2.93),(.14,-3.52,2.77),31)
shot(31.36,(-.912,.808,3.115),(.174,-3.578,2.762),33)
shot(31.41,(.846,-2.468,2.51),(.21,-.364,1.887),25)
shot(32.54,(.376,-2.35,2.182),(.121,-.398,1.813),23)
shot(34.43,(1.29,-2.14,1.324),(.698,-.365,1.102),33)
shot(34.49,(-.39,-2.286,2.23),(0,-.135,2.245),26)
shot(37,(.13,-2.703,2.412),(0,-.088,1.67),17)
for t,s in [(0,'Kailan ka huling kumurap?'),(2.79,'Kumurap ka tuloy'),(5,'Tutok sa phone'),(9.47,'Mata'),(12.41,'20-20-20'),(18.93,'Bintana'),(25,'Puno'),(31.41,'Ibaba ang phone'),(34.49,'Pahinga')]:S.timeline_markers.new(s,frame=round(t*24)+1)
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=96;S.render.filepath='//frames/niko_'
for ar in B.context.screen.areas:
 if ar.type=='VIEW_3D':ar.spaces.active.region_3d.view_perspective='CAMERA';ar.spaces.active.overlay.show_overlays=False;ar.spaces.active.shading.color_type='MATERIAL'
S.frame_set(1)
B.context.preferences.filepaths.save_version=0


S.frame_set(82)
for o in S.objects:
 if o not in head.children_recursive and o != head and o.type in ('MESH','CURVE'):o.hide_render=True
cam.constraints.clear();cam.animation_data_clear();cam.data.animation_data_clear()
cam.data.type='ORTHO';cam.data.ortho_scale=1.92
cam.location=(0,-4.2,2.51);cam.rotation_euler=(Vector((0,-.1,2.4))-cam.location).to_track_quat('-Z','Y').to_euler()
S.render.resolution_x=1350;S.render.resolution_y=1350;S.render.film_transparent=True
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
S.render.filepath=str(root/'Pip-Head.png')
B.ops.render.render(write_still=True)

