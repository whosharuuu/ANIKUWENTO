import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anikuwento_assets import font_path

sys.path.insert(0,str(Path(__file__).resolve().parent))
from episode import *
labels=[
(.7,'00:00','Ang sobre','Angat mula sa kamay'),
(5.73,'00:04','Sa gate','Lapit sa bakuran'),
(16.87,'00:15','Si Bert','Mula pirma sa larawan'),
(27.4,'00:26','Ang paalala','Tingin muna sa tasa'),
(35.05,'00:34','Kalabog','Sa likod ni Lola'),
(39.9,'00:39','Pagsilip','Dahan-dahang lapit'),
(42.88,'00:42','Ang kamay','Kuha mula sa sahig'),
(46.31,'00:46','Si Ben!','Isang hakbang paatras'),
(56.25,'00:56','Ang kahon','Sundan ang pag-angat'),
(60.35,'01:00','Alaala','Mula sa dulo ng panulat'),
(64.18,'01:04','Huling sulat','Abot mula kay Ben'),
(78.64,'01:18','Ang bilin','Lapit sa luha ni Lola'),
(84.77,'01:24','Pandesal','Sabay sa mga hakbang'),
(86.8,'01:26','Paglingon','Sumunod sa tingin'),
(89.5,'01:29','Ang pirma','Huminto sa pangalan')]
board=Image.new('RGB',(1500,2070),'#FBF0DC');dr=ImageDraw.Draw(board)
def write(x,y,text,n,c):dr.text((x,y),text,fill=c,font=ImageFont.truetype(font_path('segoeuib.ttf'),n),anchor='lt')
dr.rectangle((0,0,1500,134),fill=ink);write(39,34,'Ang Sulat ng Patay',57,cream);write(960,56,'ANIKUWENTO    /    90 SEGUNDO',29,gold)
for i,(t,ts,title,desc) in enumerate(labels):
 x=35+288*(i%5);y=167+631*(i//5);frame=shot(round(t*30))
 board.paste(frame.resize((270,480),Image.Resampling.LANCZOS),(x,y))
 write(x,y+495,ts,22,'#99503E');write(x,y+529,title,28,teal);write(x,y+575,desc,20,ink)
board.save('../../Sulat-Timeline-V4.jpg',quality=95)
board.resize((750,1035)).save('small.jpg',quality=94)
