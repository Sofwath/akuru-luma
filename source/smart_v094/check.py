from ctypes import *
from fontTools.ttLib import TTFont
import hashlib,json,time,statistics
lib=CDLL('libharfbuzz.so.0');P=c_void_p;I=c_uint;S=c_char_p
def fn(name,ret,*args):
 f=getattr(lib,'hb_'+name);f.argtypes=args;f.restype=ret;return f
blob=fn('blob_create_from_file_or_fail',P,S);face=fn('face_create',P,P,I);font=fn('font_create',P,P)
buf=fn('buffer_create',P);add=fn('buffer_add_utf32',None,P,POINTER(I),c_int,I,c_int)
guess=fn('buffer_guess_segment_properties',None,P);shape=fn('shape',None,P,P,P,I)
info=fn('buffer_get_glyph_infos',POINTER(I),P,POINTER(I));pos=fn('buffer_get_glyph_positions',POINTER(c_int),P,POINTER(I));destroy=fn('buffer_destroy',None,P)
files=['AkuruLuma093-Regular.ttf','AkuruLuma094-Regular.ttf']
fonts=[font(face(blob(x.encode()),0)) for x in files]
names=TTFont(files[0]).getGlyphOrder()
assert names==TTFont(files[1]).getGlyphOrder()[:len(names)]
names=TTFont(files[1]).getGlyphOrder()
def run(s,i=1):
 b=buf();add(b,(I*len(s))(*map(ord,s)),len(s),0,len(s));guess(b);shape(fonts[i],b,None,0)
 n=I();a=info(b,byref(n));p=pos(b,byref(n));r=[(names[a[j]],a[j+2],p[j],p[j+2],p[j+3]) for j in range(0,n.value*5,5)];destroy(b);return r
def joins(r):return sum(g.startswith(('conn.lig','ink.pair')) for g,*_ in r)
if __name__=='__main__':
 for s in ['މަން','މިއަދު','މަމަ','ނަނަ','މަންމަގު']:print(s,run(s,0),run(s))

