#!/usr/bin/env python3
"""Check default joins, guarded scope, anchor ownership and actual geometry."""
from __future__ import annotations
import argparse
from collections import Counter
from io import BytesIO
import json
from pathlib import Path
import random
import time
import gzip
import hashlib

from fontTools.ttLib import TTFont
import uharfbuzz as hb
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy import ndimage
from proof_geometry import raster, metrics

ROOT=Path(__file__).resolve().parents[2]


class Shaper:
    def __init__(self,path):
        self.tt=TTFont(path,recalcTimestamp=False)
        self.order=self.tt.getGlyphOrder()
        if self.tt.flavor:
            self.tt.flavor=None
            b=BytesIO();self.tt.save(b);blob=b.getvalue()
        else:blob=path.read_bytes()
        self.font=hb.Font(hb.Face(blob));self.font.scale=(1000,1000)
    def shape(self,text,features=None,normalize=False):
        b=hb.Buffer();b.add_str(text);b.script='Thaa';b.direction='rtl';b.language='dv'
        hb.shape(self.font,b,features or {})
        return tuple((self.order[i.codepoint].removesuffix('.focus') if normalize else self.order[i.codepoint],
                      p.x_advance,p.y_advance,p.x_offset,p.y_offset)
                     for i,p in zip(b.glyph_infos,b.glyph_positions))


def run(folder,output):
    started=time.perf_counter()
    base=Shaper(ROOT/'fonts/0.7/AkuruLuma07-Regular.ttf')
    normal=Shaper(folder/'AkuruLuma071-Regular.ttf')
    joined=Shaper(folder/'AkuruLuma071Joined-Regular.ttf')
    web=Shaper(folder/'AkuruLuma071Joined-Regular.woff2')
    metadata=json.loads((folder/'build-metadata.json').read_text())
    groups={};failures=[]
    def check(group,condition,text='',**details):
        groups.setdefault(group,Counter())['pass' if condition else 'fail']+=1
        if not condition and len(failures)<40:failures.append({'group':group,'text':text,**details})
    def names(result):return [g[0] for g in result]
    def ligs(result):return [g for g in result if g[0].startswith('conn.lig.')]
    changed=set(metadata['modified_glyphs'])
    for font,expected_family,expected_ps in [
        (normal.tt,'Akuru Luma 071','AkuruLuma071-Regular'),
        (joined.tt,'Akuru Luma 071 Joined','AkuruLuma071Joined-Regular')]:
        check('font_family_identity',all(n.toUnicode()==expected_family for n in font['name'].names if n.nameID in (1,16)))
        check('font_postscript_identity',all(n.toUnicode()==expected_ps for n in font['name'].names if n.nameID==6))
        check('font_version',abs(font['head'].fontRevision-0.710)<0.00001)
        check('cmap_preserved',font.getBestCmap()==base.tt.getBestCmap())
        check('glyph_inventory_preserved',font.getGlyphOrder()==base.order)
        for name in base.order:
            if name not in changed:
                check('unrelated_outlines_preserved',font['glyf'][name].compile(font['glyf'])==
                      base.tt['glyf'][name].compile(base.tt['glyf']),name)
                check('unrelated_metrics_preserved',font['hmtx'][name]==base.tt['hmtx'][name],name)
        for i,lookup in enumerate(base.tt['GSUB'].table.LookupList.Lookup):
            check('guarded_lookups_preserved',lookup==font['GSUB'].table.LookupList.Lookup[i],str(i))

    rows=json.loads(gzip.decompress((ROOT/'source/data/smart-rules.json.gz').read_bytes()))
    rng=random.Random(20261229)
    for tag,key in [('ss01','careful'),('ss02','explore')]:
        for raw,target in rng.sample(rows[key],1000):
            for mode in [{},{tag:1},{tag:1,'ss03':1,'ss05':1}]:
                check('feature_off_preservation',normal.shape(raw,mode)==base.shape(raw,mode),raw)
            check('completion_join_coexistence',joined.shape(raw,{tag:1})==
                  normal.shape(raw,{tag:1,'ss04':1}),raw)
            check('joined_no_double_application',joined.shape(raw,{'ss04':1,tag:1})==
                  joined.shape(raw,{tag:1}),raw)
    print('Existing completion and feature-off checks complete',flush=True)

    letters=[0x782,0x787,0x78E,0x780]
    vowels=list(range(0x7A6,0x7B1))
    sample=[]
    for second in letters:
        for m1 in vowels:
            for m2 in vowels:
                text=chr(0x789)+chr(m1)+chr(second)+chr(m2)
                sample.append(text)
                expected=normal.shape(text,{'ss04':1})
                check('default_join_activates',len(ligs(joined.shape(text)))==1,text)
                check('default_matches_optional_join',joined.shape(text)==expected,text)
                check('ss04_off_keeps_default_route',joined.shape(text,{'ss04':0})==expected,text)
                check('calt_only',joined.shape(text,{'liga':0})==expected,text)
                check('liga_only',joined.shape(text,{'calt':0})==
                      normal.shape(text,{'calt':0,'ss04':1}),text)
                check('both_default_routes_disabled',joined.shape(text,{'calt':0,'liga':0,'ss04':0})==
                      normal.shape(text,{'calt':0,'liga':0,'ss04':0}),text)
                check('no_double_joins',joined.shape(text,{'ss04':1})==expected,text)
                check('focus_retains_join_position',joined.shape(text,{'ss05':1},normalize=True)==expected,text)
                check('webfont_default_parity',web.shape(text)==joined.shape(text),text)
                check('webfont_focus_parity',web.shape(text,{'ss05':1})==joined.shape(text,{'ss05':1}),text)

    blockers=[' ','\u00a0','\t','\n','.',',','،','؛','؟','-','(',')','\u200c','\u200d','\u200b','\u200e','\u200f','\u00ad']
    for second in letters:
        for delimiter in blockers:
            for text in ['މަ'+delimiter+chr(second)+'ި','މ'+delimiter+'ަ'+chr(second)+'ި',
                         'މަ'+chr(second)+delimiter+'ި']:
                # Punctuation after the second base does not undo a legitimate
                # already-complete pair. Internal controls are conservatively
                # guarded in the source font; test the inherited decision too.
                expected=base.shape(text,{'ss04':1})
                must_block=not ligs(expected)
                check('boundary_decisions_preserved',bool(ligs(joined.shape(text)))==bool(ligs(expected)),text)
                if must_block:check('blocked_pair_has_no_ligature',not ligs(joined.shape(text)),text)
    for second in list(range(0x780,0x7A6))+[0x7B1]:
        if second in letters:continue
        text='މަ'+chr(second)+'ި'
        check('unlisted_pair_unjoined',not ligs(joined.shape(text)),text)
    for first in list(range(0x780,0x7A6))+[0x7B1]:
        if first==0x789:continue
        for second in letters:
            text=chr(first)+'ަ'+chr(second)+'ި'
            check('unlisted_first_unjoined',not ligs(joined.shape(text)),text)
    for text in ['ވދނ ސލމ','ވދނ\u00a0 ސލމ','ދިވެހ','މިހާރ']:
        check('completion_not_forced',joined.shape(text)==normal.shape(text,{'ss04':1}),text)

    # Exact logical-component mark anchors and valid caret positions.
    anchors={};ligature_tables=[]
    for lookup in normal.tt['GPOS'].table.LookupList.Lookup:
        for wrapper in lookup.SubTable:
            table=getattr(wrapper,'ExtSubTable',wrapper)
            if hasattr(table,'BaseCoverage'):
                anchors.update(dict(zip(table.BaseCoverage.glyphs,[r.BaseAnchor for r in table.BaseArray.BaseRecord])))
            if hasattr(table,'LigatureCoverage'):ligature_tables.append(table)
    geometry=[]
    for record in metadata['designs']:
        name=record['glyph']
        for n in (name,name+'f'):
            check('composite_overlap_flag',bool(normal.tt['glyf'][n].components[0].flags & 0x400),n)
            for table in ligature_tables:
                if n not in table.LigatureCoverage.glyphs:continue
                i=table.LigatureCoverage.glyphs.index(n)
                components=table.LigatureArray.LigatureAttach[i].ComponentRecord
                for c,source in enumerate([record['first'],record['second_anchor_source']]):
                    dx=record['first_x'] if c==0 else 0
                    for actual,original in zip(components[c].LigatureAnchor,anchors[source]):
                        check('logical_component_anchors',actual is None if original is None else
                              actual.XCoordinate==original.XCoordinate+dx and actual.YCoordinate==original.YCoordinate,n)
            caret=normal.tt['GDEF'].table.LigCaretList
            i=caret.Coverage.glyphs.index(n)
            x=caret.LigGlyph[i].CaretValue[0].Coordinate
            check('carets_inside_advance',0<x<record['advance'],n)
        m=metrics(normal.tt,record)
        geometry.append({'glyph':name,**m})
        check('one_continuous_base',m['full_components']==1,name)
        check('no_accidental_base_overlap',m['base_overlap_px']==0,name)
        check('open_form_no_artificial_counter',m['holes']==0,name)
        check('bridge_contacts_both_ends',m['bridge_contact_first_px']>100 and m['bridge_contact_second_px']>100,name)
        stroke=normal.tt['glyf'][name.replace('conn.lig.','conn.stroke.')]
        check('true_curve_points',any(not(f&1) for f in stroke.flags),name)
    print('Joining geometry and boundary checks complete',flush=True)

    # Body-size geometry is reported at an explicit antialias threshold. It is
    # not promoted to a blanket screen-rendering or readability guarantee.
    small=[]
    for record in metadata['designs']:
        glyph=normal.tt['glyf'][record['glyph']]
        parts=[(c.glyphName,c.x) for c in glyph.components]
        sizes={}
        for size in [20,24,32,48,96]:
            alpha=np.array(raster(normal.tt,parts,em=size))[:,:,3]
            counts={str(t):ndimage.label(alpha>=t,np.ones((3,3)))[1] for t in [32,64,128]}
            if size in (24,32):
                check('body_size_half_coverage_connection',counts['128']==1,f"{record['glyph']} at {size}px")
            sizes[str(size)]=counts
        small.append({'glyph':record['glyph'],'components_by_size_and_alpha_threshold':sizes})
    font_hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in sorted(folder.iterdir()) if p.suffix in ('.ttf','.woff2')}
    for entry in metadata['fonts']:
        for kind in ['ttf','woff2']:
            check('build_metadata_matches_file_hash',font_hashes[entry[kind]]==entry[kind+'_sha256'],entry[kind])
    report={'version':'0.710','pass':not failures,'groups':groups,
            'font_sha256':font_hashes,
            'reference_sha256':hashlib.sha256((ROOT/'fonts/0.7/AkuruLuma07-Regular.ttf').read_bytes()).hexdigest(),
            'build_metadata_sha256':hashlib.sha256((folder/'build-metadata.json').read_bytes()).hexdigest(),
            'total_pass':sum(x['pass'] for x in groups.values()),
            'total_fail':sum(x['fail'] for x in groups.values()),'failure_examples':failures,
            'geometry':geometry,'small_size_geometry':small,'engine':'HarfBuzz '+hb.version_string(),
            'seconds':round(time.perf_counter()-started,2),
            'limits':['Four original experimental stylistic pairs only.',
                      'Small-size grayscale continuity is threshold-dependent; inspect the provided raster proof.',
                      'These tests do not establish native Pages behavior or handwriting authenticity.']}
    output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ['geometry','small_size_geometry']},ensure_ascii=False,indent=2))
    return not failures


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fonts',type=Path,default=ROOT/'fonts/0.7.1')
    p.add_argument('--output',type=Path,default=ROOT/'fonts/0.7.1/validation.json')
    a=p.parse_args();raise SystemExit(0 if run(a.fonts,a.output) else 1)
