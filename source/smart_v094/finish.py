from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
import math
f=TTFont('marks.ttf',recalcTimestamp=False);gly=f['glyf'];m=f['hmtx'];s=f['GPOS'].table.LookupList.Lookup[22].SubTable[0]
# Each join blends the right exit into a short ascending pen stroke.
spec=[19,66,68,65,21,69]
for j,delta in enumerate(spec):
 n='ink.pair'+str(j);a,b,c=gly[n].components;b.x-=delta
 # Replace the isolated terminal with a continuous return curve.
 # Components share ink only at the landing on the receiving letter.
 from copy import deepcopy
 from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
 import array
 cuts=[(5,11),(9,15),(11,17),(7,13),(11,15),(9,15)]
 bends=[
  [(121,187),(30,167),(-41,151),(-164,239),(-154,259),(-51,193),(1,202),(37,209)],
  [(131,104),(38,68),(-36,39),(-125,214),(-108,232),(-34,84),(24,104),(69,121)],
  [(81,121),(27,113),(-53,100),(-146,222),(-130,239),(-49,142),(19,154),(61,161)],
  [(129,97),(54,72),(-4,51),(-51,104),(-94,162),(-150,210),(-135,233),(-74,185),(-34,143),(2,101),(45,117),(87,135)],
  [(34,137),(-7,150),(-43,154),(-87,201),(-78,222),(-42,189),(-6,204),(23,212)],
  [(118,145),(40,115),(-23,90),(-63,166),(-51,188),(-19,125),(24,150),(52,166)]]
 right=deepcopy(gly[b.glyphName]);u,w=cuts[j];seg=bends[j]
 xy=list(right.coordinates);flags=list(right.flags)
 right.coordinates=GlyphCoordinates(xy[:u]+seg+xy[w:])
 right.flags=array.array('B',flags[:u]+[0,1]*(len(seg)//4)+[1,0]*(len(seg)//4)+flags[w:])
 right.endPtsOfContours=[t+len(seg)-(w-u) for t in right.endPtsOfContours]
 right.recalcBounds(gly);label='return.'+str(j);gly[label]=right;m[label]=(m[b.glyphName][0],right.xMin);b.glyphName=label
 gly[n].components=[a,b]
 m[n]=(m[n][0]-delta,m[n][1])
 for z in s.LigatureArray.LigatureAttach[s.LigatureCoverage.glyphs.index(n)].ComponentRecord[0].LigatureAnchor:
  if z:z.XCoordinate-=delta
# Thin the interior of each older Meemu contact without shifting its endpoints.
for n in f.getGlyphOrder():
 if n.startswith('conn.stroke.'):
  a=gly[n];pts=a.coordinates;lo=min(x for x,y in pts);hi=max(x for x,y in pts)
  for j,(x,y) in enumerate(pts):
   u=(x-lo)/(hi-lo)
   pts[j]=(x,y+round((1 if j<len(pts)/2 else -4)*math.sin(math.pi*u)**2))
  a.recalcBounds(gly)
f.setGlyphOrder(list(gly.glyphOrder))
f.save('AkuruLuma094-Regular.ttf')
