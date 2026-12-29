#!/usr/bin/env python3
"""Check every mark combination directly on all sixteen final ligature forms."""
from collision_geometry import Face, ROOT
from collections import Counter
import json, math
old=Face(ROOT/'fonts/0.7/AkuruLuma07-Regular.ttf')
new=Face(ROOT/'fonts/0.7.1/AkuruLuma071-Regular.ttf')
records=json.loads((ROOT/'fonts/0.7.1/build-metadata.json').read_text())['designs']
sets=[]
for f in (old,new):
 attach={};marks={}
 for l in f.tt['GPOS'].table.LookupList.Lookup:
  for w in l.SubTable:
   t=getattr(w,'ExtSubTable',w)
   if hasattr(t,'LigatureCoverage'):
    attach.update(dict(zip(t.LigatureCoverage.glyphs,t.LigatureArray.LigatureAttach)))
    marks.update(dict(zip(t.MarkCoverage.glyphs,t.MarkArray.MarkRecord)))
 sets.append((attach,marks))
counts=Counter();regressions=[];min_bridge=math.inf
for n in [n for n in old.names if n.startswith('conn.lig.') and not n.endswith('f')]:
 for cp1 in range(0x7a6,0x7b1):
  for cp2 in range(0x7a6,0x7b1):
   obs=[]
   for fi,f in enumerate((old,new)):
    attach,marks=sets[fi];mks=[]
    for i,cp in enumerate((cp1,cp2)):
     mn=f.cmap[cp];m=marks[mn];a=attach[n].ComponentRecord[i].LigatureAnchor[m.Class]
     mks.append((mn,a.XCoordinate-m.MarkAnchor.XCoordinate,a.YCoordinate-m.MarkAnchor.YCoordinate))
    parts=[(c.glyphName,c.x,c.y)for c in f.tt['glyf'][n].components]
    rows=[('mark_mark',mks[0],mks[1])]
    for mi,m in enumerate(mks):
     for pi,p in enumerate(parts):rows.append((f'mark{mi}_'+('receiver'if pi==0 else'meemu'if pi==1 else'bridge'),m,p))
    obs.append({k:f.geometry(m,p)for k,m,p in rows})
   for category,g1 in obs[1].items():
    g0=obs[0].get(category,(math.inf,0,None));counts[category+'_compared']+=1
    if g0[1]:counts[category+'_old_overlap']+=1
    if g1[1]:counts[category+'_new_overlap']+=1
    if 'bridge'in category:min_bridge=min(min_bridge,g1[0])
    if g1[1] and not g0[1]:
     counts[category+'_new_collision']+=1;regressions.append([n,hex(cp1),hex(cp2),category,g0,g1])
report={'pass':not regressions,'old_sha256':old.hash,'new_sha256':new.hash,'records':records,'cases':1936,'counts':dict(counts),'new_collisions':regressions,'minimum_bridge_fili_bbox_clearance':min_bridge}
(ROOT/'fonts/0.7.1/collision-component-validation.json').write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items()if k!='records'},indent=2))

raise SystemExit(0 if not regressions else 1)
