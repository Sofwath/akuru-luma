#!/usr/bin/env python3
"""An exact, attributed handwriting comparison. No generative redraw."""
from pathlib import Path
import hashlib,json
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'work/research_v06/history/hh_handwriting.jpg'
OUT=ROOT/'output/akuru-luma-v06'
OUT.mkdir(parents=True,exist_ok=True)
PAPER='#f7f3eb'; INK='#292720'; MUTED='#6e695f'; BLUE='#196d86'; GOLD='#aa572c'; LINE='#d7cfc1'
def font(n,bold=False):
    return ImageFont.truetype('/usr/share/fonts/truetype/open-sans/OpenSans-'+('Semibold' if bold else 'Regular')+'.ttf',n)
im=Image.new('RGB',(1500,1210),PAPER); d=ImageDraw.Draw(im)
d.text((75,48),'AKURU LUMA  /  HANDWRITING RESEARCH',font=font(23,True),fill=MUTED)
d.text((75,104),'A real contact between letter bodies',font=font(46,True),fill=INK)
d.text((75,175),'Same writer. Same line. Enlarged original pixels.',font=font(28),fill=MUTED)
d.line((75,233,1425,233),fill=LINE,width=2)
src=Image.open(SOURCE).convert('RGB')
panels=[{'box':(664,613,701,662),'x':138,'y':345,'scale':9,'title':'1  Separate form'},
        {'box':(734,613,812,662),'x':650,'y':345,'scale':9,'title':'2  Contact with a neighbor'}]
for i,p in enumerate(panels):
    tx=75 if i==0 else 650
    d.text((tx,275),p['title'],font=font(31,True),fill=INK)
    crop=src.crop(p['box']); crop=crop.resize((crop.width*p['scale'],crop.height*p['scale']),Image.Resampling.NEAREST)
    im.paste(crop,(p['x'],p['y']))
    p['output_box']=[p['x'],p['y'],p['x']+crop.width,p['y']+crop.height]
p=panels[1]; point=(766,652)
cx=p['x']+(point[0]-p['box'][0])*p['scale']; cy=p['y']+(point[1]-p['box'][1])*p['scale']
d.ellipse((cx-49,cy-37,cx+49,cy+37),outline=GOLD,width=4)
d.line((cx+31,cy+29,cx+122,835),fill=GOLD,width=3)
d.text((cx+128,815),'Contact',font=font(25,True),fill=GOLD)
d.text((75,822),'A single base body',font=font(28,True),fill=BLUE)
d.text((75,864),'can have this bowl shape.',font=font(25),fill=MUTED)
d.text((650,864),'Two separate fili remain above the bodies.',font=font(25),fill=MUTED)
d.line((75,930,1425,930),fill=LINE,width=2)
d.text((75,970),'What this establishes',font=font(28,True),fill=INK)
d.text((75,1019),'Strong evidence of two bodies touching in this specimen.',font=font(26),fill=INK)
d.text((75,1061),'The exact letter pair and the writer\'s pen movement are still unverified.',font=font(25),fill=MUTED)
d.text((75,1132),'Source: Hassan Hameed, school handwriting page / hassanhameed.com/thaana-fonts/',font=font(20),fill=MUTED)
path=OUT/'Akuru-Luma-Handwriting-Evidence.png'; im.save(path,dpi=(180,180))
data={'image':path.name,'source_url':'https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg',
      'attribution_url':'https://hassanhameed.com/thaana-fonts/','source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
      'source_dimensions':list(src.size),'panels':panels,'marked_point_original_xy':point,
      'annotation':'Hollow ring around observed contact; no source ink redrawn.','exact_pair':None,'pen_order_confirmed':False}
(OUT/'handwriting-evidence.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(path)
