#!/usr/bin/env python3
"""Focused shaping, attachments, boundaries and preservation for the 0.6 study."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from collections import Counter
import contextlib, importlib.util, io, json, hashlib, gzip, random, math
from fontTools.ttLib import TTFont
import uharfbuzz as hb

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
NEW=HERE/'FiliManuscriptResearch06-Regular.ttf'
OLD=ROOT/'handwriting_v05/FiliManuscript-Regular.ttf'
stats=Counter();errors=[]
def check(group,ok,detail=None):
    stats[group+('_pass' if ok else '_fail')]+=1
    if not ok and len(errors)<35:errors.append({'group':group,'detail':detail})

class Font:
    def __init__(self,path):
        self.path=path;self.tt=TTFont(path);self.order=self.tt.getGlyphOrder();self.cmap=self.tt.getBestCmap()
        self.classes=self.tt['GDEF'].table.GlyphClassDef.classDefs
        self.hb=hb.Font(hb.Face(path.read_bytes()));self.hb.scale=(1000,1000)
        self.base={};self.lig={};self.mark={}
        for lookup in self.tt['GPOS'].table.LookupList.Lookup:
            for st in lookup.SubTable:
                if lookup.LookupType==9:st=st.ExtSubTable
                if hasattr(st,'BaseCoverage'):
                    self.base.update(zip(st.BaseCoverage.glyphs,[r.BaseAnchor for r in st.BaseArray.BaseRecord]))
                    self.mark.update(zip(st.MarkCoverage.glyphs,st.MarkArray.MarkRecord))
                if hasattr(st,'LigatureCoverage'):
                    self.lig.update(zip(st.LigatureCoverage.glyphs,st.LigatureArray.LigatureAttach))
                    self.mark.update(zip(st.MarkCoverage.glyphs,st.MarkArray.MarkRecord))
    def shape(self,text,calt=True,kern=True,connected=False,mode=0,proof=False):
        b=hb.Buffer();b.add_str(text);b.direction='rtl';b.script='Thaa';b.language='dv'
        hb.shape(self.hb,b,{'calt':calt,'kern':kern,'ss04':connected,'ss01':mode==1,'ss02':mode==2,'ss03':proof})
        result=[];pen=0
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            n=self.order[i.codepoint]
            result.append({'name':n,'cluster':i.cluster,'advance':p.x_advance,'offset_x':p.x_offset,'offset_y':p.y_offset,
                           'x':pen+p.x_offset,'y':p.y_offset,'kind':self.classes.get(n,0)})
            pen+=p.x_advance
        return result
    def attachment_check(self,text,rows):
        groups={}
        for row in rows:groups.setdefault(row['cluster'],[]).append(row)
        for cluster,items in groups.items():
            bases=[r for r in items if r['kind'] in [1,2]]
            marks=[r for r in items if r['kind']==3]
            if not marks:continue
            if len(bases)!=1:return False
            base=bases[0]
            actual=sorted((r['name'],r['x']-base['x'],r['y']-base['y']) for r in marks)
            expected=[]
            if base['kind']==1:
                for row in marks:
                    mr=self.mark[row['name']];a=self.base[base['name']][mr.Class];ma=mr.MarkAnchor
                    expected.append((row['name'],a.XCoordinate-ma.XCoordinate,a.YCoordinate-ma.YCoordinate))
            else:
                if len(marks)!=2:return False
                for comp,cp in enumerate([ord(text[cluster+1]),ord(text[cluster+3])]):
                    n=self.cmap[cp];mr=self.mark[n];ma=mr.MarkAnchor
                    a=self.lig[base['name']].ComponentRecord[comp].LigatureAnchor[mr.Class]
                    expected.append((n,a.XCoordinate-ma.XCoordinate,a.YCoordinate-ma.YCoordinate))
            if actual!=sorted(expected):return False
        return True

old,new=Font(OLD),Font(NEW)
for tag in ['glyf','hmtx','cmap','GDEF','hhea','OS/2']:
    check('preserved_table',old.tt.getTableData(tag)==new.tt.getTableData(tag),tag)
check('unique_research_family',new.tt['name'].getDebugName(1)=='Fili Manuscript Research 06')
check('research_version','0.600' in new.tt['name'].getDebugName(5))
check('same_glyph_inventory',old.order==new.order)

fili=[chr(c) for c in range(0x7a6,0x7b1)]
pair_cps=[(0x783,0x787),(0x789,0x782),(0x789,0x787)]
for a,b in pair_cps:
    for fa in fili:
        for fb in fili:
            for prefix in ['', 'ހި']:
                text=prefix+chr(a)+fa+chr(b)+fb
                for calt in [False,True]:
                    for kern in [False,True]:
                        for conn in [False,True]:
                            rows=new.shape(text,calt,kern,conn)
                            check('mark_attachment',new.attachment_check(text,rows),[text,calt,kern,conn])
                            base=[r for r in rows if r['kind'] in [1,2]]
                            names=[r['name'] for r in base]
                            if conn and a==0x789:
                                check('existing_connection_selected',any(n.startswith('conn.lig.') for n in names),[text,calt,kern])
                            else:
                                first=next(r for r in base if r['cluster']==len(prefix))
                                second=next(r for r in base if r['cluster']==len(prefix)+2)
                                old_rows=old.shape(text,calt,kern,conn)
                                old_bases=[r for r in old_rows if r['kind'] in [1,2]]
                                expected_first=next(r['name'] for r in old_bases if r['cluster']==len(prefix))
                                expected_second=next(r['name'] for r in old_bases if r['cluster']==len(prefix)+2)
                                if calt:
                                    if a==0x783 and prefix=='ހި' and fa=='ާ' and fb=='ް':expected_first='uni0783'
                                    if a==0x789 and b==0x787 and not prefix and fa=='ަ' and fb=='ި':expected_first='uni0789.hand'
                                    if a==0x789 and b==0x782 and fa=='ި' and fb=='ި':expected_second='uni0782'
                                check('selected_source_form',first['name']==expected_first,[text,first['name'],expected_first])
                                check('selected_following_form',second['name']==expected_second,[text,second['name'],expected_second])
                                delta=sum(r['advance'] for r in rows)-sum(r['advance'] for r in old_rows)
                                expected=0
                                if kern and a==0x789:
                                    if b==0x782 and fa=='ި' and fb=='ި':expected=6 if first['name'].endswith('.hand') else 20
                                    elif b==0x782 and fa=='ަ' and fb=='ް' and first['name'].endswith('.hand'):expected=6
                                    elif b==0x787 and fa=='ަ' and fb=='ި' and first['name']=='uni0789':expected=34 if second['name'].endswith('.hand') else 32
                                check('exact_advance_change',delta==expected,[text,calt,kern,delta,expected])

# Invalid mark counts and scoped controls must not receive the new fitting.
controls=[0xad,0x200b,0x200c,0x200d,0x200e,0x200f,0x34f,0x61c,0x2060,0xfe0f,0xfeff]
for a,b in pair_cps:
    prefix='ހި' if a==0x783 else ''
    fa,fb=('ާ','ް') if a==0x783 else (('ި','ި') if b==0x782 else ('ަ','ި'))
    core=chr(a)+fa+chr(b)+fb
    for cp in controls+[0x7a6,0x7b0]:
        for at in [1,2,3,4]:
            text=prefix+core[:at]+chr(cp)+core[at:]
            for proof in [False,True]:
                for conn in [False,True]:
                    check('blocked_context_unchanged',new.shape(text,connected=conn,proof=proof)==old.shape(text,connected=conn,proof=proof),[text,f'U+{cp:04X}',at,conn,proof])
    for text in [prefix+chr(a)+chr(b),prefix+chr(a)+'ަ'+chr(b),prefix+chr(a)+chr(b)+'ި',prefix+chr(a)+'ަ '+chr(b)+'ި',prefix+chr(a)+'ަ،'+chr(b)+'ި']:
        for conn in [False,True]:check('missing_or_boundary_unchanged',new.shape(text,connected=conn)==old.shape(text,connected=conn),text)
for cp in controls+[0x7a6,0x7b0]:
    for at in [1,2]:
        text='ހިރާއް';text=text[:at]+chr(cp)+text[at:]
        check('source_lookback_control_unchanged',new.shape(text)==old.shape(text),[text,at])

# Unaffected words: forbid all target logical pairs, then compare full output.
words=json.loads(gzip.decompress((ROOT/'handwriting_v05/source/editor/model.json.gz').read_bytes()))[0][1:]
target_pairs=['ރއ','މނ','މއ']
pool=[w for w in words if not any(p in ''.join(c for c in w if 0x780<=ord(c)<=0x7a5) for p in target_pairs)]
for text in random.Random(606).sample(pool,500):
    for mode in [0,1,2]:
        for conn in [False,True]:
            check('unaffected_words_unchanged',new.shape(text,connected=conn,mode=mode)==old.shape(text,connected=conn,mode=mode),[text,mode,conn])

# A small exact outline study of changed cluster edges, using unchanged geometry.
spec=importlib.util.spec_from_file_location('geometry',ROOT/'work/research_v06/engineering/measure_connection_candidates.py')
geo=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):spec.loader.exec_module(geo)
collision_rows=[];min_base_gap=100000;min_changed_base_gap=100000
def cluster_contacts(before,after,cluster1,cluster2,label_text):
    global min_base_gap,min_changed_base_gap
    def grouped(rows,cluster):return [r for r in rows if r['cluster']==cluster and r['kind'] in [1,3]]
    old_a,old_b=grouped(before,cluster1),grouped(before,cluster2)
    new_a,new_b=grouped(after,cluster1),grouped(after,cluster2)
    if len(old_a)!=len(new_a) or len(old_b)!=len(new_b):return
    for oa,na in zip(old_a,new_a):
        for ob,nb in zip(old_b,new_b):
            go=geo.pair_gap(oa['name'],ob['name'],oa['x']-ob['x'],oa['y']-ob['y'])['pixel_centre_gap_units']
            gn=geo.pair_gap(na['name'],nb['name'],na['x']-nb['x'],na['y']-nb['y'])['pixel_centre_gap_units']
            new_contact=gn<=math.sqrt(2) and go>math.sqrt(2)
            check('no_new_cross_cluster_ink_contact',not new_contact,[label_text,oa['name'],ob['name'],na['name'],nb['name'],go,gn])
            if new_contact:collision_rows.append({'text':label_text,'old_gap':go,'new_gap':gn,'glyphs':[na['name'],nb['name']]})
            if na['kind']==nb['kind']==1:
                min_base_gap=min(min_base_gap,gn)
                if na['name']!=oa['name'] or nb['name']!=ob['name'] or go!=gn:min_changed_base_gap=min(min_changed_base_gap,gn)
for a,b in pair_cps:
    for fa in fili:
        for fb in fili:
            for prefix in ['', 'ހި']:
                text=prefix+chr(a)+fa+chr(b)+fb
                before,after=old.shape(text),new.shape(text)
                cluster_contacts(before,after,len(prefix),len(prefix)+2,text)
                if prefix:cluster_contacts(before,after,0,len(prefix),text)

# Prefixes and following letters cover all bases with upper/lower/tall/sukun marks.
sample_fili=['ަ','ި','ީ','ު','ޯ','ް']
for cp in list(range(0x780,0x7a6))+[0x7b1]:
    for left_fili in sample_fili:
        for right_fili in sample_fili:
            text=chr(cp)+left_fili+'މ'+right_fili+'އި'
            cluster_contacts(old.shape(text),new.shape(text),0,2,text)
            text='މިނ'+left_fili+chr(cp)+right_fili
            cluster_contacts(old.shape(text),new.shape(text),2,4,text)

wf=TTFont(NEW.with_suffix('.woff2'))
for tag in ['glyf','hmtx','cmap','GDEF','GSUB','GPOS','hhea','OS/2']:
    check('woff2_table_parity',wf.getTableData(tag)==new.tt.getTableData(tag),tag)
result={'status':'0.600 research prototype focused validation','font_sha256':hashlib.sha256(NEW.read_bytes()).hexdigest(),
 'baseline_sha256':hashlib.sha256(OLD.read_bytes()).hexdigest(),'pass':not errors,
 'total_pass':sum(v for k,v in stats.items() if k.endswith('_pass')),'total_fail':sum(v for k,v in stats.items() if k.endswith('_fail')),
 'groups':dict(stats),'errors':errors,'new_cross_cluster_contacts':collision_rows,
 'minimum_base_gap_in_geometry_cases':min_base_gap,
 'minimum_changed_base_gap_in_geometry_cases':min_changed_base_gap,
 'scope':'Direct HarfBuzz, all 121 fili pairs on three changed logical pairs; scoped boundaries; byte-preserved outlines/metrics; selected surrounding mark geometry. Not native reader approval or a general handwriting rule.'}
(HERE/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['pass','total_pass','total_fail','minimum_base_gap_in_geometry_cases','errors']},ensure_ascii=False,indent=2))
raise SystemExit(0 if result['pass'] else 1)
