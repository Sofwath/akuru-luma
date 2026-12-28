#!/usr/bin/env python3
"""Verify the exact font bytes and reference-style controls in the offline HTML.

This is static bundle validation, not a browser/native-app interoperability test.
"""
import base64
import gzip
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
page_path = ROOT / 'FiliManuscript-Playground.html'
page = page_path.read_text()
ui = (ROOT / 'source/editor/ui-v2.js').read_text()
ttf = (ROOT / 'FiliManuscript-Regular.ttf').read_bytes()
woff = (ROOT / 'FiliManuscript-Regular.woff2').read_bytes()
embedded_ttf = gzip.decompress(base64.b64decode(re.search(
    r'id="font-ttf-gzip">([A-Za-z0-9+/=]+)</script>', page).group(1)))
embedded_woff = base64.b64decode(re.search(
    r'data:font/woff2;base64,([A-Za-z0-9+/=]+)', page).group(1))
ids = re.findall(r'\bid="([^"]+)"', page)
counts = Counter(ids)
references = set(re.findall(r"\$\('([^']+)'\)", ui))
connected_input = re.search(r'<input\b[^>]*\bid="connected"[^>]*>', page).group(0)
handler = re.search(r"\$\('connected'\)\.addEventListener\('change',\(\)=>\{([^}]+)\}\);", ui).group(1)
f = TTFont(ROOT / 'FiliManuscript-Regular.ttf')
features = sorted({r.FeatureTag for tag in ['GSUB', 'GPOS']
                   for r in f[tag].table.FeatureList.FeatureRecord})
report = {
    'file': page_path.name,
    'bytes': page_path.stat().st_size,
    'html_sha256': hashlib.sha256(page_path.read_bytes()).hexdigest(),
    'embedded_ttf_matches': embedded_ttf == ttf,
    'ttf_sha256': hashlib.sha256(ttf).hexdigest(),
    'embedded_woff2_matches': embedded_woff == woff,
    'woff2_sha256': hashlib.sha256(woff).hexdigest(),
    'features': features,
    'unique_dom_ids': len(counts),
    'duplicate_dom_ids': sum(v - 1 for v in counts.values()),
    'missing_dom_references': sorted(references - counts.keys()),
    'unexpanded_placeholders': sorted(set(re.findall(r'__[A-Z][A-Z0-9_]+__', page))),
    'connected_default_off': 'checked' not in connected_input,
    'connected_handler_only_changes_font': 'fontDraw();' in handler and '.value' not in handler and 'review(' not in handler,
    'reference_example_resets_connections': "if(key==='paragraph'){$('connected').checked=false;$('natural').checked=true;}" in ui,
    'reference_example_assistance_off': "paragraph:{text:DEFAULT_TEXT,mode:'off'}" in ui,
    'reference_example_label_present': 'data-example="paragraph">Reference style</button>' in page,
    'masthead_version_correct': 'Manuscript 0.5' in page,
    'browser_ui_tested': False,
    'scope': 'Static bundle/control validation; no interactive browser or native-app claim.'
}
required = ['embedded_ttf_matches', 'embedded_woff2_matches', 'connected_default_off',
            'connected_handler_only_changes_font', 'reference_example_resets_connections',
            'reference_example_assistance_off', 'reference_example_label_present', 'masthead_version_correct']
report['pass'] = all(report[k] for k in required) and not any(
    report[k] for k in ['duplicate_dom_ids', 'missing_dom_references', 'unexpanded_placeholders'])
(HERE / 'editor-build-verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(report, ensure_ascii=False, indent=2))
raise SystemExit(0 if report['pass'] else 1)
