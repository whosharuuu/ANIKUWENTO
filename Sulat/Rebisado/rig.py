import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anikuwento_assets import font_path

from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
import numpy as np,math,random
from functools import lru_cache
O=Path('../outputs')
K='#21182c';H='#151223';C='#fff1d1';G='#285b57';Y='#f6bd5c';R='#b64d39';B='#293a51'
@lru_cache(None)
def font(n):return ImageFont.truetype(font_path('seguibl.ttf'),n)
from math import sin,cos,pi,sqrt
S=1.5
def pt(x,y):return(round(x*S),round(y*S))
def rect(x,y,w,h,c,o=None,r=0):d.rounded_rectangle((*pt(x,y),*pt(x+w,y+h)),round(r*S),c,o,7)
def el(x,y,a,b,c,o=None,w=6):d.ellipse((*pt(x-a,y-b),*pt(x+a,y+b)),c,o,round(w*S))
def ln(p,c=K,w=6):
 d.line([pt(*z) for z in p],c,round(w*S),joint='curve')
 for x,y in [p[0],p[-1]]:el(x,y,w/2,w/2,c)
def pg(p,c):d.polygon([pt(*z) for z in p],c)
def tx(x,y,s,n,c=C,w=0):d.text(pt(x,y),s,c,font(round(n*S)),anchor='mm',stroke_width=w,stroke_fill=K)
def start(a):
 global im,d
 im=a;d=ImageDraw.Draw(a)
def wash(x,y,r,color,power):
 yy,xx=np.mgrid[:128,:72];mask=np.clip(power*np.exp(-((xx*10-x)**2+(yy*10-y)**2)/r**2),0,255).astype('uint8')
 im.paste(color,(0,0,1080,1920),Image.fromarray(mask).resize(im.size))

