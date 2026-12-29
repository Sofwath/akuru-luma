#!/usr/bin/env python3
"""Build the 0.800 research-informed, experimental handwritten flow revision."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables.DefaultTable import DefaultTable

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"source"))
from smart_v07.build import add_feature, feature, save_pair, sha256
from smart_v080.design import refine

BASE = ROOT/"fonts/0.7.1/AkuruLuma071-Regular.ttf"
BASE_SHA = "8076d96c9afdae0a4aa9ac8a1c9f89aa8cf101177cf4ec0a484804e7a0cc0eb7"

def identity(font, separate):
    family = "Akuru Luma 080 Separate" if separate else "Akuru Luma 080"
    ps = "AkuruLuma080Separate-Regular" if separate else "AkuruLuma080-Regular"
    values = {1: family, 2: "Regular", 3: ps+";0.800;20261229", 4: family+" Regular",
              5: "Version 0.800; experimental low-contact handwriting", 6: ps,
              16: family, 17: "Regular", 10:
              "Coordinated lower-terminal contextual forms for four existing experimental Meemu pairs. "
              +( "Joining is optional under ss04. " if separate else
                 "Guarded joining is requested by default through calt and liga. ")
              +"Research-informed original design; no newly authenticated historical pair rule. Stored Unicode unchanged."}
    for rec in font["name"].names:
        if rec.nameID in values:
            rec.string = values[rec.nameID].encode(rec.getEncoding())
    for key, value in values.items():
        font["name"].setName(value, key, 3, 1, 0x409)
        font["name"].setName(value, key, 1, 0, 0)
    font["head"].fontRevision = .800
    font.recalcTimestamp = False
    return family, ps

def build(source, output):
    if sha256(source) != BASE_SHA:
        raise ValueError("The required 0.710 input has changed")
    output.mkdir(parents=True, exist_ok=True)
    font = TTFont(source, recalcTimestamp=False)
    original_gsub = font.reader["GSUB"]
    records = refine(font)
    label_id = feature(font, "ss04").FeatureParams.UINameID
    for platform in [(3, 1, 0x409), (1, 0, 0)]:
        font["name"].setName("Low flowing joins", label_id, *platform)
    family, ps = identity(font, True)
    # Glyph IDs are unchanged for every existing glyph and eligibility is
    # unchanged, so keep the original GSUB bytes for the Separate profile.
    raw_gsub = DefaultTable("GSUB")
    raw_gsub.data = original_gsub
    font["GSUB"] = raw_gsub
    separate = save_pair(font, output/"AkuruLuma080Separate-Regular.ttf")
    separate.update(family=family, postscript=ps, default_joining=False)
    # Reopen the saved profile so unchanged outline/positioning tables can be
    # copied verbatim while the main profile adds its default GSUB routes.
    font = TTFont(output/"AkuruLuma080Separate-Regular.ttf", recalcTimestamp=False)
    joins = list(feature(font, "ss04").LookupListIndex)
    calt = feature(font, "calt")
    calt.LookupListIndex = sorted(set(calt.LookupListIndex)|set(joins))
    calt.LookupCount = len(calt.LookupListIndex)
    add_feature(font, "liga", joins)
    family, ps = identity(font, False)
    main = save_pair(font, output/"AkuruLuma080-Regular.ttf")
    main.update(family=family, postscript=ps, default_joining=True)
    report = {
        "version": "0.800", "status": "experimental research-informed typeface design",
        "source": "fonts/0.7.1/AkuruLuma071-Regular.ttf", "source_sha256": BASE_SHA,
        "fonts": [main, separate], "glyphs": len(font.getGlyphOrder()),
        "pair_count": 4, "input_form_combinations": 16,
        "new_historically_authenticated_pairs": 0,
        "new_component_glyphs": [n for r in records for n in [r["first_part"], r["second_part"]]],
        "modified_existing_glyphs": [n for r in records for n in [r["glyph"], r["glyph"]+"f", r["glyph"].replace("conn.lig.", "conn.stroke.")]],
        "designs": records,
        "default_routes": {"main": "guarded calt/liga default on; ss04 also available",
                           "separate": "guarded ss04 optional; default off"},
        "research_basis": ["research/0.8/Handwritten-Thaana-Joining-Paper.md",
                           "source/flow_v08/RESEARCH-GATE.md"],
        "notes": [
            "The existing four Unicode-pair eligibility rules and control guards are preserved.",
            "All standalone base-letter and fili outlines remain byte-identical to the 0.710 source.",
            "New contextual components edit only bounded lower-terminal regions; heads and counters remain source-derived.",
            "Only the bounded lower terminal of contextual Meemu.hand rises; its head and fili retain their original positions.",
            "All pair advances, component placements and fili anchors retain the 0.710 fitting.",
            "Receiver anchor fitting is retained from 0.710, including the normalized Noonu's existing component anchors.",
            "Both connector endpoints now lie in the lower bodies; centerline x decreases monotonically.",
            "The new drawing is an original design hypothesis, not a decoded manuscript word or recovered pen motion.",
            "An actual Pages GUI test remains separate from shaping-engine validation.",
            "No helper application is required in a host that applies the font's standard OpenType features.",
            "Completion/proofing/color features remain optional; the font does not rewrite stored Unicode.",
        ]}
    (output/"build-metadata.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({"version": report["version"], "fonts": report["fonts"]}, indent=2))
    return report

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=BASE)
    parser.add_argument("--output", type=Path, default=ROOT/"fonts/0.8")
    args = parser.parse_args()
    build(args.source.resolve(), args.output.resolve())
