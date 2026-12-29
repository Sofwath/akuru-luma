#!/usr/bin/env python3
"""Build bounded, original curved pair ligatures for Akuru Luma 0.710."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "source"))
from smart_v07.build import add_feature, feature, save_pair, sha256
from design import refine

BASE = ROOT / "fonts/0.7/AkuruLuma07-Regular.ttf"
BASE_SHA = "f0a1ceaa0040f1e35022ac8e3547f995d7664bcf4b7407fefb4b65d8c6cc68c6"


def identity(font, joined):
    family = "Akuru Luma 071 Joined" if joined else "Akuru Luma 071"
    ps = "AkuruLuma071Joined-Regular" if joined else "AkuruLuma071-Regular"
    values = {1:family, 2:"Regular", 3:ps+";0.710;20261229", 4:family+" Regular",
              5:"Version 0.710; experimental joined handwriting", 6:ps, 16:family, 17:"Regular",
              10:("Original curved and tapered ligatures for four selected Meemu pairs. " +
                  ("Guarded joining is on by default through calt and liga. " if joined else
                   "Joining is optional under ss04. ") +
                  "Stylistic design, not universal Thaana joining rules. Stored Unicode unchanged.")}
    for rec in font["name"].names:
        if rec.nameID in values:
            rec.string=values[rec.nameID].encode(rec.getEncoding())
    for key,value in values.items():
        font["name"].setName(value,key,3,1,0x409)
        font["name"].setName(value,key,1,0,0)
    font["head"].fontRevision=0.710
    font.recalcTimestamp=False
    return family,ps


def build(source, output):
    assert sha256(source)==BASE_SHA,"The required 0.700 source has changed"
    output.mkdir(parents=True,exist_ok=True)
    font=TTFont(source,recalcTimestamp=False)
    records=refine(font)
    label_id=feature(font,"ss04").FeatureParams.UINameID
    font["name"].setName("Flowing joins",label_id,3,1,0x409)
    font["name"].setName("Flowing joins",label_id,1,0,0)
    family,ps=identity(font,False)
    regular=save_pair(font,output/"AkuruLuma071-Regular.ttf")
    regular.update(family=family,postscript=ps,default_joining=False)
    # Both standard routes point to the same guarded lookups. They do not match
    # their ligature outputs again, so reapplication cannot make double joins.
    joins=list(feature(font,"ss04").LookupListIndex)
    calt=feature(font,"calt")
    calt.LookupListIndex=sorted(set(calt.LookupListIndex)|set(joins))
    calt.LookupCount=len(calt.LookupListIndex)
    add_feature(font,"liga",joins)
    family,ps=identity(font,True)
    joined=save_pair(font,output/"AkuruLuma071Joined-Regular.ttf")
    joined.update(family=family,postscript=ps,default_joining=True)
    report={"version":"0.710","status":"experimental stylistic joining",
            "source":"fonts/0.7/AkuruLuma07-Regular.ttf","source_sha256":BASE_SHA,
            "fonts":[regular,joined],"glyphs":len(font.getGlyphOrder()),
            "pair_count":4,"input_form_combinations":16,"distinct_drawings":14,"eligibility_copies":16,
            "modified_glyphs":[item for r in records for item in
                               [r['glyph'],r['glyph']+'f',r['glyph'].replace('conn.lig.','conn.stroke.')]],
            "designs":records,
            "default_routes":{"regular":"ss04 optional; default off",
                              "joined":"same guarded lookups via calt and liga; default on"},
            "notes":["All original base-letter and fili outlines are preserved.",
                     "Spacing and component-specific anchors change only inside selected ligatures.",
                     "Normal Noonu replaces the wide Noonu.hand receiving form only within these ligatures.",
                     "The receiver retains its original fili anchors to preserve neighbouring mark clearance.",
                     "Existing control, whitespace and unsupported-pair guards are retained.",
                     "Select regular Akuru Luma 071 for an explicit no-joining profile.",
                     "There are sixteen input-form combinations and fourteen distinct drawings after the Noonu normalization.",
                     "Turning off ss04 alone does not disable the Joined family's default calt/liga routes.",
                     "Turning off both calt and liga disables default joins; ss04 remains an explicit option.",
                     "Completion, proofing, focus and tabular figures remain optional.",
                     "These are designed ligatures, not authenticated pen-motion or traditional joining rules.",
                     "All behavior remains visual; the font never rewrites stored Unicode."]}
    (output/"build-metadata.json").write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({"version":report['version'],"fonts":report['fonts']},indent=2),flush=True)
    return report


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,default=BASE)
    p.add_argument('--output',type=Path,default=ROOT/'fonts/0.7.1')
    a=p.parse_args()
    build(a.source.resolve(),a.output.resolve())
