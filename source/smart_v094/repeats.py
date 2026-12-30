from proof import *
im=Image.new("RGB",(1750,1620),"#fbf9f3");d=ImageDraw.Draw(im)
d.text((85,66),"Akuru Luma   /   Repeated letters and fili",fill=ink,font=latin(50))
for i in range(2):
 x=470+810*i
 d.text((x,186),["0.930    STUDY","0.940    REFINED"][i],anchor="mm",font=latin(32),fill=teal)
 for j,s in enumerate(["ނަނަނަ","ތިތިތި","މުމުމު","ލެލެލެ","ރާރާރާ"]):
  y=247+j*260
  d.line((75,y,1675,y),fill="#ccccbe",width=2)
  d.text((x,y+204),s,font=dv(i,230),direction="rtl",anchor="ms",fill=ink)
d.text((85,1560),"Same text in both columns     /     Default OpenType shaping",font=latin(28),fill=teal)
im.save("Akuru-Luma-094-Repeats.png")
