#!/usr/bin/env python3
"""Add corpus-selected optional GSUB features to a supplied handwritten font.

Never overwrites the input. Keeps existing GPOS/GDEF and copies the complete
dependency closure of the input's calt feature after the new smart features.
Temporary end-of-word glyphs give exact boundaries at both sides of every word.
"""
from __future__ import annotations
import argparse, copy, json, re, time
from collections import defaultdict
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables as ot
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
from fontTools.otlLib.builder import buildCoverage
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.ttGlyphPen import TTGlyphPen


def compile_font(input_path, output_path, rules_path):
    if input_path.resolve()==output_path.resolve():
        raise ValueError('Input and output paths must differ')
    begun=time.perf_counter()
    data=json.loads(rules_path.read_text())
    f=TTFont(input_path)
    original_gsub=copy.deepcopy(f['GSUB'].table) if 'GSUB' in f else None
    old_classes=f['GDEF'].table.GlyphClassDef.classDefs if 'GDEF' in f and f['GDEF'].table.GlyphClassDef else {}
    classes=old_classes
    cmap=f.getBestCmap();cpnames={cp:cmap[cp] for cp in range(0x780,0x7b2)}
    chars=list(map(chr,range(0x780,0x7b2)))
    originals=[cpnames[ord(x)] for x in chars]
    if any(n.startswith('smt.') for n in f.getGlyphOrder()):
        raise ValueError('Input already contains compiled smart glyphs')

    def clone(n,src):
        f.setGlyphOrder(f.getGlyphOrder()+[n])
        glyph=Glyph();glyph.numberOfContours=-1
        part=GlyphComponent();part.glyphName=src;part.x=part.y=0;part.flags=0x4
        glyph.components=[part]
        f['glyf'][n]=glyph;f['hmtx'][n]=f['hmtx'][src]
        if src in classes:classes[n]=classes[src]
        return n

    def names(s):return ' '.join(cmap[ord(x)] for x in s)
    ends={x:clone(f'smt.end.{ord(x):04X}',cmap[ord(x)]) for x in chars}
    outputs={};holds={}
    units=defaultdict(dict)

    def encoded(raw):
        return [ends[x] if x!=' ' and (i+1==len(raw) or raw[i+1]==' ') else cmap[ord(x)]
                for i,x in enumerate(raw)]

    def added(pair):
        if pair not in outputs:
            outputs[pair]=clone('smt.put.'+str(len(outputs)),cmap[ord(pair[0])])
        return outputs[pair]

    token=re.compile('[ހ-ޥޱ][ަ-ް]?| ')
    def compile_rows(items):
        rows=defaultdict(list)
        for raw,target in items:
            ins=encoded(raw);changes=[];ix=0
            a,b=token.findall(raw),token.findall(target)
            if ''.join(a)!=raw or ''.join(b)!=target or len(a)!=len(b):
                raise ValueError(('Invalid preserving rule',raw,target))
            for p,q in zip(a,b):
                if p!=q:
                    if not(len(p)==1 and len(q)==2 and p==q[0]):
                        raise ValueError(('Rule overwrites typed content',raw,target,p,q))
                    units[q[1]][ins[ix]]=added(q)
                    changes.append((ix,q[1]))
                ix+=len(p)
            if not changes:raise ValueError(('Empty selection rule',raw,target))
            rows[ins[0]].append((ins[1:],changes))
        return rows

    careful=dict(data['careful']);explore=dict(data['explore'])
    for raw,target in careful.items():
        if explore.get(raw)!=target:raise ValueError('Explore must contain Careful unchanged')
    groups={
        'carefulContext':[(a,b) for a,b in careful.items() if ' ' in a],
        'exploreContext':[(a,b) for a,b in explore.items() if ' ' in a and a not in careful],
        'carefulWords':[(a,b) for a,b in careful.items() if ' ' not in a],
        'exploreWords':[(a,b) for a,b in explore.items() if ' ' not in a and a not in careful],
    }
    rows={k:compile_rows(v) for k,v in groups.items()}
    holdmap={}
    def guard_rows(items):
        out=defaultdict(list)
        for raw,index in items:
            ins=encoded(raw);src=ins[index]
            if src not in holds:
                # A held glyph renders like its untagged original and blocks
                # every later selection until the final restore pass.
                normal=cmap[ord(raw[index])]
                holds[src]=clone('smt.hold.'+str(len(holds)),normal)
                holdmap[src]=holds[src]
            out[ins[0]].append((ins[1:],[(index,'HOLD')]))
        return out
    guards={k:guard_rows(data[k]) for k in ['careful_conflicts','explore_conflicts']}

    # Proofing clones preserve the source fili and add a small hollow diamond.
    proof={}
    for cp in range(0x7a6,0x7b1):
        src=cmap[cp];n=src+'.proof';g=f['glyf'][src];g.recalcBounds(f['glyf'])
        p=TTGlyphPen(f.getGlyphSet());g.draw(p,f['glyf'])
        cx=g.xMax+65;cy=(g.yMin+g.yMax)/2;r=34;inner=23
        p.moveTo((cx,cy+r));p.lineTo((cx+r,cy));p.lineTo((cx,cy-r));p.lineTo((cx-r,cy));p.closePath()
        p.moveTo((cx,cy+inner));p.lineTo((cx-inner,cy));p.lineTo((cx,cy-inner));p.lineTo((cx+inner,cy));p.closePath()
        f.setGlyphOrder(f.getGlyphOrder()+[n]);f['glyf'][n]=p.glyph();f['hmtx'][n]=f['hmtx'][src];classes[n]=3
        proof[src]=n

    # Add the new mark names to all relevant positioning coverages.
    def duplicate_records(coverage, records):
        additions=[(proof[n],copy.deepcopy(records[i])) for i,n in enumerate(coverage.glyphs) if n in proof]
        for name,record in additions:coverage.glyphs.append(name);records.append(record)
    for lookup in f['GPOS'].table.LookupList.Lookup:
        for tab in lookup.SubTable:
            if lookup.LookupType==9:tab=tab.ExtSubTable
            if hasattr(tab,'MarkCoverage') and hasattr(tab,'MarkArray'):
                duplicate_records(tab.MarkCoverage,tab.MarkArray.MarkRecord)
                tab.MarkArray.MarkCount=len(tab.MarkArray.MarkRecord)
            if hasattr(tab,'Mark1Coverage'):
                duplicate_records(tab.Mark1Coverage,tab.Mark1Array.MarkRecord)
                tab.Mark1Array.MarkCount=len(tab.Mark1Array.MarkRecord)
            if hasattr(tab,'Mark2Coverage'):
                duplicate_records(tab.Mark2Coverage,tab.Mark2Array.Mark2Record)
                tab.Mark2Array.Mark2Count=len(tab.Mark2Array.Mark2Record)

    fea=['languagesystem DFLT dflt; languagesystem thaa dflt; languagesystem latn dflt;',
         '@all = ['+' '.join(originals)+'];',
         '@ends = ['+' '.join(ends.values())+'];',
         '@word = ['+' '.join(originals+list(ends.values())+list(outputs.values())+list(holds.values()))+'];']
    for mark,mapping in units.items():
        tag='fill'+str(ord(mark))
        fea += [f'lookup {tag} {{']+[f'sub {a} by {b};' for a,b in mapping.items()]+['} '+tag+';']
    fea += ['lookup holdStart {']+[f'sub {a} by {b};' for a,b in holdmap.items()]+['} holdStart;']
    fea += ['lookup tagEnds {',"ignore sub @all' @all;","sub @all' by @ends;",'} tagEnds;']
    # Every large selector begins with the same no-interior-match guard. The
    # following generated format-1 rules include tagged ends for every word.
    selectors=['carefulGuard','exploreGuard','carefulContext','exploreContext','carefulWords','exploreWords']
    for k in selectors:
        fea += [f'lookup {k} useExtension {{',"ignore sub @word @all';",'} '+k+';']
    fea += ['lookup restore {','sub @ends by @all;']
    for source,held in holds.items():
        normal = source
        if source in ends.values():normal=cmap[ord(next(c for c,e in ends.items() if e==source))]
        fea.append(f'sub {held} by {normal};')
    fea += ['} restore;','lookup expand {']+[f'sub {v} by {names(k)};' for k,v in outputs.items()]+['} expand;']
    base_names=[]
    for cp in list(range(0x780,0x7a6))+[0x7b1]:
        n=cmap[cp];base_names.append(n)
        base_names.extend(x for x in f.getGlyphOrder() if x.startswith(n+'.') and not x.endswith('.proof'))
    mark_names=list(proof)
    fea += ['@base = ['+' '.join(dict.fromkeys(base_names))+'];',
            '@marks = ['+' '.join(mark_names)+'];',
            '@proof = ['+' '.join(proof.values())+'];',
            'lookup proofFili {',"ignore sub @base @marks';","sub @marks' by @proof;",'} proofFili;']
    fea += ['feature ss01 { featureNames { name "Careful fili"; };',
            'lookup tagEnds; lookup carefulGuard; lookup carefulContext; lookup carefulWords; lookup restore; lookup expand;',
            '} ss01;',
            'feature ss02 { featureNames { name "Explore bare words"; };',
            'lookup tagEnds; lookup exploreGuard; lookup carefulContext; lookup exploreContext; lookup carefulWords; lookup exploreWords; lookup restore; lookup expand;',
            '} ss02;',
            'feature ss03 { featureNames { name "Proofing hints"; }; lookup proofFili; } ss03;']
    fea_text='\n'.join(fea)
    # Stylistic-set featureNames require the name table as well as GSUB.
    addOpenTypeFeaturesFromString(f,fea_text,tables=['GSUB','name'])
    look=f['GSUB'].table.LookupList.Lookup
    indices={m:next(i for i,l in enumerate(look) if l.LookupType==1 and l.SubTable[0].mapping==mp) for m,mp in units.items()}
    indices['HOLD']=next(i for i,l in enumerate(look) if l.LookupType==1 and l.SubTable[0].mapping==holdmap)
    extension_lookups=[l for l in look if l.LookupType==7]
    if len(extension_lookups)!=len(selectors):raise ValueError('Unexpected extension lookup inventory')
    lookup_by_name=dict(zip(selectors,extension_lookups))
    compiled_rows={'carefulGuard':guards['careful_conflicts'],'exploreGuard':guards['explore_conflicts'],**rows}
    reverse=f.getReverseGlyphMap()
    for name,collection in compiled_rows.items():
        select=lookup_by_name[name]
        for first,items in collection.items():
            for j in range(0,len(items),250):
                tab=ot.ChainContextSubst();tab.Format=1;tab.Coverage=buildCoverage([first],reverse)
                rs=ot.ChainSubRuleSet();rs.ChainSubRule=[]
                for rest,changes in items[j:j+250]:
                    r=ot.ChainSubRule();r.Backtrack=[];r.LookAhead=[];r.Input=rest;r.InputGlyphCount=1+len(rest);r.SubstLookupRecord=[]
                    for ix,m in changes:
                        rec=ot.SubstLookupRecord();rec.SequenceIndex=ix;rec.LookupListIndex=indices[m];r.SubstLookupRecord.append(rec)
                    rs.ChainSubRule.append(r)
                tab.ChainSubRuleSet=[rs]
                ext=ot.ExtensionSubst();ext.Format=1;ext.ExtensionLookupType=6;ext.ExtSubTable=tab
                select.SubTable.append(ext)

    # Copy original handwriting and optional connections, after smart-fili
    # restoration/expansion. Dependencies retain their original order, so calt
    # chooses source variants before ss04 forms a selected pair ligature.
    copied_calt=0
    if original_gsub:
        old_lookups=original_gsub.LookupList.Lookup
        design_features=[(r.FeatureTag,r.Feature) for r in original_gsub.FeatureList.FeatureRecord if r.FeatureTag in ['calt','ss04']]
        wanted=set()
        def collect_value(v):
            if isinstance(v,list):
                for x in v:collect_value(x)
            elif hasattr(v,'__dict__'):
                for k,x in vars(v).items():
                    if k=='LookupListIndex':collect_lookup(x)
                    else:collect_value(x)
        def collect_lookup(i):
            if i not in wanted:wanted.add(i);collect_value(old_lookups[i])
        for tag,feature in design_features:
            for i in feature.LookupListIndex:collect_lookup(i)
        mapping={old:len(look)+j for j,old in enumerate(sorted(wanted))}
        def remap(v):
            if isinstance(v,list):
                for x in v:remap(x)
            elif hasattr(v,'__dict__'):
                for k,x in vars(v).items():
                    if k=='LookupListIndex':setattr(v,k,mapping[x])
                    else:remap(x)
        for old in sorted(wanted):
            new=copy.deepcopy(old_lookups[old]);remap(new);look.append(new)
        if design_features:
            records=f['GSUB'].table.FeatureList.FeatureRecord
            new_records=[]
            for tag,feature in design_features:
                record=ot.FeatureRecord();record.FeatureTag=tag;record.Feature=copy.deepcopy(feature)
                record.Feature.LookupListIndex=[mapping[i] for i in feature.LookupListIndex]
                record.Feature.LookupCount=len(record.Feature.LookupListIndex)
                records.append(record);new_records.append(record)
            previous=list(records);records.sort(key=lambda r:r.FeatureTag)
            feature_mapping={i:records.index(r) for i,r in enumerate(previous)}
            for script in f['GSUB'].table.ScriptList.ScriptRecord:
                langsystems=[script.Script.DefaultLangSys]+[x.LangSys for x in script.Script.LangSysRecord]
                for lang in langsystems:
                    if lang:
                        lang.FeatureIndex=sorted(set([feature_mapping[i] for i in lang.FeatureIndex]+[records.index(r) for r in new_records]))
                        lang.FeatureCount=len(lang.FeatureIndex)
            copied_calt=len(wanted)
    f['GSUB'].table.LookupList.LookupCount=len(look)
    f['GSUB'].table.FeatureList.FeatureCount=len(f['GSUB'].table.FeatureList.FeatureRecord)
    # Final regular/proof mark identities let this stage reject extra fili.
    from apply_connection_outer_kerning import apply_font as add_connection_outer_kerning
    outer_spacing=add_connection_outer_kerning(f,Path(__file__).resolve().parent)
    if 'DSIG' in f:del f['DSIG']
    # Reference-derived tall fili reach above the old visual base's typographic
    # ascender. Keep the final line metrics large enough for the checked forms.
    f['hhea'].ascent=max(f['hhea'].ascent,1320)
    f['OS/2'].sTypoAscender=max(f['OS/2'].sTypoAscender,1320)
    f['OS/2'].usWinAscent=max(f['OS/2'].usWinAscent,1320)
    f.recalcTimestamp=False
    output_path.parent.mkdir(parents=True,exist_ok=True)
    f.save(output_path)
    web=TTFont(output_path);web.flavor='woff2'
    from fontTools.ttLib import woff2
    compress=woff2.brotli.compress
    try:
        # Level 7 gives a small offline font without making iterative builds
        # spend over a minute on maximum-compression Brotli.
        woff2.brotli.compress=lambda b,**kw:compress(b,**(kw|{'quality':7}))
        web.save(output_path.with_suffix('.woff2'))
    finally:
        woff2.brotli.compress=compress
    report={**data['stats'],'input_font':str(input_path),'output_font':str(output_path),
            'features':{'calt':'Handwriting alternates','kern':'Mark-aware optical spacing','ss01':'Careful fili','ss02':'Explore bare words','ss03':'Proofing hints','ss04':'Connected handwriting (experimental)'},
            'ttf_bytes':output_path.stat().st_size,'woff2_bytes':output_path.with_suffix('.woff2').stat().st_size,
            'handwriting_lookups_preserved':copied_calt,'temporary_glyphs':len(ends)+len(outputs)+len(holds),
            'proof_mark_glyphs':len(proof),'compile_seconds':round(time.perf_counter()-begun,2),
            'notes':['All smart/proofing/connected-style features are off by default.','Choose ss01 or ss02, not both, in application controls.',
            'ss04 joins only four selected prototype pairs; it is not a universal Thaana joining rule set.',
            'ss03 flags orphan/consecutive fili only; it does not check the spelling of whole words.',
            'Neighbor context needs a shared shaping run across spaces.','No feature changes stored Unicode.']}
    output_path.with_suffix('.smart.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    output_path.with_suffix('.smart.fea').write_text(fea_text)
    output_path.with_suffix('.connected-outer.gsub.fea').write_text(outer_spacing.pop('gsub'))
    output_path.with_suffix('.connected-outer.gpos.fea').write_text(outer_spacing.pop('gpos'))
    output_path.with_suffix('.connected-outer.json').write_text(json.dumps(outer_spacing,ensure_ascii=False,indent=2))
    print(json.dumps(report,ensure_ascii=False,indent=2),flush=True)
    return report


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--rules',type=Path,default=Path(__file__).parent/'data/smart-rules.json')
    a=p.parse_args();compile_font(a.input,a.output,a.rules)
