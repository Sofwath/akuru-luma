from inventory import *
from proof import *
from itertools import product
marks='ަިެުްާީޫޭޮޯ'
samples={}
for p in sorted(prior):
 for a,b in product(marks,repeat=2):
  s=p[0]+a+p[1]+b
  if joins(run(s,0)):
   samples[run(s,0)[-1][0]]=s;break
assert len(samples)==58
def key(g):return int(g[8:])+4 if g.startswith('ink.pair') else int(g.split('_')[1][:4],16)-2100
im=Image.new('RGB',(1200,1480),'white');d=ImageDraw.Draw(im)
for i,g in enumerate(sorted(samples,key=key)):
 x=i%6*200;y=i//6*148
 d.text((x+7,y+10),g[8:] if g.startswith('ink') else 'M',font=latin(17),fill=teal)
 d.text((x+103,y+109),samples[g],font=dv(0,153),anchor='ms',direction='rtl',fill=ink)
im.save('review.png')
json.dump(samples,open('samples.json','w'),ensure_ascii=False)
