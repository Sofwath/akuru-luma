#!/usr/bin/env python3
"""Build a narrowly scoped research font from the unchanged canonical 0.5 TTF.

Only layout and identity/version tables change. No glyph is added or redrawn.
The source hash is pinned so a different input cannot silently alter the study.
"""
from pathlib import Path
import argparse, copy, hashlib, json
from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
EXPECTED='822231c0e70800c7b20ed38b7521cc15fe626d2d2d186d23ba78134acfc7ed8e'

def walk_refs(value,mapper):
    if isinstance(value,list):
        for item in value:walk_refs(item,mapper)
    elif hasattr(value,'__dict__'):
        for key,item in vars(value).items():
            if key=='LookupListIndex':
                setattr(value,key,[mapper(i) for i in item] if isinstance(item,list) else mapper(item))
            else:walk_refs(item,mapper)

def merge(font,fragment,tag,feature_tag,insertion):
    temporary=TTFont();temporary.setGlyphOrder(font.getGlyphOrder())
    addOpenTypeFeaturesFromString(temporary,fragment,tables=[tag])
    destination,source=font[tag].table,temporary[tag].table
    if getattr(destination,'FeatureVariations',None) is not None or getattr(source,'FeatureVariations',None) is not None:
        raise ValueError('This fixed-font experiment does not support FeatureVariations')
    count=len(source.LookupList.Lookup)
    for lookup in destination.LookupList.Lookup:
        walk_refs(lookup,lambda i:i+count if i>=insertion else i)
    for record in destination.FeatureList.FeatureRecord:
        record.Feature.LookupListIndex=[i+count if i>=insertion else i for i in record.Feature.LookupListIndex]
    inserted=copy.deepcopy(source.LookupList.Lookup)
    for lookup in inserted:walk_refs(lookup,lambda i:i+insertion)
    destination.LookupList.Lookup[insertion:insertion]=inserted
    destination.LookupList.LookupCount=len(destination.LookupList.Lookup)
    target=next(r.Feature for r in destination.FeatureList.FeatureRecord if r.FeatureTag==feature_tag)
    extra=next(r.Feature for r in source.FeatureList.FeatureRecord if r.FeatureTag==feature_tag)
    target.LookupListIndex=sorted(set(target.LookupListIndex+[i+insertion for i in extra.LookupListIndex]))
    for record in destination.FeatureList.FeatureRecord:
        record.Feature.LookupCount=len(record.Feature.LookupListIndex)
    return count

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source-font',type=Path,default=ROOT/'handwriting_v05/FiliManuscript-Regular.ttf')
    ap.add_argument('--output-dir',type=Path,default=HERE)
    args=ap.parse_args();source_bytes=args.source_font.read_bytes()
    if hashlib.sha256(source_bytes).hexdigest()!=EXPECTED:
        raise ValueError('Expected the exact canonical 0.5 input recorded in this study')
    font=TTFont(args.source_font);cmap=font.getBestCmap()
    preserved={t:hashlib.sha256(font.getTableData(t)).hexdigest() for t in ['glyf','hmtx','cmap','GDEF','hhea','OS/2']}
    classes=font['GDEF'].table.GlyphClassDef.classDefs
    marks=[cmap[x] for x in range(0x7a6,0x7b1)]
    blockers=[cmap[x] for x in [0xad,0x200b,0x200c,0x200d,0x200e,0x200f] if x in cmap]
    unsafe=sorted({n for n,c in classes.items() if c==3}|set(blockers)|{'.notdef'})
    nonspace=[n for n in font.getGlyphOrder() if n not in {cmap.get(0x20),cmap.get(0xa0)}]
    word_material=sorted({n for n,c in classes.items() if c in [1,2,3]}|set(blockers)|{'.notdef'})
    header='\n'.join(['languagesystem DFLT dflt; languagesystem thaa dflt; languagesystem latn dflt;',
        '@FIT_FILI = ['+' '.join(marks)+'];',
        '@FIT_UNSAFE = ['+' '.join(unsafe)+'];',
        '@FIT_BLOCKERS = ['+' '.join(sorted(set(blockers)|{'.notdef'}))+'];',
        '@FIT_NONSPACE = ['+' '.join(nonspace)+'];',
        '@FIT_WORD = ['+' '.join(word_material)+'];',
        '@FIT_ALIFU = [uni0787 uni0787.hand];',
        '@FIT_MEEMU = [uni0789 uni0789.hand];'])+'\n'
    def rule(tokens,target,lookup,verb):
        def marked(sequence,index):
            return ' '.join(token+("'" if i==index else '') for i,token in enumerate(sequence))
        guards=[]
        for index in range(1,len(tokens)):
            seq=tokens[:index]+['@FIT_BLOCKERS']+tokens[index:]
            guards.append('    ignore '+verb+' '+marked(seq,target+(index<=target))+';')
        guards.append('    ignore '+verb+' '+marked(tokens+['@FIT_UNSAFE'],target)+';')
        seq=tokens.copy();seq[target]+="' lookup "+lookup
        guards.append('    '+verb+' '+' '.join(seq)+';')
        return '\n'.join(guards)+'\n'
    gsub=header+'''lookup SourceFitRaa { sub uni0783.hand by uni0783; } SourceFitRaa;
lookup SourceFitMeemu { sub uni0789 by uni0789.hand; } SourceFitMeemu;
lookup SourceFitNoonu { sub uni0782.hand by uni0782; } SourceFitNoonu;
lookup SourceFitContext {
'''
    gsub+=rule(['uni0780','uni07A8','uni0783.hand','uni07A7','@FIT_ALIFU','uni07B0'],2,'SourceFitRaa','sub')
    gsub+="    ignore sub @FIT_NONSPACE uni0789' uni07A6 @FIT_ALIFU uni07A8;\n"
    gsub+=rule(['uni0789','uni07A6','@FIT_ALIFU','uni07A8'],0,'SourceFitMeemu','sub')
    gsub+=rule(['@FIT_MEEMU','uni07A8','uni0782.hand','uni07A8','uni0790','uni07B0'],2,'SourceFitNoonu','sub')
    gsub+="    ignore sub @FIT_MEEMU uni07A8 uni0782.hand' uni07A8 @FIT_WORD;\n"
    gsub+=rule(['@FIT_MEEMU','uni07A8','uni0782.hand','uni07A8'],2,'SourceFitNoonu','sub')
    gsub+='} SourceFitContext;\nfeature calt { lookup SourceFitContext; } calt;\n'
    gpos=header+'''lookup SourceFitPlus20 { pos uni0782 20; } SourceFitPlus20;
lookup SourceFitPlus6 { pos uni0782 6; } SourceFitPlus6;
lookup SourceFitPlus32 { pos uni0787 32; } SourceFitPlus32;
lookup SourceFitPlus34 { pos uni0787.hand 34; } SourceFitPlus34;
lookup SourceFitSpacing {
'''
    for tokens,lookup in [
       (['uni0789','uni07A8','uni0782','uni07A8'],'SourceFitPlus20'),
       (['uni0789.hand','uni07A8','uni0782','uni07A8'],'SourceFitPlus6'),
       (['uni0789.hand','uni07A6','uni0782','uni07B0'],'SourceFitPlus6'),
       (['uni0789','uni07A6','uni0787','uni07A8'],'SourceFitPlus32'),
       (['uni0789','uni07A6','uni0787.hand','uni07A8'],'SourceFitPlus34')]:
        gpos+=rule(tokens,2,lookup,'pos')
    gpos+='} SourceFitSpacing;\nfeature kern { lookup SourceFitSpacing; } kern;\n'
    calt=next(r.Feature for r in font['GSUB'].table.FeatureList.FeatureRecord if r.FeatureTag=='calt')
    gsub_index=max(calt.LookupListIndex)+1
    gsub_count=merge(font,gsub,'GSUB','calt',gsub_index)
    mark=next(r.Feature for r in font['GPOS'].table.FeatureList.FeatureRecord if r.FeatureTag=='mark')
    gpos_index=min(mark.LookupListIndex)
    gpos_count=merge(font,gpos,'GPOS','kern',gpos_index)
    family='Fili Manuscript Research 06'
    names={1:family,2:'Regular',3:'Fili Manuscript Research 06 Regular 0.600 20261228',
      4:family+' Regular',5:'Version 0.600; research prototype',6:'FiliManuscriptResearch06-Regular',
      10:'Research prototype: source-derived neighbor fitting with existing outlines; optional ss04 bridges remain experimental.',
      16:family,17:'Regular'}
    for rec in list(font['name'].names):
        if rec.nameID in names:
            font['name'].setName(names[rec.nameID],rec.nameID,rec.platformID,rec.platEncID,rec.langID)
    for key in [16,17]:font['name'].setName(names[key],key,3,1,0x409)
    font['head'].fontRevision=.6;font.recalcTimestamp=False
    args.output_dir.mkdir(parents=True,exist_ok=True)
    target=args.output_dir/'FiliManuscriptResearch06-Regular.ttf'
    font.save(target)
    final=TTFont(target)
    for t,h in preserved.items():
        if hashlib.sha256(final.getTableData(t)).hexdigest()!=h:
            raise AssertionError(f'Preservation failure: {t}')
    font.flavor='woff2';woff=target.with_suffix('.woff2');font.save(woff)
    (args.output_dir/'source-fit.gsub.fea').write_text(gsub)
    (args.output_dir/'source-fit.gpos.fea').write_text(gpos)
    report={'status':'0.600 research prototype; not a production release',
      'family':family,'source_font_sha256':EXPECTED,
      'ttf':target.name,'ttf_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'ttf_bytes':target.stat().st_size,
      'woff2':woff.name,'woff2_sha256':hashlib.sha256(woff.read_bytes()).hexdigest(),'woff2_bytes':woff.stat().st_size,
      'outline_glyph_count':len(final.getGlyphOrder()),'glyphs_added':0,
      'unchanged_tables':preserved,
      'insertions':{'GSUB':{'index':gsub_index,'lookups':gsub_count},'GPOS':{'index':gpos_index,'lookups':gpos_count}},
      'rules':[
       {'feature':'calt','input':'ހިރާއް, when original calt selected Raa.hand','output':'existing normal Raa','advance_change':0},
       {'feature':'calt','input':'word-initial މައި','output':'existing Meemu.hand','advance_change':0},
       {'feature':'calt','input':'މިނި at word end or continuing as މިނިސް','output':'existing normal Noonu','advance_change':0},
       {'feature':'kern','input':'މިނި with normal Meemu and normal Noonu','second_base_advance_change':20},
       {'feature':'kern','input':'މިނި or މަން with Meemu.hand and normal Noonu','second_base_advance_change':6},
       {'feature':'kern','input':'މައި with normal Meemu and normal Alifu','second_base_advance_change':32},
       {'feature':'kern','input':'މައި with normal Meemu and Alifu.hand','second_base_advance_change':34}],
      'eligibility':'Exact supported fili/neighborhood list; extra marks and scoped controls block. Other valid fili and missing/ambiguous contexts retain prior behavior.',
      'ss04':'Same four optional experimental pairs and existing bridge designs; off by default. New calt may select a different pre-existing connected variant. Ordinary spacing rules do not run inside a ligature.',
      'unicode':'No character mappings or stored Unicode changed.',
      'evidence':'work/research_v06/engineering/candidate-geometric-measurements.json',
      'specimens':['ދިވެހިރާއްޖެގެ އެންމެ','މިނިސްޓްރީ','މައި','އެންވަޔަރްމަންޓް']}
    (args.output_dir/'build-summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    assert hashlib.sha256(args.source_font.read_bytes()).hexdigest()==EXPECTED
    print(json.dumps({k:report[k] for k in ['status','family','ttf','ttf_sha256','ttf_bytes','woff2_bytes','glyphs_added']},indent=2))

if __name__=='__main__':main()
