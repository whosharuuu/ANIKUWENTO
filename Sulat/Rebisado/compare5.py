import subprocess as sp,imageio_ffmpeg as ff,os,hashlib,shutil
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def check(f):
 def get(*args):
  return sp.check_output([ff.get_ffmpeg_exe(),'-loglevel','error','-xerror','-i',f,*args,'-'])
 audio=hashlib.sha256(get('-map','0:a','-c:a','copy','-f','adts')).hexdigest()
 video=[v for v in get('-map','0:v','-fps_mode','passthrough','-f','framemd5').splitlines() if not v.startswith(b'#')]
 return audio,video
a,v=check('final.mp4')
b,w=check('v5.mp4')
print(len(v),len(w),a==b,v[109:]==w[109:],len([i for i in range(109) if v[i]!=w[i]]))
assert a==b and v[109:]==w[109:] and len(w)==2700
dest=Path('../../Ang Sulat ng Patay - V5.mp4')
assert not dest.exists()
shutil.copyfile('v5.mp4',dest)
print(dest.stat().st_size)
