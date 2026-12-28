#!/usr/bin/env python3
"""Measured outer spacing for fully marked connected-pair contexts only."""
from pathlib import Path
import copy, json, re
from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

HERE = Path(__file__).resolve().parent


def walk_refs(value, mapper):
    if isinstance(value, list):
        for item in value: walk_refs(item, mapper)
    elif hasattr(value, '__dict__'):
        for key, item in vars(value).items():
            if key == 'LookupListIndex':
                setattr(value, key, [mapper(i) for i in item] if isinstance(item, list) else mapper(item))
            else: walk_refs(item, mapper)


def merge_lookups(font, temporary, tag, feature_tag, insertion):
    destination, source = font[tag].table, temporary[tag].table
    if getattr(destination, 'FeatureVariations', None) is not None or getattr(source, 'FeatureVariations', None) is not None:
        raise ValueError('FeatureVariations remapping is not supported by this fixed-font stage')
    count = len(source.LookupList.Lookup)
    for lookup in destination.LookupList.Lookup:
        walk_refs(lookup, lambda i: i + count if i >= insertion else i)
    for record in destination.FeatureList.FeatureRecord:
        feature = record.Feature
        feature.LookupListIndex = [i + count if i >= insertion else i for i in feature.LookupListIndex]
    inserted = copy.deepcopy(source.LookupList.Lookup)
    for lookup in inserted: walk_refs(lookup, lambda i: i + insertion)
    destination.LookupList.Lookup[insertion:insertion] = inserted
    destination.LookupList.LookupCount = len(destination.LookupList.Lookup)
    target = next(r.Feature for r in destination.FeatureList.FeatureRecord if r.FeatureTag == feature_tag)
    additional = next(r.Feature for r in source.FeatureList.FeatureRecord if r.FeatureTag == feature_tag)
    target.LookupListIndex = sorted(set(target.LookupListIndex + [i + insertion for i in additional.LookupListIndex]))
    for record in destination.FeatureList.FeatureRecord:
        record.Feature.LookupCount = len(record.Feature.LookupListIndex)


def compile_fragment(font, feature, table):
    temporary = TTFont(); temporary.setGlyphOrder(font.getGlyphOrder())
    addOpenTypeFeaturesFromString(temporary, feature, tables=[table])
    return temporary


def apply_font(font, source_dir=HERE):
    source_dir = Path(source_dir)
    policy = json.loads((source_dir / 'data/connected-pairs.json').read_text())
    spacing = json.loads((source_dir / 'data/optical-kerning.json').read_text())
    originals = [n for n in font.getGlyphOrder() if re.fullmatch(r'conn\.lig\.[0-9A-F]{4}_[0-9A-F]{4}\.[01][01]', n)]
    if len(originals) != 4 * len(policy['pairs']): raise ValueError('Unexpected connected-form inventory')
    cmap = font.getBestCmap(); classes = font['GDEF'].table.GlyphClassDef.classDefs
    regular_marks = [cmap[cp] for cp in range(0x7A6, 0x7B1)]
    all_marks = sorted(n for n, kind in classes.items() if kind == 3)
    blockers = sorted({cmap[cp] for cp in policy['control_policy']['mapped_blockers'] if cp in cmap} | {'.notdef'})
    unsafe = sorted(set(all_marks + blockers))
    variants = lambda cp: [cmap[cp]] + ([cmap[cp] + '.hand'] if cmap[cp] + '.hand' in classes else [])
    first_cps = sorted({row['first'] for row in policy['pairs']})
    second_cps = sorted({row['second'] for row in policy['pairs']})
    firsts = sorted(n for cp in first_cps for n in variants(cp))
    seconds = sorted(n for cp in second_cps for n in variants(cp))
    base_cps = sorted({r[0] for r in spacing['rules']} | {r[2] for r in spacing['rules']})
    bases = sorted(n for cp in base_cps for n in variants(cp))
    copies = {name: name + 'f' for name in originals}
    if any(n in font.getGlyphOrder() for n in copies.values()): raise ValueError('Eligibility copies are already present')
    for name, copied in copies.items():
        font.setGlyphOrder(font.getGlyphOrder() + [copied])
        font['glyf'][copied] = copy.deepcopy(font['glyf'][name])
        font['hmtx'][copied] = font['hmtx'][name]; classes[copied] = 2

    caret_list = font['GDEF'].table.LigCaretList
    carets = dict(zip(caret_list.Coverage.glyphs, caret_list.LigGlyph))
    for name, copied in copies.items():
        caret_list.Coverage.glyphs.append(copied)
        caret_list.LigGlyph.append(copy.deepcopy(carets[name]))
    caret_list.LigGlyphCount = len(caret_list.LigGlyph)
    reverse = font.getReverseGlyphMap()
    sorted_carets = sorted(zip(caret_list.Coverage.glyphs, caret_list.LigGlyph), key=lambda row: reverse[row[0]])
    caret_list.Coverage.glyphs = [row[0] for row in sorted_carets]
    caret_list.LigGlyph = [row[1] for row in sorted_carets]
    for lookup in font['GPOS'].table.LookupList.Lookup:
        for wrapped in lookup.SubTable:
            table = getattr(wrapped, 'ExtSubTable', wrapped)
            if not hasattr(table, 'LigatureCoverage'): continue
            records = dict(zip(table.LigatureCoverage.glyphs, table.LigatureArray.LigatureAttach))
            for name, copied in copies.items():
                if name in records:
                    table.LigatureCoverage.glyphs.append(copied)
                    table.LigatureArray.LigatureAttach.append(copy.deepcopy(records[name]))
            table.LigatureArray.LigatureCount = len(table.LigatureArray.LigatureAttach)
            ordered = sorted(zip(table.LigatureCoverage.glyphs, table.LigatureArray.LigatureAttach), key=lambda row: reverse[row[0]])
            table.LigatureCoverage.glyphs = [row[0] for row in ordered]
            table.LigatureArray.LigatureAttach = [row[1] for row in ordered]

    cls = lambda label, names: '@' + label + ' = [' + ' '.join(names) + '];'
    common = ['languagesystem DFLT dflt;', 'languagesystem thaa dflt;', 'languagesystem latn dflt;',
              cls('FULL_FIRST', firsts), cls('FULL_SECOND', seconds), cls('VALID_FILI', regular_marks),
              cls('ALL_MARKS', all_marks), cls('BLOCKERS', blockers), cls('UNSAFE', unsafe),
              cls('ELIGIBLE_LIGS', list(copies.values())), cls('ORDINARY_BASES', bases)]
    substitutions = []
    for name, copied in copies.items():
        codes, forms = name.split('.')[-2:]
        a, b = ['uni' + cp for cp in codes.split('_')]
        a += '.hand' if forms[0] == '1' else ''; b += '.hand' if forms[1] == '1' else ''
        substitutions.append(f'sub {a} {b} by {copied};')
    gsub = '\n'.join(common + [
        'lookup FullyMarkedForms { lookupflag IgnoreMarks;', *substitutions, '} FullyMarkedForms;',
        'lookup SelectFullyMarked { lookupflag 0;',
        "ignore sub @FULL_FIRST' @BLOCKERS;",
        "ignore sub @FULL_FIRST' @VALID_FILI @BLOCKERS;",
        "ignore sub @FULL_FIRST' @VALID_FILI @FULL_SECOND @BLOCKERS;",
        "ignore sub @FULL_FIRST' @VALID_FILI @FULL_SECOND @VALID_FILI @UNSAFE;",
        "sub @FULL_FIRST' lookup FullyMarkedForms @VALID_FILI @FULL_SECOND @VALID_FILI;",
        '} SelectFullyMarked;', 'feature ss04 { lookup SelectFullyMarked; } ss04;'])
    original_feature = next(r.Feature for r in font['GSUB'].table.FeatureList.FeatureRecord if r.FeatureTag == 'ss04')
    dependencies = set(original_feature.LookupListIndex)
    def add_dependencies(value):
        if isinstance(value, list):
            for item in value: add_dependencies(item)
        elif hasattr(value, '__dict__'):
            for key, item in vars(value).items():
                if key == 'LookupListIndex':
                    if item not in dependencies:
                        dependencies.add(item); add_dependencies(font['GSUB'].table.LookupList.Lookup[item])
                else: add_dependencies(item)
    for index in list(dependencies): add_dependencies(font['GSUB'].table.LookupList.Lookup[index])
    merge_lookups(font, compile_fragment(font, gsub, 'GSUB'), 'GSUB', 'ss04', min(dependencies))

    kernel = common[:]
    for cp in base_cps: kernel.append(cls(f'BASE_{cp:04X}', variants(cp)))
    for cp in first_cps:
        kernel.append(cls(f'LIG_FIRST_{cp:04X}', [new for old, new in copies.items() if int(old.split('.')[-2].split('_')[0], 16) == cp]))
    for cp in second_cps:
        kernel.append(cls(f'LIG_LAST_{cp:04X}', [new for old, new in copies.items() if int(old.split('.')[-2].split('_')[1], 16) == cp]))
    amounts = sorted({row[4] for row in spacing['rules']})
    kernel.append(cls('SPACING_TARGETS', bases + list(copies.values())))
    for amount in amounts:
        kernel += [f'lookup ConnectedTighten{amount} {{', f'pos @SPACING_TARGETS <0 0 -{amount} 0>;', f'}} ConnectedTighten{amount};']
    kernel += ['lookup ConnectedOuterSpacing useExtension { lookupflag 0;',
        "ignore pos @ORDINARY_BASES @BLOCKERS @VALID_FILI @ELIGIBLE_LIGS' @VALID_FILI @VALID_FILI;",
        "ignore pos @ORDINARY_BASES @VALID_FILI @BLOCKERS @ELIGIBLE_LIGS' @VALID_FILI @VALID_FILI;",
        "ignore pos @ELIGIBLE_LIGS @VALID_FILI @VALID_FILI @BLOCKERS @ORDINARY_BASES' @VALID_FILI;",
        "ignore pos @ELIGIBLE_LIGS @VALID_FILI @VALID_FILI @ORDINARY_BASES' @BLOCKERS @VALID_FILI;",
        "ignore pos @ELIGIBLE_LIGS @VALID_FILI @VALID_FILI @ORDINARY_BASES' @VALID_FILI @UNSAFE;"]
    counts = {'ordinary_to_ligature': 0, 'ligature_to_ordinary': 0}
    for a, ma, b, mb, amount in spacing['rules']:
        if not ma or not mb: continue
        if b in first_cps:
            kernel.append(f"pos @BASE_{a:04X} {cmap[ma]} @LIG_FIRST_{b:04X}' lookup ConnectedTighten{amount} {cmap[mb]} @VALID_FILI;")
            counts['ordinary_to_ligature'] += 1
        if a in second_cps:
            kernel.append(f"pos @LIG_LAST_{a:04X} @VALID_FILI {cmap[ma]} @BASE_{b:04X}' lookup ConnectedTighten{amount} {cmap[mb]};")
            counts['ligature_to_ordinary'] += 1
    kernel += ['} ConnectedOuterSpacing;', 'feature kern { lookup ConnectedOuterSpacing; } kern;']
    gpos = '\n'.join(kernel)
    marks = next(r.Feature for r in font['GPOS'].table.FeatureList.FeatureRecord if r.FeatureTag == 'mark')
    merge_lookups(font, compile_fragment(font, gpos, 'GPOS'), 'GPOS', 'kern', min(marks.LookupListIndex))
    return {'visual_forms': len(originals), 'fully_marked_eligibility_copies': len(copies),
            'outer_spacing_contexts': counts,
            'scope': 'Exactly one regular fili per ligature component and ordinary neighbor; ordinary↔eligible-ligature only. No internal spacing or ligature↔ligature adjustment.',
            'gsub': gsub, 'gpos': gpos}
