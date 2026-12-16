from pathlib import Path
import subprocess as sp,imageio_ffmpeg as ff
from PIL import Image
F=ff.get_ffmpeg_exe()
base='../outputs/Nay-Pahinga-Muna-V3-Pepe'
out=base+'-Reels.mp4'
cues=[(0.94,2.15,'Pauwi na si Nico'),(2.15,3.92,'nang makita niya si Nanay.'),(4.19,5.77,'Pagod na pagod,'),(5.86,7.99,'pero may dala pang labahin.'),(8.18,9.84,'Tahimik siyang lumapit.'),(10.18,10.94,'“Nay,'),(10.94,11.94,'ako na po.'),(11.94,13.44,'Pahinga ka muna.”')]
def tm(t):
 t=round(t*1000)
 return f'00:00:{t//1000:02},{t%1000:03}'
Path(base+'.srt').write_text(''.join(f'{i+1}\n{tm(a)} --> {tm(b)}\n{s}\n\n' for i,(a,b,s) in enumerate(cues)),encoding='utf-8-sig')
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Main,Arial,73,&H00FFFFFF,&H00FFFFFF,&H001D1220,&H550D0819,-1,0,0,0,100,100,0,0,1,5,2,2,72,72,345,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
for a,b,s in cues:
 for w in ['nang makita','pero may dala','Tahimik siyang']:s=s.replace(w+' ',w+r'\N')
 ass+=f'Dialogue: 0,0:00:{a:05.2f},0:00:{b:05.2f},Main,,0,0,0,,' +s+'\n'
Path('nico.ass').write_text(ass,encoding='utf8')
sp.run([F,'-loglevel','error','-y','-i',base+'.mp4','-vf','ass=nico.ass','-c:v','libx264','-preset','veryfast','-crf','15','-c:a','copy','-movflags','+faststart',out],check=True)
sp.run([F,'-loglevel','error','-y','-xerror','-i',out,'-vf',r"select='eq(n,42)+eq(n,90)+eq(n,144)+eq(n,199)+eq(n,261)+eq(n,313)+eq(n,343)+eq(n,378)',scale=216:384,tile=4x2",'-frames:v','1','capcheck.jpg'],check=True)




