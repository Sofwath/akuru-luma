#!/usr/bin/env python3
"""Recheck P01 with the separately supplied original photograph.

Requires numpy, opencv-python and scipy. No network access or image output.
The included mapping applies only to the original raster identified by SHA-256.
"""
from pathlib import Path
import argparse
import hashlib
import json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, required=True,
                        help='Original reference.jpeg, not included in this directory')
    parser.add_argument('--mapping', type=Path,
                        default=Path(__file__).with_name('reference-source-mapping.json'))
    parser.add_argument('--output', type=Path,
                        help='Write JSON here; otherwise print to standard output')
    args = parser.parse_args()
    import cv2
    import numpy as np
    from scipy.spatial.distance import cdist

    mapping = json.loads(args.mapping.read_text())
    source = mapping['source']
    digest = hashlib.sha256(args.reference.read_bytes()).hexdigest()
    if digest != source['sha256']:
        parser.error('Reference hash differs: this mapping requires the original, unchanged photograph.')
    gray = cv2.imread(str(args.reference), cv2.IMREAD_GRAYSCALE)
    if gray is None or list(gray.shape[::-1]) != source['size_pixels']:
        parser.error('Cannot read the reference at its expected dimensions.')

    states = {}
    for threshold in mapping['thresholds']:
        _, labels, _, _ = cv2.connectedComponentsWithStats(
            (gray < threshold).astype(np.uint8), connectivity=8)
        states[threshold] = labels

    def selected_label(labels, bbox):
        x0, y0, x1, y1 = bbox
        arr = labels[y0:y1, x0:x1]
        values, counts = np.unique(arr[arr > 0], return_counts=True)
        if not len(values):
            raise ValueError(f'No ink component inside mapped box {bbox}')
        return int(values[counts.argmax()])

    def observations(box_a, box_b):
        rows = []
        for threshold, labels in states.items():
            a, b = selected_label(labels, box_a), selected_label(labels, box_b)
            distance = 0.0 if a == b else float(cdist(
                np.argwhere(labels == a), np.argwhere(labels == b)).min())
            rows.append({'gray_threshold': threshold,
                         'same_connected_component': a == b,
                         'nearest_ink_pixel_centres_px': round(distance, 3)})
        return rows

    pairs = []
    glyphs = mapping['glyphs']
    for i, (a, b) in enumerate(zip(glyphs, glyphs[1:])):
        pairs.append({'logical_pair': a['char'] + b['char'],
                      'codepoints': [a['codepoint'], b['codepoint']],
                      'base_components': [a['base_component'], b['base_component']],
                      'bboxes': [a['base_bbox'], b['base_bbox']],
                      'interword': i in mapping['interword_pair_indices'],
                      'observations': observations(a['base_bbox'], b['base_bbox'])})
    meemu = []
    for context in mapping['meemu_contexts']:
        candidate = context['nearest_left_base_candidate']
        row = {'meemu_component': context['meemu_component'],
               'bbox': context['bbox'],
               'nearest_left_base_candidate': candidate,
               'interpretation': 'Static raster shows shape only; stroke order and intentional exit terminal are unknown.'}
        if candidate:
            row['observations'] = observations(context['bbox'], candidate['bbox'])
        meemu.append(row)
    result = {'project_evidence_id': 'P01', 'reference_sha256': digest,
              'source_size': source['size_pixels'], 'known_text': mapping['known_text'],
              'method': 'Original OpenCV grayscale raster; 8-connected components; largest component in each mapped box. No dilation, smoothing or redraw.',
              'known_pairs': pairs, 'meemu_observations': meemu,
              'limits': 'Pixel-centre separation only; not exact vector clearance, pen order or a universal joining rule.'}
    output = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.write_text(output)
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
