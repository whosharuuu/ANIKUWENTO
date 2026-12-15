import imageio_ffmpeg as ff,subprocess as sp
exe=ff.get_ffmpeg_exe()
f='../Ang Sulat ng Patay - Panaginip V3.mp4'
sp.run([exe,'-v','error','-n','-i','picture-r2.mp4','-i','Panaginip-V3.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',f],check=True)
p=sp.run([exe,'-hide_banner','-xerror','-i',f,'-af','volumedetect','-f','null','-'],stderr=sp.PIPE,check=True)
for row in p.stderr.decode(errors='ignore').splitlines():
 if any(x in row for x in ('Duration:','Stream #0:0','Stream #0:1','max_volume','mean_volume','frame= 2700')):print(row[:165])
