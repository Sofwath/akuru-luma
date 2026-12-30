from audit import *
from itertools import product
marks=[chr(i) for i in range(0x7a6,0x7b1)]
def hit(r):
 boxes=[]
 for n,cl,adv,x,y in r:
  z,xx,yy=crop(n);x+=xx;y=yy-y
  for b,l,t in boxes:
   x0=max(l,x);x1=min(l+b.shape[1],x+z.shape[1]);y0=max(t,y);y1=min(t+b.shape[0],y+z.shape[0])
   if x1>x0 and y1>y0 and (z[y0-y:y1-y,x0-x:x1-x]&b[y0-t:y1-t,x0-l:x1-l]).any():return True
  boxes.append((z,x,y))
 return False
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from collections import defaultdict
def move(g,x):return (*g[:3],g[3]+x,g[4])
cfg=defaultdict(list);fo=TTFont(files[1],recalcTimestamp=False)
s=fo['GPOS'].table.LookupList.Lookup[22].SubTable[0]
for name,att in zip(s.LigatureCoverage.glyphs,s.LigatureArray.LigatureAttach):
 if not name.startswith('conn.lig.') or not name.endswith('f'):continue
 for i,j in product(range(11),repeat=2):
  def place(idx,part):
   n='uni%04X'%(0x7a6+idx)+('.pen' if part else '')
   mr=s.MarkArray.MarkRecord[s.MarkCoverage.glyphs.index(n)];a=att.ComponentRecord[part].LigatureAnchor[mr.Class];b=mr.MarkAnchor
   return (n,0,0,a.XCoordinate-b.XCoordinate,a.YCoordinate-b.YCoordinate)
  a,b=place(i,0),place(j,1)
  if not hit([a,b]):continue
  for d in range(12,240,6):
   if not hit([move(a,d-6),move(b,6-d)]) and not hit([move(a,d),move(b,-d)]):break
  else:raise ValueError((name,i,j))
  cfg[a[0],b[0],d].append(name)
print('adjustments',sum(map(len,cfg.values())),max(k[2] for k in cfg))
rules=['feature mark {']
for (a,b,d),ns in cfg.items():
 rules.append("pos ["+' '.join(ns)+f"] {a}' <{d} 0 0 0> {b};")
 rules.append("pos ["+' '.join(ns)+f"] {a} {b}' <{-d} 0 0 0>;")
rules.append('} mark;')
tmp=TTFont();tmp.setGlyphOrder(names)
addOpenTypeFeaturesFromString(tmp,'\n'.join(rules))
p=fo['GPOS'].table;q=tmp['GPOS'].table;offset=len(p.LookupList.Lookup)
for lookup in q.LookupList.Lookup:
 for sub in lookup.SubTable:
  if lookup.LookupType==8:
   assert sub.Format==3
   for z in sub.PosLookupRecord:z.LookupListIndex+=offset
 p.LookupList.Lookup.append(lookup)
p.LookupList.LookupCount=len(p.LookupList.Lookup)
k=next(x.Feature for x in p.FeatureList.FeatureRecord if x.FeatureTag=='mark')
k.LookupListIndex.extend(offset+i for i in q.FeatureList.FeatureRecord[0].Feature.LookupListIndex);k.LookupCount=len(k.LookupListIndex)
fo.save('corrected.ttf')
