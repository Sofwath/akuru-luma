#!/usr/bin/env python3
"""Independent structural + HarfBuzz validation for a Thaana TTF/OTF.

Usage: python validate_thaana.py FONT.ttf --output-dir PATH
Needs fonttools and Pillow with libraqm; accesses installed libharfbuzz via ctypes.
No network, font installation, optional packages or browser required.
"""
from __future__ import annotations
import argparse
import ctypes as C
import ctypes.util
import json
from pathlib import Path
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont, features


class GlyphInfo(C.Structure):
    _fields_ = [('codepoint', C.c_uint32), ('mask', C.c_uint32),
                ('cluster', C.c_uint32), ('var1', C.c_uint32), ('var2', C.c_uint32)]


class GlyphPosition(C.Structure):
    _fields_ = [('x_advance', C.c_int32), ('y_advance', C.c_int32),
                ('x_offset', C.c_int32), ('y_offset', C.c_int32), ('var', C.c_uint32)]


class GlyphExtents(C.Structure):
    _fields_ = [('x_bearing', C.c_int32), ('y_bearing', C.c_int32),
                ('width', C.c_int32), ('height', C.c_int32)]


class HarfBuzz:
    def __init__(self, path):
        self.hb = C.CDLL(ctypes.util.find_library('harfbuzz'))
        self.bind('hb_blob_create', [C.c_char_p, C.c_uint, C.c_int, C.c_void_p, C.c_void_p], C.c_void_p)
        self.bind('hb_face_create', [C.c_void_p, C.c_uint], C.c_void_p)
        self.bind('hb_font_create', [C.c_void_p], C.c_void_p)
        self.bind('hb_ot_font_set_funcs', [C.c_void_p], None)
        self.bind('hb_font_set_scale', [C.c_void_p, C.c_int, C.c_int], None)
        self.bind('hb_face_get_upem', [C.c_void_p], C.c_uint)
        self.bind('hb_buffer_create', [], C.c_void_p)
        self.bind('hb_buffer_add_utf8', [C.c_void_p, C.c_char_p, C.c_int, C.c_uint, C.c_int], None)
        self.bind('hb_buffer_set_direction', [C.c_void_p, C.c_int], None)
        self.bind('hb_buffer_set_script', [C.c_void_p, C.c_uint32], None)
        self.bind('hb_language_from_string', [C.c_char_p, C.c_int], C.c_void_p)
        self.bind('hb_buffer_set_language', [C.c_void_p, C.c_void_p], None)
        self.bind('hb_shape', [C.c_void_p, C.c_void_p, C.c_void_p, C.c_uint], None)
        self.bind('hb_buffer_get_glyph_infos', [C.c_void_p, C.POINTER(C.c_uint)], C.POINTER(GlyphInfo))
        self.bind('hb_buffer_get_glyph_positions', [C.c_void_p, C.POINTER(C.c_uint)], C.POINTER(GlyphPosition))
        self.bind('hb_font_get_glyph_extents', [C.c_void_p, C.c_uint32, C.POINTER(GlyphExtents)], C.c_int)
        self.bind('hb_buffer_destroy', [C.c_void_p], None)
        self.bind('hb_font_destroy', [C.c_void_p], None)
        self.bind('hb_face_destroy', [C.c_void_p], None)
        self.bind('hb_blob_destroy', [C.c_void_p], None)
        raw = Path(path).read_bytes()
        self.blob = self.hb.hb_blob_create(raw, len(raw), 0, None, None)  # duplicate bytes
        self.face = self.hb.hb_face_create(self.blob, 0)
        self.font = self.hb.hb_font_create(self.face)
        self.hb.hb_ot_font_set_funcs(self.font)
        self.upem = self.hb.hb_face_get_upem(self.face)
        self.hb.hb_font_set_scale(self.font, self.upem, self.upem)

    def bind(self, name, args, result):
        f = getattr(self.hb, name)
        f.argtypes = args
        f.restype = result

    def shape(self, text):
        b = self.hb.hb_buffer_create()
        data = text.encode('utf-8')
        self.hb.hb_buffer_add_utf8(b, data, len(data), 0, len(data))
        self.hb.hb_buffer_set_direction(b, 5)  # HB_DIRECTION_RTL
        self.hb.hb_buffer_set_script(b, int.from_bytes(b'Thaa', 'big'))
        self.hb.hb_buffer_set_language(b, self.hb.hb_language_from_string(b'dv', -1))
        self.hb.hb_shape(self.font, b, None, 0)
        n = C.c_uint()
        infos = self.hb.hb_buffer_get_glyph_infos(b, C.byref(n))
        pos = self.hb.hb_buffer_get_glyph_positions(b, C.byref(n))
        result = []
        for i in range(n.value):
            ext = GlyphExtents()
            ok = self.hb.hb_font_get_glyph_extents(self.font, infos[i].codepoint, C.byref(ext))
            result.append({'gid': infos[i].codepoint, 'cluster': infos[i].cluster,
                           'advance': pos[i].x_advance, 'x': pos[i].x_offset,
                           'y': pos[i].y_offset,
                           'extents': [ext.x_bearing, ext.y_bearing, ext.width, ext.height] if ok else None})
        self.hb.hb_buffer_destroy(b)
        return result

    def close(self):
        self.hb.hb_font_destroy(self.font)
        self.hb.hb_face_destroy(self.face)
        self.hb.hb_blob_destroy(self.blob)


BASES = list(range(0x0780, 0x07A6)) + [0x07B1]
MARKS = list(range(0x07A6, 0x07B1))
SAMPLES = [
    'ދިވެހި އަކުރު',
    'ދިވެހިރާއްޖެ',
    'ހުވަދޫ އަތޮޅު',
    'ވާދޫ ރަށް',
    'ކުރީގެ ޒަމާނުގެ އަކުރު',
    'ބިސްމި ﷲ',
]


def validate(path, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    tt = TTFont(path)
    cmap = tt.getBestCmap()
    order = tt.getGlyphOrder()
    errors, notes = [], []
    missing = [f'U+{cp:04X}' for cp in BASES + MARKS if cp not in cmap]
    if missing:
        errors.append('Missing Thaana characters: ' + ', '.join(missing))
    for cp in MARKS:
        if cp in cmap and tt['hmtx'][cmap[cp]][0] != 0:
            errors.append(f'U+{cp:04X} mark has nonzero hmtx advance')
    classes = getattr(getattr(tt.get('GDEF'), 'table', None), 'GlyphClassDef', None)
    for cp in MARKS:
        if cp in cmap and (not classes or classes.classDefs.get(cmap[cp]) != 3):
            errors.append(f'U+{cp:04X} is not GDEF mark class 3')
    if 'GPOS' not in tt:
        errors.append('No GPOS table')
    else:
        scripts = [r.ScriptTag for r in tt['GPOS'].table.ScriptList.ScriptRecord]
        tags = [r.FeatureTag for r in tt['GPOS'].table.FeatureList.FeatureRecord]
        if 'thaa' not in scripts and 'DFLT' not in scripts:
            errors.append('GPOS has neither thaa nor DFLT script')
        if 'mark' not in tags:
            errors.append('GPOS has no mark feature')
    hb = HarfBuzz(path)
    pair_results = []
    vertical = [0, 0]
    for base in BASES:
        for mark in MARKS:
            if base not in cmap or mark not in cmap:
                continue
            glyphs = hb.shape(chr(base) + chr(mark))
            if any(g['gid'] == 0 for g in glyphs):
                errors.append(f'Missing glyph after shaping U+{base:04X}+U+{mark:04X}')
            expected_advance = sum(g['advance'] for g in hb.shape(chr(base)))
            if sum(g['advance'] for g in glyphs) != expected_advance:
                errors.append(f'Mark changes advance for U+{base:04X}+U+{mark:04X}')
            for g in glyphs:
                ext = g['extents']
                if ext:
                    top = g['y'] + ext[1]
                    bottom = top + ext[3]
                    vertical[0] = min(vertical[0], top, bottom)
                    vertical[1] = max(vertical[1], top, bottom)
            pair_results.append({'base': f'{base:04X}', 'mark': f'{mark:04X}', 'glyphs': glyphs})
    hb.close()
    asc, desc = tt['hhea'].ascent, tt['hhea'].descent
    if vertical[0] < desc or vertical[1] > asc:
        errors.append(f'Shaped ink {vertical} exceeds hhea vertical metrics [{desc}, {asc}]')
    os2 = tt['OS/2']
    if vertical[0] < -os2.usWinDescent or vertical[1] > os2.usWinAscent:
        errors.append(f'Shaped ink {vertical} exceeds Windows ascent/descent')
    optional_missing = [f'U+{cp:04X}' for cp in list(range(0x30,0x3a)) + [0x002C,0x002E,0x003A,0x061B,0x060C,0x061F] if cp not in cmap]
    if optional_missing:
        notes.append('Missing common digit/punctuation coverage: ' + ', '.join(optional_missing))
    notes.append('Structural/shaping verification is not a linguistic or stylistic quality certification.')
    report = {'font': str(path), 'pass': not errors, 'errors': errors, 'notes': notes,
              'thaana_characters_present': 50-len(missing),
              'consonant_mark_combinations_tested':len(pair_results),
              'shaped_ink_y_bounds': vertical, 'hhea_bounds':[desc,asc],
              'pillow_raqm':features.check_feature('raqm')}
    (output_dir/'validation.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    (output_dir/'shaping_pairs.json').write_text(json.dumps(pair_results, indent=2), encoding='utf-8')
    if features.check_feature('raqm'):
        width, step, top = 1520, 102, 150
        im = Image.new('RGB', (width,top+len(BASES)*step+70), '#ffffff')
        d = ImageDraw.Draw(im)
        latin = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
        font = ImageFont.truetype(str(path),56,layout_engine=ImageFont.Layout.RAQM)
        d.text((36,25), path.name+' — all 429 consonant/fili combinations',font=latin,fill='#222222')
        d.text((36,60),'Each row is one Unicode consonant; each column is one fili U+07A6–U+07B0.',font=latin,fill='#555555')
        for j,m in enumerate(MARKS):
            d.text((156+j*120,108),f'{m:04X}',font=latin,fill='#555555')
        for i,b in enumerate(BASES):
            y = top+i*step
            d.line((25,y,width-25,y),fill='#e6e6e6',width=1)
            d.text((36,y+35),f'{b:04X}',font=latin,fill='#555555')
            for j,m in enumerate(MARKS):
                d.text((182+j*120,y+72), chr(b)+chr(m), font=font, fill='#171717',
                       direction='rtl', language='dv',anchor='ms')
        im.save(output_dir/'all_marks_proof.png')
    print(json.dumps(report,indent=2))
    return report


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('font',type=Path)
    p.add_argument('--output-dir',type=Path,default=Path('font_validation'))
    args=p.parse_args()
    r=validate(args.font,args.output_dir)
    raise SystemExit(0 if r['pass'] else 1)
