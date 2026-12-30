from draftgeometry import *
from scipy.ndimage import maximum_filter1d
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from itertools import groupby
f=TTFont('draft.ttf',recalcTimestamp=False)
# At 1000 ppem calculate the clearance of the two facing edges on each scanline.
bases=[n for n in names if n.startswith('uni07') and len(n.split('.')[0])==7 and (0x780<=int(n[3:7],16)<=0x7a5 or n[3:7]=='07B1') and (len(n)==7 or n.endswith('.hand'))]
ligs=[n for n in names if n.startswith('conn.lig.')]
faces={}
for n in bases+ligs:
 a=mask(n);valid=a.any(axis=1)
 left=np.where(valid,a.argmax(axis=1)-200,5000)
 right=np.where(valid,999-a[:,::-1].argmax(axis=1),-5000)
 faces[n]=left,maximum_filter1d(right,11)-f['hmtx'][n][0]
adj={}
for n in faces:
 for m in faces:
  if n in ligs and m in ligs:continue
  d=int((faces[m][1]-faces[n][0]).max())+12
  if d>0:adj[n,m]=12*((d+11)//12)
print(len(bases),len(adj),max(adj.values()))
# Optional corrections for marked clusters measured from shaped text.
import os,json
if os.path.exists('extra.json'):
 for a,b,v in json.load(open('extra.json')):
  adj[a,b]=adj.get((a,b),0)+v
rules=['feature kern {','lookupflag IgnoreMarks;']
for n in faces:
 for d in sorted({v for (a,b),v in adj.items() if a==n}):
  ms=[m for m in faces if adj.get((n,m))==d]
  rules.append("pos "+n+" ["+" ".join(ms)+"]' "+str(d)+";")
rules.append('} kern;')
tmp=TTFont();tmp.setGlyphOrder(names)
addOpenTypeFeaturesFromString(tmp,'\n'.join(rules))
p=f['GPOS'].table;q=tmp['GPOS'].table;offset=len(p.LookupList.Lookup)
for lookup in q.LookupList.Lookup:
 for s in lookup.SubTable:
  if lookup.LookupType==8:
   assert s.Format==3
   for r in s.PosLookupRecord:r.LookupListIndex+=offset
 p.LookupList.Lookup.append(lookup)
p.LookupList.LookupCount=len(p.LookupList.Lookup)
k=next(x.Feature for x in p.FeatureList.FeatureRecord if x.FeatureTag=='kern')
k.LookupListIndex.extend(offset+i for i in q.FeatureList.FeatureRecord[0].Feature.LookupListIndex);k.LookupCount=len(k.LookupListIndex)
f.save('AkuruLuma092-Regular.ttf')
