from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from copy import deepcopy
from fontTools.ttLib.tables import otTables as ot
import hashlib
src='AkuruLuma092-Regular.ttf'
assert hashlib.sha256(open(src,'rb').read()).hexdigest()=='27acdfb333b43cfcaefed68cd7e6a6dfa35ed2da016645beeb478227bac0cc56'
f=TTFont(src,recalcTimestamp=False);gly=f['glyf'];met=f['hmtx']
for n in f['name'].names:
 if n.nameID in (1,3,4,5,6,16,18,21):
  n.string=n.toUnicode().replace('092','093').replace('0.920','0.930').encode(n.getEncoding())
f['head'].fontRevision=.93
tag=f.getBestCmap()
nm=lambda c:tag[ord(c)]
base,lig=[f['GPOS'].table.LookupList.Lookup[i].SubTable[0] for i in (21,22)]
def add(n,p,width):
 g=p.glyph();g.recalcBounds(gly);gly[n]=g;met[n]=width,g.xMin
# right-hand exit, intermediate control points and left-hand landing
pairs=[
 ('ކރ',398,(12,188, -60,134, -192,226, -183,247, -67,166, 18,207),'ު','ުެާަ'),
 ('ލޔ',388,(14,77, -61,37, -181,206, -168,226, -64,79, 22,97),'ި','ާެު'),
 ('ތނ',420,(19,133, -75,92, -206,214, -194,233, -65,126, 24,155),'ާުަ','ަް'),
 ('ފނ',410,(16,81, -82,24, -215,194, -200,216, -82,68, 21,101),'ޮެަ','ް'),
 ('ގއ',340,(14,181, -37,145, -109,212, -93,234, -39,180, 19,205),'ަ','ިެ'),
 ('ނއ',338,(14,125, -58,76, -112,198, -96,221, -48,122, 21,145),'ަާެ','ިުެ')]
def cls(chars):return '['+' '.join(map(nm,chars))+']'
defs=[];rules=[]
for j,(pair,dx,v,ma,mb) in enumerate(pairs):
 a,b=map(nm,pair);stroke='ink.link'+str(j);n='ink.pair'+str(j)
 l=48;dx+=l
 p=TTGlyphPen(None);pt=lambda i:(dx+v[i],v[i+1])
 p.moveTo(pt(0));p.qCurveTo(pt(2),pt(4));p.lineTo(pt(6));p.qCurveTo(pt(8),pt(10));p.closePath()
 add(stroke,p,0)
 p=TTGlyphPen(gly)
 for component,x in [(b,l),(a,dx),(stroke,0)]:p.addComponent(component,(1,0,0,1,x,0))
 add(n,p,dx+met[a][0]+42)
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
for lk in q.LookupList.Lookup:
 if lk.LookupType==6:
  for s in lk.SubTable:
   assert s.Format==3
   for z in s.SubstLookupRecord:z.LookupListIndex+=off
 t.LookupList.Lookup.append(lk)
t.LookupList.LookupCount=len(t.LookupList.Lookup)
c=next(e.Feature for e in t.FeatureList.FeatureRecord if e.FeatureTag=='calt')
c.LookupListIndex.extend(off+i for i in q.FeatureList.FeatureRecord[0].Feature.LookupListIndex);c.LookupCount=len(c.LookupListIndex)
f.save('AkuruLuma093-Regular.ttf')
