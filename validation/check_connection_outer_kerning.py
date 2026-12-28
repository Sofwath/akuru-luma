#!/usr/bin/env python3
"""Verify bounded outer kerning, component eligibility, anchors and clearance."""
from pathlib import Path
from collections import Counter
import argparse,hashlib,json,math
from fontTools.ttLib import TTFont
import uharfbuzz as hb
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
p=argparse.ArgumentParser();p.add_argument('--font',type=Path,default=ROOT/'FiliManuscript-Regular.ttf');p.add_argument('--output',type=Path,default=HERE/'connection-outer-kerning-validation.json');a=p.parse_args()
raw=a.font.read_bytes();font=TTFont(a.font);order=font.getGlyphOrder();cmap=font.getBestCmap();classes=font['GDEF'].table.GlyphClassDef.classDefs
h=hb.Font(hb.Face(raw));h.scale=(1000,1000);stats=Counter();errors=[]
data=json.loads((ROOT/'source/data/connected-pairs.json').read_text());rules=json.loads((ROOT/'source/data/optical-kerning.json').read_text())['rules']
mtb=next(t for l in font['GPOS'].table.LookupList.Lookup if l.LookupType==4 for t in l.SubTable)
mtl=next(t for l in font['GPOS'].table.LookupList.Lookup if l.LookupType==5 for t in l.SubTable)
ba=dict(zip(mtb.BaseCoverage.glyphs,mtb.BaseArray.BaseRecord));la=dict(zip(mtl.LigatureCoverage.glyphs,mtl.LigatureArray.LigatureAttach));ma=dict(zip(mtb.MarkCoverage.glyphs,mtb.MarkArray.MarkRecord))
def check(name,ok,detail):
 stats[name+('_pass' if ok else '_fail')]+=1
 if not ok and len(errors)<30:errors.append([name,detail])
def shape(text,kern=True,calt=True,proof=False,connected=True):
 b=hb.Buffer();b.add_str(text);b.direction,b.script,b.language='rtl','thaa','dv'
 hb.shape(h,b,{'ss04':connected,'ss01':0,'ss02':0,'ss03':proof,'kern':kern,'calt':calt})
 rows=[];pen=0
 for g,p in zip(b.glyph_infos,b.glyph_positions):
  rows.append((order[g.codepoint],g.cluster,p.x_advance,pen+p.x_offset,p.y_offset));pen+=p.x_advance
 return rows,pen
def full(rows):return [r for r in rows if r[0].startswith('conn.lig.') and r[0].endswith('f')]
def anchors(rows,first_mark,second_mark,context):
 ligs=full(rows)
 if len(ligs)!=1:check('one_eligible_ligature',False,context);return
 lig=ligs[0];wanted=[]
 for i,cp in enumerate([first_mark,second_mark]):
  mark=ma[cmap[cp]];anchor=la[lig[0]].ComponentRecord[i].LigatureAnchor[mark.Class]
  wanted.append((cmap[cp],lig[3]+anchor.XCoordinate-mark.MarkAnchor.XCoordinate,lig[4]+anchor.YCoordinate-mark.MarkAnchor.YCoordinate))
 actual=[(r[0],r[3],r[4]) for r in rows if r[1]==lig[1] and classes.get(r[0])==3]
 check('ligature_mark_coordinates',Counter(wanted)==Counter(actual),context)
 for base in [r for r in rows if r[0] in ba]:
  for mr in [r for r in rows if r[1]==base[1] and classes.get(r[0])==3]:
   mark=ma[mr[0]];anchor=ba[base[0]].BaseAnchor[mark.Class]
   wanted=(base[3]+anchor.XCoordinate-mark.MarkAnchor.XCoordinate,base[4]+anchor.YCoordinate-mark.MarkAnchor.YCoordinate)
   check('ordinary_mark_coordinates',(mr[3],mr[4])==wanted,context)

pair_codes=[(r['first'],r['second']) for r in data['pairs']]
for x,mx,y,my,amount in rules:
 if not mx or not my:continue
 for first,second in pair_codes:
  for calt in (False,True):
   if y==first:
    for other in range(0x7A6,0x7B1):
     text=''.join(map(chr,[x,mx,first,my,second,other]));off,width0=shape(text,False,calt);on,width1=shape(text,True,calt)
     check('right_edge_amount',width0-width1==amount,[text,calt,amount,width0-width1])
     anchors(on,my,other,['right',text,calt])
   if x==second:
    for other in range(0x7A6,0x7B1):
     text=''.join(map(chr,[first,other,second,mx,y,my]));off,width0=shape(text,False,calt);on,width1=shape(text,True,calt)
     check('left_edge_amount',width0-width1==amount,[text,calt,amount,width0-width1])
     anchors(on,other,mx,['left',text,calt])

# A second component's lone fili must never masquerade as the first's.
for first,second in pair_codes:
 A,B=chr(first),chr(second)
 cases=[('complete',A+'ަ'+B+'ު',True),('missing_first',A+B+'ު',False),
        ('missing_second',A+'ަ'+B,False),('extra_first',A+'ަި'+B+'ު',False),
        ('extra_second',A+'ަ'+B+'ުި',False),('both_on_first',A+'ަި'+B,False)]
 for label,text,eligible in cases:
  for proof in (False,True):
   rows,_=shape(text,True,True,proof)
   check('eligibility',bool(full(rows))==eligible,[label,text,proof])
   if not eligible:
    for surrounding in ['ނަ'+text,text+'ތަ']:
     _,w0=shape(surrounding,False,True,proof);_,w1=shape(surrounding,True,True,proof)
     check('ambiguous_context_no_outer_spacing',w0==w1,[label,surrounding,proof,w0-w1])
 for text in ['ނަި'+A+'ަ'+B+'ު',A+'ަ'+B+'ުތަި']:
  for proof in (False,True):
   _,w0=shape(text,False,True,proof);_,w1=shape(text,True,True,proof)
   check('extra_neighbor_mark_no_outer_spacing',w0==w1,[text,proof,w0-w1])
 for cp in [0x20,0xA0,0xAD,0x200B,0x200C,0x200D,0x200E,0x200F,0x34F,0x61C,0x2060,0x2067,0xFEFF]:
  for text in ['ނަ'+chr(cp)+A+'ަ'+B+'ު','ނ'+chr(cp)+'ަ'+A+'ަ'+B+'ު',A+'ަ'+B+'ުތ'+chr(cp)+'ަ']:
   _,w0=shape(text,False);_,w1=shape(text,True)
   check('outer_control_no_adjustment',w0==w1,[text,f'U+{cp:04X}',w0-w1])
 for other_first,other_second in pair_codes:
  text=A+'ަ'+B+'ު'+chr(other_first)+'ަ'+chr(other_second)+'ު'
  _,w0=shape(text,False);rows,w1=shape(text,True)
  check('ligature_to_ligature_unchanged',len(full(rows))==2 and w0==w1,[text,w0-w1])

# All insertion positions in three-base contexts, including extra mark/proof.
for first,second in pair_codes:
 right=next(r for r in rules if r[2]==first and r[1] and r[3])
 left=next(r for r in rules if r[0]==second and r[1] and r[3])
 for side,r in [('right',right),('left',left)]:
  x,mx,y,my,amount=r
  cps=[x,mx,first,my,second,0x7AA] if side=='right' else [first,0x7A6,second,mx,y,my]
  for inserted in [0x7A8,0xAD,0x200B,0x200C,0x200D,0x200E,0x200F,0x34F,0x61C,0x2060,0x2067,0xFEFF]:
   for position in range(7):
    for proof in (False,True):
     chars=cps[:];chars.insert(position,inserted);text=''.join(map(chr,chars))
     on,w1=shape(text,True,True,proof);off,w0=shape(text,False,True,proof)
     joined=any(row[0].startswith('conn.lig.') for row in on)
     detail=[side,text,f'U+{inserted:04X}',position,proof,w0-w1]
     if position==0:check('three_base_prefix_preserved',w0-w1==amount,detail)
     elif joined:check('three_base_guard_no_adjustment',w0==w1,detail)
     else:
      separate,_=shape(text,True,True,proof,False)
      check('three_base_blocked_pair_matches_off',on==separate,detail)

# The added contour must remain separated from the ordinary neighbor's ink.
def bbox(name,x=0,y=0):
 g=font['glyf'][name];g.recalcBounds(font['glyf'])
 return (g.xMin+x,g.yMin+y,g.xMax+x,g.yMax+y)
def gap(a,b):
 dx=max(a[0]-b[2],b[0]-a[2],0);dy=max(a[1]-b[3],b[1]-a[3],0)
 return math.hypot(dx,dy)
def ordinary_boxes(name,mark_cp,x):
 m=ma[cmap[mark_cp]];anchor=ba[name].BaseAnchor[m.Class]
 return [bbox(name,x),bbox(cmap[mark_cp],x+anchor.XCoordinate-m.MarkAnchor.XCoordinate,anchor.YCoordinate-m.MarkAnchor.YCoordinate)]
variants=lambda cp:[cmap[cp]]+([cmap[cp]+'.hand'] if cmap[cp]+'.hand' in ba else [])
minimum=None;clearance_cases=0;minimum_advance=None
for name in [n for n in order if n.startswith('conn.lig.') and n.endswith('f')]:
 codes,forms=name.split('.')[-2:];first,second=[int(c,16) for c in codes.split('_')]
 parts=font['glyf'][name].components
 if len(parts)<3:continue
 stroke=parts[2];stroke_box=bbox(stroke.glyphName,stroke.x,stroke.y)
 for x,mx,y,my,amount in rules:
  if not mx or not my:continue
  if y==first:
   adjusted=font['hmtx'][name][0]-amount
   check('positive_ligature_advance',adjusted>0,[name,amount,adjusted])
   minimum_advance=adjusted if minimum_advance is None else min(minimum_advance,adjusted)
   for neighbor in variants(x):
    for box in ordinary_boxes(neighbor,mx,font['hmtx'][name][0]-amount):
     distance=gap(stroke_box,box);clearance_cases+=1
     check('added_stroke_right_clearance',distance>0,[name,neighbor,mx,amount,distance])
     minimum=distance if minimum is None else min(minimum,distance)
  if x==second:
   for neighbor in variants(y):
    adjusted=font['hmtx'][neighbor][0]-amount
    check('positive_neighbor_advance',adjusted>0,[neighbor,amount,adjusted])
    minimum_advance=adjusted if minimum_advance is None else min(minimum_advance,adjusted)
    lig_x=font['hmtx'][neighbor][0]-amount;shifted=tuple(v+lig_x if i in [0,2] else v for i,v in enumerate(stroke_box))
    for box in ordinary_boxes(neighbor,my,0):
     distance=gap(shifted,box);clearance_cases+=1
     check('added_stroke_left_clearance',distance>0,[name,neighbor,my,amount,distance])
     minimum=distance if minimum is None else min(minimum,distance)
report={'file':a.font.name,'font_sha256':hashlib.sha256(raw).hexdigest(),'pass':not errors,'checks':dict(stats),
 'total_pass':sum(v for k,v in stats.items() if k.endswith('_pass')),'total_fail':sum(v for k,v in stats.items() if k.endswith('_fail')),
 'minimum_added_stroke_neighbor_bbox_gap':minimum,'minimum_adjusted_advance':minimum_advance,'clearance_cases':clearance_cases,'errors':errors,
 'scope':'Measured ordinary-base↔fully-marked-ligature outer edges only. Exactly one regular fili per component and neighbor. Internal and ligature↔ligature spacing is unchanged. Conservative added-stroke/neighbor bounding-box checks cover normal/hand variants.'}
a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(0 if report['pass'] else 1)
