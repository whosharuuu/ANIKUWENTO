from pathlib import Path
src=Path('reels.py').read_text(encoding='utf-8-sig')
exec(src[:src.index('Path(base+')]+src[src.index('ass="""'):src.index('for a,b,s in cues:')])
out=base+'-Reels-Highlight.mp4'
marks=[[.97,1.41,1.55,1.72,2.18],[2.18,2.34,2.82,3,3.17,3.71],[4.25,4.73,4.91,5.48],[5.91,6.43,6.57,6.82,7.03,7.72],[8.25,8.72,8.96,9.48],[10.26,10.69],[11.01,11.29,11.41,11.71],[12.02,12.4,12.53,12.96]]
for i,((a,b,s),m) in enumerate(zip(cues,marks)):
 if i==0:b=2.18
 if i==1:a=2.18
 words=s.split();assert len(words)+1==len(m)
 for j,(lo,hi) in enumerate(zip([a]+m,m+[b])):
  if hi<=lo:continue
  line=''
  for k,w in enumerate(words):
   if k:line+=r'\N' if {1:2,3:3,4:2}.get(i)==k else ' '
   line+=(r'{\1c&H00E0FF&}'+w+r'{\1c&HFFFFFF&}') if k==j-1 else w
  ass+=f'Dialogue: 0,0:00:{lo:05.2f},0:00:{hi:05.2f},Main,,0,0,0,,'+line+'\n'
Path('active.ass').write_text(ass,encoding='utf8')
sp.run([F,'-loglevel','error','-y','-i',base+'.mp4','-vf','ass=active.ass','-c:v','libx264','-preset','veryfast','-crf','15','-c:a','copy','-movflags','+faststart',out],check=True)
sp.run([F,'-loglevel','error','-y','-xerror','-i',out,'-vf',r"select='eq(n,37)+eq(n,44)+eq(n,49)+eq(n,57)+eq(n,82)+eq(n,95)+eq(n,207)+eq(n,379)',crop=1080:250:0:1360,scale=420:98,tile=2x4",'-frames:v','1','wordcheck.jpg'],check=True)

