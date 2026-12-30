import prevplan
import lastplan
from plan import contexts
import oldplan
from plan import plan
from audit import *
from itertools import product
marks=[chr(i) for i in range(0x7a6,0x7b1)]
def hit(r):
 boxes=[]
 for n,cl,adv,x,y in r:
  z,xx,yy=crop(n);x+=xx;y=yy-y
  for b,l,t in boxes:
   x0=max(l,x);x1=min(l+b.shape[1],x+z.shape[1]);y0=max(t,y);y1=min(t+b.shape[0],y+z.shape[0])
   if x1>x0 and y1>y0 and (z[y0-y:y1-y,x0-x:x1-x]&b[y0-t:y1-t,x0-l:x1-l]).any():return True
  boxes.append((z,x,y))
 return False
for pair in [v[0] for v in plan+oldplan.plan+lastplan.plan+prevplan.plan]+['ކރ','ލޔ','ތނ','ފނ','ގއ','ނއ','މނ','މއ','މގ','މހ']:
 tested=0;bad=[]
 for x,y in product(marks,marks):
  s=pair[0]+x+pair[1]+y;r=run(s)
  if not joins(r):continue
  tested+=1
  if hit(r):bad.append(s)
 print(pair,tested,'overlaps',len(bad),bad[:8])
 assert not bad
text=open('article.txt').read()
for i in (0,1):
 r=[v for s in text.splitlines() for v in run(s,i)]
 print(files[i],joins(r),'joins',sum(t[0].endswith('.pen') for t in r),'pen marks',sum(t[0].endswith('.hand') for t in r),'hand alternates')
combinations=sum(contexts,[])
issues=[];middle=0
for a,b in product(combinations,repeat=2):
 r=run(a+b)
 if joins(run(a+b,0)):
  assert r==run(a+b,0) and joins(r)==1,(a,b,r)
  middle+=1
 else:assert joins(r)==2,(a,b,r)
 total=0;placed=[]
 for n,c,w,x,y in r:
  placed.append((n,c,w,x+total,y));total+=w
 if hit(placed):issues.append((a,b))
print('Two new adjacent joins:',len(combinations)**2,'earlier middle joins',middle,'overlaps',len(issues),issues[:6])
assert not issues
# Test both orders with every earlier active pair context.
from inventory import prior
earlier=[p[0]+x+p[1]+y for p in sorted(prior) for x,y in product(marks,marks) if joins(run(p[0]+x+p[1]+y,0))]
from curves import changes
modified={f"ink.pair{i}" for i in changes}
combinations += [s for s in earlier if run(s,0)[-1][0] in modified]
mixed=0
for a,b in product(combinations,earlier):
 for word in [a+b,b+a]:
  r=run(word);total=0;placed=[]
  assert joins(r)>=1
  for n,c,w,x,y in r:
   placed.append((n,c,w,x+total,y));total+=w
  if hit(placed):issues.append(word)
  mixed+=1
print('Mixed sequences',mixed,'overlaps',len(issues),issues[:8])
assert not issues
