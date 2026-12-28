#!/usr/bin/env python3
"""Bounded shaping/attachment gate for optional experimental connections.

Reads the sibling font and selected pair data; never mutates font data.
Technical tests are not a historical or calligraphic assessment.
"""
from pathlib import Path
from collections import Counter
import hashlib,json,random,re,time
from fontTools.ttLib import TTFont
import uharfbuzz as hb

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
PATH=ROOT/'FiliManuscript-Regular.ttf'
raw_bytes=PATH.read_bytes();font=TTFont(PATH);order=font.getGlyphOrder()
classes=font['GDEF'].table.GlyphClassDef.classDefs;cmap=font.getBestCmap()
hbf=hb.Font(hb.Face(raw_bytes));hbf.scale=(1000,1000)
stats=Counter();errors=[];begun=time.perf_counter()
data=json.loads((ROOT/'source/data/connected-pairs.json').read_text())
PAIRS=[(r['first'],r['second']) for r in data['pairs']]
mtb=next(st for lookup in font['GPOS'].table.LookupList.Lookup if lookup.LookupType==4 for st in lookup.SubTable)
mtl=next(st for lookup in font['GPOS'].table.LookupList.Lookup if lookup.LookupType==5 for st in lookup.SubTable)
base_anchors={n:r.BaseAnchor for n,r in zip(mtb.BaseCoverage.glyphs,mtb.BaseArray.BaseRecord)}
lig_anchors={n:r for n,r in zip(mtl.LigatureCoverage.glyphs,mtl.LigatureArray.LigatureAttach)}
base_marks={n:r for n,r in zip(mtb.MarkCoverage.glyphs,mtb.MarkArray.MarkRecord)}
lig_marks={n:r for n,r in zip(mtl.MarkCoverage.glyphs,mtl.MarkArray.MarkRecord)}


def shape(text,ss04=True,calt=True,mode=0,kern=False,proof=False):
    b=hb.Buffer();b.add_str(text);b.direction='rtl';b.script='Thaa';b.language='dv'
    hb.shape(hbf,b,{'ss04':ss04,'ss01':mode==1,'ss02':mode==2,'ss03':proof,'calt':calt,'kern':kern})
    result=[];x=0
    for info,pos in zip(b.glyph_infos,b.glyph_positions):
        result.append([order[info.codepoint],info.cluster,pos.x_advance,pos.y_advance,
                       pos.x_offset,pos.y_offset,x+pos.x_offset])
        x+=pos.x_advance
    return result


def marks(rows):
    return [(n,x,y) for n,cluster,advance,yadvance,xoffset,y,x in rows if classes.get(n)==3]


def rendered(rows):
    return [[row[0],*row[2:6]] for row in rows]


def ligatures(rows):
    return [r[0] for r in rows if r[0].startswith('conn.lig.')]


def check(label,ok,detail):
    stats[label+'_pass' if ok else label+'_fail']+=1
    if not ok and len(errors)<30:errors.append([label,detail])


def check_attachment_math(rows,m1,m2,detail):
    joined=[r for r in rows if r[0].startswith('conn.lig.')]
    if len(joined)!=1:
        check('kern_on_ligature_exists',False,detail)
        return
    lig=joined[0];name,cluster,_,_,_,lig_y,lig_x=lig
    wanted=[]
    for component,mark in enumerate([m1,m2]):
        mr=lig_marks[cmap[mark]]
        anchor=lig_anchors[name].ComponentRecord[component].LigatureAnchor[mr.Class]
        wanted.append((cmap[mark],lig_x+anchor.XCoordinate-mr.MarkAnchor.XCoordinate,
                       lig_y+anchor.YCoordinate-mr.MarkAnchor.YCoordinate))
    actual=[(r[0],r[6],r[5]) for r in rows if r[1]==cluster and classes.get(r[0])==3]
    check('kern_on_ligature_mark_math',Counter(actual)==Counter(wanted),[detail,actual,wanted])
    for base in [r for r in rows if classes.get(r[0])==1 and r[0] in base_anchors]:
        for mark in [r for r in rows if r[1]==base[1] and classes.get(r[0])==3]:
            mr=base_marks[mark[0]];anchor=base_anchors[base[0]][mr.Class]
            wanted=(base[6]+anchor.XCoordinate-mr.MarkAnchor.XCoordinate,
                    base[5]+anchor.YCoordinate-mr.MarkAnchor.YCoordinate)
            check('kern_on_external_mark_math',(mark[6],mark[5])==wanted,[detail,base[0],mark[0],wanted])


for a,b in PAIRS:
    for m1 in range(0x7a6,0x7b1):
        for m2 in range(0x7a6,0x7b1):
            text=chr(a)+chr(m1)+chr(b)+chr(m2)
            for calt in [False,True]:
                for prefix in ['', 'ހަ']:
                    word=prefix+text;off=shape(word,False,calt);on=shape(word,True,calt)
                    check('ligature_forms',len(ligatures(on))==1,[word,calt,ligatures(on)])
                    check('mark_coordinates',marks(off)==marks(on),[word,calt,marks(off),marks(on)])
                    check('advance_preserved',sum(r[2] for r in off)==sum(r[2] for r in on),[word,calt])
                # ON/OFF width may differ with kern enabled; anchor math may not.
                word='ހަ'+text+'ކި'
                check_attachment_math(shape(word,True,calt,kern=True),m1,m2,[word,calt])
            for sep in [' ','\u00a0',',','،','.','\u200c','\u200d','\u200e','\u200f']:
                word=chr(a)+chr(m1)+sep+chr(b)+chr(m2)
                off,on=shape(word,False),shape(word,True)
                check('boundary_no_ligature',not ligatures(on),[word,sep,ligatures(on)])
                check('boundary_positions',rendered(off)==rendered(on),[word,sep])

lig_names=[n for n in order if n.startswith('conn.lig.')]
carets=font['GDEF'].table.LigCaretList
caret_map={n:r for n,r in zip(carets.Coverage.glyphs,carets.LigGlyph)}
for name in lig_names:
    check('gdef_ligature',classes.get(name)==2,name)
    caret=caret_map.get(name)
    check('caret_present',caret is not None and caret.CaretCount==1 and 0<caret.CaretValue[0].Coordinate<font['hmtx'][name][0],name)
    pair,forms=name.split('.')[-2:];a,b=pair.split('_')
    a='uni'+a+('.hand' if forms[0]=='1' else '')
    b='uni'+b+('.hand' if forms[1]=='1' else '')
    offset=font['hmtx'][b][0]
    check('caret_exact_boundary',caret is not None and caret.CaretValue[0].Coordinate==offset,name)
    record=lig_anchors[name]
    check('component_count',record.ComponentCount==2,name)
    for component,(source,xshift) in enumerate([(a,offset),(b,0)]):
        for wanted,actual in zip(base_anchors[source],record.ComponentRecord[component].LigatureAnchor):
            check('component_anchor_transform',
                  (wanted.XCoordinate+xshift,wanted.YCoordinate)==(actual.XCoordinate,actual.YCoordinate),
                  [name,component])

rules=json.loads((ROOT/'source/data/smart-rules.json').read_text())
coverage={}
for mode,label in [(1,'careful'),(2,'explore')]:
    for a,b in PAIRS:
        pair=chr(a)+chr(b)
        eligible=[(raw,target) for raw,target in rules[label] if pair in re.sub('[ަ-ް]','',target)]
        picked=random.Random(43).sample(eligible,min(75,len(eligible)))
        coverage[label+'_'+pair]=len(picked)
        for raw,target in picked:
            got=shape(raw,True,True,mode,kern=True);wanted=shape(target,True,True,0,kern=True)
            check('smart_'+label,rendered(got)==rendered(wanted),[raw,target,got,wanted])
            check('smart_contains_ligature',bool(ligatures(wanted)),target)

for mark in range(0x7a6,0x7b1):
    off=shape(chr(mark),False,proof=True);on=shape(chr(mark),True,proof=True)
    check('proof_orphan_visible',sum(r[0].endswith('.proof') for r in on)==1,chr(mark))
    check('proof_orphan_preserved',rendered(off)==rendered(on),chr(mark))
for a,b in PAIRS:
    for m1 in range(0x7a6,0x7b1):
        for repeated in range(0x7a6,0x7b1):
            word=chr(a)+chr(m1)+chr(repeated)+chr(b)+'ި'
            off=shape(word,False,proof=True);on=shape(word,True,proof=True)
            check('proof_repeated_visible',sum(r[0].endswith('.proof') for r in on)==1,word)
            check('proof_repeated_attachment',marks(off)==marks(on),[word,marks(off),marks(on)])

report={'file':PATH.name,'font_sha256':hashlib.sha256(raw_bytes).hexdigest(),
        'version':font['head'].fontRevision,'checks':dict(stats),
        'total_pass':sum(v for k,v in stats.items() if k.endswith('_pass')),
        'total_fail':sum(v for k,v in stats.items() if k.endswith('_fail')),
        'pass':not errors,'errors':errors,'ligature_glyphs':len(lig_names),
        'smart_sample_coverage':coverage,'seconds':round(time.perf_counter()-begun,2),
        'scope':'HarfBuzz shaping/attachment: all fili, reachable calt variants, controls, smart modes and proofing; kern-on anchor math includes outside bases. These tests do not assess historical authenticity or calligraphic aesthetics.'}
(HERE/'connections-shaping-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(0 if report['pass'] else 1)
