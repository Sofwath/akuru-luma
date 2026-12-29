#!/usr/bin/env python3
"""Embed the exact distributed webfonts into the offline test page."""
from pathlib import Path
import base64
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = Path(__file__).with_name('tester_template.html')
OUTPUT = ROOT / 'examples/smart-font/Akuru-Luma-07-Tester.html'

def main():
    html = TEMPLATE.read_text(encoding='utf-8')
    fonts = {}
    for token, filename in [
        ('__REGULAR_FONT__', 'AkuruLuma07-Regular.woff2'),
        ('__CAREFUL_FONT__', 'AkuruLuma07Careful-Regular.woff2'),
    ]:
        path = ROOT / 'fonts/0.7' / filename
        data = path.read_bytes()
        assert html.count(token) == 1
        html = html.replace(token, base64.b64encode(data).decode('ascii'))
        fonts[filename] = hashlib.sha256(data).hexdigest()
    assert not re.search(r'__(?:REGULAR|CAREFUL)_FONT__', html)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(html, encoding='utf-8')
    print(json.dumps({'file':str(OUTPUT.relative_to(ROOT)), 'bytes':OUTPUT.stat().st_size,
                      'sha256':hashlib.sha256(OUTPUT.read_bytes()).hexdigest(), 'embedded_fonts':fonts}, indent=2))

if __name__ == '__main__':
    main()
