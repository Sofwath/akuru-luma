from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from copy import deepcopy
from fontTools.ttLib.tables import otTables as ot
import hashlib
src='AkuruLuma095-Regular.ttf'
assert hashlib.sha256(open(src,'rb').read()).hexdigest()=='73810abc5ad55f85bee84921cd6058a7ccc501916893a3bcc67a1a5dd1eac127'
f=TTFont(src,recalcTimestamp=False);gly=f['glyf'];met=f['hmtx']
for n in f['name'].names:
 if n.nameID in (1,3,4,5,6,16,18,21):
  n.string=n.toUnicode().replace('095','096').replace('0.950','0.960').encode(n.getEncoding())
f['head'].fontRevision=.96
tag=f.getBestCmap()
nm=lambda c:tag[ord(c)]
base,lig=[f['GPOS'].table.LookupList.Lookup[i].SubTable[0] for i in (21,22)]
from plan import plan
def cls(chars):return '['+' '.join(map(nm,chars))+']'
defs=[];rules=[]
for j,(pair,ma,mb,dx) in enumerate(plan):
 a,b=map(nm,pair);n='ink.pair'+str(18+j)
 l=54;dx+=l
 right='exit96.'+str(j);gly[right]=deepcopy(gly[a]);met[right]=met[a]
 p=TTGlyphPen(gly)
 for component,x in [(b,l),(right,dx)]:p.addComponent(component,(1,0,0,1,x,0))
 g=p.glyph();g.recalcBounds(gly);gly[n]=g;met[n]=dx+met[a][0]+50,g.xMin
 f['GDEF'].table.GlyphClassDef.classDefs[n]=2
 att=deepcopy(lig.LigatureArray.LigatureAttach[0])
 for c,letter,shift in zip(att.ComponentRecord,[a,b],[dx,l]):
  c.LigatureAnchor=deepcopy(base.BaseArray.BaseRecord[base.BaseCoverage.glyphs.index(letter)].BaseAnchor)
  for anchor in c.LigatureAnchor:
   if anchor:anchor.XCoordinate+=shift
 lig.LigatureCoverage.glyphs.append(n);lig.LigatureArray.LigatureAttach.append(att);lig.LigatureArray.LigatureCount+=1
 aa=f'[{a} {a}.hand]';bb=f'[{b} {b}.hand]'
 defs.append(f'lookup Fuse{j} {{ lookupflag IgnoreMarks; sub {aa} {bb} by {n}; }} Fuse{j};')
 rules.append(f"sub {aa}' lookup Fuse{j} {cls(ma)} {bb} {cls(mb)};")
f.setGlyphOrder(list(gly.glyphOrder))
tmp=TTFont();tmp.setGlyphOrder(f.getGlyphOrder())
addOpenTypeFeaturesFromString(tmp,'\n'.join(defs+['feature calt {']+rules+['} calt;']))
q=tmp['GSUB'].table;t=f['GSUB'].table;off=len(t.LookupList.Lookup)
c=next(e.Feature for e in t.FeatureList.FeatureRecord if e.FeatureTag=='calt')
assert c.LookupListIndex[-1]==57
pen=t.LookupList.Lookup[57]
for st in pen.SubTable:
 for cov in st.BacktrackCoverage:
  if 'ink.pair0' in cov.glyphs:cov.glyphs.extend(['ink.pair'+str(i+18) for i in range(len(plan))])
for lk in q.LookupList.Lookup:
 if lk.LookupType==6:
  for st in lk.SubTable:
   assert st.Format==3
   for z in st.SubstLookupRecord:z.LookupListIndex+=off
 t.LookupList.Lookup.append(lk)
assert q.FeatureList.FeatureRecord[0].Feature.LookupListIndex==[len(plan)]
t.LookupList.Lookup[57],t.LookupList.Lookup[-1]=t.LookupList.Lookup[-1],pen
t.LookupList.LookupCount=len(t.LookupList.Lookup)
c.LookupListIndex.append(len(t.LookupList.Lookup)-1);c.LookupCount=len(c.LookupListIndex)
f.save('skeleton.ttf')
