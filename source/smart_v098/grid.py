from proof import *
from plan import plan
from curves import changes
originals=json.load(open("samples.json"))
samples=[p[0]+a[0]+p[1]+b[0] for p,a,b,_ in plan]+[originals[f"ink.pair{i}"] for i in sorted(changes)]
im=Image.new('RGB',(3080,3160),'#fbf9f3');d=ImageDraw.Draw(im)
d.text((90,65),'Akuru Luma    /    01–09   New joins       10–26   Redrawn joins',font=latin(58),fill=ink)
for col in range(3):
 for v in range(2):
  d.text((390+col*1000+v*480,200),['0.970','0.980'][v],font=latin(40),fill=teal,anchor='ms')
for i,s in enumerate(samples):
 x=80+(i//9)*1000;y=250+(i%9)*318
 d.line((x,y,x+910,y),fill='#c5c7bc',width=2)
 d.text((x,y+50),str(i+1).zfill(2),font=latin(30),fill=teal)
 for v in range(2):d.text((x+310+v*480,y+237),s,font=dv(v,264),fill=ink,direction='rtl',anchor='ms')
 print(s,run(s)[-1][0])
im.save('Akuru-Luma-098-Joins.png')
