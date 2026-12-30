from check import *
from itertools import product
letters=list(map(chr,[*range(0x780,0x7a6),0x7b1]))
for i in [0,1]:
 pairs=set()
 for a,b in product(letters,letters):
  for x,y in [('ަ','ަ'),('ު','ު'),('ި','ާ'),('ޮ','ް'),('ަ','ި')]:
   if joins(run(a+x+b+y,i)):pairs.add(a+b)
 print(i,sorted(pairs))
 print('page',sum(joins(run(s,i)) for s in open('article.txt').read().splitlines()))
for s in ['އަކުރު','ލިޔާ','ތާނަ','ފޮންޓު','ގައި','ނައި']:
 print(s,run(s))
marks=list(map(chr,range(0x7a6,0x7b1)))
new=['ކރ','ލޔ','ތނ','ފނ','ގއ','ނއ']
for p in new+['މނ','މއ','މގ','މހ']:
 count=0
 for a,b in product(marks,marks):
  s=p[0]+a+p[1]+b;r=run(s)
  assert sum(x[2]==0 for x in r)==2 and all(x[0]!='.notdef' for x in r)
  if joins(r):
   count+=1
   assert r[0][0].split('.')[0]=='uni%04X'%ord(b) and r[1][0].split('.')[0]=='uni%04X'%ord(a)
   assert r[1][3]>r[0][3],(s,r)
   for gap in [' ','،','\u200c','.']:
    assert not joins(run(s[:2]+gap+s[2:]))
 print(p,count)
for s in ['ދިވެހިރާއްޖެގެ','އެންމެ']:
 assert not joins(run(s))
