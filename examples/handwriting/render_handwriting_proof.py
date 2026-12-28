#!/usr/bin/env python3
"""Precise, actual-font specimens for the Akuru Luma handwriting study."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin, features
from fontTools.ttLib import TTFont
import uharfbuzz as hb

PAPER='#f8f4ec'; INK='#30271e'; MUTED='#827461'; RULE='#d9cdbb'; ACCENT='#736647'
NORMAL=['kern','calt','-ss01','-ss02','-ss03','-ss04']
PHRASE='ދިވެހިރާއްޖެގެ އެންމެ'
UI='/usr/share/fonts/truetype/open-sans/OpenSans-Regular.ttf'
UIB='/usr/share/fonts/truetype/open-sans/OpenSans-Semibold.ttf'

def uf(n,bold=False): return ImageFont.truetype(UIB if bold else UI,n)

def run_image(font, text, size, connected=False):
    f=ImageFont.truetype(str(font),size)
    flags=NORMAL[:-1]+(['ss04'] if connected else ['-ss04'])
    kw=dict(font=f,direction='rtl',language='dv',features=flags)
    b=f.getbbox(text,direction='rtl',language='dv',features=flags)
    im=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8))
    ImageDraw.Draw(im).text((4-b[0],4-b[1]),text,fill=INK,**kw)
    return im

def shape(font_path,text,kern=True):
    data=Path(font_path).read_bytes(); face=hb.Face(data); f=hb.Font(face); f.scale=(face.upem,face.upem)
    b=hb.Buffer(); b.add_str(text); b.direction='rtl'; b.script='thaa'; b.language='dv'
    hb.shape(f,b,{'kern':kern,'calt':True,'ss04':True,'ss01':False,'ss02':False,'ss03':False})
    return sum(p.x_advance for p in b.glyph_positions)

def wrap(font,text,size,width):
    f=ImageFont.truetype(str(font),size); result=[]; line=''
    for word in text.split():
        trial=(line+' '+word).strip()
        if line and f.getlength(trial,direction='rtl',language='dv',features=NORMAL)>width:
            result.append(line); line=word
        else: line=trial
    if line: result.append(line)
    assert ' '.join(result)==' '.join(text.split())
    return result

def save(im,path,title,meta):
    png=PngImagePlugin.PngInfo(); png.add_text('Title',title); png.add_text('Description',json.dumps(meta,ensure_ascii=False))
    im.save(path,optimize=True,dpi=(200,200),pnginfo=png)
    im2=im.copy(); im2.thumbnail((1100,1500)); im2.save(path.with_name(path.stem+'-preview.png'),optimize=True)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--font',type=Path,required=True); ap.add_argument('--previous',type=Path,required=True)
    ap.add_argument('--reference',type=Path,required=True); ap.add_argument('--news',type=Path,required=True); ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args(); a.out.mkdir(parents=True,exist_ok=True)
    assert features.check('raqm')
    ft=TTFont(a.font); version=ft['name'].getDebugName(5); assert '0.500' in version,version
    metadata={'font':str(a.font.resolve()),'font_sha256':hashlib.sha256(a.font.read_bytes()).hexdigest(),'version':version,
              'reference_passage':PHRASE,'source_crop':[890,42,1093,89],'source_dimensions':[1254,1254],
              'rendering':'Pillow Raqm; actual Unicode font; no synthetic image generation','features':NORMAL}
    canvas=Image.new('RGB',(1680,1880),PAPER); d=ImageDraw.Draw(canvas)
    d.text((100,64),'AKURU LUMA  /  HANDWRITING STUDY 0.5',font=uf(25),fill=MUTED)
    d.text((100,125),'Your handwriting is the reference',font=uf(51,True),fill=INK)
    d.text((100,205),'Original photograph, followed by the same passage typed with the font.',font=uf(28),fill=MUTED)
    d.line((100,265,1580,265),fill=RULE,width=2)
    d.text((100,293),'FROM YOUR PHOTOGRAPH',font=uf(25),fill=MUTED)
    source=Image.open(a.reference).convert('RGB').crop(tuple(metadata['source_crop']))
    source=source.resize((1421,329),Image.Resampling.LANCZOS)
    canvas.paste(source,((1680-source.width)//2,345))
    d.text((100,708),'AKURU LUMA 0.5  /  REFERENCE STYLE',font=uf(25),fill=MUTED)
    typed=run_image(a.font,PHRASE,372)
    assert typed.width<1480 and typed.height<350
    canvas.paste(typed,((1680-typed.width)//2,770),typed)
    d.text((100,1144),'Sloping strokes. Small natural gaps. Fili placed for each letter.',font=uf(27),fill=MUTED)
    d.line((100,1205,1580,1205),fill=RULE,width=2)
    d.text((100,1235),'NEW TEXT TYPED WITH THE SAME FONT',font=uf(25),fill=MUTED)
    para=json.loads(a.news.read_text())['paragraphs'][0]
    lines=wrap(a.font,para,112,1420)
    assert len(lines)<=3,(len(lines),lines)
    y=1312
    for line in lines:
        run=run_image(a.font,line,112)
        canvas.paste(run,(1560-run.width,y),run); y+=151
    d.line((100,1780,1580,1780),fill=RULE,width=2)
    d.text((100,1810),'Real font output  /  Contextual forms + optical spacing  /  Optional bridges off',font=uf(23),fill=MUTED)
    path=a.out/'Akuru-Luma-Handwriting-Reference.png'; save(canvas,path,'Akuru Luma: reference handwriting and typed font',metadata)
    # Plain passage image is useful in a precise report without interface text.
    plain=Image.new('RGB',(1540,430),PAPER); plain.paste(typed,((1540-typed.width)//2,(430-typed.height)//2),typed)
    plain.save(a.out/'reference-passage-typed.png',optimize=True)
    source.save(a.out/'reference-passage-photo.png',optimize=True)

    p=Image.new('RGB',(1680,1500),PAPER); dd=ImageDraw.Draw(p)
    dd.text((100,62),'AKURU LUMA  /  OPTIONAL CONNECTION SPACING',font=uf(25),fill=MUTED)
    dd.text((100,125),'Joined forms sit closer to their neighbours',font=uf(45,True),fill=INK)
    dd.text((100,202),'Actual font output at the same size. The bridge designs are unchanged.',font=uf(27),fill=MUTED)
    dd.line((100,268,1580,268),fill=RULE,width=2)
    specimens=[('ނަމަގު','Ordinary letter before a joined pair'),('މަގަތަ','Ordinary letter after a joined pair')]
    comparisons=[]
    for idx,(text,label) in enumerate(specimens):
        top=310+idx*470
        dd.text((100,top),label,font=uf(29,True),fill=INK)
        dd.text((100,top+55),'VERSION 0.4',font=uf(24),fill=MUTED)
        dd.text((900,top+55),'VERSION 0.5',font=uf(24),fill=MUTED)
        old=run_image(a.previous,text,250,True); new=run_image(a.font,text,250,True)
        p.paste(old,(720-old.width,top+105),old); p.paste(new,(1520-new.width,top+105),new)
        old_adjust=shape(a.previous,text,False)-shape(a.previous,text,True)
        new_adjust=shape(a.font,text,False)-shape(a.font,text,True)
        item={'text':text,'v04_total_advance':shape(a.previous,text),'v05_total_advance':shape(a.font,text),
              'v04_kern_reduction':old_adjust,'v05_kern_reduction':new_adjust}
        comparisons.append(item)
        dd.text((100,top+367),f'Outer spacing: {old_adjust} units tighter',font=uf(24),fill=MUTED)
        dd.text((900,top+367),f'Outer spacing: {new_adjust} units tighter',font=uf(24),fill=ACCENT)
    dd.line((100,1270,1580,1270),fill=RULE,width=2)
    dd.text((100,1308),'Only fully marked, measured contexts receive this spacing adjustment.',font=uf(27),fill=INK)
    dd.text((100,1357),'Missing or extra fili and ambiguous contexts keep their existing spacing.',font=uf(26),fill=MUTED)
    dd.text((100,1430),'ss04 enabled here  /  Four experimental pair designs  /  Not a traditional joining table',font=uf(23),fill=MUTED)
    save(p,a.out/'Akuru-Luma-Connection-Spacing.png','Akuru Luma: measured spacing around optional ligatures',{**metadata,'comparisons':comparisons,'ss04':True})
    metadata['comparisons']=comparisons
    (a.out/'proof-metadata.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2))
    print(json.dumps(metadata,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
