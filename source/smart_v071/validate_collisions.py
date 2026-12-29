#!/usr/bin/env python3
"""Exhaustive actual-font fili collision regression audit against v0.700.

This deliberately compares against existing overlaps, not a claim of universal
collision-free typography. Run separately; it covers 830,544 neighbour texts.
"""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product
import json, time
from collision_geometry import Face, ROOT

old=Face(ROOT/'fonts/0.7/AkuruLuma07-Regular.ttf');new=Face(ROOT/'fonts/0.7.1/AkuruLuma071-Regular.ttf')
faces=(old,new);start=time.perf_counter();pairs=[0x782,0x787,0x78e,0x780];marks=range(0x7a6,0x7b1);letters=list(range(0x780,0x7a6))+[0x7b1]
summary={};examples=defaultdict(list);unique={0:set(),1:set()};min_gap={};max_overlap={};regression_keys=set();resolved_keys=set();count=0

def compare(kind,text,calt,comparisons):
 global count
 for category,a0,b0,a1,b1 in comparisons:
  count+=1;g0,area0,k0=old.geometry(a0,b0);g1,area1,k1=new.geometry(a1,b1)
  stats=summary.setdefault((kind,category),Counter());stats['comparisons']+=1
  if area0:stats['old_overlap']+=1
  if area1:stats['new_overlap']+=1
  key=(kind,category)
  for label,gap,area,k in [('old',g0,area0,k0),('new',g1,area1,k1)]:
   if gap>0 and (key,label) not in min_gap or (gap>0 and gap<min_gap.get((key,label),(float('inf'),))[0]):min_gap[(key,label)]=(gap,text,calt,k)
   if area>max_overlap.get((key,label),(0,))[0]:max_overlap[(key,label)]=(area,text,calt,k)
  if area1 and not area0:
   stats['new_collisions']+=1;regression_keys.add((kind,category,k0,k1))
   if len(examples['new_collision'])<30:examples['new_collision'].append([kind,category,text,calt,area0,area1,k0,k1])
  if area0 and not area1:
   stats['resolved_collisions']+=1;resolved_keys.add((kind,category,k0,k1))
   if len(examples['resolved'])<10:examples['resolved'].append([kind,category,text,calt,area0,area1,k0,k1])
  if area1>area0:
   stats['increased_overlap']+=1
   if len(examples['increased'])<20:examples['increased'].append([kind,category,text,calt,area0,area1,k0,k1])

def extract(face,rows):
 lig=[r for r in rows if r[0].startswith('conn.lig.')]
 assert len(lig)==1,rows
 internal=[r for r in rows if r[0] in face.marks and r[3]==lig[0][3]]
 outer=[r for r in rows if r[3]!=lig[0][3]]
 assert len(internal)==2,rows
 return lig[0],internal,outer

for cp,m1,m2,calt in product(pairs,marks,marks,(0,1)):
 text=''.join(map(chr,[0x789,m1,cp,m2]));results=[extract(f,f.shape(text,calt))for f in faces]
 l0,ms0,_=results[0];l1,ms1,_=results[1]
 compare('internal',text,calt,[('mark_mark',ms0[0],ms0[1],ms1[0],ms1[1])]+[('mark_body',m0,l0,m1_,l1)for m0,m1_ in zip(ms0,ms1)])
print('Internal completed',time.perf_counter()-start,flush=True)
# All ordinary Thaana neighbours, every single fili on all three bases, both sides.
outer_cases=0
for side in ('before','after'):
 for cp,neighbor,m1,m2,mn,calt in product(pairs,letters,marks,marks,marks,(0,1)):
  pair=[0x789,m1,cp,m2];around=[neighbor,mn];cps=around+pair if side=='before'else pair+around;text=''.join(map(chr,cps))
  results=[extract(f,f.shape(text,calt))for f in faces];l0,ms0,os0=results[0];l1,ms1,os1=results[1]
  if len(os0)!=2 or len(os1)!=2:raise AssertionError((text,results))
  assert [r[0]for r in os0]==[r[0]for r in os1],(text,results)
  comps=[]
  for o0,o1 in zip(os0,os1):
   if o0[0]in old.marks:comps.append(('outer_mark_ligature',o0,l0,o1,l1))
   for mark0,mark1 in zip(ms0,ms1):comps.append(('outer_mark_mark' if o0[0]in old.marks else 'internal_mark_outer_body',mark0,o0,mark1,o1))
  compare('outer_'+side,text,calt,comps);outer_cases+=1
 print(side,'completed',outer_cases,time.perf_counter()-start,flush=True)

report={'pass':len(regression_keys)==0,'old_sha256':old.hash,'new_sha256':new.hash,'internal_texts':4*121*2,'outer_texts':outer_cases,'comparisons':count,'seconds':time.perf_counter()-start,'unique_geometry_counts':[len(f.geom_cache)for f in faces], 'unique_new_collisions':len(regression_keys),'unique_resolved_collisions':len(resolved_keys),'groups':{'/'.join(k):dict(v)for k,v in summary.items()},'examples':dict(examples),'minimum_positive_bbox_gap':{str(k):v for k,v in min_gap.items()},'maximum_raster_overlap':{str(k):v for k,v in max_overlap.items()},'method':'HarfBuzz actual positioned glyphs, 1000-unit scale; conservative bounding-box disjointness or separate outlined alpha masks at 1000 ppem and alpha>=128 for bbox-overlap cases. Fully marked pairs only, exactly one fili on each base. calt 0 and 1; old/new ss04 1, default kern. No native Pages claim.'}
(ROOT/'fonts/0.7.1/collision-exhaustive-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in report.items() if k not in ['minimum_positive_bbox_gap','maximum_raster_overlap','examples']},indent=2),flush=True)
print('examples',json.dumps(report['examples'],ensure_ascii=False,indent=2),flush=True)

raise SystemExit(0 if not regression_keys else 1)
