from proof import *
from io import BytesIO
from functools import lru_cache
# Draw each shaped glyph at its HarfBuzz position so that only the ink colour changes.
f=TTFont(files[1])
for tag in ['GSUB','GPOS','GDEF']:del f[tag]
alias={g:chr(0xe000+i) for i,g in enumerate(names)}
for t in f['cmap'].tables:
 if t.isUnicode():t.cmap.update({ord(a):g for g,a in alias.items()})
b=BytesIO();f.save(b)
@lru_cache(None)
def ft(sz):return ImageFont.truetype(BytesIO(b.getvalue()),sz,layout_engine=ImageFont.Layout.BASIC)
navy='#073d40';paper='#fff8ea';green='#00796c';copper='#b74625';gold='#ffbd64';mist='#dcefe4';rule='#b5c6b9'
im=Image.new('RGB',(2480,3508),paper);d=ImageDraw.Draw(im)
def label(x,y,s,size=38,color=navy,a='lm',bold=False):
 d.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size),fill=color,anchor=a)
def word(s,cx,cy,sz,mode='plain',maximum=2150):
 r=run(s);assert not any(t[0]=='.notdef' for t in r)
 sz=min(sz,int(maximum*1000/sum(g[2] for g in r)))
 k=sz/1000;face=ft(sz);lst=[];box=[]
 for g,c,w,u,v in r:
  color=navy
  if mode=='hero':color=gold if w==0 else paper
  if mode=='join' and joins([(g,)]):color=green
  if mode=='repeat' and c==2:color=copper
  if mode=='fili' and not w:color=copper if g.endswith('.pen') else green
  x=round(sum(item[2] for item in r[:len(lst)])*k+u*k);y=round(-v*k)
  lst.append((alias[g],x,y,color))
  l,t,h,j=d.textbbox((x,y),alias[g],font=face,anchor='ls');box.append((l,t,h,j))
 l=min(q[0] for q in box);t=min(q[1] for q in box);h=max(q[2] for q in box);j=max(q[3] for q in box)
 ox=cx-(h+l)//2;oy=cy-(j+t)//2
 print(s,sz,ox+l,oy+t,ox+h,oy+j)
 for a,x,y,color in lst:d.text((x+ox,y+oy),a,font=face,fill=color,anchor='ls')
def section(y,num,title,sub):
 label(142,y,num,40,copper,bold=True);label(255,y,title,48,navy,bold=True);label(2338,y,sub,36,navy,'rm')
d.rectangle((0,0,2480,935),fill=navy)
label(145,106,'A K U R U   L U M A',46,paper,bold=True)
label(2335,106,'THAANA     /     0.980',39,gold,'rm')
d.line((145,181,2335,181),fill='#618682',width=3)
word('އަކުރު ލުމާ',1240,545,826,'hero')
section(1046,'01','Joined strokes','Follow the green strokes from right to left.')
for x,s in [(680,'މިނިވަންކަން'),(1800,'ސަމާލުކަން')]:
 assert joins(run(s))==2
 word(s,x,1306,411,'join',1000)
for x,s in zip([482,1240,1998],['ގުޅުން','ފިލި','މަންމަ']):word(s,x,1685,346,'join',630)
d.rectangle((0,1920,2480,2480),fill=mist)
section(2023,'02','Same akuru, different strokes','The middle letter and its fili both change.')
for x,s in zip([485,1240,1995],['ނަ','ކު','ލި']):
 r=run(s*3);assert r[2][0].endswith('.pen') and r[3][0].endswith('.hand')
 word(s*3,x,2267,435,'repeat',645)
section(2590,'03','Fili in close-up','Compare the green and orange marks.')
for x,m in zip([363,800,1240,1680,2117],'ަްިުެ'):
 s=('މ'+m)*2
 assert run(s)[0][0].endswith('.pen')
 word(s,x,2870,453,'fili',380)
d.line((145,3130,2335,3130),fill=rule,width=3)
word('ދެ އަކުރު ގުޅުމުން ފިލިތައް ބަހައްޓާ ތަނަށްވެސް ސަމާލުކަން ދޭން ޖެހެއެވެ.',1240,3302,140)
im.save('Akuru-Luma-098-Showcase-A4.png',dpi=(300,300))
