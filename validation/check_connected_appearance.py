#!/usr/bin/env python3
"""Check canonical v0.5 ink continuity, default preservation and webfont parity.

The contact proof isolates base ink; it does not remove marks in the real font.
Needs fontTools, brotli, Pillow, NumPy, SciPy and uharfbuzz.
"""
from pathlib import Path
from io import BytesIO
from collections import Counter
import argparse,copy,gzip,hashlib,json,math,random
import numpy as np
from scipy.ndimage import label
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
import uharfbuzz as hb

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--baseline',type=Path,default=ROOT.parent/'handwriting_v04/FiliManuscript-Regular.ttf')
a=p.parse_args()
path=ROOT/'FiliManuscript-Regular.ttf';font=TTFont(path);order=font.getGlyphOrder()
ligs=[n for n in order if n.startswith('conn.lig.') and not n.endswith('f')]
full_ligs=[n for n in order if n.startswith('conn.lig.') and n.endswith('f')]
stats=Counter();errors=[];contacts=[]
def check(kind,ok,detail):
    stats[kind+'_pass' if ok else kind+'_fail']+=1
    if not ok and len(errors)<30:errors.append([kind,detail])

# A tiny temporary font maps the real joined contours and their two unjoined
# components to PUA characters, bypassing GSUB/GPOS for a pure ink-contact test.
glyf={};metrics={};cmap={};probe_ligs={}
def add(name):
    if name in glyf:return
    g=copy.deepcopy(font['glyf'][name]);glyf[name]=g;metrics[name]=font['hmtx'][name]
    if g.isComposite():
        for c in g.components:add(c.glyphName)
add('.notdef')
for i,name in enumerate(ligs):
    add(name);off=name+'.off';g=copy.deepcopy(font['glyf'][name]);g.components=g.components[:2]
    glyf[off]=g;metrics[off]=font['hmtx'][name];cmap[0xe000+i*2]=name;cmap[0xe001+i*2]=off
    probe_ligs[name]=(chr(0xe000+i*2),chr(0xe001+i*2))
fb=FontBuilder(1000,isTTF=True);fb.setupGlyphOrder(list(glyf));fb.setupCharacterMap(cmap);fb.setupGlyf(glyf)
fb.setupHorizontalMetrics(metrics);fb.setupHorizontalHeader(ascent=1320,descent=-560)
fb.setupOS2(sTypoAscender=1320,sTypoDescender=-560,usWinAscent=1320,usWinDescent=560)
fb.setupNameTable({'familyName':'Connection validation','styleName':'Regular'});fb.setupPost();fb.setupMaxp()
stream=BytesIO();fb.save(stream);probe_bytes=stream.getvalue()
proof=Image.new('RGB',(1440,len(ligs)*170+130),'#fffdf7');pd=ImageDraw.Draw(proof)
pd.text((30,20),'Fili Manuscript 0.5 — direct base-ink continuity, all 16 forms',fill='#201d18',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',25))
pd.text((30,60),'Unjoined component outlines   |   Connected form   |   Added stroke (green)',fill='#645d50',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17))
for size in [48,96,256,1000]:
    pf=ImageFont.truetype(BytesIO(probe_bytes),size)
    for idx,(name,(on_char,off_char)) in enumerate(probe_ligs.items()):
        masks=[];parts=[]
        for char in [off_char,on_char]:
            im=Image.new('L',(max(100,size*2),size*2),0);dr=ImageDraw.Draw(im)
            dr.text((size*.15,size*1.35),char,font=pf,anchor='ls',fill=255)
            mask=np.asarray(im)>128;lab,count=label(mask,np.ones((3,3),dtype=int))
            areas=np.bincount(lab.ravel())[1:];parts.append(int(sum(areas>max(1,size//100))));masks.append(np.asarray(im))
        check('connected_ink',parts[1]==1,[name,size,parts]);contacts.append({'glyph':name,'size_px':size,'components_off':parts[0],'components_on':parts[1]})
        if size==256:
            # Reduced large-size proof includes every variation and isolates only
            # pixels gained by the connecting contour; no glyph synthesis is used.
            off,on=masks;ink=(on>0)|(off>0);ys,xs=np.where(ink);bbox=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
            offim=Image.fromarray(255-off).convert('RGB').crop(bbox);onim=Image.fromarray(255-on).convert('RGB').crop(bbox)
            delta=np.full((on.shape[0],on.shape[1],3),255,dtype=np.uint8);delta[off>128]=[75,70,63];delta[(on>128)&~(off>128)]=[26,137,91]
            dim=Image.fromarray(delta).crop(bbox)
            y=120+idx*170
            pd.text((30,y),name,fill='#645d50',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14))
            for x,im in [(320,offim),(680,onim),(1040,dim)]:
                im.thumbnail((310,140));proof.paste(im,(x,y+20))
proof_path=HERE/'connected-ink-variants.png';proof.save(proof_path)

base_data=path.read_bytes();baseline_status='not supplied'
if a.baseline.exists():
    before=TTFont(a.baseline);before_data=a.baseline.read_bytes();before_names=before.getGlyphOrder()
    check('default_cmap',font.getBestCmap()==before.getBestCmap(),'Unicode cmap unchanged')
    for name in before_names:
        check('existing_metrics',font['hmtx'][name]==before['hmtx'][name],name)
        old=before['glyf'][name].getCoordinates(before['glyf']);new=font['glyf'][name].getCoordinates(font['glyf'])
        check('existing_ink',old==new,name)
    # Avoid reparsing the large font per sample.
    bh=hb.Font(hb.Face(before_data));ah=hb.Font(hb.Face(base_data));bh.scale=ah.scale=(1000,1000)
    def run(f,names,text,mode=0,calt=True):
        b=hb.Buffer();b.add_str(text);b.direction='rtl';b.script='Thaa';b.language='dv'
        hb.shape(f,b,{'ss01':mode==1,'ss02':mode==2,'ss03':False,'ss04':False,'calt':calt})
        return [(names[i.codepoint],p.x_advance,p.y_advance,p.x_offset,p.y_offset) for i,p in zip(b.glyph_infos,b.glyph_positions)]
    words=json.loads(gzip.decompress((ROOT/'source/editor/model.json.gz').read_bytes()))[0][1:]
    samples=random.Random(408).sample(words,1200)
    samples += [chr(a)+chr(m)+chr(b)+chr(n) for a,b in [(0x789,b) for b in [0x782,0x787,0x78e,0x780]] for m in range(0x7a6,0x7b1) for n in range(0x7a6,0x7b1)]
    for word in samples:
        for calt in [False,True]:check('default_shape',run(bh,before_names,word,calt=calt)==run(ah,order,word,calt=calt),word)
    rules=json.loads((ROOT/'source/data/smart-rules.json').read_text())
    for mode,label_ in [(1,'careful'),(2,'explore')]:
        for raw,target in random.Random(409).sample(rules[label_],300):
            check('default_smart_shape',run(bh,before_names,raw,mode)==run(ah,order,raw,mode),raw)
    baseline_status={'path':str(a.baseline),'sha256':hashlib.sha256(before_data).hexdigest()}

woff=TTFont(path.with_suffix('.woff2'));woff.flavor=None;out=BytesIO();woff.save(out);decoded=TTFont(BytesIO(out.getvalue()))
for tag in ['cmap','GSUB','GPOS','GDEF','hmtx']:
    check('woff2_table_parity',font.getTableData(tag)==decoded.getTableData(tag),tag)
for name in ligs+full_ligs:
    check('woff2_ligature_ink',font['glyf'][name].getCoordinates(font['glyf'])==decoded['glyf'][name].getCoordinates(decoded['glyf']),name)
# Added connections stay clear of every regular fili on both components.
# Bounding-box separation is conservative: a positive gap guarantees that
# the actual outlines cannot overlap, without relying on pixel thresholding.
minimum_fili_clearance=None
for lookup in font['GPOS'].table.LookupList.Lookup:
    for table in lookup.SubTable:
        table=getattr(table,'ExtSubTable',table)
        if not hasattr(table,'LigatureCoverage'):continue
        for name,attach in zip(table.LigatureCoverage.glyphs,table.LigatureArray.LigatureAttach):
            strokes=[c for c in font['glyf'][name].components if c.glyphName.startswith('conn.stroke.')]
            if not strokes:continue
            g=font['glyf'][strokes[0].glyphName];box=(g.xMin,g.yMin,g.xMax,g.yMax)
            for component,record in enumerate(attach.ComponentRecord):
                for mark,mr in zip(table.MarkCoverage.glyphs,table.MarkArray.MarkRecord):
                    if mark.endswith('.proof'):continue
                    anchor=record.LigatureAnchor[mr.Class]
                    dx=anchor.XCoordinate-mr.MarkAnchor.XCoordinate;dy=anchor.YCoordinate-mr.MarkAnchor.YCoordinate
                    g=font['glyf'][mark];b=(g.xMin+dx,g.yMin+dy,g.xMax+dx,g.yMax+dy)
                    gap=math.hypot(max(box[0]-b[2],b[0]-box[2],0),max(box[1]-b[3],b[1]-box[3],0))
                    check('bridge_fili_clearance',gap>0,[name,component+1,mark,gap])
                    if minimum_fili_clearance is None or gap<minimum_fili_clearance['font_units']:
                        minimum_fili_clearance={'font_units':gap,'ligature':name,'logical_component':component+1,'mark':mark,'method':'nonoverlapping outline bounding boxes'}
for name in full_ligs:
    original=name[:-1]
    check('eligibility_copy_ink',font['glyf'][name].getCoordinates(font['glyf'])==font['glyf'][original].getCoordinates(font['glyf']),name)
    check('eligibility_copy_metrics',font['hmtx'][name]==font['hmtx'][original],name)
check('version',abs(font['head'].fontRevision-.5)<.0001,font['head'].fontRevision)
report={'font':str(path),'font_sha256':hashlib.sha256(base_data).hexdigest(),'pass':not errors,'checks':dict(stats),'total_pass':sum(v for k,v in stats.items() if k.endswith('_pass')),'total_fail':sum(v for k,v in stats.items() if k.endswith('_fail')),'errors':errors,'contact_cases':contacts,'baseline':baseline_status,'proof':proof_path.name,'minimum_bridge_fili_clearance':minimum_fili_clearance,'scope':'Direct base-ink continuity, original outlines and default shaping, TTF/WOFF2 parity. Native reading and app interoperability are not assessed.'}
(HERE/'connections-appearance-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='contact_cases'},ensure_ascii=False,indent=2))
raise SystemExit(0 if report['pass'] else 1)
