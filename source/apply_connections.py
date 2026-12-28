#!/usr/bin/env python3
"""Add selected optional two-letter connections, SS04, to a Thaana font.

The same operation accepts the outline master before smart compilation and the
compiled font for a rapid pilot. No existing glyph or Unicode mapping changes.
"""
from pathlib import Path
import argparse,copy,json,math
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables as ot
from fontTools.ttLib.tables._g_l_y_f import Glyph,GlyphComponent
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.otlLib.builder import buildCoverage,buildLigCaretList
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

HERE=Path(__file__).resolve().parent


def bridge_glyph(start,end,data):
    dx,dy=end[0]-start[0],end[1]-start[1]
    length=math.hypot(dx,dy);nx,ny=-dy/length,dx/length
    mid=((start[0]+end[0])/2+nx*data['bridge_bend'],(start[1]+end[1])/2+ny*data['bridge_bend'])
    upper=[];lower=[]
    for i in range(25):
        t=i/24;u=1-t
        x=u*u*start[0]+2*u*t*mid[0]+t*t*end[0];y=u*u*start[1]+2*u*t*mid[1]+t*t*end[1]
        vx=2*(u*(mid[0]-start[0])+t*(end[0]-mid[0]));vy=2*(u*(mid[1]-start[1])+t*(end[1]-mid[1]))
        norm=math.hypot(vx,vy);px,py=-vy/norm,vx/norm
        width=data['bridge_neck_width']+(data['bridge_end_width']-data['bridge_neck_width'])*abs(2*t-1)**2
        upper.append((round(x+px*width/2),round(y+py*width/2)))
        lower.append((round(x-px*width/2),round(y-py*width/2)))
    pts=upper+lower[::-1]
    area=sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
    if area>0:pts.reverse()
    pen=TTGlyphPen(None);pen.moveTo(pts[0])
    for p in pts[1:]:pen.lineTo(p)
    pen.closePath();return pen.glyph(),length


def add_glyph(font,name,glyph,advance):
    font.setGlyphOrder(font.getGlyphOrder()+[name]);font['glyf'][name]=glyph;glyph.recalcBounds(font['glyf'])
    font['hmtx'][name]=(advance,getattr(glyph,'xMin',0))


def append_gsub(font,fea):
    temp=TTFont();temp.setGlyphOrder(font.getGlyphOrder());temp['name']=copy.deepcopy(font['name'])
    addOpenTypeFeaturesFromString(temp,fea,tables=['GSUB'])
    font['name']=temp['name'];src=temp['GSUB'].table;dst=font['GSUB'].table
    offset=len(dst.LookupList.Lookup)
    def remap(value):
        if isinstance(value,list):
            for item in value:remap(item)
        elif hasattr(value,'__dict__'):
            for key,item in vars(value).items():
                if key=='LookupListIndex':setattr(value,key,item+offset)
                else:remap(item)
    for lookup in src.LookupList.Lookup:
        lookup=copy.deepcopy(lookup);remap(lookup);dst.LookupList.Lookup.append(lookup)
    dst.LookupList.LookupCount=len(dst.LookupList.Lookup)
    old=list(dst.FeatureList.FeatureRecord)
    rec=copy.deepcopy(next(r for r in src.FeatureList.FeatureRecord if r.FeatureTag=='ss04'))
    rec.Feature.LookupListIndex=[i+offset for i in rec.Feature.LookupListIndex]
    dst.FeatureList.FeatureRecord.append(rec);dst.FeatureList.FeatureRecord.sort(key=lambda r:r.FeatureTag)
    remap_features={i:dst.FeatureList.FeatureRecord.index(r) for i,r in enumerate(old)}
    new_index=dst.FeatureList.FeatureRecord.index(rec)
    for record in dst.ScriptList.ScriptRecord:
        for lang in [record.Script.DefaultLangSys]+[x.LangSys for x in record.Script.LangSysRecord]:
            if lang:
                lang.FeatureIndex=sorted(set([remap_features[i] for i in lang.FeatureIndex]+[new_index]))
                lang.FeatureCount=len(lang.FeatureIndex)
                if lang.ReqFeatureIndex!=0xffff:lang.ReqFeatureIndex=remap_features[lang.ReqFeatureIndex]
    dst.FeatureList.FeatureCount=len(dst.FeatureList.FeatureRecord)


def apply_font(font,source_dir=HERE):
    source_dir=Path(source_dir);data=json.loads((source_dir/'data/connected-pairs.json').read_text())
    if any(n.startswith('conn.') for n in font.getGlyphOrder()):raise ValueError('Input already has connection glyphs')
    cmap=font.getBestCmap();glyph_order=set(font.getGlyphOrder())
    gpos=font['GPOS'].table;mark_feature=next(r.Feature for r in gpos.FeatureList.FeatureRecord if r.FeatureTag=='mark')
    original_mark=None
    for index in mark_feature.LookupListIndex:
        lookup=gpos.LookupList.Lookup[index]
        for tab in lookup.SubTable:
            if lookup.LookupType==9:tab=tab.ExtSubTable
            if hasattr(tab,'BaseCoverage'):original_mark=tab;break
        if original_mark is not None:break
    if original_mark is None:raise ValueError('Expected mark-to-base table')
    anchors={n:r.BaseAnchor for n,r in zip(original_mark.BaseCoverage.glyphs,original_mark.BaseArray.BaseRecord)}
    variants=lambda cp:[cmap[cp]]+([cmap[cp]+'.hand'] if cmap[cp]+'.hand' in glyph_order else [])
    ligatures=[];carets={};subs=[]
    for pair in data['pairs']:
        for ai,a in enumerate(variants(pair['first'])):
            for bi,b in enumerate(variants(pair['second'])):
                advance_b=font['hmtx'][b][0];advance_a=font['hmtx'][a][0]
                first_anchor=pair.get('first_hand_anchor',data['first_hand_anchor']) if ai else pair.get('first_anchor',data['first_anchor'])
                second_anchor=pair.get('second_hand_anchor',pair['second_anchor']) if bi else pair['second_anchor']
                start=(advance_b+first_anchor[0],first_anchor[1]);end=tuple(second_anchor)
                tag=f"{pair['first']:04X}_{pair['second']:04X}.{ai}{bi}"
                stroke='conn.stroke.'+tag;name='conn.lig.'+tag
                bridge_added=f'{ai}{bi}' not in pair.get('already_touching_variants',[])
                g,length=bridge_glyph(start,end,data)
                if not bridge_added:g=TTGlyphPen(None).glyph()
                add_glyph(font,stroke,g,0)
                lg=Glyph();lg.numberOfContours=-1;lg.components=[]
                parts=[(b,0),(a,advance_b)]+([(stroke,0)] if bridge_added else [])
                for index,(part,x) in enumerate(parts):
                    component=GlyphComponent();component.glyphName=part;component.x=x;component.y=0
                    component.flags=0x400 if index==0 else 0;lg.components.append(component)
                add_glyph(font,name,lg,advance_a+advance_b)
                font['GDEF'].table.GlyphClassDef.classDefs[name]=2;carets[name]=[advance_b]
                first=copy.deepcopy(anchors[a]);second=copy.deepcopy(anchors[b])
                for anchor in first:
                    if anchor:anchor.XCoordinate+=advance_b
                ligatures.append({'name':name,'first':a,'second':b,'advance':advance_a+advance_b,
                                  'first_x':advance_b,'anchors':[first,second],
                                  'bridge_start':start,'bridge_end':end,'bridge_length':round(length,2),'bridge_added':bridge_added})
                subs.append(f'sub {a} {b} by {name};')
    firsts=sorted({r['first'] for r in ligatures});seconds=sorted({r['second'] for r in ligatures})
    policy=data['control_policy']
    controls=sorted({cmap[cp] for cp in policy['mapped_blockers'] if cp in cmap})
    if policy.get('unsupported_glyph_guard'):controls.append('.notdef')
    fea='\n'.join(['languagesystem DFLT dflt; languagesystem thaa dflt; languagesystem latn dflt;',
        '@CONNECT_FIRST = ['+' '.join(firsts)+'];','@CONNECT_SECOND = ['+' '.join(seconds)+'];',
        '@CONNECT_CONTROLS = ['+' '.join(controls)+'];',
        'lookup FormConnections { lookupflag IgnoreMarks;',*subs,'} FormConnections;',
        'lookup SelectConnections { lookupflag IgnoreMarks;',
        "ignore sub @CONNECT_FIRST' @CONNECT_CONTROLS @CONNECT_SECOND;",
        "ignore sub @CONNECT_FIRST' @CONNECT_SECOND @CONNECT_CONTROLS;",
        "sub @CONNECT_FIRST' lookup FormConnections @CONNECT_SECOND;",'} SelectConnections;',
        'feature ss04 { featureNames { name "Connected handwriting (experimental)"; }; lookup SelectConnections; } ss04;'])
    append_gsub(font,fea)
    tab=ot.MarkLigPos();tab.Format=1;tab.MarkCoverage=copy.deepcopy(original_mark.MarkCoverage)
    tab.MarkArray=copy.deepcopy(original_mark.MarkArray);tab.ClassCount=original_mark.ClassCount
    by_name={r['name']:r for r in ligatures};reverse=font.getReverseGlyphMap()
    tab.LigatureCoverage=buildCoverage(list(by_name),reverse);tab.LigatureArray=ot.LigatureArray();tab.LigatureArray.LigatureAttach=[]
    for name in tab.LigatureCoverage.glyphs:
        attach=ot.LigatureAttach();attach.ComponentRecord=[];attach.ComponentCount=2
        for component_anchors in by_name[name]['anchors']:
            rec=ot.ComponentRecord();rec.LigatureAnchor=copy.deepcopy(component_anchors);attach.ComponentRecord.append(rec)
        tab.LigatureArray.LigatureAttach.append(attach)
    tab.LigatureArray.LigatureCount=len(tab.LigatureArray.LigatureAttach)
    lookup=ot.Lookup();lookup.LookupType=5;lookup.LookupFlag=0;lookup.SubTable=[tab];lookup.SubTableCount=1
    insert=max(mark_feature.LookupListIndex)+1
    gpos.LookupList.Lookup.insert(insert,lookup);gpos.LookupList.LookupCount=len(gpos.LookupList.Lookup)
    for rec in gpos.FeatureList.FeatureRecord:
        rec.Feature.LookupListIndex=[i+1 if i>=insert else i for i in rec.Feature.LookupListIndex]
        if rec.FeatureTag=='mark':rec.Feature.LookupListIndex.append(insert);rec.Feature.LookupListIndex.sort()
        rec.Feature.LookupCount=len(rec.Feature.LookupListIndex)
    old_carets=font['GDEF'].table.LigCaretList
    if old_carets and old_carets.Coverage and old_carets.Coverage.glyphs:raise ValueError('Existing caret records need merging')
    font['GDEF'].table.LigCaretList=buildLigCaretList(carets,{},reverse)
    font['head'].fontRevision=0.5
    replacements={3:'Fili Manuscript Regular 0.500 20261228',5:'Version 0.500',
      10:'Thaana prototype with smart fili, mark-aware spacing and an optional experimental selected-pair connected handwriting style (ss04).'}
    for rec in font['name'].names:
        if rec.nameID in replacements:font['name'].setName(replacements[rec.nameID],rec.nameID,rec.platformID,rec.platEncID,rec.langID)
    font.recalcTimestamp=False
    report={k:v for k,v in data.items() if k!='pairs'};report['pairs']=data['pairs'];report['ligature_glyphs']=len(ligatures)
    report['glyphs']=[{k:v for k,v in r.items() if k!='anchors'} for r in ligatures]
    return report,fea


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('input',type=Path);parser.add_argument('output',type=Path)
    args=parser.parse_args()
    if args.input.resolve()==args.output.resolve():raise ValueError('Use a different output path')
    font=TTFont(args.input);report,fea=apply_font(font);font.save(args.output)
    args.output.with_suffix('.connections.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    args.output.with_suffix('.connections.fea').write_text(fea)
    print(json.dumps({'file':str(args.output),'pairs':len(report['pairs']),'ligatures':report['ligature_glyphs']},indent=2))
