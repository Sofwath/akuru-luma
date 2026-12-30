from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
import json
f=TTFont('unspaced.ttf',recalcTimestamp=False)
t=f['GPOS'].table
kern=next(a.Feature for a in t.FeatureList.FeatureRecord if a.FeatureTag=='kern')
tmp=TTFont();tmp.setGlyphOrder(f.getGlyphOrder())
marks=[n for n in f.getGlyphOrder() if n.startswith('uni07') and n.split('.')[0] in {'uni%04X'%i for i in range(0x7a6,0x7b1)}]
rules=['@vowels = ['+' '.join(marks)+'];','feature kern {']
for right,mr,left,ml,gap in json.load(open('spacing.json')):
 rules.append(f"pos {right} @vowels {mr} {left}' {gap+12} {ml};")
rules.append('} kern;')
addOpenTypeFeaturesFromString(tmp,'\n'.join(rules))
q=tmp['GPOS'].table;off=len(t.LookupList.Lookup)
for lk in q.LookupList.Lookup:
 if lk.LookupType==8:
  for st in lk.SubTable:
   assert st.Format==3
   for z in st.PosLookupRecord:z.LookupListIndex+=off
 else:assert lk.LookupType==1
 t.LookupList.Lookup.append(lk)
t.LookupList.LookupCount=len(t.LookupList.Lookup)
kern.LookupListIndex.extend(off+i for i in q.FeatureList.FeatureRecord[0].Feature.LookupListIndex)
kern.LookupCount=len(kern.LookupListIndex)
f.save('AkuruLuma097-Regular.ttf')
