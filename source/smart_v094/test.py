from check import *
metrics=TTFont(files[1])["hmtx"]
from itertools import product
marks=list(map(chr,range(0x7a6,0x7b1)))
pairs='ނއގހ'
def width(r):return sum(x[2] for x in r)
for l,a,b in product(pairs,marks,marks):
 s='މ'+a+l+b
 x,y=run(s,0),run(s)
 assert joins(y)==1 and len(y)==3 and [v[:2] for v in x]==[(v[0].removesuffix(".pen"),v[1]) for v in y]
 assert x[0][4]==y[0][4] and x[1][4]==y[1][4] and y[1][3]-x[1][3]==x[0][3]-y[0][3] and y[1][3]>=x[1][3]
for l,r,a,b in product(pairs,pairs,marks,marks):
 s='މ'+a+l+b;t='މ'+a+r+b
 z=run(s+t);assert joins(z)==2 and z[2][2]==metrics[z[2][0]][0]+44 and z[5][2]==metrics[z[5][0]][0],(s+t,z)
for l in pairs:
 for c in [' ','،','.','\u200c','\n']:
  assert not joins(run('މަ'+c+l+'ަ'))
changed=0
for l,a,b in product(map(chr,range(0x780,0x798)),marks,marks):
 s=l+a+l+b
 x,y=run(s,0),run(s)
 assert len(y)==4 and all(t[0]!='.notdef' for t in y)
 changed+=x!=y
print('484 marked pairs, 1936 adjacent pairs, 20 boundaries, 2904 repeated consonants passed. Changed repeated cases:',changed)
paras=json.load(open('news.json'))['paragraphs']*4
for i in range(2):
 times=[]
 for j in range(12):
  start=time.perf_counter()
  for s in paras:run(s,i)
  times.append((time.perf_counter()-start)*1000)
 print(files[i],hashlib.sha256(open(files[i],'rb').read()).hexdigest(),round(statistics.median(times),2),'ms median for 356 words, includes Python extraction')
cc=[chr(x) for x in [*range(0x780,0x7a6),0x7b1]]
seen=set()
for a,b,m in product(cc,cc,marks):
 r=run(a+m+b+m)
 assert not any(g=='.notdef' for g,*_ in r)
 assert sum(adv==0 for g,c,adv,x,y in r)==2
 if a==b:
  assert r[1][0].endswith('.hand'),(a,b,r)
  seen.add(r[1][0])
assert len(seen)==39
print('16,731 marked sequences, 39 alternate forms reached')

for l,m in product(cc,marks):
 s=(l+m)*3
 r=run(s)
 assert len(r)==6 and r==run(s)
 assert r[0][0]==r[4][0] and r[2][0]==r[4][0]+'.pen',(s,r)
 assert r[1][0]==r[5][0] and r[3][0]==r[5][0]+'.hand',(s,r)
print('429 repeated letter and fili triples passed')
