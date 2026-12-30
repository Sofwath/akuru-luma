from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from plan import plan
import array
f=TTFont('skeleton.ttf',recalcTimestamp=False);gly=f['glyf'];m=f['hmtx']
# Replace only the exit portion of the original contour. The turn and
# landing are individually controlled for each receiving stroke.
cuts={'ކ':(5,11),'ތ':(11,17),'ފ':(7,13),'ލ':(9,15),'ގ':(11,15),'ނ':(9,15)}
paths=[
 [(119,188),(26,165),(-44,146),(-168,233),(-156,254),(-60,187),(-1,203),(40,216)],
 [(124,186),(37,165),(-53,141),(-207,238),(-198,260),(-61,179),(-4,201),(44,216)],
 [(118,190),(31,163),(-50,138),(-216,218),(-201,239),(-70,179),(-6,201),(39,218)],
 [(76,116),(13,114),(-50,111),(-122,234),(-105,251),(-32,145),(16,154),(58,160)],
 [(74,117),(12,116),(-51,116),(-80,177),(-65,198),(-34,149),(18,154),(60,160)],
 [(77,117),(21,113),(-47,109),(-152,231),(-138,251),(-40,141),(16,152),(53,159)],
 [(123,93),(48,68),(-36,41),(-81,172),(-66,191),(-22,92),(33,111),(76,126)],
 [(124,114),(45,71),(-42,26),(-87,169),(-70,193),(-23,84),(20,101),(63,117)],
 [(35,135),(-6,146),(-76,151),(-189,236),(-178,254),(-69,190),(-8,203),(30,213)],
 [(131,153),(43,116),(-47,79),(-146,223),(-129,239),(-28,123),(26,151),(50,165)],
 [(122,94),(42,71),(-42,47),(-113,215),(-95,231),(-21,87),(37,112),(77,135)],
 [(129,105),(37,65),(-55,25),(-141,221),(-124,242),(-38,81),(20,101),(69,118)]]
for j,((pair,_,_,dx),seg) in enumerate(zip(plan,paths)):
 n='exit.'+str(j);g=gly[n];u,w=cuts[pair[0]]
 coords=list(g.coordinates);flags=list(g.flags)
 g.coordinates=GlyphCoordinates(coords[:u]+seg+coords[w:])
 g.flags=array.array('B',flags[:u]+[0,1,0,1,1,0,1,0]+flags[w:])
 g.endPtsOfContours=[v+len(seg)-(w-u) for v in g.endPtsOfContours]
 g.recalcBounds(gly);m[n]=(m[n][0],g.xMin)
f.save('AkuruLuma095-Regular.ttf')
