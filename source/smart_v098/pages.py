from proof import *
title,*paras=open('article.txt').read().strip().splitlines()
from plan import plan
from collections import Counter
from curves import changes
redrawn={f"ink.pair{i}" for i in changes}
lilac="#d7c3fc"
new={f'ink.pair{i+54}' for i in range(len(plan))}
old='#ace1d7';marks='#ffca63';paper='#fffcf5';line='#d3d6cc'
def width(s,i):return sum(g[2] for g in run(s,i))
def layout(size):
 out=[]
 for p in paras:
  words=p.split();w=[]
  for word in words:
   if max(width(' '.join(w+[word]),i) for i in (0,1))*size>2090000:
    out.append((w,0));w=[]
   w.append(word)
  if len(w)<4 and out and not out[-1][1]:
   while len(w)<5 and len(out[-1][0])>6:w.insert(0,out[-1][0].pop())
  out.append((w,1))
 return out
for size in range(112,70,-1):
 lines=layout(size)
 if (len(lines)-1)*size*1.42+6*37<2150:break
print('size',size,'lines',len(lines))
spread=Image.new('RGB',(5010,3508),'#a6aba8')
for i,marked in [(0,False),(1,False),(1,True)]:
 im=Image.new('RGB',(2480,3508),paper);d=ImageDraw.Draw(im);count=Counter()
 def label(x,y,s,sz,fill=teal,anchor='lm'):d.text((x,y),s,font=latin(sz),fill=fill,anchor=anchor)
 def typeset(s,right,y,sz,highlight):
  r=run(s,i);font=dv(i,sz)
  assert not any(x[0]=='.notdef' for x in r)
  advance=d.textlength(s,font=font,direction='rtl')
  k=advance/sum(z[2] for z in r);x=right-advance
  assert x>125,(s,x)
  before={cl:g for g,cl,adv,_,_ in run(s,0) if adv}
  for g,cl,adv,_,_ in r:
   if g.startswith(('ink.pair','conn.lig.')):
    assert (before[cl]!=g)==(g in new)
    count[g]+=1
    if highlight:
     d.rounded_rectangle((x+1,y-.84*sz,x+adv*k-1,y+.21*sz),radius=12,fill=marks if g in new else lilac if g in redrawn else old)
   x+=adv*k
  d.text((right,y),s,font=font,anchor='rs',direction='rtl',fill=ink)
 label(155,128,'AKURU LUMA    /    '+['0.970','0.980'][i],42)
 label(2320,128,'JOINING STUDY     /     THAANA',34,anchor='rm')
 d.line((155,205,2320,205),fill=line,width=3)
 typeset(title,2300,426,158,marked)
 y=615
 for words,end in lines:
  typeset(' '.join(words),2300,round(y),size,marked)
  y+=(2130-6*37)/(len(lines)-1)+end*37
 print(i,marked,sum(count.values()),len(count))
 added=sum(count[g] for g in new);refined=sum(count[g] for g in redrawn)
 assert sum(count.values())-added==184
 print('Added',added,'Redrawn',refined,'Unchanged',184-refined)
 d.line((155,2840,2320,2840),fill=line,width=3)
 if marked:
  for x,col,caption in [(155,marks,f'{added} new'),(570,lilac,f'{refined} redrawn'),(1130,old,f'{184-refined} unchanged')]:
   d.rounded_rectangle((x,2900,x+68,2953),radius=10,fill=col)
   label(x+92,2927,caption,41,ink)
  label(2320,2928,'0.970   →   0.980',37,anchor='rm')
  for j,s in enumerate(['ދަލު','ސިފަ','ފިލި']):
   x=510+j*720
   if j:d.line((x-360,3020,x-360,3330),fill=line,width=2)
   for v in [0,1]:
    assert joins(run(s,v))==(1 if j==2 else v)
    d.text((x-165+330*v,3210),s,font=dv(v,255),direction='rtl',anchor='ms',fill=ink if not v else teal)
   label(x,3130,'→',50,teal,'mm')
   label(x-165,3320,'Before',32,ink,'mm');label(x+165,3320,'After',32,teal,'mm')
 else:
  label(155,2960,'Original Dhivehi sample    /    Default shaping',37)
  label(2320,2960,f'{sum(count.values())} joins',37,anchor='rm')
  d.text((2300,3280),'އަކުރު ލުމާ',font=dv(i,175),anchor='rs',direction='rtl',fill=teal)
 ver=['097','098'][i]
 im.save('Akuru-Luma-'+ver+'-A4'+('-Highlighted' if marked else '')+'.png',dpi=(300,300))
 if not marked:spread.paste(im,(2530*i,0))
spread.save('Akuru-Luma-097-vs-098.png',dpi=(300,300))
