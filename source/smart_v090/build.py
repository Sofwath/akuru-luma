from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from copy import deepcopy
import hashlib,math
assert hashlib.sha256(open('old.woff2','rb').read()).hexdigest()=='770e682a4671ff2546a19a99dd58f9dd689b3bed52e8fbbbd5cbc5936407fe10'
f=TTFont('old.woff2',recalcTimestamp=False);f.flavor=None
f.save('old.ttf')
for n in f['name'].names:
 if n.nameID in (1,3,4,5,6,16,18,21):
  n.string=n.toUnicode().replace('080','090').replace('0.800','0.900').replace('20261229','20261230').encode(n.getEncoding())
f['head'].fontRevision=.9
# Reuse existing hand drawings and mark tables for repeated consonants.
t=f['GSUB'].table.LookupList.Lookup
s=t[24].SubTable[0]
for g in list(s.InputCoverage[0].glyphs):
 if g in s.BacktrackCoverage[0].glyphs:continue
 c=deepcopy(s);c.InputCoverage[0].glyphs=[g];c.BacktrackCoverage[0].glyphs=[g]
 t[24].SubTable.insert(0,c)
t[24].SubTableCount=len(t[24].SubTable)
p=f['GPOS'].table
m=p.LookupList.Lookup[22].SubTable[0]
done=set()
for i,name in enumerate(m.LigatureCoverage.glyphs):
 g=f['glyf'][name];left,right,bridge=g.components
 dx={'0782':34,'0787':28,'078E':32,'0780':38}[name.split('_')[1][:4]]
 right.x+=dx
 w,b=f['hmtx'][name];f['hmtx'][name]=(w+dx,b)
 for a in m.LigatureArray.LigatureAttach[i].ComponentRecord[0].LigatureAnchor:a.XCoordinate+=dx
 if bridge.glyphName in done:continue
 done.add(bridge.glyphName)
 stroke=f['glyf'][bridge.glyphName];pts=stroke.coordinates
 lo=min(x for x,y in pts);hi=max(x for x,y in pts)
 for j,(x,y) in enumerate(pts):
  u=(x-lo)/(hi-lo);v=max(0,min(1,(u-.18)/.64))
  pts[j]=(x+round(dx*v*v*(3-2*v)),y-round((9 if j<len(pts)/2 else 14)*math.sin(math.pi*u)**2))
 stroke.recalcBounds(f['glyf'])
for n in m.LigatureCoverage.glyphs:f['glyf'][n].recalcBounds(f['glyf'])
# Adjacent joined clusters need breathing room across intervening marks.
tmp=TTFont();tmp.setGlyphOrder(f.getGlyphOrder())
addOpenTypeFeaturesFromString(tmp,'@J = ['+' '.join(m.LigatureCoverage.glyphs)+']; feature kern { lookupflag IgnoreMarks; pos @J <0 0 0 0> @J <0 0 44 0>; } kern;')
k=next(x.Feature for x in p.FeatureList.FeatureRecord if x.FeatureTag=='kern')
k.LookupListIndex.append(len(p.LookupList.Lookup));k.LookupCount+=1
p.LookupList.Lookup.append(tmp['GPOS'].table.LookupList.Lookup[0]);p.LookupList.LookupCount+=1
f.save('AkuruLuma090-Regular.ttf')
