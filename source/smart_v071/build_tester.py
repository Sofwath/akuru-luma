#!/usr/bin/env python3
"""Embed the exact distributed 0.710 fonts in the optional comparison page."""
from pathlib import Path
import base64, hashlib, json
ROOT = Path(__file__).resolve().parents[2]
def main():
    html = Path(__file__).with_name('tester_template.html').read_text()
    hashes = {}
    for token, name in [('__REGULAR_FONT__','AkuruLuma071-Regular.woff2'),('__JOINED_FONT__','AkuruLuma071Joined-Regular.woff2')]:
        data = (ROOT/'fonts/0.7.1'/name).read_bytes()
        assert html.count(token)==1
        html = html.replace(token,base64.b64encode(data).decode())
        hashes[name]=hashlib.sha256(data).hexdigest()
    out=ROOT/'examples/smart-font/Akuru-Luma-071-Joining-Tester.html'
    out.write_text(html)
    print(json.dumps({'file':str(out.relative_to(ROOT)),'bytes':out.stat().st_size,'fonts':hashes},indent=2))
if __name__=='__main__': main()
