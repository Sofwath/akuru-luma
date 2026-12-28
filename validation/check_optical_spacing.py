#!/usr/bin/env python3
"""Focused v0.3 gate: actual RTL spacing, marks, boundaries and preservation."""
from pathlib import Path
from collections import Counter
from io import BytesIO
import hashlib,json,random,time
import uharfbuzz as hb
from fontTools.ttLib import TTFont

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
PATH=ROOT/'FiliManuscript-Regular.ttf'
begun=time.perf_counter();f=TTFont(PATH)
prior_hashes=json.loads((ROOT/'source/data/v02-preservation-hashes.json').read_text())['table_sha256']
assert round(f['head'].fontRevision,3)==0.3,'Expected new 0.3 build, not copied prior binary'
order=f.getGlyphOrder();classes=f['GDEF'].table.GlyphClassDef.classDefs
hbfont=hb.Font(hb.Face(PATH.read_bytes()));hbfont.scale=(1000,1000)
data=json.loads((ROOT/'source/data/optical-kerning.json').read_text())
stats=Counter();errors=[]

def shape(text,kern=True,mode=0,calt=True):
 b=hb.Buffer();b.add_str(text);b.direction='rtl';b.script='Thaa';b.language='dv'
 hb.shape(hbfont,b,{'kern':kern,'calt':calt,'ss01':mode==1,'ss02':mode==2,'ss03':False})
 return [(i.codepoint,i.cluster,p.x_advance,p.y_advance,p.x_offset,p.y_offset) for i,p in zip(b.glyph_infos,b.glyph_positions)]
def width(result):return sum(r[2] for r in result)
def without_clusters(result):return [(r[0],*r[2:]) for r in result]
def mark_relations(result):
 positioned=[];cursor=0;bases={}
 for gid,cluster,adv,yadv,x,y in result:
  positioned.append((gid,cluster,cursor+x,y))
  if classes.get(order[gid])==1:bases[cluster]=(cursor+x,y)
  cursor+=adv
 return [(gid,c,x-bases[c][0],y-bases[c][1]) for gid,c,x,y in positioned if classes.get(order[gid])==3 and c in bases]
def check(group,ok,detail):
 stats[group+'_pass' if ok else group+'_fail']+=1
 if not ok and len(errors)<30:errors.append([group,detail])

for tag in ['GSUB','GDEF','glyf','hmtx','cmap']:
 check('unchanged_'+tag,hashlib.sha256(f.getTableData(tag)).hexdigest()==prior_hashes[tag],tag)
patterns=[]
for a,ma,b,mb,amount in data['rules']:
 text=chr(a)+(chr(ma) if ma else '')+chr(b)+chr(mb)
 off,on=shape(text,False),shape(text,True)
 check('all_context_spacing',width(off)-width(on)==amount,[text,amount,width(off)-width(on)])
 check('glyph_sequence_preserved',[r[:2] for r in off]==[r[:2] for r in on],text)
 check('marks_follow_bases',mark_relations(off)==mark_relations(on),text)
 patterns.append((a,ma,b,mb,amount,text))
for a,ma,b,mb,amount,text in random.Random(38).sample(patterns,200):
 for sep in [' ','\u00a0',',','،','.','\n','\t']:
  raw=chr(a)+(chr(ma) if ma else '')+sep+chr(b)+chr(mb)
  check('no_cross_boundary_kerning',shape(raw,False)==shape(raw,True),raw)
 check('calt_off_spacing',width(shape(text,False,calt=False))-width(shape(text,True,calt=False))==amount,text)
smart=json.loads((ROOT/'source/data/smart-rules.json').read_text())
for mode,label in [(1,'careful'),(2,'explore')]:
 for raw,target in random.Random(28).sample(smart[label],2000):
  check('smart_'+label,without_clusters(shape(raw,True,mode))==without_clusters(shape(target)),raw)
 for raw in ['ދިވެހ','ފެނއި','ދވެހި','ދިވހި']:
  target=dict(smart[label]).get(raw)
  if target:check('actual_demo_smart',without_clusters(shape(raw,True,mode))==without_clusters(shape(target)),raw)

examples=[]
for text in ['ދިވެހި އަކުރު','ފެނާއި ނަރުދަމާ','ލައިސަންސް ލިބިގެން','މަސައްކަތް ކުރުން','ގަވާއިދު ހަދައިފި']:
 before,after=width(shape(text,False)),width(shape(text,True))
 examples.append({'text':text,'before_units':before,'after_units':after,'tightening_units':before-after,'percent':round(100*(before-after)/before,2)})
bio=BytesIO();f.recalcTimestamp=False;f.save(bio);roundtrip=TTFont(BytesIO(bio.getvalue()))
for tag in ['GPOS','GSUB','GDEF','glyf','hmtx','cmap']:
 check('ttf_roundtrip_'+tag,roundtrip.getTableData(tag)==f.getTableData(tag),tag)
web=TTFont(PATH.with_suffix('.woff2'))
for tag in ['GPOS','GSUB','GDEF','glyf','hmtx','cmap']:
 check('woff2_roundtrip_'+tag,web.getTableData(tag)==f.getTableData(tag),tag)
report={'font':str(PATH),'pass':not errors,'checks':dict(stats),'errors':errors,'examples':examples,
 'contexts':len(data['rules']),'base_pairs':data['selection']['active_base_pairs'],
 'source_gsub_and_outlines_unchanged':all(hashlib.sha256(f.getTableData(tag)).hexdigest()==prior_hashes[tag] for tag in ['GSUB','GDEF','glyf','hmtx','cmap']),
 'seconds':round(time.perf_counter()-begun,2),'ttf_bytes':PATH.stat().st_size,'woff2_bytes':PATH.with_suffix('.woff2').stat().st_size}
(HERE/'optical-spacing-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2),flush=True)
raise SystemExit(0 if report['pass'] else 1)
