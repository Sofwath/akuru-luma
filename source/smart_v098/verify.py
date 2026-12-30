import prevplan
import lastplan
from plan import contexts
import oldplan
from check import *
from plan import plan
from itertools import product
from collections import Counter
marks=list(map(chr,range(0x7a6,0x7b1)))
new={p:(a,b) for p,a,b,_ in plan}
old=[v[0] for v in oldplan.plan+lastplan.plan+prevplan.plan]+['ކރ','ލޔ','ތނ','ފނ','ގއ','ނއ','މނ','މއ','މގ','މހ']
tested=blocked=active=0
for p in list(new)+old:
 for a,b in product(marks,marks):
  s=p[0]+a+p[1]+b;r=run(s);tested+=1
  assert sum(x[2]==0 for x in r)==2 and all(x[0]!='.notdef' for x in r)
  if p in new:
   assert joins(r)==int(s in sum(contexts,[]))
  else:assert r==run(s,0),(s,r,run(s,0))
  if joins(r):
   active+=1
   assert r[0][0].split('.')[0]=='uni%04X'%ord(b) and r[1][0].split('.')[0]=='uni%04X'%ord(a)
   assert r[1][3]>r[0][3],(s,r)
   for gap in [' ','،','\u200c','.','\n']:
    assert not joins(run(s[:2]+gap+s[2:]));blocked+=1
for s in ['ދިވެހިރާއްޖެގެ','އެންމެ']:
 assert run(s,0)==run(s) and not joins(run(s))
print('Pair cases',tested,'activated',active,'blocked at boundaries',blocked)
newnames={f'ink.pair{i+54}':p for i,p in enumerate(new)}
counts=Counter()
for s in open('article.txt').read().splitlines():
 x,y=run(s,0),run(s)
 assert Counter((c,g) for g,c,*_ in x if joins([(g,)]))==Counter((c,g) for g,c,*_ in y if joins([(g,)]) and g not in newnames)
 counts.update(newnames[g] for g,*_ in y if g in newnames)
print('New contacts in specimen',counts)
from curves import changes
assert set(counts)==set(new)
baseline,final=[TTFont(s)['glyf'] for s in files]
different=set()
for j in range(54):
 name='ink.pair'+str(j)
 if baseline[name].getCoordinates(baseline)[0]!=final[name].getCoordinates(final)[0]:different.add(j)
assert different==set(changes)
print('Verified actual redraws',len(different),'New pairs present',len(counts))
