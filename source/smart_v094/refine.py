from fontTools.ttLib import TTFont
f=TTFont('first.ttf',recalcTimestamp=False)
gly=f['glyf'];m=f['hmtx'];s=f['GPOS'].table.LookupList.Lookup[22].SubTable[0]
for j,delta,v in [(0,18,[20,186,-50,139,-198,227,-189,250,-54,169,24,211]),(1,54,[20,76,-78,37,-176,217,-164,244,-68,76,25,100]),(2,52,[24,130,-52,95,-202,221,-192,249,-54,134,28,156]),(3,58,[23,80,-70,26,-201,206,-191,235,-61,70,29,107])]:
 n='ink.pair'+str(j);a,b,c=gly[n].components;b.x-=delta
 coords=gly[c.glyphName].coordinates
 for i in range(6):coords[i]=b.x+v[2*i],v[2*i+1]
 gly[c.glyphName].recalcBounds(gly);m[c.glyphName]=(0,gly[c.glyphName].xMin)
 m[n]=(m[n][0]-delta,m[n][1])
 for z in s.LigatureArray.LigatureAttach[s.LigatureCoverage.glyphs.index(n)].ComponentRecord[0].LigatureAnchor:
  if z:z.XCoordinate-=delta
f.save('AkuruLuma093-Regular.ttf')
