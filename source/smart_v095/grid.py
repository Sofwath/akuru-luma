from proof import *
from plan import plan
samples=['ކަށް','ކަން','ކިޔާ','ތަކު','ތައް','ތަރު','ފައި','ލައި','ގެން','ނެވެ','ފަހަ','ލުކަ']
im=Image.new('RGB',(2080,2210),'#fbf9f3');d=ImageDraw.Draw(im)
d.text((90,65),'Akuru Luma    /    Twelve new joins',font=latin(58),fill=ink)
for col in range(2):
 for v in range(2):
  d.text((390+col*1000+v*480,200),['0.940','0.950'][v],font=latin(40),fill=teal,anchor='ms')
for i,s in enumerate(samples):
 x=80+(i//6)*1000;y=250+(i%6)*318
 d.line((x,y,x+910,y),fill='#c5c7bc',width=2)
 d.text((x,y+50),str(i+1).zfill(2),font=latin(30),fill=teal)
 for v in range(2):d.text((x+310+v*480,y+237),s,font=dv(v,264),fill=ink,direction='rtl',anchor='ms')
 print(s,run(s)[-1][0])
im.save('Akuru-Luma-095-Joins.png')
