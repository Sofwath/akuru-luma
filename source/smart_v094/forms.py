from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from copy import deepcopy
from math import sin,pi
import hashlib
src='AkuruLuma093-Regular.ttf'
assert hashlib.sha256(open(src,'rb').read()).hexdigest()=='8d69b001032038e90e49ff062957f68f622c2e27ba045d9197d089570f453d4a'
f=TTFont(src,recalcTimestamp=False);gly=f['glyf'];met=f['hmtx']
for n in f['name'].names:
 if n.nameID in (1,3,4,5,6,16,18,21):
  n.string=n.toUnicode().replace('093','094').replace('0.930','0.940').encode(n.getEncoding())
f['head'].fontRevision=.94
marks=['uni%04X'%i for i in range(0x7a6,0x7b1)]
def outline(*paths):
 p=TTGlyphPen(None)
 for v in paths:
  p.moveTo(v[:2])
  for i in range(2,len(v),4):p.qCurveTo(v[i:i+2],v[i+2:i+4])
  p.closePath()
 return p.glyph()
# Alternate ductus. Wider initial pressure, shorter return and a slight tilt.
alt={
0:outline([282,209,328,207,304,171,257,94,49,19,7,8,26,35,63,47,159,116,256,210,282,209]),
1:outline([239,252,273,250,253,216,180,146,33,83,5,80,17,104,92,140,206,240,220,253,239,252],
 [306,185,336,178,308,145,215,56,102,18,59,3,81,36,170,73,261,164,289,186,306,185]),
2:outline([167,-9,204,-6,188,-38,151,-100,29,-126,3,-128,19,-111,85,-83,132,-27,149,-10,167,-9]),
3:outline([226,-7,265,-6,246,-45,179,-114,33,-157,4,-159,25,-132,128,-94,201,-16,213,-7,226,-7],
 [247,-143,282,-146,249,-184,177,-254,89,-272,53,-275,77,-250,153,-220,222,-155,233,-144,247,-143]),
4:outline([182,193,252,192,232,141,189,53,47,12,4,4,23,29,97,58,147,120,169,152,107,131,59,116,76,151,102,190,182,193]),
6:outline([142,201,193,203,160,160,82,107,70,70,65,42,149,54,195,55,146,19,75,-8,22,27,-13,70,49,135,117,203,142,201]),
10:outline([151,187,221,191,218,141,215,66,88,12,12,-5,12,55,15,115,87,164,116,185,151,187],
 [65,62,71,32,139,79,184,125,153,136,118,148,74,93,62,77,65,62])}
look=f['GPOS'].table.LookupList.Lookup
for i,n in enumerate(marks):
 a=n+'.pen';g=alt.get(i,deepcopy(gly[n]))
 if i not in alt:
  for j,(x,y) in enumerate(g.coordinates):
   u=x/g.xMax;v=(y-g.yMin)/(g.yMax-g.yMin)
   g.coordinates[j]=(round(13+x*.945+16*(v-.5)),round(y*.92+8+sin(pi*2*u)*12))
 g.recalcBounds(gly);gly[a]=g;met[a]=(0,g.xMin)
 f['GDEF'].table.GlyphClassDef.classDefs[a]=3
 for idx,typ in [(21,'Mark'),(22,'Mark'),(23,'Mark1'),(23,'Mark2')]:
  s=look[idx].SubTable[0];cov=getattr(s,typ+'Coverage').glyphs;arr=getattr(s,typ+'Array')
  typ=typ.replace('Mark1','Mark');rec=getattr(arr,typ+'Record');rec.append(deepcopy(rec[cov.index(n)]));cov.append(a);setattr(arr,typ+'Count',len(rec))
f.setGlyphOrder(list(gly.glyphOrder))
def group(items):return '['+' '.join(items)+']'
hands=look[21].SubTable[0].BaseCoverage.glyphs
ligs=look[22].SubTable[0].LigatureCoverage.glyphs
fea=['@M = '+group(marks)+';','@N = '+group([n+'.pen' for n in marks])+';',
 '@H = '+group([n for n in hands if n.endswith('.hand')])+';',
 '@B = '+group(hands)+';','@L = '+group(ligs)+';',
 'feature calt {',"sub @H @M' by @N;","sub @L @M @M' by @N;"]
# Also alternate a repeated vowel over two different plain letters.
for n in marks:fea.append(f"sub {n} @B {n}' by {n}.pen;")
fea.append('} calt;')
tmp=TTFont();tmp.setGlyphOrder(f.getGlyphOrder())
addOpenTypeFeaturesFromString(tmp,'\n'.join(fea))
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
# Carry the optional colour treatment into alternate marks.
for n in marks:
 a=n+'.pen';focus=a+'.focus'
 if n+'.focus' in gly:
  f['GSUB'].table.LookupList.Lookup[34].SubTable[0].mapping[a]=n+'.focus'
f.save('marks.ttf')
