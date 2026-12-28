#!/usr/bin/env python3
"""Direct HarfBuzz guard checks; not universal bidi/application validation."""
from pathlib import Path
from collections import Counter
import argparse,hashlib,json,unicodedata
from fontTools.ttLib import TTFont
import uharfbuzz as hb
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
p=argparse.ArgumentParser();p.add_argument('--font',type=Path,default=ROOT/'FiliManuscript-Regular.ttf');p.add_argument('--output',type=Path,default=HERE/'connection-boundary-validation.json');a=p.parse_args()
def load(path):
 raw=path.read_bytes();tt=TTFont(path);h=hb.Font(hb.Face(raw));h.scale=(1000,1000)
 return tt,h,tt.getGlyphOrder(),hashlib.sha256(raw).hexdigest()
tt,font,order,digest=load(a.font)
before_tt,before_font,before_order,before_digest=load(ROOT.parent/'handwriting_v04/FiliManuscript-Regular.ttf')
assert tt['name'].getDebugName(5)=='Version 0.500'
data=json.loads((ROOT/'source/data/connected-pairs.json').read_text());stats=Counter();errors=[]
classes=tt['GDEF'].table.GlyphClassDef.classDefs
def shape(text,enabled,natural,f=font,names=order):
 b=hb.Buffer();b.add_str(text);b.direction,b.script,b.language='rtl','thaa','dv'
 hb.shape(f,b,{'ss04':enabled,'calt':natural,'ss01':0,'ss02':0,'ss03':0,'kern':0})
 result=[];pen=0
 for g,p in zip(b.glyph_infos,b.glyph_positions):
  result.append((names[g.codepoint],p.x_advance,p.y_advance,p.x_offset,p.y_offset,pen+p.x_offset));pen+=p.x_advance
 return result
def check(name,ok,detail):
 stats[name+('_pass' if ok else '_fail')]+=1
 if not ok and len(errors)<30:errors.append([name,detail])
def marks(rows):return [(n,ax,y) for n,xa,ya,x,y,ax in rows if classes.get(n)==3]
mapped=data['control_policy']['mapped_blockers']
unmapped=[0x034F,0x061C,0x202A,0x202B,0x202C,0x202D,0x202E,0x2060,0x2066,0x2067,0x2068,0x2069,0xFE0F,0xFEFF]
controls=mapped+unmapped;cmap=tt.getBestCmap()
assert all(cp in cmap for cp in mapped) and all(cp not in cmap for cp in unmapped)
mark_pairs=[(0x7A6+n,0x7A6+(n*3)%11) for n in range(11)]
for pair in data['pairs']:
 for m1,m2 in mark_pairs:
  original=[chr(pair['first']),chr(m1),chr(pair['second']),chr(m2)]
  for natural in (False,True):
   for cp in controls:
    for position in range(5):
     chars=original[:];chars.insert(position,chr(cp));text=''.join(chars)
     off=shape(text,False,natural);on=shape(text,True,natural);previous=shape(text,False,natural,before_font,before_order)
     joined=sum(r[0].startswith('conn.lig.') for r in on);detail=[pair['label'],f'U+{cp:04X}',position,natural,text]
     check('ss04_off_preserved',off==previous,detail)
     check('control_policy',joined==(1 if position==0 else 0),detail)
     check('fili_coordinates_preserved',marks(off)==marks(on),detail)
     if position:check('blocked_shape_unchanged',off==on,detail)
check('cmap_preserved',cmap==before_tt.getBestCmap(),'No mapping changes')
for name in before_order:check('glyph_metric_preserved',tt['hmtx'][name]==before_tt['hmtx'][name],name)
report={'file':a.font.name,'font_sha256':digest,'baseline_sha256':before_digest,'pass':not errors,'checks':dict(stats),
 'total_pass':sum(v for k,v in stats.items() if k.endswith('_pass')),'total_fail':sum(v for k,v in stats.items() if k.endswith('_fail')),
 'controls':[{'codepoint':f'U+{cp:04X}','name':unicodedata.name(chr(cp),'Unknown'),'mapped':cp in cmap} for cp in controls],
 'positions':['before first base','between first base and fili','between syllables','between second base and fili','after second fili'],
 'scope':'Bounded selected-pair policy in direct HarfBuzz shaping. Preceding controls permit a new pair; between/following controls suppress it. Unmapped controls are only the tested cases. This is not normative Unicode behavior or full application bidi validation.','errors':errors}
a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(0 if report['pass'] else 1)
