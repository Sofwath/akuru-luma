"""Measure conservative mark-aware pair spacing from the existing outlines."""
from optical_geometry import F,GS,raster,union,dilate,collision
from collections import Counter
from pathlib import Path
import gzip,json,re,time

begun=time.perf_counter()
model=json.loads(gzip.decompress((Path(__file__).resolve().parent/'editor/model.json.gz').read_bytes()))
frequencies=Counter()
for word,freq in zip(model[0][1:],model[1][1:]):
 bases=re.findall('[ހ-ޥޱ]',word)
 for a,b in zip(bases,bases[1:]):frequencies[a+b]+=freq
selected=[pair for pair,f in frequencies.most_common(192)]
for pair in ['ނގ','ނދ','ނޑ']:
 if pair not in selected:selected.append(pair)
cps=sorted({ord(c) for p in selected for c in p});cmap=F.getBestCmap();glyphorder=set(F.getGlyphOrder())
variants={cp:[cmap[cp]]+([cmap[cp]+'.hand'] if cmap[cp]+'.hand' in glyphorder else []) for cp in cps}
names=[n for ns in variants.values() for n in ns]
gpos=F['GPOS'].table.LookupList.Lookup[0].SubTable[0]
mark_records={name:record for name,record in zip(gpos.MarkCoverage.glyphs,gpos.MarkArray.MarkRecord)}
base_records={name:record for name,record in zip(gpos.BaseCoverage.glyphs,gpos.BaseArray.BaseRecord)}
body={n:raster(n) for n in names};body_guard={n:dilate(body[n],6) for n in names}
clusters={};guards={}
for n in names:
 for cp in range(0x7a6,0x7b1):
  m=cmap[cp];mr=mark_records[m];ba=base_records[n].BaseAnchor[mr.Class];ma=mr.MarkAnchor
  clusters[n,cp]=union(body[n],raster(m,(ba.XCoordinate-ma.XCoordinate,ba.YCoordinate-ma.YCoordinate)))
  guards[n,cp]=dilate(clusters[n,cp],2)
 clusters[n,0]=body[n];guards[n,0]=dilate(body[n],2)

body_max={}
for pair in selected:
 best=32
 for a in variants[ord(pair[0])]:
  for b in variants[ord(pair[1])]:
   adv=round(F['hmtx'][b][0]/4);n=0
   if not collision(body[a],body_guard[b],adv):
    for k in range(1,9):
     if collision(body[a],body_guard[b],adv-k):break
     n=k*4
   best=min(best,n)
 body_max[pair]=best

rules=[];tested=0
for pair in selected:
 max_value=body_max[pair]
 if max_value<8:continue
 for m1 in list(range(0x7a6,0x7b1))+([0] if pair in ['ނގ','ނދ','ނޑ'] else []):
  for m2 in range(0x7a6,0x7b1):
   tested+=1;best=max_value
   for a in variants[ord(pair[0])]:
    for b in variants[ord(pair[1])]:
     adv=round(F['hmtx'][b][0]/4);n=0
     if not collision(clusters[a,m1],guards[b,m2],adv):
      for k in range(1,best//4+1):
       if collision(clusters[a,m1],guards[b,m2],adv-k):break
       n=k*4
     best=min(best,n)
     if best<8:break
    if best<8:break
   if best>=8:rules.append([ord(pair[0]),m1,ord(pair[1]),m2,best])

active_pairs={chr(a)+chr(b) for a,ma,b,mb,n in rules}
report={
 'version':1,'font_revision':'0.300','method':'Mark-aware contextual pair spacing measured from existing outlines; no connecting strokes or ligature substitution.',
 'design':{'measurement_grid_units':4,'body_clearance_guard_units':24,'cluster_clearance_guard_units':8,'maximum_tightening_units':32,'minimum_tightening_units':8,'upem':1000,'base_and_hand_variants_checked':True,'rule_order':'logical Unicode order; reduce second base glyph advance'},
 'selection':{'source':'existing retained corpus aggregate word frequencies','selected_base_pairs':len(selected),'selected_pair_frequency_fraction':round(sum(frequencies[p] for p in selected)/sum(frequencies.values()),6),'active_base_pairs':len(active_pairs),'considered_mark_contexts':tested,'kerning_contexts':len(rules),'bare_noonu_allowed_pairs':['ނގ','ނދ','ނޑ']},
 'rules':rules,'seconds':round(time.perf_counter()-begun,2),
 'limitations':['Designer optical spacing; not a linguistic joining standard.','Only listed mark contexts are adjusted; unlisted combinations retain their original spacing.','Raster geometry is a conservative design aid, not a native-reader quality benchmark.','No claims that existing unadjusted pairs are collision-free.']}
out=Path(__file__).resolve().parent/'data/optical-kerning.json';out.write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='rules'},ensure_ascii=False,indent=2),flush=True)
