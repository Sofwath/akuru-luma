#!/usr/bin/env python3
"""Typeset an original Dhivehi news summary with the actual supplied font.

Requires Pillow with Raqm and fontTools. No text generation, font substitution,
network lookup, spelling replacement or image model is used by this renderer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from functools import lru_cache

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin, features as pil_features

HERE = Path(__file__).resolve().parent
WIDTH, HEIGHT, DPI = 2480, 3508, 300
PAPER, INK, MUTED, RULE = '#f7f3eb', '#2f281f', '#827665', '#d5cab9'
FEATURES = ['kern', 'calt', '-ss01', '-ss02', '-ss03']
MARGIN, GUTTER = 215, 110
COLUMN_WIDTH = (WIDTH - 2 * MARGIN - GUTTER) // 2
FIRST_BASELINE, BODY_BOTTOM = 805, 3070
PARAGRAPH_GAP = 48


def ui_font(size: int):
    candidates = [
        'DejaVuSans.ttf',
        '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
        '/System/Library/Fonts/Supplemental/Arial.ttf',
        'C:/Windows/Fonts/arial.ttf',
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def get_font_version(path: Path):
    with TTFont(path) as font:
        def name(name_id):
            values = [n.toUnicode() for n in font['name'].names if n.nameID == name_id]
            return values[0] if values else None
        return {'family': name(1), 'style': name(2), 'version': name(5),
                'revision': font['head'].fontRevision}


@lru_cache(maxsize=4096)
def measure(face, text):
    return face.getlength(text, direction='rtl', language='dv', features=FEATURES)


@lru_cache(maxsize=4096)
def ink_bbox(face, text):
    return face.getbbox(text, anchor='rs', direction='rtl', language='dv', features=FEATURES)


def wrap_paragraph(face, text, max_width):
    words, lines, current = text.split(), [], []
    for word in words:
        if measure(face, word) > max_width:
            raise ValueError(f'Word cannot fit the column: {word}')
        trial = current + [word]
        if current and measure(face, ' '.join(trial)) > max_width:
            lines.append(current)
            current = [word]
        else:
            current = trial
    if current:
        lines.append(current)

    # Keep a final single word with at least one word from the preceding line.
    if len(lines) >= 2 and len(lines[-1]) == 1 and len(lines[-2]) >= 3:
        candidate = [lines[-2][-1]] + lines[-1]
        if measure(face, ' '.join(candidate)) <= max_width:
            lines[-2] = lines[-2][:-1]
            lines[-1] = candidate
    result = [' '.join(line) for line in lines]
    assert ' '.join(result) == ' '.join(words), 'Wrapping altered the source text'
    return result


def column_positions(records, leading, face):
    result, baseline, previous_paragraph = [], FIRST_BASELINE, None
    previous_bottom = None
    for index, record in enumerate(records):
        if index:
            baseline += leading
            if record['paragraph'] != previous_paragraph:
                baseline += PARAGRAPH_GAP
        ink = ink_bbox(face, record['text'])
        # Rare adapted letters can extend farther vertically than common letters.
        # Add only the clearance their actual ink requires, rather than clipping.
        if previous_bottom is not None:
            baseline += max(0, previous_bottom + 14 - (baseline + ink[1]))
        result.append((record, baseline))
        previous_paragraph = record['paragraph']
        previous_bottom = baseline + ink[3]
    return result


def choose_split(records, paragraph_lengths, leading, face):
    candidates = []
    for cut in range(1, len(records)):
        before, after = records[cut - 1], records[cut]
        is_split = before['paragraph'] == after['paragraph']
        if is_split:
            left_part = after['line']
            right_part = paragraph_lengths[after['paragraph']] - left_part
            if min(left_part, right_part) < 2:
                continue
        first = column_positions(records[:cut], leading, face)
        second = column_positions(records[cut:], leading, face)
        if max(first[-1][1], second[-1][1]) > BODY_BOTTOM - 45:
            continue
        # Prefer similar occupied heights; a paragraph boundary wins ties.
        score = abs(first[-1][1] - second[-1][1]) + (32 if is_split else 0)
        candidates.append((score, cut, first, second, is_split))
    if not candidates:
        raise ValueError('Text will not fit two columns without a one-line widow')
    return min(candidates, key=lambda candidate: candidate[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font', required=True, type=Path)
    parser.add_argument('--text', type=Path, default=HERE / 'news-summary.json')
    parser.add_argument('--output-dir', type=Path, default=HERE)
    parser.add_argument('--name', default='Akuru-Luma-News-Page')
    parser.add_argument('--body-size', type=int, choices=range(124, 133), default=128)
    parser.add_argument('--connected', action='store_true', help='Enable experimental connected handwriting (ss04) in the supplied font')
    args = parser.parse_args()
    FEATURES.append('ss04' if args.connected else '-ss04')
    if args.connected:
        with TTFont(args.font) as selected_font:
            tags = {r.FeatureTag for r in selected_font['GSUB'].table.FeatureList.FeatureRecord}
            if 'ss04' not in tags:
                raise ValueError('The selected font has no connected-handwriting feature (ss04).')
    if not pil_features.check('raqm'):
        raise RuntimeError('Pillow must be built with Raqm for correct Thaana shaping')
    if Path(args.name).name != args.name:
        raise ValueError('--name must be a filename stem, not a path')
    data = json.loads(args.text.read_text(encoding='utf-8'))
    paragraphs = data['paragraphs']
    assert len(paragraphs) == 5
    body_face = ImageFont.truetype(str(args.font), args.body_size)
    leading = round(args.body_size * 1.28125)
    line_width = COLUMN_WIDTH - 56
    wrapped = [wrap_paragraph(body_face, paragraph, line_width) for paragraph in paragraphs]
    records = [{'paragraph': paragraph, 'line': line, 'text': text}
               for paragraph, lines in enumerate(wrapped) for line, text in enumerate(lines)]
    assert ' '.join(r['text'] for r in records) == ' '.join(paragraphs)
    _, cut, right_records, left_records, split_inside_paragraph = choose_split(
        records, [len(lines) for lines in wrapped], leading, body_face)

    page = Image.new('RGB', (WIDTH, HEIGHT), PAPER)
    d = ImageDraw.Draw(page)
    ink_bounds = []

    def english(x, y, text, size, color=MUTED, anchor=None):
        kw = {'font': ui_font(size), 'fill': color}
        if anchor:
            kw['anchor'] = anchor
        bounds = d.textbbox((x, y), text, **{k: v for k, v in kw.items() if k != 'fill'})
        assert 0 <= bounds[0] < bounds[2] <= WIDTH
        assert 0 <= bounds[1] < bounds[3] <= HEIGHT
        d.text((x, y), text, **kw)

    def dhivehi(x, y, text, face, color=INK):
        kw = dict(font=face, anchor='rs', direction='rtl', language='dv', features=FEATURES)
        bounds = d.textbbox((x, y), text, **kw)
        d.text((x, y), text, fill=color, **kw)
        return bounds

    english(MARGIN, 174, 'AKURU LUMA', 42)
    english(WIDTH - MARGIN, 181, 'ORIGINAL NEWS SUMMARY', 29, anchor='rt')
    d.line((MARGIN, 265, WIDTH - MARGIN, 265), fill=RULE, width=2)

    # The title remains one restrained line; a new font can alter its width.
    title_size = 190
    while title_size >= 132:
        title_face = ImageFont.truetype(str(args.font), title_size)
        if measure(title_face, data['headline']) <= WIDTH - 2 * MARGIN - 48:
            break
        title_size -= 1
    else:
        raise ValueError('Headline is too long for the single-line title area')
    title_bounds = dhivehi(WIDTH - MARGIN - 22, 501, data['headline'], title_face)
    assert title_bounds[0] >= MARGIN - 6 and title_bounds[2] <= WIDTH - MARGIN + 6
    assert 310 <= title_bounds[1] and title_bounds[3] < 550
    label_face = ImageFont.truetype(str(args.font), 72)
    label_bounds = dhivehi(WIDTH - MARGIN - 22, 625, data['label'], label_face, MUTED)
    assert label_bounds[0] >= MARGIN and label_bounds[3] < 653
    d.line((MARGIN, 670, WIDTH - MARGIN, 670), fill=RULE, width=2)

    columns = [
        ('right', WIDTH - MARGIN - COLUMN_WIDTH, WIDTH - MARGIN, right_records),
        ('left', MARGIN, MARGIN + COLUMN_WIDTH, left_records),
    ]
    local_clearances = []
    for column_name, left, right, positioned in columns:
        previous_bottom = None
        previous_baseline = None
        previous_paragraph = None
        for record, baseline in positioned:
            bounds = dhivehi(right - 30, baseline, record['text'], body_face)
            assert bounds[0] >= left - 6 and bounds[2] <= right + 6, (column_name, record, bounds)
            assert bounds[1] >= 700 and bounds[3] <= BODY_BOTTOM, (column_name, record, bounds)
            if previous_bottom is not None:
                assert bounds[1] > previous_bottom + 8, ('Adjacent lines collide', column_name, record)
                normal_step = leading + (PARAGRAPH_GAP if record['paragraph'] != previous_paragraph else 0)
                extra = baseline - previous_baseline - normal_step
                if extra:
                    local_clearances.append({'column': column_name, 'paragraph': record['paragraph'],
                                             'line': record['line'], 'extra_leading_px': extra})
            previous_bottom = bounds[3]
            previous_baseline = baseline
            previous_paragraph = record['paragraph']
            ink_bounds.append({'column': column_name, 'paragraph': record['paragraph'],
                               'line': record['line'], 'bounds': bounds})
    rule_bottom = max(b['bounds'][3] for b in ink_bounds) + 38
    d.line((WIDTH // 2, 715, WIDTH // 2, rule_bottom), fill=RULE, width=2)

    d.line((MARGIN, 3150, WIDTH - MARGIN, 3150), fill=RULE, width=2)
    english(MARGIN, 3203, 'Original summary based on Mihaaru; not the original article text.', 29)
    english(MARGIN, 3256, data['source_url'], 31)
    version = get_font_version(args.font)
    style_label = ' / connected handwriting prototype' if args.connected else ''
    english(MARGIN, 3350, f"{version['family']} / {version['version']}{style_label}", 27)
    english(WIDTH - MARGIN, 3350, '01', 29, anchor='rt')

    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / f'{args.name}.png'
    preview = args.output_dir / f'{args.name}-review.png'
    info_path = args.output_dir / f'{args.name}.json'
    png_info = PngImagePlugin.PngInfo()
    png_info.add_text('Title', 'Akuru Luma - original Dhivehi news summary')
    png_info.add_text('Description', 'Five paragraphs in two columns, reading the right column first. Original selective summary, not a reproduction of the Mihaaru article.')
    png_info.add_text('Source', data['source_url'])
    png_info.add_text('Font', f"{version['family']}; {version['version']}")
    page.save(target, optimize=True, dpi=(DPI, DPI), pnginfo=png_info)
    small = page.copy()
    small.thumbnail((1000, 1415))
    small.save(preview, optimize=True)

    metadata = {
        'file': target.name, 'width': WIDTH, 'height': HEIGHT, 'dpi': DPI,
        'font_file': str(args.font.resolve()), 'font': version,
        'font_sha256': hashlib.sha256(args.font.read_bytes()).hexdigest(),
        'features': FEATURES, 'connected_handwriting': args.connected,
        'body_size_px': args.body_size, 'leading_px': leading,
        'headline_size_px': title_size, 'headline_lines': 1,
        'body_word_count': sum(len(paragraph.split()) for paragraph in paragraphs),
        'headline_and_body_words': len(data['headline'].split()) + sum(len(p.split()) for p in paragraphs),
        'paragraphs': len(paragraphs), 'body_lines': len(records),
        'lines_per_paragraph': [len(lines) for lines in wrapped],
        'lines_per_column': [len(right_records), len(left_records)],
        'local_ink_clearance_adjustments': local_clearances,
        'reading_order': ['right', 'left'],
        'column_break_splits_paragraph': split_inside_paragraph,
        'column_break_after_line': cut,
        'text_preserved': True, 'no_single_line_column_widows': True,
        'source_url': data['source_url'],
        'kind': 'Original selective summary; not exact Mihaaru article text',
        'bounds': {'headline': title_bounds, 'label': label_bounds, 'body': ink_bounds},
    }
    info_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in metadata.items() if k != 'bounds'}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
