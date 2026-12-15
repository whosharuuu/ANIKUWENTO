import subprocess as sp,imageio_ffmpeg as ff
from pathlib import Path
import os, hashlib
os.chdir(Path(__file__).resolve().parent)
f='revised.mp4'
exe=ff.get_ffmpeg_exe()
def audio(fn):
 return hashlib.sha256(sp.check_output([exe,'-v','error','-i',fn,'-map','0:a','-c:a','copy','-f','adts','-'])).hexdigest()
p=sp.run([exe,'-hide_banner','-xerror','-i',f,'-af','volumedetect','-f','null','-'],stderr=sp.PIPE,check=True)
for row in p.stderr.decode(errors='ignore').splitlines():
 if any(x in row for x in ('Duration:','Stream #0:0','Stream #0:1','max_volume','mean_volume','frame= 2700')):print(row[:165])
assert b'moov' in open(f,'rb').read(80)
assert audio(f)==audio('../../Ang Sulat ng Patay - Panaginip V3.mp4')
print('Audio identical',os.stat(f).st_size)
frames=[1,20,52,95,126,222,335,412,525,650,824,907,1011,1138,1214,1280,1315,1336,1348,1354,1361,1380,1381,1382,1387,1390,1450,1502,1590,1621,1645,1680,1705,1743,1799,1857,1921,1924,1930,1954,1984,2110,2225,2312,2357,2372,2446,2532,2534,2535,2536,2540,2545,2550,2555,2561,2568,2600,2661,2690]
sp.run([exe,'-loglevel','error','-y','-i',f,'-vf','select='+'+'.join('eq(n\\,%d)'%n for n in frames)+',scale=144:256,tile=10x6','-frames:v','1','-q:v','2','reviewfinal.jpg'],check=True)
