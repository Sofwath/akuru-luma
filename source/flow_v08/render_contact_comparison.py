#!/usr/bin/env python3
"""A precise research figure: native handwriting pixels and existing font ink.

This compares different hands and unidentified versus known letter groups.
It is not a before/after reconstruction and assigns no joining permission.
"""
from pathlib import Path
import hashlib, json
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin, features

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'research/0.8/work/hh_handwriting.jpg'
FONT=ROOT/'fonts/0.7.1/AkuruLuma071Joined-Regular.ttf'
OUT=ROOT/'research/0.8/figures'
CONTEXT=(600,600,930,675)
DETAIL=(734,613,812,662)
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
INK='#26372e';MUTED='#626c65';ORANGE='#ad4b25';BLUE='#17616a';PAPER='#f6f2e9'

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    assert features.check('raqm')
    assert sha(SOURCE)=='4d33e0b2b1cace4b4a87117c7c70618c1359f82afd05e6b763824d5e17d093a5'
    assert sha(FONT)=='adb5c3a3e4306fc7aea1bbd23be2255bc15275b12c6276f418376a75631c6229'
    original=Image.open(SOURCE).convert('RGB');assert original.size==(1304,1600)
    OUT.mkdir(parents=True,exist_ok=True)
    im=Image.new('RGB',(2400,1590),PAPER);d=ImageDraw.Draw(im)
    def text(x,y,s,size=30,color=INK,bold=False):
        d.text((x,y),s,font=ImageFont.truetype(BOLD if bold else SANS,size),fill=color)
    text(70,45,'Observed contact and current font construction',53,bold=True)
    text(70,123,'A study of contact location. Different hands; no exact letter-pair correspondence.',30,MUTED)
    for x in [60,1220]:
        d.rounded_rectangle((x,205,x+1120,1250),radius=20,fill='#fffdf8',outline='#d7d8d0',width=2)

    text(95,238,'A  Handwriting on paper',40,ORANGE,True)
    text(95,294,'Hassan Hameed · school-time sample; year unconfirmed',26,MUTED)
    context=original.crop(CONTEXT).resize((990,225),Image.Resampling.NEAREST)
    im.paste(context,(125,350))
    # Rectangle belongs to the figure annotation layer; the source crop itself
    # is unchanged and enlarged by an exact integer nearest-neighbor scale.
    mark=(125+(DETAIL[0]-CONTEXT[0])*3,350+(DETAIL[1]-CONTEXT[1])*3,
          125+(DETAIL[2]-CONTEXT[0])*3,350+(DETAIL[3]-CONTEXT[1])*3)
    d.rectangle(mark,outline=ORANGE,width=4)
    text(125,590,'Word context · 3× native pixels',25,MUTED)
    detail=original.crop(DETAIL).resize((624,392),Image.Resampling.NEAREST)
    im.paste(detail,(305,660))
    # Enclose the low contact region without painting over its ink.
    point=(305+(770-DETAIL[0])*8,660+(653-DETAIL[1])*8)
    d.ellipse((point[0]-93,point[1]-50,point[0]+93,point[1]+50),outline=ORANGE,width=4)
    text(95,1092,'Low contact beneath two separately marked heads.',29,ORANGE,True)
    text(95,1140,'Detail · 8× native pixels; no smoothing or redrawing.',27,MUTED)
    text(95,1183,'Exact letter pair and pen movement remain unconfirmed.',27,MUTED)

    text(1255,238,'B  Existing font geometry',40,BLUE,True)
    text(1255,294,'Akuru Luma 0.710 Joined · Meemu–Gaafu example',28,MUTED)
    word='މަގު';size=900;face=ImageFont.truetype(str(FONT),size)
    mask=Image.new('L',(1600,1400),0);md=ImageDraw.Draw(mask)
    md.text((160,1000),word,font=face,fill=255,anchor='ls',direction='rtl',language='dv')
    bbox=mask.getbbox();assert bbox
    crop=mask.crop(bbox)
    x=1410;y=415
    im.paste(INK,(x,y,x+crop.width,y+crop.height),crop)
    junction=(x+160+334*.9-bbox[0],y+1000-365*.9-bbox[1])
    d.ellipse((junction[0]-78,junction[1]-60,junction[0]+78,junction[1]+60),outline=BLUE,width=4)
    text(1255,1092,'Designed bridge in the upper part of the letter bodies.',29,BLUE,True)
    text(1255,1140,'Actual font rendering, with its normal default features.',27,MUTED)
    text(1255,1183,'This shape was not traced from the contact at left.',27,MUTED)

    text(70,1296,'The observations do not establish a modern letter-pair joining rule.',35,bold=True)
    text(70,1360,'Pixel topology: connection appears at threshold 104 with 8-neighbour links; 117 with 4-neighbour links.',28,MUTED)
    text(70,1408,'Those thresholds describe image sensitivity — not certainty, pen pressure or stroke order.',28,MUTED)
    text(70,1480,'Handwriting source: hassanhameed.com/thaana-fonts/ · Original source pixels retained in both crops.',25,MUTED)
    text(70,1520,'Research comparison · 29 December 2026 · Full crop coordinates and file hashes accompany this figure.',25,MUTED)

    record={'title':'Observed contact and current font construction','date':'2026-12-29',
      'purpose':'Compare observed lower contact geometry with an existing designed upper bridge; different hands and no exact letter-pair correspondence.',
      'handwriting':{'source_page':'https://hassanhameed.com/thaana-fonts/','source_url':'https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg',
        'source_file':str(SOURCE.relative_to(ROOT)),'sha256':sha(SOURCE),'dimensions':[1304,1600],
        'context_crop_ltrb':CONTEXT,'context_scale':3,'detail_crop_ltrb':DETAIL,'detail_scale':8,
        'resampling':'nearest-neighbor, exact integer enlargement','transcription':None,'writing_date':'school years according to creator; exact year unconfirmed'},
      'font':{'file':str(FONT.relative_to(ROOT)),'sha256':sha(FONT),'text':word,'font_size_px':size,
        'renderer':'Pillow RAQM FreeType','features':'untouched defaults','rendered_ink_bbox':bbox},
      'annotations':'Outline rectangle/circles are annotation overlays; no ink is added, traced or removed.',
      'topology_result':'research/0.8/engineering/hameed-contact-native-analysis.json',
      'thresholds':{'eight_connected_first':104,'four_connected_first':117,'meaning':'image topology sensitivity only; not certainty, ink pressure or pen order'},
      'limits':['Different handwriting and different letter groups: not a before/after reconstruction.',
                'No Unicode pair is assigned to the handwritten contact.',
                'A static contact does not establish pen movement or a general joining rule.']}
    info=PngImagePlugin.PngInfo();info.add_text('Title',record['title']);info.add_text('Description',json.dumps(record,ensure_ascii=False))
    path=OUT/'Observed-Contact-and-Font-Geometry.png';im.save(path,pnginfo=info,dpi=(300,300))
    record['output']={'file':str(path.relative_to(ROOT)),'dimensions':[2400,1590],'sha256':sha(path),'bytes':path.stat().st_size}
    meta=OUT/'Observed-Contact-and-Font-Geometry.json';meta.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(record['output']))

if __name__=='__main__':main()
