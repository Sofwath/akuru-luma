#!/usr/bin/env python3
"""Render exact pre/post outline geometry, and measure contacts/openings."""
from __future__ import annotations
import argparse
from io import BytesIO
import json
from pathlib import Path
import sys
import cairosvg
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from design import refine

ROOT = Path(__file__).resolve().parents[2]


def outline(font, glyph):
    glyphs = font.getGlyphSet()
    pen = SVGPathPen(glyphs)
    glyphs[glyph].draw(pen)
    return pen.getCommands()


def raster(font, parts, em=1000):
    paths = ''.join(f'<path d="{outline(font,n)}" transform="translate({x},0)"/>' for n,x in parts)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="850" height="480" viewBox="-50 0 850 480"><g transform="translate(0,480) scale(1,-1)" fill="black">{paths}</g></svg>'
    data = cairosvg.svg2png(bytestring=svg.encode(),output_width=round(850*em/1000),output_height=round(480*em/1000))
    return Image.open(BytesIO(data)).convert('RGBA')


def metrics(font, record, threshold=128):
    name = record['glyph']
    ligature = font['glyf'][name]
    parts = [(c.glyphName,c.x) for c in ligature.components]
    base_a = np.array(raster(font,[parts[1]]))[:,:,3] >= threshold
    base_b = np.array(raster(font,[parts[0]]))[:,:,3] >= threshold
    full = np.array(raster(font,parts))[:,:,3] >= threshold
    stroke = np.array(raster(font,parts[2:]))[:,:,3] >= threshold if len(parts)>2 else np.zeros_like(full)
    structure = np.ones((3,3),dtype=int)
    holes = ndimage.binary_fill_holes(full) & ~full
    hlabels, hcount = ndimage.label(holes,structure)
    hsizes = np.bincount(hlabels.ravel())[1:]
    return {'base_components':ndimage.label(base_a|base_b,structure)[1],
            'full_components':ndimage.label(full,structure)[1],
            'base_overlap_px':int((base_a&base_b).sum()),
            'bridge_contact_first_px':int((stroke&base_a).sum()),
            'bridge_contact_second_px':int((stroke&base_b).sum()),
            'added_ink_px':int((stroke&~(base_a|base_b)).sum()),
            'holes':int(sum(hsizes>=4)), 'hole_areas':sorted(int(x) for x in hsizes if x>=4),
            'ink_px':int(full.sum())}


def main(output):
    output.mkdir(parents=True,exist_ok=True)
    old = TTFont(ROOT/'fonts/0.7/AkuruLuma07-Regular.ttf')
    new = TTFont(ROOT/'fonts/0.7/AkuruLuma07-Regular.ttf')
    records=refine(new)
    canvas=Image.new('RGB',(2000,1750),'#f6f2e8')
    draw=ImageDraw.Draw(canvas)
    title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28)
    label=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
    draw.text((35,20),'Akuru Luma — exact ligature outlines: existing / refined',font=title,fill='#171b1d')
    reports=[]
    for i,record in enumerate(records):
        col,row=i%4,i//4
        x,y=20+col*495,80+row*410
        draw.rounded_rectangle((x,y,x+475,y+390),radius=12,fill='#fffdf8',outline='#d4ccbc')
        draw.text((x+14,y+10),record['label']+' '+record['variant'],font=label,fill='#303739')
        for font,dy,lab in [(old,55,'Existing'),(new,235,'Refined')]:
            glyph=font['glyf'][record['glyph']]
            img=raster(font,[(c.glyphName,c.x) for c in glyph.components],em=400)
            canvas.paste(img,(x+15,y+dy),img)
            draw.text((x+14,y+dy-20),lab,font=label,fill='#586569')
        before,after=metrics(old,record),metrics(new,record)
        reports.append({**record,'before':before,'after':after})
    canvas.save(output/'joining-geometry.png')
    (output/'joining-geometry.json').write_text(json.dumps(reports,indent=2)+'\n')
    print(json.dumps([{k:r[k] for k in ['glyph','spacing_delta','before','after']} for r in reports],indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=ROOT/'fonts/0.7.1/proofs')
    main(parser.parse_args().output)
