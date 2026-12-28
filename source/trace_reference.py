#!/usr/bin/env python3
"""Fili Manuscript: reference-derived outlines, GPOS, calt, optional fili GSUB."""
from pathlib import Path
import json, copy, itertools, collections, shutil
import numpy as np
import cv2
from scipy import ndimage
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'raster-rebuild'; SOURCE=OUT/'source'
OUT.mkdir(exist_ok=True); SOURCE.mkdir(exist_ok=True)
BASE=ROOT/'NotoSansThaana-Regular.ttf'
LATIN=ROOT/'NotoSans-Italic.ttf'
IMAGE=ROOT/'reference.jpeg'
SCALE=20
font=TTFont(BASE); original=TTFont(BASE); cmap=font.getBestCmap()
for t in ['DSIG','GDEF','GPOS','GSUB']:
    if t in font:del font[t]
gray=cv2.imread(str(IMAGE),cv2.IMREAD_GRAYSCALE)
mapping=json.loads((ROOT/'reference_mapping.json').read_text())
sources={int(x['codepoint'][2:],16):x for x in mapping['bases']+mapping['marks']}
alternates=json.loads((ROOT/'reference_alternates.json').read_text())
# Visual review selects clearer loop samples and rejects one ambiguous letter.
for cp,cid in [(0x780,47),(0x784,315),(0x788,35),(0x78b,36),(0x78c,566),(0x7a8,77)]:sources[cp]['component_ids']=[cid]
sources.pop(0x797,None)
byid={c['id']:c for c in json.loads((ROOT/'components.json').read_text())}
row_models=json.loads((ROOT/'line_baselines.json').read_text())
meta={}; bases=list(range(0x780,0x7a6))+[0x7b1]; marks=list(range(0x7a6,0x7b1))
def bounds(g):
    g.recalcBounds(font['glyf'])
    return tuple(getattr(g,k,0) for k in ['xMin','yMin','xMax','yMax'])
def transform(g,t):
    p=TTGlyphPen(font.getGlyphSet());g.draw(TransformPen(p,t),font['glyf']);return p.glyph()
def install(n,g,aw):
    b=bounds(g);font['glyf'][n]=g;font['hmtx'][n]=(round(aw),b[0])
    if n not in font.getGlyphOrder():font.setGlyphOrder(font.getGlyphOrder()+[n])
    return b
def isolate(cid):
    x0,y0,x1,y1=byid[cid]['bbox'];px=max(0,x0-3);py=max(0,y0-3)
    patch=gray[py:y1+3,px:x1+3];ink=(patch<132).astype(np.uint8)
    _,labels,_,_=cv2.connectedComponentsWithStats(ink,8)
    target=labels[y0-py:y1-py,x0-px:x1-px]
    vals,cnts=np.unique(target[target>0],return_counts=True)
    chosen=vals[np.argmax(cnts)]
    # Retain photographed antialiasing at the edge, assigning every soft pixel
    # to its nearest ink component so a neighboring letter cannot leak in.
    _,indices=ndimage.distance_transform_edt(labels==0,return_indices=True)
    nearest=labels[tuple(indices)]
    alpha=np.clip((218-patch.astype(float))/175,0,1)
    alpha[nearest!=chosen]=0
    return (alpha*255).astype(np.uint8),px,py
def trace(ids,kind):
    masks=[isolate(i) for i in ids]
    minx=min(x for a,x,y in masks);miny=min(y for a,x,y in masks)
    maxx=max(x+a.shape[1] for a,x,y in masks);maxy=max(y+a.shape[0] for a,x,y in masks)
    mask=np.zeros((maxy-miny,maxx-minx),np.uint8)
    for a,x,y in masks:mask[y-miny:y-miny+a.shape[0],x-minx:x-minx+a.shape[1]]|=a
    up=8;large=cv2.resize(mask,None,fx=up,fy=up,interpolation=cv2.INTER_CUBIC)
    large=cv2.GaussianBlur(large,(11,11),2.2);_,large=cv2.threshold(large,150,255,cv2.THRESH_BINARY)
    contours,hierarchy=cv2.findContours(large,cv2.RETR_TREE,cv2.CHAIN_APPROX_NONE)
    curves=[]
    for ci,c in enumerate(contours):
        if cv2.contourArea(c)<5:continue
        pts=cv2.approxPolyDP(c,1.7,True)[:,0,:].astype(float)/up
        depth=0;parent=hierarchy[0][ci][3]
        while parent!=-1:depth+=1;parent=hierarchy[0][parent][3]
        if kind=='base' and ids==[423] and depth%2 and cv2.contourArea(c)<40:continue
        if depth%2:
            # Small photographed counters need optical opening after smoothing.
            center=pts.mean(axis=0)
            factor=(1.85 if cv2.contourArea(c)<180 else 1.35) if kind=='base' else (1.32 if cv2.contourArea(c)<150 else 1.15)
            pts=center+(pts-center)*factor
        if len(pts)>=3:curves.append(pts)
    points=np.concatenate(curves);xl=points[:,0].min();yl=points[:,1].min();yh=points[:,1].max()
    if kind=='base':
        center=miny+(yl+yh)/2
        cx=minx+(points[:,0].min()+points[:,0].max())/2
        model=min(row_models,key=lambda r:abs(center-(r['body_top_intercept']+r['body_top_slope_per_x_pixel']*cx+8)))
        baseline=model['body_top_intercept']+20+model['body_top_slope_per_x_pixel']*cx
        yo=(baseline-miny)*SCALE;xo=-xl*SCALE-10
    else:yo=(yh if kind=='top' else yl)*SCALE;xo=-xl*SCALE
    p=TTGlyphPen(None)
    for c in curves:
        pts=np.column_stack((c[:,0]*SCALE+xo,-c[:,1]*SCALE+yo))[::-1]
        mids=(pts+np.roll(pts,1,axis=0))/2;p.moveTo(tuple(mids[0]))
        for i,pt in enumerate(pts):p.qCurveTo(tuple(pt),tuple(mids[(i+1)%len(pts)]))
        p.closePath()
    return p.glyph()
def kind(cp):return 'base' if cp in bases else ('bottom' if cp in [0x7a8,0x7a9] else 'top')
for cp,s in sources.items():
    n=cmap[cp];g=trace(s['component_ids'],kind(cp));b=bounds(g)
    aw=(b[2]-b[0])*.82+12 if cp in bases else 0
    aw={0x780:280,0x788:260,0x783:400,0x796:360,0x78e:300}.get(cp,aw)
    install(n,g,aw)
    meta[n]={'codepoint':f'U+{cp:04X}','origin':'traced reference','component_ids':s['component_ids'],'confidence':s['confidence']}
derived={0x795:(0x78a,1,'below'),0x798:(0x78c,3,'above'),0x799:(0x780,1,'below'),0x79a:(0x780,1,'above'),0x79b:(0x78b,1,'above'),0x79c:(0x783,1,'above'),0x79d:(0x790,3,'above'),0x79e:(0x790,1,'below'),0x79f:(0x790,1,'above'),0x7a0:(0x78c,1,'below'),0x7a1:(0x78c,1,'above'),0x7a2:(0x787,1,'below'),0x7a3:(0x787,1,'above'),0x7a4:(0x78e,2,'above'),0x7a5:(0x788,1,'above')}
def dot(p,x,y,r=23):
    p.moveTo((x+r,y));p.qCurveTo((x+r,y+r),(x,y+r));p.qCurveTo((x-r,y+r),(x-r,y));p.qCurveTo((x-r,y-r),(x,y-r));p.qCurveTo((x+r,y-r),(x+r,y));p.closePath()
for cp in bases:
    n=cmap[cp]
    if n in meta:continue
    if cp in derived:
        bc,num,where=derived[cp];bg=font['glyf'][cmap[bc]];b=bounds(bg)
        p=TTGlyphPen(None);bg.draw(p,font['glyf']);cx=b[0]+.6*(b[2]-b[0]);cy=b[3]+72 if where=='above' else b[1]-72
        for dx,dy in {1:[(0,0)],2:[(-43,0),(43,0)],3:[(-43,0),(43,0),(0,70)]}[num]:dot(p,cx+dx,cy+dy)
        install(n,p.glyph(),font['hmtx'][cmap[bc]][0]);meta[n]={'codepoint':f'U+{cp:04X}','origin':'derived from traced base','base':f'U+{bc:04X}'}
    else:
        g=transform(original['glyf'][n],(.65,0,.18,.64,0,20));b=bounds(g);g=transform(g,(1,0,0,1,-b[0]-10,0));b=bounds(g)
        install(n,g,(b[2]-b[0])*.91+18);meta[n]={'codepoint':f'U+{cp:04X}','origin':'adapted Noto; not established in reference'}

# Latin and numerals follow the scale and slant of the reference.
latin=TTFont(LATIN);ls=latin.getGlyphSet();lc=latin.getBestCmap()
for cp in sorted(set(range(0x21,0x7f))|set(range(0xa1,0x100))|{0x2010,0x2011,0x2013,0x2014,0x2018,0x2019,0x201c,0x201d,0x2026,0x2022}):
    if cp not in lc:continue
    n=f'lat{cp:04X}';r=DecomposingRecordingPen(ls);ls[lc[cp]].draw(r)
    p=TTGlyphPen(None);r.replay(TransformPen(p,(.76,0,.14,.76,0,0)));install(n,p.glyph(),latin['hmtx'][lc[cp]][0]*.76)
    for tab in font['cmap'].tables:
        if tab.isUnicode():tab.cmap[cp]=n
    cmap[cp]=n
font['hmtx']['space']=(245,0);font['hmtx'][cmap[0xa0]]=(245,0)
anchors={}
def base_anchors(n,cp):
    b=bounds(font['glyf'][n]);w=b[2]-b[0]
    bottom_fraction={0x780:.15625,0x78b:.34}.get(cp,.26)
    return {'top':[round(b[0]+.75*w),b[3]+300],
            'talltop':[round(b[0]+.75*w),b[3]+95],
            'bottom':[round(b[0]+bottom_fraction*w),b[1]-30]}
for cp in bases:
    n=cmap[cp];anchors[n]=base_anchors(n,cp)
# Real second photographed drawings for the common letters; small optical
# transformations for letters whose alternate is not established.
for cp in range(0x780,0x798):
    n=cmap[cp];alt=n+'.hand';main=bounds(font['glyf'][n]);samples=alternates.get(f'U+{cp:04X}')
    if cp==0x78c:samples=None  # keep the required loop in the alternate
    if samples:
        g=trace(samples[0]['component_ids'],'base');b=bounds(g)
        # Preserve photographed proportions and locally corrected baseline.
        g=g
        origin='second traced reference sample'
    else:
        g=transform(font['glyf'][n],(.99,0,.018,1.015,0,0));origin='optical variant'
    install(alt,g,font['hmtx'][n][0]);anchors[alt]=base_anchors(alt,cp);meta[alt]={'origin':origin,'base':n}

words='ދިވެހި ދުވަހު ދޯނި ދޫނި ދެން ދީން ދަނީ ރާއްޖެ ރާއްޖޭ ރާއްޖޭގެ ބަހުގެ ހުކުރު ތާނަ ތިން ތަން މަސް މޫސާ މަސްހުނި ކޮބާ ފަޅު ސަލާމް ދޯނިއަކީ ރަށް ދުވަސް މާލެ މާލޭ ލިޔަމާ ދިވެހިން'.split()
options=collections.defaultdict(set)
for w in words:
    for mask in itertools.product([0,1],repeat=len(w)//2):
        raw=''.join(a+b*k for a,b,k in zip(w[::2],w[1::2],mask))
        if raw!=w:options[raw].add(w)
for w in words:options.pop(w,None)
suggestions={k:next(iter(v)) for k,v in options.items() if len(v)==1};suggestions.pop('ދވހ',None)
fea=['languagesystem DFLT dflt;','languagesystem thaa dflt;','languagesystem latn dflt;']
allth=[cmap[cp] for cp in range(0x780,0x7b2)]+[cmap[cp]+'.hand' for cp in range(0x780,0x798)]+['smartGuard']
fea+=['@THAANA = ['+' '.join(allth)+'];']
def names(text):return ' '.join(cmap[ord(x)] for x in text)
fills={};lookups={}
def rule(raw,w,before='',after=''):
    out=[];idx=0
    for b,m in zip(w[::2],w[1::2]):
        assert raw[idx]==b,(raw,w);idx+=1
        if raw[idx:idx+1]==m:out.extend([cmap[ord(b)]+"'",cmap[ord(m)]+"'"]);idx+=1
        else:
            key=b+m
            if key not in fills:
                name='fill'+str(len(fills));lk='addFili'+str(len(fills));fills[key]=name;lookups[key]=lk
                src=cmap[ord(b)];install(name,copy.deepcopy(font['glyf'][src]),font['hmtx'][src][0]);fea.append(f'lookup {lk} {{ sub {src} by {name}; }} {lk};')
            out.append(cmap[ord(b)]+"' lookup "+lookups[key])
    return 'sub '+names(before)+' '+' '.join(out)+' '+names(after)+';'
rules=["ignore sub @THAANA @THAANA';"]
for raw in sorted(suggestions,key=lambda x:(-len(x),x)):
    marked=' '.join(cmap[ord(x)]+"'" for x in raw)
    rules+=['ignore sub '+marked+' @THAANA;',rule(raw,suggestions[raw])]
contexts=[{'raw':'ދވހ','before':'ހުކުރު ','after':'','word':'ދުވަހު'},{'raw':'ދވހ','before':'','after':' ރާއްޖެ','word':'ދިވެހި'}]
for r in contexts:
    raw=r['raw'];marked=' '.join(cmap[ord(x)]+"'" for x in raw)
    rules+=['ignore sub '+marked+' @THAANA;']
    if r['before']:rules.append('ignore sub @THAANA '+names(r['before'])+' '+marked+';')
    if r['after']:rules.append('ignore sub '+marked+' '+names(r['after'])+' @THAANA;')
    rules.append(rule(raw,r['word'],r['before'],r['after']))
guardbase=cmap[0x78b];install('smartGuard',copy.deepcopy(font['glyf'][guardbase]),font['hmtx'][guardbase][0])
fea.append(f'lookup shieldConflict {{ sub {guardbase} by smartGuard; }} shieldConflict;')
before=names(contexts[0]['before']);after=names(contexts[1]['after']);tail=names('ވހ')
conflict=[f'ignore sub @THAANA {before} {guardbase}\' {tail} {after};',f'ignore sub {before} {guardbase}\' {tail} {after} @THAANA;',f'sub {before} {guardbase}\' lookup shieldConflict {tail} {after};']
fea+=['feature ss01 {','featureNames { name "Suggested fili (experimental)"; };','lookup conflictingContexts {']+conflict+['} conflictingContexts;','lookup suggestFili {']+rules+['} suggestFili;','lookup expandFili {']+[f'sub {v} by {names(k)};' for k,v in fills.items()]+['} expandFili;',f'lookup unshield {{ sub smartGuard by {guardbase}; }} unshield;','} ss01;']
core=[cmap[cp] for cp in range(0x780,0x798)]
fea+=['@CORE = ['+' '.join(core)+'];','@HAND = ['+' '.join(n+'.hand' for n in core)+'];','@TRIGGER = ['+' '.join(core[::3])+'];','feature calt { lookup handwriting { lookupflag IgnoreMarks;','sub @TRIGGER @CORE\' by @HAND;','} handwriting; } calt;']
for cp in marks:
    n=cmap[cp];b=bounds(font['glyf'][n]);mx=round((b[0]+b[2])/2);my=b[1] if cp==0x7af else b[3]
    cl='BOTTOM' if cp in [0x7a8,0x7a9] else ('TALLTOP' if cp==0x7af else 'TOP');fea.append(f'markClass {n} <anchor {mx} {my}> @{cl};')
fea+=['feature mark {']
for n,a in anchors.items():fea.append(f'pos base {n} <anchor {a["top"][0]} {a["top"][1]}> mark @TOP <anchor {a["talltop"][0]} {a["talltop"][1]}> mark @TALLTOP <anchor {a["bottom"][0]} {a["bottom"][1]}> mark @BOTTOM;')
fea+=['} mark;','feature mkmk {']
for cp in marks:
    n=cmap[cp];b=bounds(font['glyf'][n]);mx=round((b[0]+b[2])/2)
    if cp in [0x7a8,0x7a9]:fea.append(f'pos mark {n} <anchor {mx} {b[1]-70}> mark @BOTTOM;')
    else:
        fea.append(f'pos mark {n} <anchor {mx} {b[3]+300}> mark @TOP;')
        fea.append(f'pos mark {n} <anchor {mx} {b[3]+70}> mark @TALLTOP;')
fea+=['} mkmk;'];fea_text='\n'.join(fea);addOpenTypeFeaturesFromString(font,fea_text)
font['hhea'].ascent=1320;font['hhea'].descent=-560;font['hhea'].lineGap=0
o=font['OS/2'];o.sTypoAscender=1320;o.sTypoDescender=-560;o.sTypoLineGap=0;o.usWinAscent=1320;o.usWinDescent=720;o.usWeightClass=400;o.usWidthClass=5;o.fsType=0;o.fsSelection=(1<<6)|(1<<7)
font['head'].macStyle=0;font['head'].fontRevision=.200;font['post'].italicAngle=-28;font['post'].isFixedPitch=0
for g in font['glyf'].glyphs.values():
    if hasattr(g,'program'):g.program.fromBytecode([])
values={1:'Fili Manuscript',2:'Regular',3:'Fili Manuscript Regular 0.200 20261228',4:'Fili Manuscript Regular',5:'Version 0.200',6:'FiliManuscript-Regular',16:'Fili Manuscript',17:'Regular',7:'',8:'Fili Manuscript project',9:'Reference supplied by Chopey; digitization and OpenType build with ChatGPT',10:'Reference-derived Thaana with contextual handwriting and optional suggested fili. Prototype 0.2.',11:'',12:'',13:'Includes Noto outlines licensed under SIL Open Font License 1.1. See included license and provenance.',14:'https://openfontlicense.org/'}
for n in list(font['name'].names):
    if n.nameID in values:n.string=values[n.nameID].encode(n.getEncoding())
for key,value in values.items():font['name'].setName(value,key,3,1,0x409)
font['name'].setName('Copyright 2026 Fili Manuscript contributors. Includes modified Noto outlines: Copyright 2010, 2012-2020 Google Inc.; 2015-2020 Google LLC. Supplied reference lettering not independently attributed.',0,3,1,0x409)
font.recalcTimestamp=False;font.save(OUT/'FiliManuscript-Regular.ttf')
web=TTFont(OUT/'FiliManuscript-Regular.ttf');web.flavor='woff2';web.save(OUT/'FiliManuscript-Regular.woff2')
(SOURCE/'features.fea').write_text(fea_text)
(SOURCE/'glyph-provenance.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
(SOURCE/'anchors.json').write_text(json.dumps(anchors,indent=2))
(SOURCE/'suggestions.json').write_text(json.dumps({'words':words,'suggestions':suggestions,'contexts':contexts},ensure_ascii=False,indent=2))
shutil.copy2(BASE,SOURCE/'NotoSansThaana-Regular.ttf');shutil.copy2(LATIN,SOURCE/'NotoSans-Italic.ttf');shutil.copy2(ROOT.parent/'LICENSE-Noto.txt',OUT/'LICENSE-Noto.txt')
gs=font.getGlyphSet();glyphdir=SOURCE/'glyphs';glyphdir.mkdir(exist_ok=True)
for cp in bases+marks:
    n=cmap[cp];p=SVGPathPen(gs);gs[n].draw(p);b=bounds(font['glyf'][n]);w=max(1,b[2]-b[0]);h=max(1,b[3]-b[1])
    (glyphdir/(n+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b[0]-30} {-b[3]-30} {w+60} {h+60}"><path transform="scale(1,-1)" d="{p.getCommands()}"/></svg>')
summary={'family':'Fili Manuscript','version':'0.200','thaana_characters':50,'reference_traced':sum(x['origin']=='traced reference' for x in meta.values()),'derived':sum(x['origin'].startswith('derived') for x in meta.values()),'adapted':sum(x['origin'].startswith('adapted') for x in meta.values()),'handwriting_variants':24,'selected_words':len(words),'partial_spelling_rules':len(suggestions),'context_rules':len(contexts),'ttf_bytes':(OUT/'FiliManuscript-Regular.ttf').stat().st_size,'woff2_bytes':(OUT/'FiliManuscript-Regular.woff2').stat().st_size}
(OUT/'build-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
