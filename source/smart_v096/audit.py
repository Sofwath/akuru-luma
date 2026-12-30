from geometry import *
from scipy.ndimage import label
from functools import lru_cache
@lru_cache(None)
def crop(n):
 a=mask(n);y,x=np.where(a)
 return a[y.min():y.max()+1,x.min():x.max()+1],x.min(),y.min()
over=[]
for i in [*range(0x780,0x7a6),0x7b1]:
 for suffix in ['','.hand']:
  n='uni%04X'%i+suffix
  body,x,y=crop(n)
  if label(body)[1] > gly[n].numberOfContours: print('disconnected',n)
  for m in range(0x7a6,0x7b1):
   r=run((chr(i)+chr(m))*(1+int(bool(suffix))))
   assert r[1][0]==n and r[0][2]==0 and r[0][4]!=0,(n,m,r)
   a,xx,yy=crop(r[0][0]);dx=xx+r[0][3]-x;dy=yy-r[0][4]-y
   l,h=max(0,dx),min(body.shape[1],dx+a.shape[1]);u,v=max(0,dy),min(body.shape[0],dy+a.shape[0])
   if l<h and u<v:
    k=(body[u:v,l:h]&a[u-dy:v-dy,l-dx:h-dx]).sum()
    if k:over.append((n,hex(m),int(k)))
print('858 letter/mark combinations, overlaps:',len(over),over[:30])
assert not over
for word in open('article.txt').read().split():
 boxes=[];pen=0
 for n,cl,adv,ox,oy in run(word):
  a,x,y=crop(n);x+=pen+ox;y-=oy;pen+=adv
  for b,xx,yy,other in boxes:
   l=max(x,xx);h=min(x+a.shape[1],xx+b.shape[1]);u=max(y,yy);v=min(y+a.shape[0],yy+b.shape[0])
   if l<h and u<v:
    k=(a[u-y:v-y,l-x:h-x]&b[u-yy:v-yy,l-xx:h-xx]).sum()
    if k:over.append((word,n,other,int(k)))
  boxes.append((a,x,y,n))
print('Article overlaps',len(over),over[:10])
assert not over

