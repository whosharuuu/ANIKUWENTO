import subprocess as sp,imageio_ffmpeg as ff
from PIL import Image
f='../Ang Sulat ng Patay.mp4'
a=sp.run([ff.get_ffmpeg_exe(),'-hide_banner','-i',f,'-af','volumedetect','-vf','scale=180:320,select='+ '+'.join('eq(n\\,%d)'%n for n in [5,47,81,319,901,912,1349,1364,1389,1479,1620,1716,1795,2338,2547,2548,2550,2555,2669,2699])+',tile=5x4','-y','qa.jpg','-map','0:v','-map','0:a','-f','null','-'],stderr=sp.PIPE)
print(a.returncode)
for l in a.stderr.decode(errors='replace').splitlines():
 if any(x in l for x in ['Duration','Stream #0','max_volume','mean_volume','frame= 2700','Error']):print(l[:190])
print(open(f,'rb').read(70))
