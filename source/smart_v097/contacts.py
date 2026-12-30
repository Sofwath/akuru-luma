from geometry import *
from scipy.ndimage import label
for j in range(54):
 n='ink.pair'+str(j)
 a,b=[mask(t.glyphName,t.x,t.y) for t in gly[n].components]
 print(n,'overlap',int((a&b).sum()),'regions',label(a|b)[1])
 assert (a&b).sum()>100 and label(a|b)[1]==1
