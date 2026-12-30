from check import *
from PIL import Image,ImageDraw,ImageFont
def latin(sz):return ImageFont.truetype('DejaVuSans.ttf',sz)
def dv(i,sz):return ImageFont.truetype(files[i],sz)
ink='#172c39';teal='#007966'
def compare():
 im=Image.new('RGB',(1680,1580),'#faf9f5');d=ImageDraw.Draw(im)
 d.text((80,55),'Akuru Luma    /    Thaana handwriting',font=latin(44),fill=ink)
 for i in range(2):d.text((720+840*i,160),['0.910    ORIGINAL','0.920    HANDWRITING'][i],font=latin(32),fill=teal,anchor='ra')
 for j,s in enumerate(['ދިވެހި','އަކުރު','ތާނަ','ލިޔުން','ފެން','މަންޒަރު']):
  y=235+j*218
  d.line((75,y,1605,y),fill='#ccd2cc',width=2)
  for i in range(2):d.text((720+840*i,y+165),s,font=dv(i,190),direction='rtl',fill=ink,anchor='rs')
 im.save('Akuru-Luma-092-Comparison.png')
if __name__=='__main__':compare()
