from proof import *
title,*paras=open('article.txt').read().strip().splitlines()
def width(s,i):return sum(g[2] for g in run(s,i))
for sz in range(115,55,-1):
 lines=[]
 for p in paras:
  line=[]
  for word in p.split():
   if max(width(' '.join(line+[word]),i) for i in (0,1))*sz>2070000:
    lines.append((line,0));line=[]
   line.append(word)
  lines.append((line,1))
 if len(lines)*sz*1.38+7*37<2630:break
for j,(words,last) in enumerate(lines):
 if last and len(words)<4 and j and not lines[j-1][1]:
  while len(words)<5 and len(lines[j-1][0])>6:words.insert(0,lines[j-1][0].pop())
print(sz,len(lines))
spread=Image.new('RGB',(5020,3508),'#cbc7ba')
for i,marked in [(0,False),(1,False),(1,True)]:
 im=Image.new('RGB',(2480,3508),'#fbf9f3');d=ImageDraw.Draw(im);f=dv(i,sz)
 ver=['093','094'][i]
 d.text((180,134),'AKURU LUMA     /     0.'+ver[1:]+'0',font=latin(40),fill=teal)
 d.text((2300,134),'THAANA     /     A4 SPECIMEN',font=latin(36),fill=ink,anchor='ra')
 for y in [225,3260]:d.line((180,y,2300,y),fill='#b7bdb3',width=3)
 d.text((2290,430),title,font=dv(i,130),anchor='rs',direction='rtl',fill=ink)
 y=625;count=0
 for words,last in lines:
  s=' '.join(words);r=run(s,i);x=2280-width(s,i)*sz/1000
  assert all(g[0]!='.notdef' for g in r)
  old={a[1]:a[0] for a in run(s,0) if a[2]}
  for g,cl,adv,_,_ in r:
   if adv and g.startswith(('conn.lig','ink.pair')):
    count+=1
    if marked:d.rounded_rectangle((x,y-sz*.87,x+adv*sz/1000,y+sz*.25),8,fill='#f9deb0' if g.startswith('conn.lig') else '#abe0d5')
   x+=adv*sz/1000
  d.text((2280,round(y)),s,font=f,anchor='rs',direction='rtl',fill=ink)
  y+=(2510-6*36)/(len(lines)-1)+last*36
 d.text((180,3330),'Gold   /   Meemu joins         Green   /   refined joins' if marked else 'Original Dhivehi sample     /     Default shaping',font=latin(36),fill=teal)
 print(ver,count,y)
 im.save('Akuru-Luma-'+ver+'-A4'+('-Marked' if marked else '')+'.png',dpi=(300,300))
 if not marked:spread.paste(im,(2540*i,0))
spread.save('Akuru-Luma-093-vs-094.png',dpi=(300,300))

