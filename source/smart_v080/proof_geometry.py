#!/usr/bin/env python3
"""Render the exact old/new pair contours, and measure the actual contacts."""
from __future__ import annotations
import argparse
import hashlib
import json
from io import BytesIO
from pathlib import Path
import cairosvg
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parents[2]

def outline(font, name):
    glyphs = font.getGlyphSet()
    pen = SVGPathPen(glyphs)
    glyphs[name].draw(pen)
    return pen.getCommands()

def raster(font, parts, scale=1):
    paths = ''.join(f'<path d="{outline(font,n)}" transform="translate({x},{y})"/>' for n,x,y in parts)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="850" height="480" viewBox="-50 0 850 480"><g transform="translate(0,480) scale(1,-1)" fill="black">{paths}</g></svg>'
    data = cairosvg.svg2png(bytestring=svg.encode(), output_width=round(850*scale), output_height=round(480*scale))
    return Image.open(BytesIO(data)).convert('RGBA')

def measure(font, name):
    parts = [(c.glyphName,c.x,c.y) for c in font['glyf'][name].components]
    masks = [np.asarray(raster(font, [p]))[:,:,3] >= 128 for p in parts]
    full = np.asarray(raster(font,parts))[:,:,3] >= 128
    holes = ndimage.binary_fill_holes(full) & ~full
    labels, _ = ndimage.label(holes, np.ones((3,3),int))
    sizes = np.bincount(labels.ravel())[1:]
    return {'ink_components': ndimage.label(full, np.ones((3,3),int))[1],
        'base_overlap_px': int((masks[0]&masks[1]).sum()),
        'contact_to_receiver_px': int((masks[0]&masks[2]).sum()),
        'contact_to_meemu_px': int((masks[1]&masks[2]).sum()),
        'holes': sorted(int(x) for x in sizes if x>=4),
        'ink_area_px': int(full.sum())}

def main(output):
    output.mkdir(parents=True, exist_ok=True)
    old_path = ROOT/'fonts/0.7.1/AkuruLuma071-Regular.ttf'
    new_path = ROOT/'fonts/0.8/AkuruLuma080-Regular.ttf'
    old, new = TTFont(old_path), TTFont(new_path)
    metadata = json.loads((ROOT/'fonts/0.8/build-metadata.json').read_text())
    canvas = Image.new('RGB', (2040,1900), '#f3efe5')
    draw = ImageDraw.Draw(canvas)
    typepath = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    title, label = ImageFont.truetype(typepath,30), ImageFont.truetype(typepath,18)
    draw.text((30,20), 'Akuru Luma 0.710 / 0.800 — actual pair outlines', font=title, fill='#173d35')
    draw.text((30,65), 'Same four experimental pair families; lower-contact design hypothesis, not a historical pair claim.', font=label, fill='#555b56')
    observations = []
    for i,r in enumerate(metadata['designs']):
        x,y = 20+(i%4)*505, 110+(i//4)*445
        draw.rounded_rectangle((x,y,x+490,y+425), radius=10, fill='white', outline='#d3d5ce')
        draw.text((x+15,y+12),r['label']+' '+r['variant'],font=label,fill='#173d35')
        for f,dy,lab in [(old,45,'0.710 — upper contact'),(new,230,'0.800 — lower contact')]:
            parts=[(c.glyphName,c.x,c.y) for c in f['glyf'][r['glyph']].components]
            img=raster(f,parts,.42)
            canvas.paste(img,(x+10,y+dy+15),img)
            draw.text((x+15,y+dy),lab,font=label,fill='#555b56')
        observations.append({'glyph':r['glyph'],'before':measure(old,r['glyph']), 'after':measure(new,r['glyph'])})
    canvas.save(output/'low-contact-geometry.png')
    report={'font_sha256':hashlib.sha256(new_path.read_bytes()).hexdigest(),
        'comparison_sha256':hashlib.sha256(old_path.read_bytes()).hexdigest(),
        'threshold_alpha':128, 'raster_scale':'1 pixel per font unit',
        'observations':observations}
    (output/'low-contact-geometry.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--output',type=Path,default=ROOT/'fonts/0.8/proofs')
    main(p.parse_args().output)
