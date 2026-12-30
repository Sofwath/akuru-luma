import prevplan
from check import *
from collections import Counter,defaultdict
from oldplan import plan
from lastplan import plan as extra
prior={x[0] for x in plan+extra+prevplan.plan}|set('ކރ ލޔ ތނ ފނ ގއ ނއ މނ މއ މގ މހ'.split())
sep=set('ދވ ވހ ހރ ރއ އޖ ޖގ އނ ނމ'.split())
pairs=defaultdict(Counter)
if __name__=="__main__":
 for word in open('article.txt').read().split():
  r=run(word,0)
  free={cl for g,cl,w,*_ in r if w and not joins([(g,)])}
  for i in sorted(free):
   if i+2 not in free or i+3>=len(word):continue
   s=word[i:i+4]
   if all('ަ'<=c<='ް' for c in s[1::2]):pairs[s[::2]][s]+=1
 for pair,d in sorted(pairs.items(),key=lambda a:-a[1].total()):
  print(pair,d.total(),*d,'prior' if pair in prior else 'separate' if pair in sep else 'repeat' if pair[0]==pair[1] else '')
