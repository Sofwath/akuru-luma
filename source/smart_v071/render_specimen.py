#!/usr/bin/env python3
"""Render actual old/new font output and create an editable Pages test document."""
from pathlib import Path
import hashlib, json
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin, features
from fontTools.ttLib import TTFont

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'examples/smart-font'
REGULAR=ROOT/'fonts/0.7.1/AkuruLuma071-Regular.ttf'
JOINED=ROOT/'fonts/0.7.1/AkuruLuma071Joined-Regular.ttf'
OLD=ROOT/'fonts/0.7/AkuruLuma07-Regular.ttf'
SAMPLES=[('Meemu + Noonu','މަންޒަރު'),('Meemu + Alifu','މިއަދު'),('Meemu + Gaafu','މަގު'),('Meemu + Haa','މީހުން')]
PAPER='#f5f0e4';INK='#26372e';MUTED='#667367';TEAL='#17616a'

def family(path):
    f=TTFont(path)
    names=[n.toUnicode() for n in f['name'].names if n.nameID==1]
    return names[0]

def rtf_text(text):
    output=[]
    for ch in text:
        cp=ord(ch)
        if ch in '\\{}': output.append('\\'+ch)
        elif cp<128: output.append(ch)
        else: output.append('\\u'+str(cp if cp<32768 else cp-65536)+'?')
    return ''.join(output)

def write_rtf():
    normal_family=family(REGULAR);joined_family=family(JOINED)
    head=r'{\rtf1\ansi\ansicpg1252\deff0\uc1{\fonttbl{\f0\fswiss Helvetica;}{\f1 '+normal_family+r';}{\f2 '+joined_family+r';}}\paperw11907\paperh16840\margl1100\margr1100\margt900\margb900'
    body=[r'\pard\ltrpar\f0\fs38\b Akuru Luma - joining test\b0\par',
          r'\pard\ltrpar\f0\fs22 Install both supplied TTF fonts first, then open this document in Pages. The same words appear in both sections. No stylistic-set switch is needed.\par\par']
    for label,fontnum in [('Separate forms - '+normal_family,1),('Joined forms - '+joined_family,2)]:
        body.append(r'\pard\ltrpar\f0\fs24\b '+rtf_text(label)+r'\b0\par')
        for _,word in SAMPLES:
            body.append(r'\pard\rtlpar\qr\f'+str(fontnum)+r'\fs80 '+rtf_text(word)+r'\par')
        body.append(r'\pard\ltrpar\f0\fs12\par')
    body.append(r'\pard\ltrpar\f0\fs21 Four experimental Meemu-led pair designs. The Joined family requests its connections by default. This document is a test fixture, not evidence that Pages has passed. If the rows look identical, check the selected font family and share a screenshot.\par')
    path=OUT/'Akuru-Luma-071-Pages-Test.rtf'
    path.write_text(head+'\n'+'\n'.join(body)+'\n}',encoding='ascii')
    return path

def main():
    assert features.check('raqm'),'Real RTL font shaping requires RAQM'
    OUT.mkdir(parents=True,exist_ok=True)
    im=Image.new('RGB',(2400,2040),PAPER);d=ImageDraw.Draw(im)
    sans='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    def text(x,y,s,size=28,color=MUTED,heavy=False):
        d.text((x,y),s,font=ImageFont.truetype(bold if heavy else sans,size),fill=color)
    text(100,75,'AKURU LUMA',36,TEAL,True);text(1970,83,'JOINING 0.710',25,TEAL,True)
    text(100,145,'Akuru, joined.',68,INK,True)
    text(100,245,'The same words. The actual fonts. A closer look at four selected connections.',29)
    columns=[(100,REGULAR,False,'SEPARATE FORMS'),(855,OLD,True,'PREVIOUS JOINS'),(1610,JOINED,False,'REFINED JOINS')]
    for x,_,_,label in columns:
        text(x+22,335,label,27,TEAL,True)
    for row,(label,word) in enumerate(SAMPLES):
        y=385+row*345
        for col,(x,path,old_joins,_) in enumerate(columns):
            d.rounded_rectangle((x,y,x+690,y+315),radius=22,fill='#fffdf7',outline='#d6dbce',width=2)
            text(x+24,y+22,label,24)
            face=ImageFont.truetype(str(path),275)
            flags=['kern','mark','mkmk','-ss01','-ss02','-ss03','-ss04','-ss05','-tnum']
            if old_joins:flags.append('ss04')
            bbox=d.textbbox((0,0),word,font=face,direction='rtl',language='dv',features=flags)
            assert bbox[2]-bbox[0]<630 and bbox[3]-bbox[1]<240
            position=(x+345-(bbox[0]+bbox[2])/2,y+190-(bbox[1]+bbox[3])/2)
            d.text(position,word,font=face,fill=INK,direction='rtl',language='dv',features=flags)
    text(100,1810,'Select the Joined font. Type normally.',37,TEAL,True)
    text(100,1870,'Connections are built into the TTF and requested by default. No helper app.',29,INK)
    text(100,1920,'Four experimental pair designs; other pairs keep their separate forms. Pages needs an app test.',25)
    text(100,1970,'github.com/Sofwath/akuru-luma',26,INK)
    info=PngImagePlugin.PngInfo()
    info.add_text('Title','Akuru Luma 0.710 - separate, previous and refined joining')
    info.add_text('Description',json.dumps({'renderer':'Pillow RAQM FreeType','text_unchanged':True,
      'fonts':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [REGULAR,OLD,JOINED]},
      'scope':'Four experimental Meemu-led ligatures. Actual font output. Not a universal joining table or a Pages verification.'}))
    path=OUT/'Akuru-Luma-071-Joining.png';im.save(path,pnginfo=info,dpi=(240,240))
    rtf=write_rtf()
    print(json.dumps({'image':str(path.relative_to(ROOT)),'pages_test':str(rtf.relative_to(ROOT)),
      'regular_family':family(REGULAR),'joined_family':family(JOINED)},indent=2))

if __name__=='__main__':main()
