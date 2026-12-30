from proof import *
from curves import changes
samples=json.load(open('samples.json'))
updated={f'ink.pair{i}' for i in changes}
ordered=sorted(samples,key=lambda k:(k not in updated,samples[k][::2]))
im=Image.new('RGB',(3400,4580),'#fffcf5');d=ImageDraw.Draw(im)
def txt(x,y,s,size,col=ink,a='lm'):d.text((x,y),s,font=latin(size),fill=col,anchor=a)
txt(100,110,'AKURU LUMA     /     58 PAIRS REVIEWED',57,teal)
txt(3300,110,'17 redrawn in purple     ·     41 retained',43,ink,'rm')
d.line((100,203,3300,203),fill=ink,width=3)
for i,g in enumerate(ordered):
 x=100+820*(i//15);y=330+276*(i%15);s=samples[g]
 assert run(s,0)[-1][0]==run(s)[-1][0]==g
 if i%15==0:
  for v in range(2):txt(x+225+345*v,272,['0.970','0.980'][v],36,teal,'mm')
 if g in updated:d.rounded_rectangle((x+402,y+4,x+738,y+264),radius=20,fill='#eadffd')
 d.line((x,y,x+738,y),fill='#c6d0ca',width=2)
 txt(x,y+118,str(i+1).zfill(2),31,teal)
 for v in range(2):d.text((x+225+345*v,y+199),s,font=dv(v,247),fill=ink,direction='rtl',anchor='ms')
txt(100,4510,'One marked example per pair     /     Default shaping',34,teal)
im.save('Akuru-Luma-098-Review.png',dpi=(300,300))
