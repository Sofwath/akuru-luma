from draftcheck import *
from PIL import Image,ImageDraw,ImageFont
from io import BytesIO
import numpy as np
f=TTFont(files[1]); gly=f['glyf']
for tag in ['GSUB','GPOS','GDEF']:del f[tag]
for t in f['cmap'].tables:
 if t.isUnicode():t.cmap.update({0xe000+i:n for i,n in enumerate(names)})
b=BytesIO();f.save(b);b.seek(0);ft=ImageFont.truetype(b,1000,layout_engine=ImageFont.Layout.BASIC)
def mask(n,x=0,y=0):
 im=Image.new('L',(1200,1200));ImageDraw.Draw(im).text((200+x,900-y),chr(0xe000+names.index(n)),font=ft,fill=255,anchor='ls');return np.array(im)>127
mins=[]
for n in names:
 if n.startswith('conn.lig.') and not n.endswith('f'):
  a,b,c=[mask(t.glyphName,t.x,t.y) for t in gly[n].components]
  mins.append(min((a&c).sum(),(b&c).sum()))
print(len(mins),'contact shapes, minimum overlap',min(mins),'pixels at 1000 ppem');assert min(mins)>0
