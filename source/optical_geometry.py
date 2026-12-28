from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from PIL import Image, ImageDraw
import numpy as np, math, json

F=TTFont(Path(__file__).resolve().parent/'FiliManuscript-OutlineBase.ttf')
GS=F.getGlyphSet()
SCALE=4; XMIN=-900; YMIN=-600; W=625; H=525

class FlattenPen(BasePen):
 def __init__(self,glyphSet):super().__init__(glyphSet);self.contours=[];self.current=[]
 def _moveTo(self,p):self.current=[p]
 def _lineTo(self,p):self.current.append(p)
 def _qCurveToOne(self,p1,p2):
  p0=self._getCurrentPoint();n=max(3,math.ceil((math.dist(p0,p1)+math.dist(p1,p2))/3))
  for j in range(1,n+1):
   t=j/n;u=1-t;self.current.append((u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0],u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]))
 def _curveToOne(self,p1,p2,p3):
  p0=self._getCurrentPoint();n=max(4,math.ceil((math.dist(p0,p1)+math.dist(p1,p2)+math.dist(p2,p3))/3))
  for j in range(1,n+1):
   t=j/n;u=1-t;self.current.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
 def _closePath(self):self.contours.append(self.current);self.current=[]
 def _endPath(self):self._closePath()

def area(c):return sum(c[i][0]*c[(i+1)%len(c)][1]-c[(i+1)%len(c)][0]*c[i][1] for i in range(len(c)))

def raster(name,offset=(0,0)):
 p=FlattenPen(GS);GS[name].draw(p);contours=sorted(p.contours,key=lambda c:abs(area(c)),reverse=True)
 im=Image.new('1',(W,H));d=ImageDraw.Draw(im)
 if contours:
  outer=1 if area(contours[0])>0 else -1
  for c in contours:
   pts=[((x+offset[0]-XMIN)/SCALE,(y+offset[1]-YMIN)/SCALE) for x,y in c]
   d.polygon(pts,fill=int(area(c)*outer>0))
 arr=np.array(im,dtype=np.uint8);rows={}
 for y in range(H):
  v=int.from_bytes(np.packbits(arr[y],bitorder='little').tobytes(),'little')
  if v:rows[y]=v
 return rows

def union(a,b):
 d=a.copy()
 for y,bits in b.items():d[y]=d.get(y,0)|bits
 return d
def dilate(a,r=5):
 d={}
 for y,v in a.items():
  wide=v
  for x in range(1,r+1):wide|=(v<<x)|(v>>x)
  for yy in range(y-r,y+r+1):d[yy]=d.get(yy,0)|wide
 return d
def collision(a,b,shift):
 if shift>=0:return any((v<<shift)&b.get(y,0) for y,v in a.items())
 return any((v>>-shift)&b.get(y,0) for y,v in a.items())

