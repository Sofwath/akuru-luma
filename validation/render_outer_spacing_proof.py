#!/usr/bin/env python3
"""Same-font reading proof of default style and optional outer spacing."""
from pathlib import Path
import hashlib,json
from PIL import Image,ImageDraw,ImageFont,features
ROOT=Path(__file__).resolve().parent.parent
FONT=ROOT/'FiliManuscript-Regular.ttf'
assert features.check('raqm')
samples=[('Right edge: Noonu / Meemu–Gaafu','ނަމަގު'),
         ('Left edge: Meemu–Gaafu / Thaa','މަގަތަ'),
         ('Right edge: Noonu / Meemu–Alifu','ނަމާއި'),
         ('Right edge: Noonu / Meemu–Haa','ނަމަހު')]
styles=[('Reference setting',['calt','kern','-ss04']),('Connected · spacing off',['calt','-kern','ss04']),('Connected · spacing on',['calt','kern','ss04'])]
paper,ink,muted='#f7f3eb','#2f281f','#827665'
im=Image.new('RGB',(1800,1400),paper);d=ImageDraw.Draw(im)
ui='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def label(x,y,text,size,color=muted):d.text((x,y),text,font=ImageFont.truetype(ui,size),fill=color)
label(70,46,'FILI MANUSCRIPT 0.5',40,ink)
label(70,108,'Same font and Unicode; only font settings change.',28)
for col,(name,opts) in enumerate(styles):label(70+col*580,178,name,26)
face=ImageFont.truetype(str(FONT),200)
measurements=[]
for row,(name,text) in enumerate(samples):
 top=250+row*250;label(70,top,name,22)
 record={'label':name,'text':text,'settings':[]}
 for col,(title,opts) in enumerate(styles):
  opts=opts+['-ss01','-ss02','-ss03']
  kw={'font':face,'direction':'rtl','language':'dv','features':opts}
  box=d.textbbox((0,0),text,**kw);x=330+580*col-(box[0]+box[2])/2;y=top+125-(box[1]+box[3])/2
  actual=d.textbbox((x,y),text,**kw);assert actual[0]>=50+580*col and actual[2]<=600+580*col
  d.text((x,y),text,fill=ink,**kw)
  record['settings'].append({'name':title,'features':opts,'advance_px':d.textlength(text,**kw),'bounds':actual})
 measurements.append(record)
 d.line((70,top+220,1730,top+220),fill='#d5cab9',width=2)
label(70,1280,'Shaping specimens, not a spelling exercise. Reference setting keeps experimental joins off.',23)
label(70,1325,'Only fully marked ordinary-base / ligature edges receive the new spacing.',23)
out=ROOT/'validation/outer-spacing-proof.png';im.save(out,optimize=True)
out.with_suffix('.json').write_text(json.dumps({'font_sha256':hashlib.sha256(FONT.read_bytes()).hexdigest(),'samples':measurements},ensure_ascii=False,indent=2))
print(out)
