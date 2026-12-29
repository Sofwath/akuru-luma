#!/usr/bin/env python3
"""Focused regression gate for the 0.700 font's new tables and profiles.

Checks exact glyphs/positions rather than screenshots alone. This is an
implementation test, not a language-accuracy or native Pages certification.
"""
from __future__ import annotations
import argparse
from collections import Counter
import gzip
import hashlib
from io import BytesIO
import json
from pathlib import Path
import random
import time

import uharfbuzz as hb
from fontTools.ttLib import TTFont
from build import BASE_NAME, BASE_SHA256, LABELS, ROOT, TABULAR_ADVANCE


class Shaper:
    def __init__(self, path):
        self.tt = TTFont(path)
        self.order = self.tt.getGlyphOrder()
        if self.tt.flavor:
            self.tt.flavor = None
            out = BytesIO()
            self.tt.save(out)
            blob = out.getvalue()
        else:
            blob = Path(path).read_bytes()
        self.font = hb.Font(hb.Face(blob))
        self.font.scale = (1000, 1000)

    def shape(self, text, features=None, script="Thaa", direction="rtl", normalize=False):
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.script, buffer.direction, buffer.language = script, direction, "dv"
        hb.shape(self.font, buffer, features or {})
        result = []
        for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
            name = self.order[info.codepoint]
            if normalize and name.endswith(".focus"):
                name = name.removesuffix(".focus")
            result.append((name, pos.x_advance, pos.y_advance, pos.x_offset, pos.y_offset))
        return tuple(result)


def validate(output: Path, report_path: Path, sample_size=3000):
    start = time.perf_counter()
    base_path = ROOT / BASE_NAME
    assert hashlib.sha256(base_path.read_bytes()).hexdigest() == BASE_SHA256
    base = Shaper(base_path)
    normal = Shaper(output / "AkuruLuma07-Regular.ttf")
    careful = Shaper(output / "AkuruLuma07Careful-Regular.ttf")
    web = Shaper(output / "AkuruLuma07-Regular.woff2")
    careful_web = Shaper(output / "AkuruLuma07Careful-Regular.woff2")
    metadata = json.loads((output / "build-metadata.json").read_text())
    groups, failures = {}, []

    def check(group, condition, text="", **details):
        groups.setdefault(group, Counter())["pass" if condition else "fail"] += 1
        if not condition and len(failures) < 30:
            failures.append({"group": group, "text": text, **details})

    for font, family, ps in [(normal.tt, "Akuru Luma 07", "AkuruLuma07-Regular"),
                             (careful.tt, "Akuru Luma 07 Careful", "AkuruLuma07Careful-Regular")]:
        check("identity", font["name"].getDebugName(1) == family)
        check("identity", font["name"].getDebugName(6) == ps)
        check("identity", font["name"].getDebugName(5).startswith("Version 0.700"))
        check("cmap_preserved", font.getBestCmap() == base.tt.getBestCmap())
        for tag, label in LABELS.items():
            record = next(r for r in font["GSUB"].table.FeatureList.FeatureRecord if r.FeatureTag == tag)
            parameter = record.Feature.FeatureParams
            check("friendly_feature_names", parameter is not None and parameter.Version == 0)
            check("friendly_feature_names", font["name"].getDebugName(parameter.UINameID) == label)
        for name in base.order:
            check("old_glyphs_preserved", font["glyf"][name].compile(font["glyf"]) ==
                  base.tt["glyf"][name].compile(base.tt["glyf"]), name)
            check("old_metrics_preserved", font["hmtx"][name] == base.tt["hmtx"][name], name)
        for i, lookup in enumerate(base.tt["GSUB"].table.LookupList.Lookup):
            check("old_gsub_lookups_preserved", lookup == font["GSUB"].table.LookupList.Lookup[i], str(i))

    cases = ["ދިވެހ", "ކަމުގއި", "މިހާރ", "ވދނ\u00a0 ސލމ", "ވދނ ސލމ",
             "ހިރާއް", "މައި", "މިނިސް", "ރާއްޖެ", "މިހާރު 2026", "ި", "ހިި", "ހިު"]
    modes = [{}, {"ss01": 1}, {"ss02": 1}, {"ss03": 1}, {"ss04": 1},
             {"ss01": 1, "ss03": 1, "ss04": 1}, {"calt": 0}]
    for text in cases:
        for mode in modes:
            expected = base.shape(text, mode)
            check("explicit_old_behavior", normal.shape(text, mode) == expected, text, mode=mode)
            check("webfont_parity", web.shape(text, mode) == normal.shape(text, mode), text, mode=mode)
            check("focus_keeps_positioning", normal.shape(text, mode | {"ss05": 1}, normalize=True)
                  == expected, text, mode=mode)
            check("webfont_focus_parity", web.shape(text, mode | {"ss05": 1}) ==
                  normal.shape(text, mode | {"ss05": 1}), text, mode=mode)

    rows = json.loads(gzip.decompress((ROOT / "source/data/smart-rules.json.gz").read_bytes()))
    rng = random.Random(20261229)
    for key, tag in [("careful", "ss01"), ("explore", "ss02")]:
        sampled = rng.sample(rows[key], min(sample_size, len(rows[key])))
        for text, target in sampled:
            old = base.shape(text, {tag: 1})
            check("old_" + key + "_rule_parity", normal.shape(text, {tag: 1}) == old, text)
            check("focus_" + key + "_rule_parity",
                  normal.shape(text, {tag: 1, "ss05": 1}, normalize=True) == old, text)
            if tag == "ss01":
                check("careful_profile_default", careful.shape(text) == old, text)
            check("fully_typed_preserved", normal.shape(target) == base.shape(target), target)
        print(key + " rule samples complete", flush=True)

    # Mark placement matrix plus repeated/orphan marks and adjacent contextual
    # kerning: these exercise the alias propagation, not word correctness.
    letters = list(range(0x780, 0x7A6)) + [0x7B1]
    marks = list(range(0x7A6, 0x7B1))
    for cp in letters:
        for sign in marks:
            texts = [chr(cp) + chr(sign), "މަ" + chr(cp) + chr(sign) + "އި"]
            for text in texts:
                for proof, join in [(0, 0), (1, 0), (0, 1), (1, 1)]:
                    mode = {"ss03": proof, "ss04": join}
                    check("focus_mark_matrix", normal.shape(text, mode | {"ss05": 1}, normalize=True)
                          == base.shape(text, mode), text, proof=proof, joining=join)
    for m1 in marks:
        for m2 in marks:
            text = "ހ" + chr(m1) + chr(m2)
            check("focus_duplicate_proof", normal.shape(text, {"ss03": 1, "ss05": 1}, normalize=True)
                  == base.shape(text, {"ss03": 1}), text)

    # The exact user examples retain their unsupported/ambiguous behavior.
    for text in ["ވދނ\u00a0 ސލމ", "ވދނ ސލމ", "ވދނ", "ސލމ"]:
        check("unsupported_unchanged", careful.shape(text) == base.shape(text), text)
    for raw, target in [("ދިވެހ", "ދިވެހި"), ("ކަމުގއި", "ކަމުގައި"), ("މިހާރ", "މިހާރު")]:
        for text, expected in [(raw, target), (raw + " ", target + " "),
                               ("(" + raw + ")", "(" + target + ")")]:
            check("known_demo_default_careful", careful.shape(text) == normal.shape(expected), text)
            check("careful_with_ss01_off", careful.shape(text, {"ss01": 0, "ss02": 0}) ==
                  normal.shape(expected), text)
            check("careful_webfont_default", careful_web.shape(text, {"ss01": 0, "ss02": 0}) ==
                  careful.shape(text, {"ss01": 0, "ss02": 0}), text)
            check("careful_can_be_disabled", careful.shape(text, {"calt": 0}) ==
                  normal.shape(text, {"calt": 0}), text)

    for start_cp, script in [(0x30, "Latn"), (0x660, "Arab")]:
        digits = "".join(chr(cp) for cp in range(start_cp, start_cp + 10))
        shaped = normal.shape(digits, {"tnum": 1}, script, "ltr")
        check("tabular_figures_equal", len(shaped) == 10 and all(x[1] == TABULAR_ADVANCE for x in shaped), digits)
        check("tabular_order", [x[0] for x in shaped] ==
              [normal.tt.getBestCmap()[ord(ch)] + ".tnum" for ch in digits], digits)
        for digit in digits:
            expected = normal.shape(digit, {"tnum": 1}, script, "ltr")
            check("tabular_individual", len(expected) == 1 and expected[0][1] == TABULAR_ADVANCE, digit)
        check("tabular_feature_off", normal.shape(digits, {}, script, "ltr") ==
              base.shape(digits, {}, script, "ltr"), digits)
        check("webfont_tnum_parity", web.shape(digits, {"tnum": 1}, script, "ltr") == shaped, digits)
    check("tnum_leaves_thaana", normal.shape("ދިވެހި", {"tnum": 1}) == normal.shape("ދިވެހި"))
    word = "ދިވެހި"
    off, on = normal.shape(word), normal.shape(word, {"ss05": 1})
    check("focus_activates", sum(g[0].endswith(".focus") for g in on) == 3, word)
    check("focus_default_off", not any(g[0].endswith(".focus") for g in off), word)
    check("focus_retains_consonants", [g for g in on if not g[0].endswith(".focus")] ==
          [g for g in off if not ("uni07A6" <= g[0] <= "uni07B0")], word)
    warning = normal.shape("ހިި", {"ss03": 1, "ss05": 1})
    check("focus_activates_on_warning", any(g[0].endswith(".proof.focus") for g in warning), "ހިި")
    mixed = "ދިވެހި 2026 ٢٠٢٦"
    options = {"ss05": 1, "tnum": 1}
    check("webfont_new_features_together", web.shape(mixed, options) == normal.shape(mixed, options), mixed)

    for alias, source in metadata["focus_aliases"].items():
        check("focus_fallback_outline", normal.tt["glyf"][alias].isComposite() and
              normal.tt["glyf"][alias].components[0].glyphName == source, alias)
        check("focus_color_layer", normal.tt["COLR"].ColorLayers[alias][0].name == source, alias)
        check("focus_mark_class", normal.tt["GDEF"].table.GlyphClassDef.classDefs[alias] == 3, alias)
    check("palette_version", normal.tt["COLR"].version == 0 and normal.tt["CPAL"].version == 1)

    report = {"version": "0.700", "pass": not failures, "groups": groups,
              "total_pass": sum(x["pass"] for x in groups.values()),
              "total_fail": sum(x["fail"] for x in groups.values()),
              "failure_examples": failures, "seconds": round(time.perf_counter() - start, 2),
              "engine": "HarfBuzz " + hb.version_string(),
              "sample_rules_per_completion_mode": sample_size,
              "scope": ["Font table structure and original glyph/lookup preservation.",
                        "Known examples and deterministic sampled existing rule parity.",
                        "All supported base/fili cells with focus/proofing/joins; not all are valid words.",
                        "WOFF2 parity, visual-only focus positioning, tabular advances.",
                        "This is not native Pages testing or linguistic accuracy certification."]}
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return not failures


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fonts", type=Path, default=ROOT / "fonts/0.7")
    parser.add_argument("--output", type=Path, default=ROOT / "fonts/0.7/validation.json")
    parser.add_argument("--sample", type=int, default=3000)
    args = parser.parse_args()
    raise SystemExit(0 if validate(args.fonts, args.output, args.sample) else 1)
