#!/usr/bin/env python3
"""Render actual 0.7 font features through Pillow/RAQM/FreeType."""
from pathlib import Path
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin, features

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'examples/smart-font/Akuru-Luma-07-Features.png'
NORMAL = ROOT / 'fonts/0.7/AkuruLuma07-Regular.ttf'
CAREFUL = ROOT / 'fonts/0.7/AkuruLuma07Careful-Regular.ttf'
INK = '#26342f'
MUTED = '#65716a'
TEAL = '#17616a'
PAPER = '#f5f0e4'

def main():
    assert features.check('raqm'), 'RAQM is required for real Thaana shaping'
    canvas = Image.new('RGB', (2400, 2280), PAPER)
    draw = ImageDraw.Draw(canvas)
    sans = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
    bold = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
    def label(x,y,text,size=30,color=MUTED,heavy=False):
        font=ImageFont.truetype(str(bold if heavy else sans),size)
        draw.text((x,y),text,font=font,fill=color)
    cache={}
    def thaana(x,y,text,size=150,flags=(),careful=False,direction='rtl'):
        key=(size,careful)
        if key not in cache:cache[key]=ImageFont.truetype(str(CAREFUL if careful else NORMAL),size)
        font=cache[key]
        settings=['kern','calt','mark','mkmk','-ss01','-ss02','-ss03','-ss04','-ss05','-tnum']+list(flags)
        draw.text((x,y),text,font=font,fill=INK,anchor='ra' if direction=='rtl' else 'la',
                  direction=direction,language='dv',features=settings,embedded_color=True)
    def card(x,y,w,h):
        draw.rounded_rectangle((x,y,x+w,y+h),radius=28,fill='#fffdf6',outline='#d7dbcf',width=2)
    label(105,80,'AKURU LUMA',42,TEAL,True)
    label(1965,87,'RESEARCH 0.700',25,TEAL,True)
    label(105,160,'Handwritten Thaana, with a little help.',58,INK,True)
    thaana(2260,245,'ދިވެހި އަކުރު',205)
    label(105,505,'The existing handwritten drawings. New, optional behaviour inside the font.',32)
    card(95,600,1085,665);card(1220,600,1085,665)
    card(95,1305,1085,715);card(1220,1305,1085,715)
    label(140,637,'01  CAREFUL FILI',29,TEAL,True)
    label(140,690,'Same input. Select the Careful font.',29)
    label(145,775,'AS TYPED',22,MUTED,True)
    thaana(1095,780,'ދިވެހ',160)
    label(145,1000,'CAREFUL DEFAULT',22,MUTED,True)
    thaana(1095,1000,'ދިވެހ',160,careful=True)
    label(140,1205,'A supported missing-fili suggestion; text is unchanged.',26)
    label(1265,637,'02  FILI FOCUS',29,TEAL,True)
    label(1265,690,'Colour the fili for reading practice.',29)
    label(1270,775,'NORMAL',22,MUTED,True)
    thaana(2220,780,'ދިވެހި އަކުރު',135)
    label(1270,1000,'FOCUS ON',22,MUTED,True)
    thaana(2220,1000,'ދިވެހި އަކުރު',135,flags=['ss05'])
    label(1265,1205,'All fili are coloured, including the ones you typed.',26)
    label(140,1342,'03  FILI WARNINGS',29,TEAL,True)
    label(140,1395,'Keep malformed marks visible.',29)
    label(145,1485,'WARNINGS OFF',22,MUTED,True)
    thaana(1095,1480,'ހިި ހިު ި',145)
    label(145,1710,'WARNINGS ON',22,MUTED,True)
    thaana(1095,1705,'ހިި ހިު ި',145,flags=['ss03'])
    label(140,1948,'Detached / consecutive fili; not a full spell checker.',26)
    label(1265,1342,'04  SHARED NUMBER WIDTHS',29,TEAL,True)
    label(1265,1395,'Align European and Arabic-Indic digits.',29)
    label(1270,1485,'NORMAL',22,MUTED,True)
    label(1825,1485,'TABULAR',22,MUTED,True)
    for index,text in enumerate(['1111','١١١١','8888','٨٨٨٨']):
        yy=1525+index*95
        thaana(1290,yy,text,75,direction='ltr')
        thaana(1845,yy,text,75,flags=['tnum'],direction='ltr')
    label(1265,1948,'European digits were already equal-width in 0.6.',26)
    label(105,2085,'Actual font rendering · Original characters preserved · Experimental build',30,TEAL,True)
    label(105,2140,'Optional joins remain the four earlier prototype pairs. Native app support is tested separately.',26)
    label(105,2185,'github.com/Sofwath/akuru-luma',29,INK)
    metadata=PngImagePlugin.PngInfo()
    metadata.add_text('Title','Akuru Luma 07 — Actual font feature specimen')
    metadata.add_text('Description',json.dumps({'renderer':'Pillow RAQM FreeType','font_version':'0.700',
        'regular_font':NORMAL.name,'regular_sha256':hashlib.sha256(NORMAL.read_bytes()).hexdigest(),
        'careful_font':CAREFUL.name,'careful_sha256':hashlib.sha256(CAREFUL.read_bytes()).hexdigest(),
        'notes':'Actual shaped font output. Careful panel receives the same incomplete input. Fili focus colours all fili.'}))
    OUT.parent.mkdir(parents=True,exist_ok=True)
    canvas.save(OUT,pnginfo=metadata,dpi=(220,220))
    print(json.dumps({'file':str(OUT.relative_to(ROOT)),'size':canvas.size,'bytes':OUT.stat().st_size}))

if __name__=='__main__':main()
