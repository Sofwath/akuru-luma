from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from plan import plan
import array
f=TTFont('skeleton.ttf',recalcTimestamp=False);gly=f['glyf'];m=f['hmtx']
# Replace only the exit portion of the original contour. The turn and
# landing are individually controlled for each receiving stroke.
from curves import changes
for i,(start,pts) in changes.items():
 n=gly['ink.pair'+str(i)].components[1].glyphName
 g=gly[n]
 for k,pt in enumerate(pts):g.coordinates[start+k]=pt
 g.recalcBounds(gly);m[n]=(m[n][0],g.xMin)
cuts={'ދ':(9,15),'އ':(11,17),'ރ':(11,17),'ކ':(5,11),'ސ':(7,13),'ތ':(11,17)}
paths=[
 [(93,110),(10,96),(-73,82),(-180,226),(-165,243),(-59,113),(11,128),(55,138)],
 [(96,113),(14,99),(-74,84),(-141,208),(-127,224),(-54,116),(16,131),(60,143)],
 [(106,179),(21,153),(-67,126),(-197,233),(-180,249),(-58,160),(9,192),(54,216)],
 [(97,138),(15,120),(-64,103),(-144,239),(-129,255),(-47,133),(13,154),(55,168)],
 [(118,189),(31,166),(-49,145),(-151,244),(-137,260),(-51,176),(10,201),(49,218)],
 [(104,300),(41,228),(-29,148),(-122,204),(-109,222),(-46,187),(-17,229),(-6,246)],
 [(103,300),(42,227),(-29,142),(-167,242),(-152,259),(-46,178),(-16,227),(-4,248)],
 [(102,301),(41,227),(-28,143),(-148,234),(-135,251),(-41,184),(-15,228),(-4,246)],
 [(79,120),(14,117),(-67,113),(-131,225),(-117,242),(-56,147),(12,152),(52,156)]]
assert len(plan)==len(paths)
for j,((pair,_,_,dx),seg) in enumerate(zip(plan,paths)):
 n='exit98.'+str(j);g=gly[n];u,w=cuts[pair[0]]
 coords=list(g.coordinates);flags=list(g.flags)
 g.coordinates=GlyphCoordinates(coords[:u]+seg+coords[w:])
 g.flags=array.array('B',flags[:u]+[0,1,0,1,1,0,1,0]+flags[w:])
 g.endPtsOfContours=[v+len(seg)-(w-u) for v in g.endPtsOfContours]
 g.recalcBounds(gly);m[n]=(m[n][0],g.xMin)
# Room for the overhanging Dhaalu when preceded by Baa.
for n in ['ink.pair54','ink.pair55']:m[n]=(m[n][0]+36,m[n][1])
f.save('unspaced.ttf')
