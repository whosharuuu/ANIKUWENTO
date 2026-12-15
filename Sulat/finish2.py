import subprocess as sp,imageio_ffmpeg as ff,os
from pathlib import Path
f='../Ang Sulat ng Patay - Panaginip.mp4'
exe=ff.get_ffmpeg_exe()
sp.run([exe,'-v','error','-n','-i','picture-r2.mp4','-i','Panaginip-mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f],check=True)
p=sp.run([exe,'-hide_banner','-xerror','-i',f,'-af','volumedetect','-f','null','-'],stderr=sp.PIPE,check=True)
for row in p.stderr.decode(errors='ignore').splitlines():
 if any(x in row for x in ('Duration:','Stream #0:0','Stream #0:1','max_volume','mean_volume','frame= 2700')):print(row[:165])
print(os.stat(f).st_size)
assert b'moov' in open(f,'rb').read(80)
frames=[4,37,77,201,441,753,829,911,1055,1210,1280,1331,1346,1360,1399,1491,1525,1620,1666,1721,1782,1857,1935,2060,2240,2344,2458,2534,2545,2546,2547,2552,2564,2575,2645,2698]
sp.run([exe,'-loglevel','error','-y','-i',f,'-vf','select='+'+'.join('eq(n\\,%d)'%n for n in frames)+',scale=153:272,tile=6x6','-frames:v','1','qa2.jpg'],check=True)
