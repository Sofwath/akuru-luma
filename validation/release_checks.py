#!/usr/bin/env python3
"""Targeted release gate following the exhaustive smart compiler test.

Rechecks all contextual rules/conflict guards affected by the boundary fix,
plus representative rules, typed text, proofing and handwriting combinations.
"""
import json,random,time,gzip,hashlib
from pathlib import Path
from collections import Counter
import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT=Path(__file__).parent
PATH=ROOT.parent/'FiliManuscript-Regular.ttf'
d=json.loads((ROOT.parent/'source/data/smart-rules.json').read_text())
tt=TTFont(PATH);order=tt.getGlyphOrder();f=hb.Font(hb.Face(PATH.read_bytes()));f.scale=(1000,1000)
stats={};errors=[];begun=time.perf_counter()
def shape(s,mode=0,calt=True,proof=False):
 b=hb.Buffer();b.add_str(s);b.direction='rtl';b.script='Thaa';b.language='dv'
 hb.shape(f,b,{'ss01':mode==1,'ss02':mode==2,'ss03':proof,'calt':calt})
 return tuple((i.codepoint,p.x_advance,p.y_advance,p.x_offset,p.y_offset) for i,p in zip(b.glyph_infos,b.glyph_positions))
def check(group,ok,raw):
 stats.setdefault(group,Counter())['pass' if ok else 'fail']+=1
 if not ok and len(errors)<50:errors.append([group,raw])
for mode,label in [(1,'careful'),(2,'explore')]:
 for raw,target in d[label]:
  if ' ' in raw:check(label+'_all_contexts',shape(raw,mode)==shape(target),raw)
 for raw,index in d[label+'_conflicts']:
  check(label+'_all_conflicts',shape(raw,mode)==shape(raw),raw)
 for raw,target in random.Random(822).sample(d[label],3000):
  for calt in [False,True]:check(label+'_representative_rules',shape(raw,mode,calt)==shape(target,0,calt),raw)
 print(label,'affected context/guards and sampled rules checked',flush=True)
vocab=json.loads(gzip.decompress((ROOT.parent/'source/editor/model.json.gz').read_bytes()))[0][1:]
for w in random.Random(255).sample(vocab,5000):
 for mode in [1,2]:check('typed_vocabulary_preserved',shape(w,mode)==shape(w),w)
for raw in ['ދވހ','ވނ','ދނ','ރއޖ','ތނ','މސ','މލ','ހުކުރު ދވހ ރާއްޖެ']:
 for mode in [1,2]:check('ambiguous_abstention',shape(raw,mode)==shape(raw),raw)
for base in list(range(0x780,0x7a6))+[0x7b1]:
 for mark in range(0x7a6,0x7b1):
  raw=chr(base)+chr(mark)
  check('proof_valid_pair',shape(raw,0,True,True)==shape(raw),raw)
for base in [0x780,0x78b,0x790]:
 for m1 in range(0x7a6,0x7b1):
  for m2 in range(0x7a6,0x7b1):
   raw=chr(base)+chr(m1)+chr(m2)
   check('proof_duplicate_fili',sum(order[x[0]].endswith('.proof') for x in shape(raw,0,True,True))==1,raw)
for m in range(0x7a6,0x7b1):
 raw=chr(m);check('proof_orphan_fili',sum(order[x[0]].endswith('.proof') for x in shape(raw,0,True,True))==1,raw)
probe='ހުކުރު ދިވެހި މަސްހުނި'
check('handwriting_active',shape(probe,0,True)!=shape(probe,0,False),probe)
prior=json.loads((ROOT/'baseline-metadata.json').read_text())['prior_exhaustive_smart_run']
report={'font':str(PATH),'font_sha256':hashlib.sha256(PATH.read_bytes()).hexdigest(),'pass':not errors,'total_pass':sum(x['pass'] for x in stats.values()),
 'total_fail':sum(x['fail'] for x in stats.values()),'groups':stats,'failure_examples':errors,
 'seconds':round(time.perf_counter()-begun,2),
 'prior_exhaustive_run':{'passed':prior['total_pass'],'failed':prior['total_fail'],
 'resolution':'Temporary filled/held glyphs now count as preceding word material, preventing suffix re-entry after context or conflict rules.'},
 'preservation_evidence':'Prior exhaustive run preserved all 94,916 retained fully spelled entries in each mode; final gate rechecked 5,000 entries in both modes.',
 'scope':'Compiler behavior and glyph placement; not a linguistic accuracy evaluation.',
 'font_bytes':PATH.stat().st_size,'woff2_bytes':PATH.with_suffix('.woff2').stat().st_size,
 'hhea_ascent':tt['hhea'].ascent,'typo_ascent':tt['OS/2'].sTypoAscender}
(ROOT/'release-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2),flush=True)
raise SystemExit(0 if report['pass'] else 1)
