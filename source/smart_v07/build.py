#!/usr/bin/env python3
"""Build the 0.700 experiment from the pinned 0.600 research font.

The existing outlines and lookup order are retained. New optional substitutions
are appended after the original shaping, and their positioning aliases are
explicitly carried into GDEF and GPOS. The resulting font changes only display.
"""
from __future__ import annotations
import argparse
import copy
import hashlib
import json
from pathlib import Path
from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.otlLib.builder import buildLookup, buildSingleSubstSubtable
from fontTools.ttLib import TTFont, woff2
from fontTools.ttLib.tables import otTables as ot
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent

ROOT = Path(__file__).resolve().parents[2]
BASE_NAME = "FiliManuscriptResearch06-Regular.ttf"
BASE_SHA256 = "e239306a8db5054df1d015720f96d3658ff47b293da0be8232dffa01953606c9"
TABULAR_ADVANCE = 560
LABELS = {"ss01": "Careful fili", "ss02": "Explore bare words",
          "ss03": "Fili warnings", "ss04": "Experimental joins", "ss05": "Fili focus"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def feature(font: TTFont, tag: str):
    return next(r.Feature for r in font["GSUB"].table.FeatureList.FeatureRecord
                if r.FeatureTag == tag)


def clone_outline(font: TTFont, source: str, target: str, dx: int = 0,
                  advance: int | None = None) -> None:
    """Composite clone retains a real monochrome outline for color fallback."""
    glyph = Glyph()
    glyph.numberOfContours = -1
    component = GlyphComponent()
    component.glyphName = source
    component.x, component.y, component.flags = dx, 0, 0x4
    glyph.components = [component]
    font.setGlyphOrder(font.getGlyphOrder() + [target])
    font["glyf"][target] = glyph
    width, lsb = font["hmtx"][source]
    font["hmtx"][target] = (width if advance is None else advance, lsb + dx)


def add_feature(font: TTFont, tag: str, lookups: list[int]) -> None:
    table = font["GSUB"].table
    old_records = list(table.FeatureList.FeatureRecord)
    assert not any(r.FeatureTag == tag for r in old_records), tag
    record = ot.FeatureRecord()
    record.FeatureTag = tag
    record.Feature = ot.Feature()
    record.Feature.FeatureParams = None
    record.Feature.LookupListIndex = lookups
    record.Feature.LookupCount = len(lookups)
    records = sorted(old_records + [record], key=lambda r: r.FeatureTag)
    index_map = {i: records.index(r) for i, r in enumerate(old_records)}
    new_index = records.index(record)
    for script in table.ScriptList.ScriptRecord:
        systems = [script.Script.DefaultLangSys]
        systems += [entry.LangSys for entry in script.Script.LangSysRecord]
        for system in filter(None, systems):
            system.FeatureIndex = sorted({index_map[i] for i in system.FeatureIndex} | {new_index})
            system.FeatureCount = len(system.FeatureIndex)
            if system.ReqFeatureIndex != 0xFFFF:
                system.ReqFeatureIndex = index_map[system.ReqFeatureIndex]
    table.FeatureList.FeatureRecord = records
    table.FeatureList.FeatureCount = len(records)


def append_single_substitution(font: TTFont, mapping: dict[str, str]) -> int:
    lookups = font["GSUB"].table.LookupList
    index = len(lookups.Lookup)
    lookups.Lookup.append(buildLookup([buildSingleSubstSubtable(mapping)]))
    lookups.LookupCount = len(lookups.Lookup)
    return index


def add_feature_labels(font: TTFont) -> None:
    for tag, label in LABELS.items():
        parameters = ot.FeatureParamsStylisticSet()
        parameters.Version = 0
        parameters.UINameID = font["name"].addName(label, platforms=((3, 1, 0x409), (1, 0, 0)))
        feature(font, tag).FeatureParams = parameters


def expand_positioning_aliases(font: TTFont, aliases: dict[str, str]) -> None:
    """Treat each alias exactly like its source throughout GDEF/GPOS.

    Paired coverage/record arrays are expanded together before the general
    class/coverage walk. Reject unsupported glyph-literal contextual GPOS.
    """
    order = font.getReverseGlyphMap()

    def paired(coverage, records):
        original = dict(zip(coverage.glyphs, records, strict=True))
        extended = dict(original)
        for target, source in aliases.items():
            if source in original:
                extended[target] = copy.deepcopy(original[source])
        names = sorted(extended, key=order.__getitem__)
        coverage.glyphs = names
        records[:] = [extended[n] for n in names]

    for lookup in font["GPOS"].table.LookupList.Lookup:
        for wrapper in lookup.SubTable:
            kind, table = lookup.LookupType, wrapper
            if kind == 9:
                kind, table = wrapper.ExtensionLookupType, wrapper.ExtSubTable
            if kind in (7, 8) and table.Format == 1:
                raise ValueError("Unexpected glyph-literal contextual GPOS")
            if kind == 1 and table.Format == 2:
                paired(table.Coverage, table.Value)
                table.ValueCount = len(table.Value)
            if hasattr(table, "MarkCoverage"):
                paired(table.MarkCoverage, table.MarkArray.MarkRecord)
                table.MarkArray.MarkCount = len(table.MarkArray.MarkRecord)
            if hasattr(table, "Mark1Coverage"):
                paired(table.Mark1Coverage, table.Mark1Array.MarkRecord)
                table.Mark1Array.MarkCount = len(table.Mark1Array.MarkRecord)
            if hasattr(table, "Mark2Coverage"):
                paired(table.Mark2Coverage, table.Mark2Array.Mark2Record)
                table.Mark2Array.Mark2Count = len(table.Mark2Array.Mark2Record)

    seen = set()
    def visit(value):
        if id(value) in seen:
            return
        if isinstance(value, (list, dict)) or hasattr(value, "__dict__"):
            seen.add(id(value))
        if isinstance(value, ot.Coverage):
            names = set(value.glyphs)
            names.update(target for target, source in aliases.items() if source in names)
            value.glyphs = sorted(names, key=order.__getitem__)
        elif isinstance(value, ot.ClassDef):
            for target, source in aliases.items():
                if source in value.classDefs:
                    value.classDefs[target] = value.classDefs[source]
        elif isinstance(value, list):
            for item in value:
                visit(item)
        elif isinstance(value, dict):
            for item in value.values():
                visit(item)
        elif hasattr(value, "__dict__"):
            for item in vars(value).values():
                visit(item)
    visit(font["GPOS"].table)
    visit(font["GDEF"].table)


def add_fili_focus(font: TTFont) -> dict[str, str]:
    cmap, aliases, mapping = font.getBestCmap(), {}, {}
    for cp in range(0x7A6, 0x7B1):
        normal = cmap[cp]
        for source in (normal, normal + ".proof"):
            assert source in font.getGlyphOrder()
            target = source + ".focus"
            clone_outline(font, source, target)
            aliases[target], mapping[source] = source, target
    expand_positioning_aliases(font, aliases)
    add_feature(font, "ss05", [append_single_substitution(font, mapping)])
    font["COLR"] = buildCOLR({target: [(source, 0)] for target, source in aliases.items()},
                             version=0, glyphMap=font.getReverseGlyphMap())
    font["CPAL"] = buildCPAL(
        [[(23/255, 104/255, 174/255, 1)], [(1, 193/255, 102/255, 1)]],
        paletteLabels=["Fili blue on light", "Fili gold on dark"],
        paletteEntryLabels=["Fili focus"], nameTable=font["name"])
    return aliases


def add_tabular_figures(font: TTFont) -> dict[str, str]:
    cmap, mapping = font.getBestCmap(), {}
    for cp in list(range(0x30, 0x3A)) + list(range(0x660, 0x66A)):
        source = cmap[cp]
        target = source + ".tnum"
        dx = round((TABULAR_ADVANCE - font["hmtx"][source][0]) / 2)
        clone_outline(font, source, target, dx, TABULAR_ADVANCE)
        mapping[source] = target
        classes = font["GDEF"].table.GlyphClassDef.classDefs
        classes[target] = classes.get(source, 1)
    add_feature(font, "tnum", [append_single_substitution(font, mapping)])
    return mapping


def set_identity(font: TTFont, family: str, postscript: str, careful: bool) -> None:
    values = {
        1: family, 2: "Regular", 3: postscript + ";0.700;20261229",
        4: family + " Regular", 5: "Version 0.700; experimental smart-font build",
        6: postscript, 16: family, 17: "Regular",
        10: ("Handwritten Thaana research font. Fili focus, tabular figures and named optional features. " +
             ("Careful visual fili suggestions are on through calt. " if careful else
              "Fili suggestions are optional and off by default. ") +
             "Stored Unicode is unchanged. Native Pages compatibility requires testing."),
    }
    for record in font["name"].names:
        if record.nameID in values:
            record.string = values[record.nameID].encode(record.getEncoding())
    for name_id, value in values.items():
        font["name"].setName(value, name_id, 3, 1, 0x409)
        font["name"].setName(value, name_id, 1, 0, 0)
    font["head"].fontRevision = 0.700
    font.recalcTimestamp = False
    if "DSIG" in font:
        del font["DSIG"]


def save_pair(font: TTFont, path: Path) -> dict:
    font.save(path)
    web = TTFont(path, recalcTimestamp=False)
    web.flavor = "woff2"
    original_compress = woff2.brotli.compress
    try:
        woff2.brotli.compress = lambda data, **kw: original_compress(data, **(kw | {"quality": 7}))
        web.save(path.with_suffix(".woff2"))
    finally:
        woff2.brotli.compress = original_compress
    return {"ttf": path.name, "ttf_bytes": path.stat().st_size, "ttf_sha256": sha256(path),
            "woff2": path.with_suffix(".woff2").name,
            "woff2_bytes": path.with_suffix(".woff2").stat().st_size,
            "woff2_sha256": sha256(path.with_suffix(".woff2"))}


def build(source: Path, output: Path) -> dict:
    if sha256(source) != BASE_SHA256:
        raise ValueError("Base font does not match the pinned 0.600 source")
    output.mkdir(parents=True, exist_ok=True)
    font = TTFont(source, recalcTimestamp=False)
    original_order = list(font.getGlyphOrder())
    original_lookup_count = len(font["GSUB"].table.LookupList.Lookup)
    aliases = add_fili_focus(font)
    figures = add_tabular_figures(font)
    add_feature_labels(font)
    assert font.getGlyphOrder()[:len(original_order)] == original_order
    set_identity(font, "Akuru Luma 07", "AkuruLuma07-Regular", False)
    normal = save_pair(font, output / "AkuruLuma07-Regular.ttf")
    normal.update(family="Akuru Luma 07", postscript="AkuruLuma07-Regular", default_careful=False)
    calt = feature(font, "calt")
    calt.LookupListIndex = sorted(set(calt.LookupListIndex) | set(feature(font, "ss01").LookupListIndex))
    calt.LookupCount = len(calt.LookupListIndex)
    set_identity(font, "Akuru Luma 07 Careful", "AkuruLuma07Careful-Regular", True)
    careful = save_pair(font, output / "AkuruLuma07Careful-Regular.ttf")
    careful.update(family="Akuru Luma 07 Careful", postscript="AkuruLuma07Careful-Regular", default_careful=True)
    report = {
        "version": "0.700", "status": "experimental", "base_font": BASE_NAME,
        "base_sha256": BASE_SHA256, "original_glyphs": len(original_order),
        "glyphs": len(font.getGlyphOrder()), "original_gsub_lookups_preserved": original_lookup_count,
        "focus_aliases": aliases, "tabular_figures": figures, "tabular_advance": TABULAR_ADVANCE,
        "units_per_em": font["head"].unitsPerEm,
        "features": LABELS | {"tnum": "Tabular figures", "calt": "Contextual handwriting"},
        "fonts": [normal, careful],
        "notes": ["All original glyph outlines and cmap entries are preserved.",
                  "Fili focus colours all vowel/sukun signs, both typed and suggested.",
                  "Focus aliases retain monochrome fallback outlines and original positioning.",
                  "Careful profile enables bounded visual suggestions through calt, not required ligatures.",
                  "Use the regular profile for optional Explore mode; do not combine completion modes.",
                  "Unknown bare words remain outside the completion coverage.",
                  "Proofing still flags only orphan/consecutive fili, not arbitrary spelling or grammar.",
                  "No feature changes stored Unicode; native Pages support is not established by a build."],
    }
    (output / "build-metadata.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / BASE_NAME)
    parser.add_argument("--output", type=Path, default=ROOT / "fonts" / "0.7")
    args = parser.parse_args()
    result = build(args.source.resolve(), args.output.resolve())
    print(json.dumps({"version": result["version"], "fonts": result["fonts"], "glyphs": result["glyphs"]}, indent=2))
