#!/usr/bin/env python3
"""Render actual HarfBuzz/FreeType body-size proofs, without redrawing text."""
from pathlib import Path
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin, features

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'fonts/0.7.1/proofs'
OLD=ROOT/'fonts/0.7/AkuruLuma07-Regular.ttf'
REGULAR=ROOT/'fonts/0.7.1/AkuruLuma071-Regular.ttf'
JOINED=ROOT/'fonts/0.7.1/AkuruLuma071Joined-Regular.ttf'
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
WORDS=[('Meemu–Noonu','މަންޒަރު'),('Meemu–Alifu','މިއަދު'),
       ('Meemu–Gaafu','މަގު'),('Meemu–Haa','މީހުން')]
STYLES=[('Separate forms',REGULAR,['-ss04']),
        ('Previous connections',OLD,['ss04']),
        ('Refined: default Joined',JOINED,['-ss04'])]


def metadata(description):
    info=PngImagePlugin.PngInfo()
    info.add_text('Description',json.dumps({'renderer':'Pillow RAQM / FreeType',
        'description':description,'fonts':{p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                                         for p in [OLD,REGULAR,JOINED]}},ensure_ascii=False))
    return info


def main():
    assert features.check('raqm')
    OUT.mkdir(parents=True,exist_ok=True)
    im=Image.new('RGB',(1200,1300),'#f6f2e8');d=ImageDraw.Draw(im)
    def label(x,y,text,size=17,bold=False):
        d.text((x,y),text,font=ImageFont.truetype(BOLD if bold else SANS,size),fill='#24342b')
    label(30,25,'Akuru Luma 0.710 — real body-size font output',28,True)
    label(30,70,'Actual pixel sizes shown below. Open at 100% to judge thin strokes.',17)
    label(30,97,'The Joined column uses the font defaults; no optional joining switch is enabled.',16)
    for i,(title,_,_) in enumerate(STYLES):
        label(35+395*i,145,title,20,True)
    y=190
    for size in [20,24,32,48]:
        row_h=4*(size+14)+44
        for col,(_,path,flags) in enumerate(STYLES):
            x=25+395*col
            d.rounded_rectangle((x,y,x+375,y+row_h-8),radius=10,fill='#fffdf8',outline='#d2cbbb')
            label(x+15,y+10,f'{size} px',16,True)
            face=ImageFont.truetype(str(path),size)
            for j,(name,word) in enumerate(WORDS):
                baseline=y+40+size+j*(size+14)
                label(x+14,baseline-size+4,name,12)
                d.text((x+350,baseline),word,font=face,fill='#151e19',anchor='rs',
                       direction='rtl',language='dv',features=flags)
        y+=row_h+12
    label(30,y+4,'Four designed pair ligatures. Fili remain attached to their own letter component.',15)
    label(30,y+29,'This is a Linux HarfBuzz/FreeType proof; native Pages behavior requires its own test.',15)
    im=im.crop((0,0,1200,min(1300,y+63)))
    im.save(OUT/'joining-text-sizes.png',pnginfo=metadata('Native 20, 24, 32 and 48 px samples; no text scaling.'))

    # A nearest-neighbour enlargement shows the actual grayscale pixels at
    # 24px, including faint connector pixels; no sharpening or smoothing.
    atlas=Image.new('RGB',(1200,1040),'#f6f2e8');a=ImageDraw.Draw(atlas)
    a.text((25,20),'24 px output — 6× pixel inspection',font=ImageFont.truetype(BOLD,27),fill='#24342b')
    a.text((25,62),'Left: previous connections. Right: refined default Joined.',font=ImageFont.truetype(SANS,17),fill='#24342b')
    for row,(name,word) in enumerate(WORDS):
        top=105+row*230
        a.text((25,top),name,font=ImageFont.truetype(BOLD,18),fill='#24342b')
        for col,(_,path,flags) in enumerate(STYLES[1:]):
            face=ImageFont.truetype(str(path),24)
            tile=Image.new('RGB',(92,32),'white');td=ImageDraw.Draw(tile)
            td.text((88,23),word,font=face,fill='black',anchor='rs',direction='rtl',language='dv',features=flags)
            atlas.paste(tile.resize((552,192),Image.Resampling.NEAREST),(25+595*col,top+29))
    atlas.save(OUT/'joining-24px-pixels.png',pnginfo=metadata('24px actual font output enlarged 6x with nearest-neighbour sampling.'))
    print(json.dumps({'body_proof':str((OUT/'joining-text-sizes.png').relative_to(ROOT)),
                      'pixel_proof':str((OUT/'joining-24px-pixels.png').relative_to(ROOT))},indent=2))


if __name__=='__main__':main()
