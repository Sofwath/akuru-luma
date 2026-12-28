#!/usr/bin/env python3
"""Render actual OpenType font proofs; annotations never draw joining ink."""
from pathlib import Path
import hashlib, json, base64, html
from PIL import Image, ImageDraw, ImageFont, features as pil_features
from fontTools.ttLib import TTFont
import uharfbuzz as hb

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'output/akuru-luma-v06'; OUT.mkdir(parents=True,exist_ok=True)
OLD=ROOT/'handwriting_v05/FiliManuscript-Regular.ttf'
NEW=ROOT/'work/prototype_v06/FiliManuscriptResearch06-Regular.ttf'
PAPER='#f7f3eb'; INK='#292720'; MUTED='#716b61'; BLUE='#196d86'; GOLD='#aa572c'; LINE='#d7cfc1'
FEATURES=['kern','calt','-ss01','-ss02','-ss03','-ss04']
RECORDS=[]

def ui(n,bold=False):
    return ImageFont.truetype('/usr/share/fonts/truetype/open-sans/OpenSans-'+('Semibold' if bold else 'Regular')+'.ttf',n)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def shaped(path,text,connected=False):
    face=hb.Face(path.read_bytes()); f=hb.Font(face); f.scale=(face.upem,face.upem); hb.ot_font_set_funcs(f)
    b=hb.Buffer(); b.add_str(text); b.direction='rtl'; b.script='thaa'; b.language='dv'
    hb.shape(f,b,{'calt':True,'kern':True,'ss01':False,'ss02':False,'ss03':False,'ss04':connected})
    ft=TTFont(path); order=ft.getGlyphOrder(); pen=0; result=[]
    for info,pos in zip(b.glyph_infos,b.glyph_positions):
        name=order[info.codepoint]; g=ft['glyf'][name]
        result.append({'glyph':name,'cluster':info.cluster,'x':pen+pos.x_offset,'y':pos.y_offset,
                       'advance':pos.x_advance,'bbox':([g.xMin,g.yMin,g.xMax,g.yMax] if hasattr(g,'xMin') else None)})
        pen+=pos.x_advance
    return result,pen,face.upem

def draw_text(im,path,text,right,baseline,size,connected=False,mark_clusters=()):
    d=ImageDraw.Draw(im); face=ImageFont.truetype(str(path),size)
    fea=FEATURES[:-1]+(['ss04'] if connected else ['-ss04'])
    kw={'font':face,'anchor':'rs','direction':'rtl','language':'dv','features':fea}
    bounds=d.textbbox((right,baseline),text,**kw)
    assert bounds[0]>=35 and bounds[2]<=im.width-35,(text,bounds)
    assert bounds[1]>=0 and bounds[3]<=im.height,(text,bounds)
    d.text((right,baseline),text,fill=INK,**kw)
    glyphs,advance,upem=shaped(path,text,connected)
    # HarfBuzz and Raqm must agree on the total advance before positioning annotations.
    raqm_advance=face.getlength(text,direction='rtl',language='dv',features=fea)
    assert abs(raqm_advance-advance*size/upem)<0.3,(raqm_advance,advance*size/upem)
    marked=[]
    for g in glyphs:
        if g['cluster'] in mark_clusters and g['bbox'] and not (g['glyph'].startswith('uni07A') or g['glyph'].startswith('uni07B')):
            a,b,c,e=g['bbox']; sc=size/upem; left=right-advance*sc
            box=[left+(g['x']+a)*sc-9,baseline-(g['y']+e)*sc-9,left+(g['x']+c)*sc+9,baseline-(g['y']+b)*sc+9]
            d.rounded_rectangle(box,radius=12,outline=BLUE if path==NEW else GOLD,width=3)
            marked.append({'glyph':g['glyph'],'box':box})
    RECORDS.append({'font':path.name,'font_sha256':digest(path),'text':text,'right':right,'baseline':baseline,'size':size,
                    'ss04':connected,'bounds':list(bounds),'glyphs':glyphs,'highlighted':marked})

assert pil_features.check('raqm')
im=Image.new('RGB',(1600,2080),PAPER); d=ImageDraw.Draw(im)
d.text((75,44),'AKURU LUMA  /  0.600 RESEARCH PROTOTYPE',font=ui(23,True),fill=MUTED)
d.text((75,100),'Better letter fit, in the font',font=ui(49,True),fill=INK)
d.text((75,175),'Same Unicode and scale. Existing handwriting outlines.',font=ui(28),fill=MUTED)
d.line((75,237,1525,237),fill=LINE,width=2)
d.text((75,269),'1  Raa before Alifu in the reference passage',font=ui(31,True),fill=INK)
text='ދިވެހިރާއްޖެގެ އެންމެ'
d.text((75,430),'0.5',font=ui(28,True),fill=GOLD)
draw_text(im,OLD,text,1500,580,305,mark_clusters=(6,))
d.text((75,740),'0.6',font=ui(28,True),fill=BLUE)
draw_text(im,NEW,text,1500,890,305,mark_clusters=(6,))
d.text((75,950),'The highlighted Raa changes form to fit the following Alifu.',font=ui(26),fill=MUTED)
d.line((75,1030,1525,1030),fill=LINE,width=2)

d.text((75,1060),'2  Meemu + Noonu',font=ui(31,True),fill=INK)
d.text((850,1060),'3  Meemu + Alifu',font=ui(31,True),fill=INK)
for x,right,t,clusters in [(75,710,'މިނި',(2,)),(850,1485,'މައި',(0,))]:
    d.text((x,1260),'0.5',font=ui(28,True),fill=GOLD)
    draw_text(im,OLD,t,right,1460,440,mark_clusters=clusters)
    d.text((x,1650),'0.6',font=ui(28,True),fill=BLUE)
    draw_text(im,NEW,t,right,1850,440,mark_clusters=clusters)
d.text((75,1900),'Narrower Noonu + a small gap adjustment.',font=ui(23),fill=MUTED)
d.text((850,1900),'A fitting Meemu avoids accidental contact.',font=ui(23),fill=MUTED)
d.line((75,1975,1525,1975),fill=LINE,width=2)
d.text((75,2010),'Actual font output. Optional connected mode is off in this comparison.',font=ui(24,True),fill=MUTED)
main=OUT/'Akuru-Luma-06-Font-Comparison.png'; im.save(main,dpi=(200,200))

# A separate view of the existing optional pair designs, explicitly experimental.
im2=Image.new('RGB',(1600,1930),PAPER); d=ImageDraw.Draw(im2)
d.text((75,44),'AKURU LUMA  /  OPTIONAL CONNECTED MODE',font=ui(23,True),fill=MUTED)
d.text((75,100),'What the join switch does today',font=ui(46,True),fill=INK)
d.text((75,174),'Four existing pair designs. Traditional pair rules remain unverified.',font=ui(26),fill=MUTED)
d.text((335,270),'Joining off',font=ui(29,True),fill=BLUE)
d.text((1000,270),'Joining on (experimental)',font=ui(29,True),fill=GOLD)
pairs=[('Meemu + Noonu','މިނި'),('Meemu + Alifu','މައި'),('Meemu + Gaafu','މަގު'),('Meemu + Haa','މަހަ')]
for i,(label,t) in enumerate(pairs):
    top=345+i*355; base=top+325
    d.line((75,top,1525,top),fill=LINE,width=2)
    d.text((75,top+22),label,font=ui(25,True),fill=MUTED)
    draw_text(im2,NEW,t,715,base,360,connected=False)
    draw_text(im2,NEW,t,1460,base,360,connected=True)
d.text((75,1810),'The switch substitutes drawn pair forms inside the font.',font=ui(25),fill=INK)
d.text((75,1850),'This shows working software behavior; it is not proof of authentic pen movement.',font=ui(23),fill=MUTED)
joins=OUT/'Akuru-Luma-06-Optional-Joins.png'; im2.save(joins,dpi=(200,200))

# Report detail is a crop of our rendered proof, not an alternative font rendering.
report=ROOT/'work/research_v06/report/figures';report.mkdir(parents=True,exist_ok=True)
Image.open(main).crop((55,1045,1545,1940)).save(report/'prototype-comparison-report.png')
(OUT/'comparison-metadata.json').write_text(json.dumps({'old_font_sha256':digest(OLD),'new_font_sha256':digest(NEW),'records':RECORDS,'renderer':'Pillow/Raqm plus HarfBuzz annotation coordinates','no_source_text_modified':True},ensure_ascii=False,indent=2)+'\n')

# Self-contained comparison. Javascript changes only CSS settings, never the text.
old64=base64.b64encode(OLD.with_suffix('.woff2').read_bytes()).decode();new64=base64.b64encode(NEW.with_suffix('.woff2').read_bytes()).decode()
words=[text,'މިނިސްޓްރީ','މައި','އެންވަޔަރްމަންޓް','މަގު މަހަ']
rows=''.join('<section><div><small>0.5</small><p class="old" lang="dv" dir="rtl">'+html.escape(t)+'</p></div><div><small>0.600 research</small><p class="new" lang="dv" dir="rtl">'+html.escape(t)+'</p></div></section>' for t in words)
doc='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Akuru Luma 0.6 Research Comparison</title>
<style>@font-face{font-family:Old;src:url(data:font/woff2;base64,'''+old64+''')}@font-face{font-family:New;src:url(data:font/woff2;base64,'''+new64+''')}
:root{--size:90px;--join:0;--calt:1}*{box-sizing:border-box}body{max-width:1300px;margin:0 auto;padding:30px;background:#f7f3eb;color:#292720;font:18px system-ui}h1{font-weight:600}header{position:sticky;top:0;background:#f7f3eb;padding:10px 0;z-index:2}label{display:inline-block;margin:8px 24px 8px 0}section{display:grid;grid-template-columns:1fr 1fr;gap:25px;border-top:1px solid #d7cfc1;padding:24px 0}section>div{min-width:0}small{color:#716b61}.old{font-family:Old}.new{font-family:New}p.old,p.new{font-size:var(--size);line-height:1.5;margin:15px 0;overflow-wrap:anywhere;font-feature-settings:"calt" var(--calt),"kern" 1,"ss01" 0,"ss02" 0,"ss03" 0,"ss04" var(--join)}@media(max-width:700px){section{grid-template-columns:1fr}body{padding:18px}}</style>
<h1>Akuru Luma: handwriting comparison</h1><p>0.600 research prototype. Existing source-derived outlines with bounded contextual-fit corrections. Connected pair designs remain experimental.</p>
<header><label>Size <input id="size" type="range" min="32" max="150" value="90"></label><label><input id="calt" type="checkbox" checked> Contextual forms</label><label><input id="joins" type="checkbox"> Experimental joins</label></header>'''+rows+'''
<p>All text above is ordinary Unicode. These controls change font features only. They do not rewrite spelling or add bridges to an image. No network calls or companion app are needed for the included layout rules.</p>
<script>const r=document.documentElement;document.getElementById('size').oninput=e=>r.style.setProperty('--size',e.target.value+'px');document.getElementById('calt').onchange=e=>r.style.setProperty('--calt',e.target.checked?1:0);document.getElementById('joins').onchange=e=>r.style.setProperty('--join',e.target.checked?1:0);</script></html>'''
(OUT/'Akuru-Luma-06-Comparison.html').write_text(doc,encoding='utf-8')
print(json.dumps({'images':[str(main),str(joins)],'new_font_sha256':digest(NEW),'rows':len(RECORDS)},indent=2))
