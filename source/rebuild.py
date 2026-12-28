#!/usr/bin/env python3
"""Rebuild the font and editor from the editable vector master and corpus rules."""
from pathlib import Path
import argparse, subprocess, sys, tempfile, json
from fontTools.ttLib import TTFont
from apply_optical_kerning import apply_font
from apply_connections import apply_font as apply_connection_font

HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--output-dir',type=Path,default=HERE.parent)
p.add_argument('--font-only',action='store_true')
a=p.parse_args();out=a.output_dir.resolve();out.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(prefix='fili-manuscript-') as scratch:
    base=Path(scratch)/'OutlineBase.ttf'
    f=TTFont();f.importXML(HERE/'FiliManuscript-Outlines.ttx')
    spacing,layout=apply_font(f,HERE)
    (out/'FiliManuscript-Regular.kerning.fea').write_text(layout)
    connections,connection_layout=apply_connection_font(f,HERE)
    (out/'FiliManuscript-Regular.connections.json').write_text(json.dumps(connections,ensure_ascii=False,indent=2))
    (out/'FiliManuscript-Regular.connections.fea').write_text(connection_layout)
    f.recalcTimestamp=False;f.save(base)
    subprocess.run([sys.executable,str(HERE/'compile_smart_font.py'),str(base),str(out/'FiliManuscript-Regular.ttf'),'--rules',str(HERE/'data/smart-rules.json')],check=True)
if not a.font_only:
    subprocess.run([sys.executable,str(HERE/'editor/make_smart_playground.py'),
        '--font',str(out/'FiliManuscript-Regular.ttf'),
        '--woff2',str(out/'FiliManuscript-Regular.woff2'),
        '--base-font',str(HERE/'NotoSansThaana-Regular.ttf'),
        '--font-license',str(HERE.parent/'LICENSE-Noto.txt'),
        '--font-summary',str(out/'FiliManuscript-Regular.smart.json'),
        '--output',str(out/'FiliManuscript-Playground.html')],check=True)
print('Rebuilt in '+str(out))
