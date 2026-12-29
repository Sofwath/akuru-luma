#!/usr/bin/env python3
"""Package the installable fonts and simple Pages comparison for handoff."""
from pathlib import Path
import hashlib, json, shutil, zipfile

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT.parent/'deliverables'

def main():
    report=json.loads((ROOT/'fonts/0.7.1/validation.json').read_text())
    assert report['pass'] and report['total_fail']==0,'Do not package a failed font build'
    OUT.mkdir(parents=True,exist_ok=True)
    mapping={
      'AkuruLuma071Joined-Regular.ttf':'fonts/0.7.1/AkuruLuma071Joined-Regular.ttf',
      'AkuruLuma071-Regular.ttf':'fonts/0.7.1/AkuruLuma071-Regular.ttf',
      'Akuru-Luma-071-Pages-Test.rtf':'examples/smart-font/Akuru-Luma-071-Pages-Test.rtf',
      'Akuru-Luma-071-Joining.png':'examples/smart-font/Akuru-Luma-071-Joining.png',
      'Research/HANDWRITTEN-JOINING.md':'research/0.7/HANDWRITTEN-JOINING.md',
      'Research/SMART-FONTS-RESEARCH.md':'research/0.7/SMART-FONTS-RESEARCH.md',
      'Validation/build-metadata.json':'fonts/0.7.1/build-metadata.json',
      'Validation/validation.json':'fonts/0.7.1/validation.json',
      'NOTICE.md':'NOTICE.md',
      'LICENSE-Noto.txt':'LICENSE-Noto.txt',
      'RESEARCH-NOTICE.md':'research/0.6/NOTICE.md',
      'RELEASE-0.7.1.md':'RELEASE-0.7.1.md',
    }
    content={name:(ROOT/path).read_bytes() for name,path in mapping.items()}
    content['START-HERE.txt']=('''AKURU LUMA 0.710 — JOINING TEST

1. Install AkuruLuma071Joined-Regular.ttf with Font Book.
2. Open Pages and choose the font named Akuru Luma 071 Joined.
3. Type normally. The four supported pair connections are requested by default.

No helper app, extension or special test webpage is needed.

For a comparison, also install AkuruLuma071-Regular.ttf. Then, inside Pages,
choose File > Open and select Akuru-Luma-071-Pages-Test.rtf. The document uses
the Regular and Joined families on the same words. You can also switch the
font family manually. Use 48 pt to see the junctions clearly.

Test words:
މަންޒަރު މިއަދު މަގު މީހުން

SUPPORTED PAIRS
Meemu–Noonu, Meemu–Alifu, Meemu–Gaafu and Meemu–Haa.
Other pairs keep their separate forms. These are four experimental typeface
designs, not a complete traditional joining system.

The application must apply OpenType features. Apple Pages GUI has not yet
been verified. A working preview or Core Text check does not certify Pages.
If the comparison looks identical, confirm the exact selected font family
and share a screenshot. Do not assume an older Fili Manuscript installation
is the new Joined font.

Fili that you type are positioned by the font. Optional missing-fili
suggestions cover only supported contexts and do not change saved Unicode.
This font does not supply a general spelling or grammar checker.

SOURCE, RESEARCH AND UPDATES
https://github.com/Sofwath/akuru-luma

Research documents reference the complete repository layout. Keep the
included notices and licenses with any redistributed files.
''').encode('utf-8')
    content['SHA256SUMS.txt']=''.join(hashlib.sha256(data).hexdigest()+'  '+name+'\n' for name,data in sorted(content.items())).encode()
    path=OUT/'Akuru-Luma-071-Mac-Test.zip'
    with zipfile.ZipFile(path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,data in sorted(content.items()):
            info=zipfile.ZipInfo('Akuru-Luma-071/'+name,date_time=(2026,12,29,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        for name,data in content.items():assert z.read('Akuru-Luma-071/'+name)==data
    for name in ['AkuruLuma071Joined-Regular.ttf','AkuruLuma071-Regular.ttf','Akuru-Luma-071-Pages-Test.rtf','Akuru-Luma-071-Joining.png']:
        shutil.copyfile(ROOT/mapping[name],OUT/name)
    print(json.dumps({'bundle':str(path),'bytes':path.stat().st_size,
                      'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'files':len(content)},indent=2))

if __name__=='__main__':main()
