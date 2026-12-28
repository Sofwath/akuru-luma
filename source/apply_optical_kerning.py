#!/usr/bin/env python3
"""Add measured, mark-aware Thaana spacing to an uncompiled outline master.

This changes GPOS only. It preserves outlines, cmap, GSUB and typed characters.
The later smart-font compiler restores/expands its temporary glyphs before GPOS,
so the same spacing applies to explicit and font-supplied fili.
"""
from pathlib import Path
import argparse,json
from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

HERE=Path(__file__).resolve().parent


def apply_font(font,source_dir=HERE):
    source_dir=Path(source_dir)
    data=json.loads((source_dir/'data/optical-kerning.json').read_text())
    cmap=font.getBestCmap();order=set(font.getGlyphOrder())
    cps=sorted({cp for a,ma,b,mb,value in data['rules'] for cp in (a,b)})
    classes={cp:[cmap[cp]]+([cmap[cp]+'.hand'] if cmap[cp]+'.hand' in order else []) for cp in cps}
    fea=['languagesystem DFLT dflt;','languagesystem thaa dflt;','languagesystem latn dflt;']
    fea += [f'@K{cp:04X} = ['+' '.join(names)+'];' for cp,names in classes.items()]
    fea += ['@KBASES = ['+' '.join(n for ns in classes.values() for n in ns)+'];']
    amounts=sorted({rule[4] for rule in data['rules']})
    # With a logical RTL pair A,B, B appears to the left. Reducing B's advance
    # moves A closer to B. Reducing only A's advance would shrink the line box
    # without reducing the internal gap.
    for amount in amounts:
        fea += [f'lookup Tighten{amount} {{',f'pos @KBASES <0 0 -{amount} 0>;',f'}} Tighten{amount};']
    fea += ['lookup MarkAwareSpacing useExtension {']
    previous_pair=None
    for first,m1,second,m2,amount in data['rules']:
        pair=(first,second)
        if previous_pair is not None and pair!=previous_pair:fea.append('subtable;')
        previous_pair=pair
        left=f'@K{first:04X}'+(' '+cmap[m1] if m1 else '')
        fea += [f"pos {left} @K{second:04X}' lookup Tighten{amount} {cmap[m2]};"]
    fea += ['} MarkAwareSpacing;','feature kern { lookup MarkAwareSpacing; } kern;']
    # Include the exact existing attachment definitions after spacing, so mark
    # placement follows the adjusted base positions. No mark is skipped in the
    # contextual spacing lookup: actual fili are part of the safety condition.
    old=(source_dir/'outline-layout.fea').read_text()
    fea.append(old[old.index('markClass '):])
    layout='\n'.join(fea)
    addOpenTypeFeaturesFromString(font,layout,tables=['GPOS'])
    font['head'].fontRevision=0.3
    replacements={3:'Fili Manuscript Regular 0.300 20261228',5:'Version 0.300',
                  10:'Reference-derived Thaana with contextual handwriting, mark-aware optical spacing and optional smart fili. Prototype 0.3.'}
    for record in font['name'].names:
        if record.nameID in replacements:
            font['name'].setName(replacements[record.nameID],record.nameID,record.platformID,record.platEncID,record.langID)
    font.recalcTimestamp=False
    return data,layout


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path);p.add_argument('output',type=Path)
    args=p.parse_args()
    if args.input.resolve()==args.output.resolve():raise ValueError('Input and output must differ')
    f=TTFont(args.input);data,layout=apply_font(f);f.save(args.output)
    args.output.with_suffix('.kerning.fea').write_text(layout)
    print(json.dumps(data['selection'],indent=2))
