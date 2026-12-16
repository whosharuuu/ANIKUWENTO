import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anikuwento_assets import caption_filter

sys.path.insert(0,str(Path(__file__).resolve().parent))
from opening5 import *
exe=ff.get_ffmpeg_exe()
def run(*args):
 sp.run([exe,'-loglevel','error','-y',*args],check=True)
if 'assemble' not in sys.argv:
 pipe=sp.Popen([exe,'-v','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-r','30','-i','-','-vf',caption_filter('../Sulat.ass'),'-c:v','libx264','-crf','16','-preset','veryfast','-threads','6','-pix_fmt','yuv420p','opening.mp4'],stdin=sp.PIPE)
 for i in range(109):pipe.stdin.write(shot(i).tobytes())
 pipe.stdin.close();assert pipe.wait()==0
run('-ss','3.633334','-i','final.mp4','-map','0:v','-c:v','copy','tail.mp4')
Path('join5.txt').write_text("file 'opening.mp4'\nduration 3.633333\nfile 'tail.mp4'\n")
run('-f','concat','-safe','0','-i','join5.txt','-i','final.mp4','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart','v5.mp4')
print(ff.count_frames_and_secs('v5.mp4'))
run('-i','v5.mp4','-vf','select='+'+'.join('eq(n\\,%d)'%i for i in [0,22,39,55,69,80,94,107,108,109,110,111])+',scale=189:336,tile=6x2','-frames:v','1','-q:v','2','test5.jpg')
