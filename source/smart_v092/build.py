from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from copy import deepcopy
import hashlib,sys,math
src='AkuruLuma091-Regular.ttf'
assert hashlib.sha256(open(src,'rb').read()).hexdigest()=='ffe7b91bd1450fc5484ce2e8bce3a5778f9f4728eb3fc9c5eb82a1ecb345f8bb'
f=TTFont(src,recalcTimestamp=False)
for n in f['name'].names:
 if n.nameID in (1,3,4,5,6,16,18,21):
  n.string=n.toUnicode().replace('091','092').replace('0.910','0.920').encode(n.getEncoding())
f['head'].fontRevision=.920
gly=f['glyf']; met=f['hmtx'];name=lambda k:f'uni07{k:02X}'
def put(n,g,w):
 g.recalcBounds(gly);gly[n]=g;met[n]=(w,g.xMin)
def path(p,v):
 a,b,*rest=v;p.moveTo((a,b))
 assert len(rest)%4==0
 for i in range(0,len(rest),4):
  x,y,u,w=rest[i:i+4];p.qCurveTo((x,y),(u,w))
 p.closePath()
def draw(k,*paths):
 p=TTGlyphPen(None)
 for v in paths:path(p,v)
 put(name(k),p.glyph(),met[name(k)][0])
# Clockwise bodies, counterclockwise enclosed spaces. The exit narrows as the nib lifts.
draw(0x81,[412,409,443,406,442,381,427,311,310,285,266,282,237,249,116,151,9,123,-10,120,-10,137,-9,157,42,178,130,218,197,283,211,294,192,315,169,348,222,379,263,404,293,372,314,340,380,398,393,409,412,409])
draw(0x82,[447,398,473,395,472,366,450,312,371,272,338,252,291,276,261,294,234,259,133,148,8,104,-10,100,-10,116,-7,135,38,154,136,213,177,271,195,289,171,317,151,341,203,379,230,400,262,378,281,355,316,383,366,410,353,357,338,306,405,378,425,398,447,398])
draw(0x83,[401,385,433,385,432,359,425,334,343,327,318,325,342,298,378,246,302,252,251,260,206,223,98,137,6,110,-10,110,-10,125,-10,143,51,171,126,209,181,269,157,323,202,346,243,376,279,352,306,337,362,373,386,385,401,385])
draw(0x84,[228,404,271,396,269,351,267,300,185,251,112,207,38,215,-10,218,-10,269,-10,326,70,376,99,394,133,378,158,366,186,390,209,405,228,404],
[38,264,50,245,87,268,123,294,97,313,74,329,48,297,31,280,38,264],
[154,301,171,281,201,308,234,340,214,353,187,364,165,338,147,322,154,301])
draw(0x85,[274,433,325,429,302,402,194,331,246,324,275,324,345,383,383,408,399,373,406,343,320,289,128,149,9,97,-10,91,-10,108,-7,128,51,155,151,214,202,267,215,277,181,292,121,318,195,390,249,433,274,433])
draw(0x88,[293,408,342,409,342,360,336,294,203,226,95,163,6,146,-10,146,-10,162,-6,179,53,200,146,237,173,273,122,327,198,370,258,405,293,408],
[214,302,246,283,279,314,309,349,278,363,249,369,222,343,198,316,214,302])
draw(0x8A,[325,424,378,423,351,378,309,346,331,308,365,242,218,155,111,88,5,62,-10,58,-10,77,0,96,48,115,188,179,248,247,282,276,232,313,182,352,258,398,293,423,325,424])
draw(0x8B,[410,403,484,407,482,352,479,281,408,235,368,211,307,217,244,224,183,178,83,100,4,79,-10,77,-10,93,-4,109,41,129,168,194,206,260,221,302,262,279,322,247,375,278,425,329,355,322,296,310,310,352,331,391,410,403])
draw(0x8C,[361,420,411,413,406,366,395,300,353,282,332,268,291,286,240,300,243,235,242,183,128,144,67,119,10,113,-10,114,-10,130,-9,151,45,158,147,185,179,227,190,249,164,277,137,310,254,377,327,419,361,420],
[282,317,300,297,333,320,372,352,344,371,321,380,292,353,271,334,282,317])
draw(0x8D,[298,371,338,375,322,324,315,299,375,342,412,367,431,338,445,312,348,253,120,100,6,55,-10,51,-10,67,-7,84,39,108,169,184,222,234,238,255,196,248,147,244,178,286,217,335,298,371])
# Descenders and return strokes
draw(0x8F,[465,260,490,254,482,230,462,191,382,154,326,128,329,194,276,141,231,164,96,107,66,42,22,-46,228,-26,294,-17,273,-49,247,-79,124,-79,-9,-80,-10,1,-11,93,193,191,165,216,227,246,259,264,265,221,271,198,325,243,376,280,365,220,355,182,430,243,447,260,465,260])
draw(0x90,[551,489,585,484,582,442,577,352,439,326,299,299,157,301,99,300,25,211,-6,191,-1,228,13,250,-5,278,-28,327,62,357,99,373,140,352,204,321,388,356,512,374,513,448,514,486,551,489])
draw(0x91,[158,268,190,265,167,237,148,214,91,184,173,173,173,145,172,113,80,90,1,57,111,48,185,49,172,17,161,-16,81,-4,-10,10,-10,52,-10,101,106,128,128,139,60,144,20,145,45,185,83,234,158,268])
draw(0x92,[331,350,383,346,365,316,315,277,329,243,351,192,264,199,203,224,170,201,37,124,64,88,92,58,201,74,275,87,251,49,222,17,120,15,-12,16,-10,100,-8,171,147,254,183,277,226,251,246,245,259,293,278,339,331,350])
draw(0x93,[389,264,445,264,443,224,433,139,263,109,189,97,136,105,7,38,66,-8,109,-37,235,-13,282,-4,260,-45,228,-79,101,-78,-9,-71,-10,1,-10,71,93,129,52,175,119,225,200,269,261,221,350,266,389,264],
[131,156,148,144,166,151,199,174,222,190,196,216,152,196,117,179,131,156],
[220,144,290,144,355,185,400,221,354,217,312,217,220,144])
draw(0x94,[391,376,437,369,439,332,430,282,353,230,304,201,320,242,384,314,343,312,305,311,236,252,124,161,8,119,-10,115,-10,132,-10,149,39,169,152,227,188,270,209,289,196,311,191,344,237,366,264,384,290,355,303,339,346,365,369,376,391,376])
draw(0x96,[291,373,333,367,323,337,302,311,303,278,305,228,227,210,171,208,148,198,39,114,69,101,110,71,204,98,271,112,251,78,224,41,116,40,-13,46,-9,122,-5,162,106,242,128,260,198,259,234,265,196,289,156,316,234,354,272,370,291,373])
draw(0x97,[558,355,594,358,590,330,586,307,397,227,458,208,415,145,372,85,284,96,240,101,220,139,178,109,202,84,232,39,122,-29,58,-69,5,-79,-10,-79,-10,-63,-7,-49,64,-14,161,40,133,72,104,99,166,147,254,219,519,344,540,354,558,355],
[274,149,301,122,356,162,395,204,350,203,269,181,274,149])
draw(0xB1,[277,270,336,270,329,213,317,137,159,80,29,29,57,-12,87,-54,201,-10,269,22,246,-22,201,-83,94,-91,-13,-91,-10,-8,-7,51,146,111,78,134,131,208,184,269,277,270],
[169,159,179,138,235,160,298,206,251,225,218,235,178,195,161,175,169,159])
def dotted(base,k,dots):
 p=TTGlyphPen(None);gly[name(base)].draw(p,gly)
 for x,y in dots:
  path(p,[x+7,y+23,x+28,y+21,x+21,y-1,x+14,y-24,x-9,y-22,x-30,y-18,x-19,y+7,x-8,y+24,x+7,y+23])
 put(name(k),p.glyph(),met[name(k)][0])
dotted(0x8A,0x95,[(216,-10)])
for j,(base,dots) in enumerate([(0x8c,[(198,490),(280,495),(241,562)]),(0x80,[(179,79)]),(0x80,[(179,437)]),(0x8b,[(287,475)]),(0x83,[(256,457)]),(0x90,[(304,559),(390,565),(347,631)]),(0x90,[(347,132)]),(0x90,[(347,561)]),(0x8c,[(241,40)]),(0x8c,[(241,492)]),(0x87,[(200,80)]),(0x87,[(200,459)]),(0x8e,[(138,465),(224,470)]),(0x88,[(202,480)])]):dotted(base,0x98+j,dots)
# Preserve the 0.910 pressure studies, adding a shallow bend at mid-stroke.
def curve(g,amount,lift):
 for j,(x,y) in enumerate(g.coordinates):
  u=(x-g.xMin)/(g.xMax-g.xMin);v=(y-g.yMin)/(g.yMax-g.yMin)
  g.coordinates[j]=(x+round(amount*(v-.5)*4*u*(1-u)),y+round(lift*math.sin(u*math.pi)*(1-.6*v)))
for k in [0x80,0x86,0x87,0x89,0x8e]:
 n=name(k);curve(gly[n],-16,-10);put(n,gly[n],met[n][0])
# A more open sukun and an uneven pair of pen strokes for long vowels.
draw(0xB0,[156,200,241,198,231,127,211,38,91,3,-1,-13,1,66,4,143,111,192,134,200,156,200],
[53,65,66,29,131,74,209,139,155,147,110,155,64,99,48,78,53,65])
for k in range(0xa7,0xb0):
 if k==0xa8:continue
 n=name(k);curve(gly[n],13,8 if k%2 else -8);put(n,gly[n],met[n][0])
# Second set. Retain previously drawn variants, vary pressure near exit.
letters=list(range(0x80,0xa6))+[0xb1]
new=[]
for k in letters:
 n=name(k);a=n+'.hand'
 if a in gly:
  g=gly[a];curve(g,(-16,22,-24)[k%3],(-14,10)[k%2])
  if k in [0x80,0x81,0x82,0x83,0x85,0x86,0x87,0x88,0x89,0x8a,0x8b,0x8c,0x8d,0x94,0x95,0x97]:
   for j,(x,y) in enumerate(g.coordinates):
    u=max(0,1-(x-g.xMin)/130)
    g.coordinates[j]=x,round(y+(g.yMin+24-y)*.46*u*u)
 else:
  new.append(a);g=deepcopy(gly[n])
  curve(g,36 if k%2 else -29,15 if k%3 else -18)
  for j,(x,y) in enumerate(g.coordinates):
   u=(x-g.xMin)/(g.xMax-g.xMin)
   g.coordinates[j]=(round(x+9*math.sin(2*math.pi*u)),round(y+22*(u-.5)))
 put(a,g,met[n][0])
if '--preview' in sys.argv:
 for t in ['GPOS','GSUB','GDEF']:del f[t]
 f.save('preview.ttf');sys.exit()
# Append the new alternate names to the existing mark-to-base lookup.
assert len(new)==15
s=f['GPOS'].table.LookupList.Lookup[21].SubTable[0]
for a in new:
 n=a[:-5];i=s.BaseCoverage.glyphs.index(n)
 s.BaseCoverage.glyphs.append(a)
 s.BaseArray.BaseRecord.append(deepcopy(s.BaseArray.BaseRecord[i]))
 s.BaseArray.BaseCount+=1
 f['GDEF'].table.GlyphClassDef.classDefs[a]=1
# Retain mark-skipping repeat rules. Classify the preceding exit and next entry.
t=f['GSUB'].table.LookupList.Lookup
look=t[24];template=look.SubTable[-1]
mapping=t[template.SubstLookupRecord[0].LookupListIndex].SubTable[0].mapping
for a in new:mapping[a[:-5]]=a
def context(before,after):
 z=deepcopy(template)
 z.BacktrackCoverage[0].glyphs=sorted(set(before),key=f.getGlyphID)
 z.InputCoverage[0].glyphs=sorted(set(after),key=f.getGlyphID)
 return z
rules=[context([name(k)],[name(k)]) for k in letters]
# Long sweeping exits lead into compact bodies. Short exits allow fuller forms.
long=[0x81,0x82,0x83,0x85,0x88,0x8a,0x8b,0x8c,0x8d,0x94,0x95,0x97,0x98,0x9b,0x9c,0xa0,0xa1,0xa5]
compact=[0x80,0x84,0x86,0x87,0x89,0x8e,0x91,0x96,0x99,0x9a,0xa2,0xa3,0xa4,0xb1]
rules.append(context([name(k) for k in long],[name(k) for k in compact]))
rules.append(context([name(k) for k in compact if k!=0x89],[name(k) for k in letters if k not in compact]))
rules.append(context([name(0x89)],[name(k) for k in letters]))
look.SubTable=rules;look.SubTableCount=len(rules)
f.save('draft.ttf')
