#!/usr/bin/env python3
"""Independent actual-font checks for the bounded Akuru Luma 0.800 redesign.

This validates font mechanics and measured ink relationships. It does not
authenticate a manuscript pair, score readability, or certify Apple Pages.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from io import BytesIO
from itertools import product
import gzip
import hashlib
import json
from pathlib import Path
import random
import struct
import subprocess
import sys
import time

import cairosvg
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
import numpy as np
from PIL import Image
from scipy import ndimage
import uharfbuzz as hb

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "source/smart_v071"))
from collision_geometry import Face

PAIRS = (0x0782, 0x0787, 0x078E, 0x0780)
MARKS = tuple(range(0x07A6, 0x07B1))
LETTERS = tuple(range(0x0780, 0x07A6)) + (0x07B1,)
PREVIOUS = ROOT / "fonts/0.7.1/AkuruLuma071-Regular.ttf"
PREVIOUS_SHA256 = "8076d96c9afdae0a4aa9ac8a1c9f89aa8cf101177cf4ec0a484804e7a0cc0eb7"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Shaper:
    def __init__(self, path):
        self.path = Path(path)
        self.tt = TTFont(self.path, recalcTimestamp=False)
        self.order = self.tt.getGlyphOrder()
        self.cmap = self.tt.getBestCmap()
        if self.tt.flavor:
            self.tt.flavor = None
            output = BytesIO()
            self.tt.save(output)
            data = output.getvalue()
        else:
            data = self.path.read_bytes()
        self.font = hb.Font(hb.Face(data))
        self.font.scale = (1000, 1000)
        self.mark_names = {self.cmap[cp] for cp in MARKS}

    def shape(self, text, features=None, focus=False, positions=False):
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.direction, buffer.script, buffer.language = "rtl", "Thaa", "dv"
        hb.shape(self.font, buffer, features or {})
        rows, pen = [], 0
        for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
            name = self.order[info.codepoint]
            if focus:
                name = name.removesuffix(".focus")
            if positions:
                rows.append((name, pen + pos.x_offset, pos.y_offset, info.cluster))
            else:
                rows.append((name, pos.x_advance, pos.y_advance, pos.x_offset, pos.y_offset))
            pen += pos.x_advance
        return tuple(rows)


def ligatures(rows):
    return [row for row in rows if row[0].startswith("conn.lig.")]


def mark_names(rows):
    return Counter(row[0].removesuffix(".focus") for row in rows
                   if row[0].removesuffix(".focus") in {f"uni{cp:04X}" for cp in MARKS})


def subtables(font, tag):
    for lookup in font[tag].table.LookupList.Lookup:
        for wrapper in lookup.SubTable:
            yield getattr(wrapper, "ExtSubTable", wrapper)


def raster(font, parts, em=1000):
    """Render real outlines in a bounded union box without altering the ink."""
    glyphs = font.getGlyphSet()
    bounds, paths = [], []
    for name, x, y in parts:
        glyph = font["glyf"][name]
        glyph.recalcBounds(font["glyf"])
        if not hasattr(glyph, "xMin"):
            continue
        bounds.append((glyph.xMin+x, glyph.yMin+y, glyph.xMax+x, glyph.yMax+y))
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(pen)
        paths.append(f'<path d="{pen.getCommands()}" transform="translate({x},{y})"/>')
    x0, y0 = min(b[0] for b in bounds)-8, min(b[1] for b in bounds)-8
    x1, y1 = max(b[2] for b in bounds)+8, max(b[3] for b in bounds)+8
    width, height = x1-x0, y1-y0
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="{x0} {-y1} {width} {height}"><g transform="scale(1,-1)" '
           f'fill="black">{"".join(paths)}</g></svg>')
    data = cairosvg.svg2png(bytestring=svg.encode(),
                           output_width=max(1, round(width*em/1000)),
                           output_height=max(1, round(height*em/1000)))
    return np.asarray(Image.open(BytesIO(data)).convert("RGBA"))[:, :, 3]


class Checks:
    def __init__(self):
        self.groups = defaultdict(Counter)
        self.failures = []

    def __call__(self, group, ok, text="", **details):
        self.groups[group]["pass" if ok else "fail"] += 1
        if not ok and len(self.failures) < 80:
            self.failures.append({"group": group, "text": text, **details})

    @property
    def failed(self):
        return sum(value["fail"] for value in self.groups.values())


def run(folder, output, rebuild=False, collisions=True):
    started = time.perf_counter()
    check = Checks()
    metadata_path = folder / "build-metadata.json"
    metadata = json.loads(metadata_path.read_text())
    joined_entry = next(row for row in metadata["fonts"] if row["default_joining"])
    separate_entry = next(row for row in metadata["fonts"] if not row["default_joining"])
    joined = Shaper(folder / joined_entry["ttf"])
    separate = Shaper(folder / separate_entry["ttf"])
    web = Shaper(folder / joined_entry["woff2"])
    previous = Shaper(PREVIOUS)
    records = metadata["designs"]
    initial_hashes = {entry[kind]: sha256(folder/entry[kind])
                      for entry in metadata["fonts"] for kind in ("ttf", "woff2")}
    check("pinned_previous_release", sha256(PREVIOUS) == PREVIOUS_SHA256)
    check("four_pair_scope", {r["pair"].upper() for r in records} ==
          {f"0789_{cp:04X}" for cp in PAIRS})
    check("sixteen_form_scope", len(records) == 16)
    for face, entry in ((joined, joined_entry), (separate, separate_entry)):
        for name_id, expected in ((1, entry["family"]), (16, entry["family"]),
                                  (6, entry["postscript"])):
            names = [n.toUnicode() for n in face.tt["name"].names if n.nameID == name_id]
            check("font_identity", bool(names) and set(names) == {expected}, entry["ttf"])
        check("font_version", abs(face.tt["head"].fontRevision-0.800) < 0.00001)
        check("character_mapping_preserved", face.cmap == previous.cmap)
        check("source_glyphs_retained", set(previous.order).issubset(face.order))
        for name in previous.order:
            if name.startswith(("conn.lig.", "conn.stroke.")):
                continue
            check("unrelated_outline_preserved", face.tt["glyf"][name].compile(face.tt["glyf"]) ==
                  previous.tt["glyf"][name].compile(previous.tt["glyf"]), name)
            check("unrelated_advance_preserved", face.tt["hmtx"][name] == previous.tt["hmtx"][name], name)
        old_lookups = previous.tt["GSUB"].table.LookupList.Lookup
        new_lookups = face.tt["GSUB"].table.LookupList.Lookup
        check("eligibility_lookup_count_preserved", len(old_lookups) == len(new_lookups))
        for i, old in enumerate(old_lookups):
            check("eligibility_lookup_preserved", old == new_lookups[i], str(i))
        # sfnt checksum includes checkSumAdjustment; it must equal this constant.
        data = (folder / entry["ttf"]).read_bytes()
        data += b"\0" * (-len(data) % 4)
        checksum = sum(struct.unpack(f">{len(data)//4}I", data)) & 0xFFFFFFFF
        check("sfnt_checksum", checksum == 0xB1B0AFBA, entry["ttf"])
    for table in ("cmap", "glyf", "hmtx", "GPOS", "GDEF"):
        check("profiles_share_drawings_and_positions", joined.tt.getTableData(table) ==
              separate.tt.getTableData(table), table)

    test_strings = []
    for second, first_mark, second_mark in product(PAIRS, MARKS, MARKS):
        text = "".join(map(chr, (0x0789, first_mark, second, second_mark)))
        test_strings.append(text)
        automatic = joined.shape(text)
        explicit = separate.shape(text, {"ss04": 1})
        expected_prefix = f"conn.lig.0789_{second:04X}."
        check("default_joins_correct_pair", len(ligatures(automatic)) == 1 and
              ligatures(automatic)[0][0].startswith(expected_prefix), text)
        check("separate_default_unjoined", not ligatures(separate.shape(text)), text)
        check("default_matches_optional_route", automatic == explicit, text)
        check("optional_off_keeps_default_join", joined.shape(text, {"ss04": 0}) == automatic, text)
        check("calt_route", joined.shape(text, {"liga": 0}) == automatic, text)
        check("liga_route", joined.shape(text, {"calt": 0}) ==
              separate.shape(text, {"calt": 0, "ss04": 1}), text)
        check("all_joining_routes_disabled", joined.shape(text, {"calt": 0, "liga": 0, "ss04": 0}) ==
              separate.shape(text, {"calt": 0, "liga": 0, "ss04": 0}), text)
        check("no_double_application", joined.shape(text, {"ss04": 1}) == automatic, text)
        check("focus_keeps_geometry", joined.shape(text, {"ss05": 1}, focus=True) == automatic, text)
        check("typed_fili_preserved", mark_names(automatic) ==
              Counter([f"uni{first_mark:04X}", f"uni{second_mark:04X}"]), text)
        check("no_missing_glyph", all(row[0] != ".notdef" for row in automatic), text)
        check("webfont_default_parity", web.shape(text) == automatic, text)
        check("webfont_focus_parity", web.shape(text, {"ss05": 1}) ==
              joined.shape(text, {"ss05": 1}), text)

    blockers = [" ", "\u00a0", "\t", "\n", ".", ",", "،", "؛", "؟", "-", "(", ")",
                "\u200c", "\u200d", "\u200b", "\u200e", "\u200f", "\u00ad"]
    for second, delimiter in product(PAIRS, blockers):
        direct = "މަ" + delimiter + chr(second) + "ި"
        check("no_join_across_boundary", not ligatures(joined.shape(direct)), direct)
        for text in (direct, "މ"+delimiter+"ަ"+chr(second)+"ި",
                     "މަ"+chr(second)+delimiter+"ި", "މަ"+chr(second)+"ި"+delimiter):
            check("boundary_guard_preserved", bool(ligatures(joined.shape(text))) ==
                  bool(ligatures(previous.shape(text, {"ss04": 1}))), text)
    for first, second in product(LETTERS, LETTERS):
        if first == 0x0789 and second in PAIRS:
            continue
        text = chr(first)+"ަ"+chr(second)+"ި"
        check("unlisted_pair_unjoined", not ligatures(joined.shape(text)), text)
    for text in ("ވދނ ސލމ", "ވދނ\u00a0 ސލމ", "ދިވެހ", "މިހާރ", "މނ"):
        check("completion_remains_optional", mark_names(joined.shape(text)) ==
              Counter(f"uni{ord(c):04X}" for c in text if ord(c) in MARKS), text)
    rng = random.Random(800)
    rule_data = json.loads(gzip.decompress((ROOT/"source/data/smart-rules.json.gz").read_bytes()))
    for tag, key in (("ss01", "careful"), ("ss02", "explore")):
        for raw, _ in rng.sample(rule_data[key], 160):
            check("optional_completion_coexists_with_joins", joined.shape(raw, {tag: 1}) ==
                  separate.shape(raw, {tag: 1, "ss04": 1}), raw)
            check("unjoined_completion_preserved", separate.shape(raw, {tag: 1}) ==
                  previous.shape(raw, {tag: 1}), raw)
    print("Default shaping, fili and guard checks complete", flush=True)

    geometry = []
    anchor_tables, previous_anchors, base_anchors = {}, {}, {}
    for table in subtables(joined.tt, "GPOS"):
        if hasattr(table, "LigatureCoverage"):
            anchor_tables.update(zip(table.LigatureCoverage.glyphs,
                                     table.LigatureArray.LigatureAttach))
    for table in subtables(previous.tt, "GPOS"):
        if hasattr(table, "LigatureCoverage"):
            previous_anchors.update(zip(table.LigatureCoverage.glyphs,
                                        table.LigatureArray.LigatureAttach))
        if hasattr(table, "BaseCoverage"):
            base_anchors.update(zip(table.BaseCoverage.glyphs,
                                    [row.BaseAnchor for row in table.BaseArray.BaseRecord]))
    carets = joined.tt["GDEF"].table.LigCaretList
    caret_map = dict(zip(carets.Coverage.glyphs, carets.LigGlyph))
    for record in records:
        name = record["glyph"]
        glyph = joined.tt["glyf"][name]
        parts = [(c.glyphName, c.x, c.y) for c in glyph.components]
        check("pair_outline_changed_from_previous", joined.tt["glyf"][name].compile(joined.tt["glyf"]) !=
              previous.tt["glyf"][name].compile(previous.tt["glyf"]), name)
        check("overlap_composite_flag", bool(glyph.components[0].flags & 0x400), name)
        stroke_name = name.replace("conn.lig.", "conn.stroke.")
        current_stroke, previous_stroke = joined.tt["glyf"][stroke_name], previous.tt["glyf"][stroke_name]
        current_stroke.recalcBounds(joined.tt["glyf"])
        previous_stroke.recalcBounds(previous.tt["glyf"])
        check("contact_moved_below_previous_band",
              current_stroke.yMin < previous_stroke.yMin and current_stroke.yMax < previous_stroke.yMax, name)
        for part_index, source_name in ((0, record["second"]), (1, record["first"])):
            source = previous.tt["glyf"][source_name]
            contextual = joined.tt["glyf"][glyph.components[part_index].glyphName]
            source.recalcBounds(previous.tt["glyf"])
            head_cutoff = source.yMax - (source.yMax-source.yMin)*0.15
            head_indices = [i for i, point in enumerate(source.coordinates) if point[1] >= head_cutoff]
            check("contextual_top_of_head_preserved", bool(head_indices) and
                  len(source.coordinates) == len(contextual.coordinates) and
                  all(source.coordinates[i] == contextual.coordinates[i] for i in head_indices),
                  name, component=part_index)
        for variant in (name, name+"f"):
            components = anchor_tables[variant].ComponentRecord
            check("two_logical_mark_components", len(components) == 2, variant)
            check("every_fili_class_has_component_anchor",
                  all(all(a is not None for a in comp.LigatureAnchor) for comp in components), variant)
            # First letter's original mark fitting must follow its actual
            # placement, including any vertical rise. The receiver keeps the
            # previous release's fitting as specified in the design record.
            original_first = base_anchors[record["first"]]
            original_second = previous_anchors[variant].ComponentRecord[1].LigatureAnchor
            first_component = joined.tt["glyf"][variant].components[1]
            for ci, sources in enumerate((original_first, original_second)):
                dx = first_component.x if ci == 0 else 0
                dy = first_component.y if ci == 0 else 0
                for actual, original in zip(components[ci].LigatureAnchor, sources):
                    expected = actual is None if original is None else (
                        actual is not None and actual.XCoordinate == original.XCoordinate+dx
                        and actual.YCoordinate == original.YCoordinate+dy)
                    check("logical_component_anchor_ownership", expected, variant, component=ci)
            points = [value.Coordinate for value in caret_map[variant].CaretValue]
            check("caret_inside_pair_advance", bool(points) and all(0 < x < joined.tt["hmtx"][variant][0]
                  for x in points), variant)
        check("eligibility_copy_same_outline", joined.tt["glyf"][name].compile(joined.tt["glyf"]) ==
              joined.tt["glyf"][name+"f"].compile(joined.tt["glyf"]), name)
        check("eligibility_copy_same_advance", joined.tt["hmtx"][name] == joined.tt["hmtx"][name+"f"], name)
        alpha = raster(joined.tt, parts)
        mask = alpha >= 128
        structure = np.ones((3, 3), dtype=int)
        component_count = ndimage.label(mask, structure)[1]
        hole_labels, _ = ndimage.label(ndimage.binary_fill_holes(mask) & ~mask, structure)
        holes = [int(x) for x in np.bincount(hole_labels.ravel())[1:] if x >= 4]
        check("continuous_pair_body", component_count == 1, name, components=component_count)
        check("no_artificial_closed_counter", not holes, name, holes=holes)
        small = {}
        for size in (20, 24, 32, 48, 96):
            small_alpha = raster(joined.tt, parts, em=size)
            counts = {str(t): int(ndimage.label(small_alpha >= t, structure)[1]) for t in (32, 64, 128)}
            small[str(size)] = counts
            if size in (24, 32):
                check("small_size_half_coverage_continuity", counts["128"] == 1,
                      f"{name} at {size}px", counts=counts)
        geometry.append({"glyph": name, "body_components": component_count,
                         "closed_hole_areas": holes, "ink_pixels_at_1000_ppem": int(mask.sum()),
                         "previous_connector_vertical_bounds": [previous_stroke.yMin, previous_stroke.yMax],
                         "current_connector_vertical_bounds": [current_stroke.yMin, current_stroke.yMax],
                         "small_size_component_counts": small})
    print("Pair geometry checks complete", flush=True)

    collision_report = check_collisions(folder, joined_entry, records, check) if collisions else {
        "run": False, "reason": "Explicitly skipped; do not claim collision validation."}

    reproducibility = {"run": False}
    if rebuild:
        rebuilt = ROOT / "build/v080-validation-rebuild"
        subprocess.run([sys.executable, str(ROOT/"source/smart_v080/build.py"),
                        "--output", str(rebuilt)], check=True, stdout=subprocess.DEVNULL)
        hashes = {name: sha256(rebuilt/name) for name in initial_hashes}
        reproducibility = {"run": True, "font_sha256": hashes,
                           "byte_identical": hashes == initial_hashes}
        check("byte_identical_rebuild", hashes == initial_hashes)
    final_hashes = {name: sha256(folder/name) for name in initial_hashes}
    check("candidate_stable_during_validation", initial_hashes == final_hashes)
    for entry in metadata["fonts"]:
        for kind in ("ttf", "woff2"):
            check("metadata_hash_matches_font", final_hashes[entry[kind]] == entry[kind+"_sha256"], entry[kind])
    report = {"version": "0.800", "pass": check.failed == 0, "groups": dict(check.groups),
              "total_pass": sum(c["pass"] for c in check.groups.values()),
              "total_fail": check.failed, "failure_examples": check.failures,
              "font_sha256": final_hashes, "previous_font_sha256": sha256(PREVIOUS),
              "build_metadata_sha256": sha256(metadata_path), "engine": "HarfBuzz "+hb.version_string(),
              "fully_marked_pair_cases": len(test_strings), "geometry": geometry,
              "collision_review": collision_report, "reproducibility": reproducibility,
              "seconds": round(time.perf_counter()-started, 2),
              "input_policy": "Original Unicode strings passed directly to the shaper. No input text replacement is used. Clipboard, editing and document export require separate application tests.",
              "limits": ["The four supported pairs are original experiments, not historically authenticated rules.",
                         "Raster measurements use explicit resolution and alpha thresholds.",
                         "This Linux check does not establish Apple Pages GUI behavior or reading quality."]}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({k: v for k, v in report.items() if k not in ("geometry", "collision_review")},
                     ensure_ascii=False, indent=2))
    return check.failed == 0


def check_collisions(folder, joined_entry, records, check):
    """Compare actual internal and bounded neighbour ink with the old release."""
    old, new = Face(PREVIOUS), Face(folder/joined_entry["ttf"])
    groups = defaultdict(Counter)
    failures = []
    increases = []

    def compare(category, text, old_parts, new_parts):
        a0, b0 = old_parts
        a1, b1 = new_parts
        gap0, area0, _ = old.geometry(a0, b0)
        gap1, area1, _ = new.geometry(a1, b1)
        g = groups[category]
        g["comparisons"] += 1
        g["previous_overlap"] += bool(area0)
        g["current_overlap"] += bool(area1)
        g["increased_overlap"] += area1 > area0
        g["maximum_overlap_area"] = max(g["maximum_overlap_area"], area1)
        g["maximum_overlap_increase"] = max(g["maximum_overlap_increase"], area1-area0)
        if area1 > area0 and area0 > 0:
            increases.append({"category": category, "text": text,
                              "previous_area": area0, "current_area": area1,
                              "increase": area1-area0,
                              "previous": old_parts, "current": new_parts})
        regression = area1 > 0 and area0 == 0
        g["new_collision"] += regression
        check("no_new_unintended_ink_collision", not regression, text, category=category,
              previous_area=area0, current_area=area1)
        if regression and len(failures) < 30:
            failures.append({"category": category, "text": text, "previous": old_parts,
                             "current": new_parts, "previous_area": area0, "current_area": area1})

    def extract(face, text, calt):
        shaped = face.shape(text, calt)
        ligature = next(row for row in shaped if row[0].startswith("conn.lig."))
        internal = [row for row in shaped if row[0] in face.marks and row[3] == ligature[3]]
        outside = [row for row in shaped if row[3] != ligature[3]]
        return ligature, internal, outside

    # All 484 fully marked inputs with both contextual variants enabled/disabled.
    for second, m1, m2, calt in product(PAIRS, MARKS, MARKS, (0, 1)):
        text = "".join(map(chr, (0x0789, m1, second, m2)))
        l0, ms0, _ = extract(old, text, calt)
        l1, ms1, _ = extract(new, text, calt)
        assert len(ms0) == len(ms1) == 2
        compare("internal/mark_mark", text, (ms0[0], ms0[1]), (ms1[0], ms1[1]))
        for a, b in zip(ms0, ms1):
            compare("internal/mark_body", text, (a, l0), (b, l1))

    # Every letter as a neighbour, all neighbour fili, both sides and calt modes.
    # Pair marks are a fixed mixed above/below control here. The all-fili pair
    # sweep above and direct component sweep below are separately reported.
    outer_texts = 0
    for side, second, neighbour, mark, calt in product(("before", "after"), PAIRS, LETTERS, MARKS, (0, 1)):
        pair, around = [0x0789, 0x07A6, second, 0x07AA], [neighbour, mark]
        text = "".join(map(chr, around+pair if side == "before" else pair+around))
        l0, ms0, os0 = extract(old, text, calt)
        l1, ms1, os1 = extract(new, text, calt)
        assert len(os0) == len(os1) == 2 and [r[0] for r in os0] == [r[0] for r in os1]
        for o0, o1 in zip(os0, os1):
            if o0[0] in old.marks:
                compare(side+"/outer_mark_body", text, (o0, l0), (o1, l1))
            else:
                compare(side+"/outer_body_ligature", text, (o0, l0), (o1, l1))
            for a, b in zip(ms0, ms1):
                category = "outer_mark_internal_mark" if o0[0] in old.marks else "internal_mark_outer_body"
                compare(side+"/"+category, text, (a, o0), (b, o1))
        outer_texts += 1

    sets = []
    for face in (old, new):
        attachments, marks = {}, {}
        for table in subtables(face.tt, "GPOS"):
            if hasattr(table, "LigatureCoverage"):
                attachments.update(zip(table.LigatureCoverage.glyphs, table.LigatureArray.LigatureAttach))
                marks.update(zip(table.MarkCoverage.glyphs, table.MarkArray.MarkRecord))
        sets.append((attachments, marks))
    direct_cases = 0
    for record, m1, m2 in product(records, MARKS, MARKS):
        name = record["glyph"]
        observations = []
        for face, (attachments, mark_records) in zip((old, new), sets):
            attached = []
            for component, cp in enumerate((m1, m2)):
                mn = face.cmap[cp]
                mark = mark_records[mn]
                anchor = attachments[name].ComponentRecord[component].LigatureAnchor[mark.Class]
                attached.append((mn, anchor.XCoordinate-mark.MarkAnchor.XCoordinate,
                                 anchor.YCoordinate-mark.MarkAnchor.YCoordinate))
            parts = [(c.glyphName, c.x, c.y) for c in face.tt["glyf"][name].components]
            observations.append((attached, parts))
        for mi, (a, b) in enumerate(zip(observations[0][0], observations[1][0])):
            for pi, (p0, p1) in enumerate(zip(observations[0][1], observations[1][1])):
                category = f"component/mark{mi}_" + ("receiver" if pi == 0 else "meemu" if pi == 1 else "connector")
                compare(category, name+f" {m1:04X}/{m2:04X}", (a, p0), (b, p1))
        direct_cases += 1
    return {"run": True, "previous_sha256": old.hash, "candidate_sha256": new.hash,
            "internal_shaped_texts": 968, "bounded_neighbour_texts": outer_texts,
            "direct_component_mark_cases": direct_cases, "groups": dict(groups),
            "new_collision_examples": failures,
            "largest_existing_overlap_increases": sorted(increases, key=lambda row: row["increase"], reverse=True)[:20],
            "method": "Actual HarfBuzz placement at 1000-unit scale. Disjoint bounds prove no intersection; overlapping bounds use exact-outline masks at 1000 ppem and alpha >= 128. New intersections fail; increases to pre-existing intersections are reported separately.",
            "scope_limit": "Neighbour sweep uses a fixed above/below pair-mark pattern and every neighbouring letter/fili on each side. It is not an exhaustive all-three-mark Cartesian product or a proof against every possible word."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fonts", type=Path, default=ROOT/"fonts/0.8")
    parser.add_argument("--output", type=Path, default=ROOT/"fonts/0.8/validation.json")
    parser.add_argument("--rebuild", action="store_true")
    parser.add_argument("--skip-collisions", action="store_true")
    args = parser.parse_args()
    raise SystemExit(0 if run(args.fonts.resolve(), args.output.resolve(), args.rebuild,
                             not args.skip_collisions) else 1)
