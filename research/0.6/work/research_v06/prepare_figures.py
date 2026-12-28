#!/usr/bin/env python3
"""Prepare exact source crops for a typography research report, without redraw."""
from pathlib import Path
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[1]
OUT = ROOT / 'report' / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
PAPER = '#f8f4ec'
INK = '#30271e'
MUTED = '#796d5c'

def font(size, bold=False):
    name = 'OpenSans-Semibold.ttf' if bold else 'OpenSans-Regular.ttf'
    return ImageFont.truetype('/usr/share/fonts/truetype/open-sans/' + name, size)

manifest = []
def crop_file(src, box, name, source_id, caption, width=None):
    im = Image.open(src).convert('RGB')
    piece = im.crop(box)
    if width:
        piece = piece.resize((width, round(piece.height * width / piece.width)), Image.Resampling.NEAREST)
    path = OUT / name
    piece.save(path)
    manifest.append({'filename': name, 'source_id': source_id, 'source_path': str(src.relative_to(PROJECT)),
                     'source_sha256': hashlib.sha256(src.read_bytes()).hexdigest(), 'original_dimensions': list(im.size),
                     'original_crop_box': list(box), 'output_dimensions': list(piece.size), 'resampling': 'nearest if enlarged',
                     'caption': caption, 'ink_modified': False})
    return piece

crop_file(PROJECT/'handwriting_v05/source/reference.jpeg', (893,42,1092,91), 'reference-passage.png', 'P01',
          'User reference, previously mapped passage; enlarged original pixels.', 1393)
crop_file(ROOT/'history/hh_handwriting.jpg', (728,615,821,663), 'hameed-contact-candidate.png', 'N02',
          'A contact candidate in Hassan Hameed\'s school handwriting; exact letters and pen movement remain unverified.', 744)
crop_file(ROOT/'ductus/viyafaari-miadhu-1968.jpg', (600,12,911,87), 'stencil-hand-detail.png', 'N01',
          'Stencil-hand detail reproduced by Hassan Hameed. The displayed sample itself is not securely dated.', 1244)
crop_file(ROOT/'root_sources/ukashath.jpg', (382,259,706,286), 'avas-ukashath-detail.png', 'N03',
          'Detail from Ukashath\'s 2024 Avas entry, Academy gallery published in 2025.', 1296)
crop_file(ROOT/'root_sources/zuhudha.jpg', (385,258,705,292), 'avas-zuhudha-detail.png', 'N03',
          'Detail from Zuhudha\'s 2024 Avas entry; low-resolution source limits exact contact readings.', 1280)

# A compact visual catalogue is an internal review aid, not a training dataset.
entries = [('ansar.jpg','Ansar'),('abdulla-jameel.jpg','Abdulla Jameel'),
           ('maryam-aboobakuru.jpg','Maryam Aboobakuru'),('shiufa.jpg','Shiufa'),
           ('siyama.jpg','Siyama'),('ukashath.jpg','Ukashath'),('zuhudha.jpg','Zuhudha')]
canvas = Image.new('RGB',(1600,1530),PAPER)
d = ImageDraw.Draw(canvas)
d.text((65,42),'Seven additional Avas hands',font=font(36,True),fill=INK)
d.text((65,98),'2024 competition / Academy gallery published 25 August 2025',font=font(23),fill=MUTED)
for i,(name,label) in enumerate(entries):
    x = 65 + (i%2)*775
    y = 175 + (i//2)*320
    im=Image.open(ROOT/'root_sources'/name).convert('RGB')
    box=(265,252,min(im.width,720),min(im.height,355))
    crop=im.crop(box); crop=crop.resize((680,round(680*crop.height/crop.width)),Image.Resampling.NEAREST)
    d.text((x,y),label,font=font(25,True),fill=INK)
    canvas.paste(crop,(x,y+49))
    d.text((x,y+225),'Static specimen; pair reading not authenticated',font=font(18),fill=MUTED)
canvas.save(ROOT/'root_sources'/'seven-additional-hands-review.png')
(OUT.parent/'figure-provenance.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'figures':len(manifest),'output':str(OUT)},indent=2))
