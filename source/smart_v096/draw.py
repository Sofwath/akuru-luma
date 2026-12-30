from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from plan import plan
import array
f=TTFont('skeleton.ttf',recalcTimestamp=False);gly=f['glyf'];m=f['hmtx']
# Replace only the exit portion of the original contour. The turn and
# landing are individually controlled for each receiving stroke.
cuts={'ހ':(5,11),'ވ':(5,11),'ށ':(7,13),'ދ':(9,15),'ކ':(5,11),'ތ':(11,17),'ފ':(7,13),'ލ':(9,15),'ގ':(11,15),'ނ':(9,15)}
paths=[
 [(38,134),(-10,147),(-55,159),(-134,217),(-123,237),(-53,193),(-8,201),(30,213)],
 [(103,168),(25,151),(-38,137),(-83,186),(-69,205),(-25,175),(14,188),(61,204)],
 [(105,167),(27,151),(-48,135),(-202,228),(-188,250),(-49,171),(8,190),(51,204)],
 [(95,164),(19,150),(-65,135),(-197,234),(-183,255),(-68,174),(4,189),(46,202)],
 [(108,148),(23,126),(-52,107),(-120,229),(-105,248),(-39,139),(13,166),(71,196)],
 [(118,189),(36,164),(-16,148),(-72,222),(-55,238),(-16,184),(27,204),(63,219)],
 [(76,116),(16,114),(-42,112),(-80,178),(-67,197),(-29,148),(18,154),(58,160)],
 [(114,92),(37,69),(-51,43),(-133,218),(-117,239),(-29,90),(27,111),(70,127)],
 [(90,107),(17,82),(-50,59),(-86,177),(-72,195),(-37,102),(8,118),(62,139)],
 [(124,114),(45,71),(-38,26),(-124,226),(-108,246),(-29,86),(20,101),(63,117)],
 [(77,117),(21,113),(-47,109),(-148,231),(-134,251),(-40,141),(16,152),(53,159)],
 [(129,105),(37,65),(-55,25),(-174,231),(-157,252),(-38,81),(20,101),(69,118)]]
assert len(plan)==len(paths)
for j,((pair,_,_,dx),seg) in enumerate(zip(plan,paths)):
 n='exit96.'+str(j);g=gly[n];u,w=cuts[pair[0]]
 coords=list(g.coordinates);flags=list(g.flags)
 g.coordinates=GlyphCoordinates(coords[:u]+seg+coords[w:])
 g.flags=array.array('B',flags[:u]+[0,1,0,1,1,0,1,0]+flags[w:])
 g.endPtsOfContours=[v+len(seg)-(w-u) for v in g.endPtsOfContours]
 g.recalcBounds(gly);m[n]=(m[n][0],g.xMin)
f.save('AkuruLuma096-Regular.ttf')
