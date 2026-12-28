#!/usr/bin/env python3
"""Repeat P03 against separately obtained first-party font archives.

Requires fontTools. Reads local archives only. Emits layout metadata, no outlines,
font binaries, screenshots or table XML files. Downloads are not automated.
"""
from pathlib import Path
import argparse
import hashlib
import io
import json
import xml.etree.ElementTree as ET
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archives', type=Path, required=True,
                        help='Directory containing Hawwa.zip, Haluvidhaa.zip and Fiyuzu.zip')
    parser.add_argument('--manifest', type=Path,
                        default=Path(__file__).with_name('thaana-layout-summary.json'))
    parser.add_argument('--output', type=Path,
                        help='Write JSON here; otherwise print to standard output')
    args = parser.parse_args()
    from fontTools.ttLib import TTFont

    manifest = json.loads(args.manifest.read_text())
    rows = []
    for expected in manifest['fonts']:
        archive = args.archives / (expected['family'] + '.zip')
        archive_digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        if archive_digest != expected['archive_sha256']:
            parser.error(f'{archive.name} differs from the audited release; see its source URL in the manifest.')
        with zipfile.ZipFile(archive) as bundle:
            raw = bundle.read(expected['font_file'])
        font_digest = hashlib.sha256(raw).hexdigest()
        if font_digest != expected['font_sha256']:
            parser.error(f'{expected["font_file"]} differs from the audited font.')
        font = TTFont(io.BytesIO(raw))
        thaana = {glyph for cp, glyph in font.getBestCmap().items() if 0x780 <= cp <= 0x7B1}
        row = {key: expected[key] for key in (
            'family', 'source_page', 'font_download', 'font_file', 'report_source_id')}
        row.update(archive_sha256=archive_digest, font_sha256=font_digest,
                   outline_exported=False, font_modified=False, tables={})
        for tag in ('GSUB', 'GPOS'):
            if tag not in font:
                continue
            buffer = io.BytesIO()
            font.saveXML(buffer, tables=[tag])
            tree = ET.fromstring(buffer.getvalue())
            references = {v for node in tree.iter() for v in node.attrib.values()} & thaana
            table = font[tag].table
            row['tables'][tag] = {
                'feature_tags': sorted({r.FeatureTag for r in table.FeatureList.FeatureRecord}),
                'thaana_glyph_references': sorted(references),
                'thaana_glyph_reference_count': len(references),
                'lookup_types': [lookup.LookupType for lookup in table.LookupList.Lookup]}
        font.close()
        rows.append(row)
    result = {'project_evidence_id': 'P03', 'fonts': rows,
              'limits': manifest['limits']}
    output = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.write_text(output)
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
