#!/usr/bin/env python3
"""Inspect a released font without changing it; optionally time local shaping.

Requires fontTools. The optional benchmark additionally requires uharfbuzz.
Timing is a shaping-only Linux measurement, not an application benchmark.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import importlib.metadata
import json
import math
from pathlib import Path
import platform
import statistics
import time

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[3]


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inventory(path: Path) -> dict:
    data = path.read_bytes()
    font = TTFont(path)
    result = {
        'font_file': str(path.relative_to(ROOT)),
        'font_sha256': digest(data),
        'size_bytes': len(data),
        'glyph_count': len(font.getGlyphOrder()),
        'table_bytes': {tag: font.reader.tables[tag].length for tag in font.reader.tables},
        'names': {str(n): font['name'].getDebugName(n) for n in (1, 2, 4, 5, 6, 16, 17)},
        'fonttools_version': importlib.metadata.version('fonttools'),
    }
    for tag in ('GSUB', 'GPOS'):
        table = font[tag].table
        features = {r.FeatureTag: list(r.Feature.LookupListIndex)
                    for r in table.FeatureList.FeatureRecord}
        scripts = {}
        for record in table.ScriptList.ScriptRecord:
            systems = {'default': record.Script.DefaultLangSys}
            systems.update({r.LangSysTag: r.LangSys for r in record.Script.LangSysRecord})
            scripts[record.ScriptTag] = {
                key: {'features': [table.FeatureList.FeatureRecord[i].FeatureTag
                                   for i in value.FeatureIndex],
                      'required_feature_index': value.ReqFeatureIndex}
                for key, value in systems.items() if value
            }
        result[tag] = {
            'version': table.Version,
            'features': features,
            'scripts': scripts,
            'lookup_count': len(table.LookupList.Lookup),
            'lookup_types': dict(Counter(r.LookupType for r in table.LookupList.Lookup)),
            'has_feature_variations': bool(getattr(table, 'FeatureVariations', None)),
        }
    result['hand_alternates'] = [name for name in font.getGlyphOrder() if name.endswith('.hand')]
    result['variation_axes'] = [a.axisTag for a in font['fvar'].axes] if 'fvar' in font else []
    result['color'] = {
        'COLR_version': font['COLR'].version,
        'color_glyphs': len(font['COLR'].ColorLayers or {}),
        'palettes': len(font['CPAL'].palettes),
        'palette_entries': font['CPAL'].numPaletteEntries,
    } if 'COLR' in font else None
    result['GDEF'] = {
        'version': font['GDEF'].table.Version,
        'classes': dict(Counter(font['GDEF'].table.GlyphClassDef.classDefs.values())),
        'has_ligature_carets': bool(font['GDEF'].table.LigCaretList),
    }
    result['GSUB_percentage_of_file'] = round(100 * result['table_bytes']['GSUB'] / len(data), 4)
    font.close()
    assert digest(path.read_bytes()) == result['font_sha256'], 'Released font changed during inspection'
    return result


def summary(samples: list[float]) -> dict:
    ordered = sorted(samples)
    return {'runs': len(samples), 'median_ms': statistics.median(samples),
            'p95_ms': ordered[max(0, math.ceil(.95 * len(ordered)) - 1)],
            'min_ms': ordered[0], 'max_ms': ordered[-1]}


def benchmark(path: Path, runs: int) -> dict:
    import uharfbuzz as hb
    font_data = path.read_bytes()
    sample_path = ROOT / 'examples/news/news-summary.json'
    sample_data = sample_path.read_bytes()
    paragraphs = json.loads(sample_data)['paragraphs']
    body_words = sum(len(p.split()) for p in paragraphs)
    repeats = math.ceil(330 / body_words)
    cases = [('summary', paragraphs), ('page_length_repetition', paragraphs * repeats)]
    face = hb.Face(font_data)
    font = hb.Font(face)
    font.scale = (face.upem, face.upem)

    def shape_all(target_font, texts, features):
        # Time shaping and buffer setup, excluding bidi segmentation,
        # line breaking, rasterization and the application UI.
        total = 0
        for text in texts:
            buffer = hb.Buffer()
            buffer.add_str(text)
            buffer.direction = 'rtl'
            buffer.script = 'Thaa'
            buffer.language = 'dv'
            hb.shape(target_font, buffer, features)
            total += len(buffer.glyph_infos)
        return total

    results = []
    for name, texts in cases:
        for mode, features in [('default', {}), ('fili_warnings_ss03', {'ss03': 1})]:
            for _ in range(5):
                shape_all(font, texts, features)
            warm = []
            counts = set()
            for _ in range(runs):
                start = time.perf_counter()
                counts.add(shape_all(font, texts, features))
                warm.append((time.perf_counter() - start) * 1000)
            fresh = []
            for _ in range(10):
                start = time.perf_counter()
                fresh_face = hb.Face(font_data)
                fresh_font = hb.Font(fresh_face)
                fresh_font.scale = (fresh_face.upem, fresh_face.upem)
                counts.add(shape_all(fresh_font, texts, features))
                fresh.append((time.perf_counter() - start) * 1000)
            assert len(counts) == 1, 'Glyph count changed across identical shaping calls'
            results.append({'case': name, 'mode': mode, 'features': features,
                            'words': sum(len(t.split()) for t in texts),
                            'characters': sum(map(len, texts)), 'paragraph_runs': len(texts),
                            'glyphs': next(iter(counts)), 'warm': summary(warm),
                            'fresh_face_from_memory': summary(fresh)})
    assert digest(path.read_bytes()) == digest(font_data), 'Released font changed during benchmark'
    return {
        'font_file': str(path.relative_to(ROOT)), 'font_sha256': digest(font_data),
        'sample_file': str(sample_path.relative_to(ROOT)), 'sample_sha256': digest(sample_data),
        'sample_type': 'Existing original selective Dhivehi news summary, repeated to page-like length',
        'base_body_word_count': body_words, 'page_repetition_count': repeats,
        'environment': {'os': platform.system(), 'architecture': platform.machine(),
                        'python': platform.python_version(),
                        'uharfbuzz': importlib.metadata.version('uharfbuzz'),
                        'harfbuzz': hb.version_string()},
        'results': results,
        'limitations': [
            'Local single-process shaping measurements, not Mac Pages or browser timings.',
            'No isolated CPU reservation; host load can affect timings.',
            'Fresh face uses already resident bytes; this is not a cold disk or OS font-cache benchmark.',
            'Paragraphs are explicit RTL Thaana runs; no bidirectional segmentation or line breaking is timed.',
            'European digits in the sample are not a bidirectional rendering test.',
            'Buffer creation is timed; painting, selection, edits, export, and accessibility are not.',
            'Only default and structural fili-warning modes are measured; no spelling-accuracy or historical-authenticity claim.',
            'One repeated source sample is not a representative performance corpus.',
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font', type=Path, default=ROOT / 'fonts/0.8/AkuruLuma080-Regular.ttf')
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'research/0.9/notes')
    parser.add_argument('--benchmark', action='store_true')
    parser.add_argument('--runs', type=int, default=50)
    args = parser.parse_args()
    assert 1 <= args.runs <= 500
    path = args.font.resolve()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report = inventory(path)
    (args.output_dir / 'font080-inventory.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'font_sha256': report['font_sha256'], 'size_bytes': report['size_bytes'],
                      'GSUB_bytes': report['table_bytes']['GSUB'],
                      'GSUB_percentage': report['GSUB_percentage_of_file']}))
    if args.benchmark:
        measured = benchmark(path, args.runs)
        (args.output_dir / 'font080-shaping-benchmark.json').write_text(json.dumps(measured, indent=2) + '\n')
        print(json.dumps(measured, indent=2))


if __name__ == '__main__':
    main()
