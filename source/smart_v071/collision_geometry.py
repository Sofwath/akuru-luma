"""Shared exact-outline raster geometry for fili collision regression checks."""
from pathlib import Path
from io import BytesIO
from collections import Counter, defaultdict
from itertools import product
from functools import lru_cache
import json, math, hashlib, time
import numpy as np
from PIL import Image
import cairosvg
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT=Path(__file__).resolve().parents[2]
class Face:
 def __init__(self,path):
  data=path.read_bytes();self.hash=hashlib.sha256(data).hexdigest();self.tt=TTFont(BytesIO(data));self.names=self.tt.getGlyphOrder();self.hb=hb.Font(hb.Face(data));self.hb.scale=(1000,1000);self.gs=self.tt.getGlyphSet();self.bounds={};self.masks={};self.cmap=self.tt.getBestCmap();self.marks={self.cmap[c] for c in range(0x7a6,0x7b1)};self.geom_cache={}
  for n in self.names:
   g=self.tt['glyf'][n]
   if not hasattr(g,'xMin'):g.recalcBounds(self.tt['glyf'])
   self.bounds[n]=(g.xMin,g.yMin,g.xMax,g.yMax) if hasattr(g,'xMin') else (0,0,0,0)
 def shape(self,text,calt):
  b=hb.Buffer();b.add_str(text);b.script='Thaa';b.language='dv';b.direction='rtl';hb.shape(self.hb,b,{'ss04':1,'calt':calt})
  pen=0;result=[]
  for i,p in zip(b.glyph_infos,b.glyph_positions):
   n=self.names[i.codepoint];result.append((n,pen+p.x_offset,p.y_offset,i.cluster));pen+=p.x_advance
  return result
 def mask(self,n):
  if n in self.masks:return self.masks[n]
  x0,y0,x1,y1=self.bounds[n];width=x1-x0+4;height=y1-y0+4
  pen=SVGPathPen(self.gs);self.gs[n].draw(pen)
  svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="{x0-2} {-y1-2} {width} {height}"><path d="{pen.getCommands()}" transform="scale(1,-1)" fill="black"/></svg>'
  data=cairosvg.svg2png(bytestring=svg.encode());a=np.asarray(Image.open(BytesIO(data)).convert('RGBA'))[:,:,3]>=128
  # Rows are increasing font y after flip.
  result=(a[::-1],x0-2,y0-2);self.masks[n]=result;return result
 def geometry(self,a,b):
  na,ax,ay,*_=a;nb,bx,by,*_=b;dx=bx-ax;dy=by-ay
  key=(na,nb,dx,dy)
  if key in self.geom_cache:return self.geom_cache[key]
  A=self.bounds[na];B=self.bounds[nb];B=(B[0]+dx,B[1]+dy,B[2]+dx,B[3]+dy)
  gx=max(A[0]-B[2],B[0]-A[2],0);gy=max(A[1]-B[3],B[1]-A[3],0);gap=math.hypot(gx,gy)
  area=0
  if gap==0:
   ma,xa,ya=self.mask(na);mb,xb,yb=self.mask(nb);xb+=dx;yb+=dy
   x0=max(xa,xb);x1=min(xa+ma.shape[1],xb+mb.shape[1]);y0=max(ya,yb);y1=min(ya+ma.shape[0],yb+mb.shape[0])
   if x1>x0 and y1>y0:area=int(np.count_nonzero(ma[y0-ya:y1-ya,x0-xa:x1-xa] & mb[y0-yb:y1-yb,x0-xb:x1-xb]))
  result=(gap,area,key);self.geom_cache[key]=result;return result
