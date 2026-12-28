#!/usr/bin/env python3
"""Read-only geometry study of canonical 0.5 outlines and source-photo gaps.

No installable font is changed or written. An in-memory PUA view exposes the
existing glyphs for independent raster measurement; it contains no new artwork.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from io import BytesIO
import copy, hashlib, json, math
import numpy as np
from scipy.ndimage import binary_erosion, distance_transform_edt, label
from scipy.spatial import cKDTree
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
import uharfbuzz as hb

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FONT_PATH = ROOT / 'handwriting_v05/FiliManuscript-Regular.ttf'
SOURCE = FONT_PATH.parent / 'source'
CONTACT_PATH = ROOT / 'work/research_v05/calligraphy/reference-contact-observations.json'
font_bytes = FONT_PATH.read_bytes()
font_hash = hashlib.sha256(font_bytes).hexdigest()
font = TTFont(BytesIO(font_bytes))
design = json.loads((SOURCE / 'data/connected-pairs.json').read_text())
connections = json.loads(FONT_PATH.with_suffix('.connections.json').read_text())
photo = json.loads(CONTACT_PATH.read_text())
optical = json.loads((SOURCE / 'data/optical-kerning.json').read_text())
order = font.getGlyphOrder()

# At 1000 px/em, one raster unit equals one font unit. Generous frame, no clipping.
ORIGIN_X, BASELINE, W, H = 100, 850, 1400, 1300
all_names = [n for n in order if n.startswith('uni') and (len(n) == 7 or n.endswith('.hand'))]
all_names += [r['name'] for r in connections['glyphs']]
all_names += [n for n in order if n.startswith('conn.stroke.')]
all_names = list(dict.fromkeys(all_names))
glyf, metrics = {}, {}
def add(name):
    if name in glyf:
        return
    g = copy.deepcopy(font['glyf'][name])
    glyf[name], metrics[name] = g, font['hmtx'][name]
    if g.isComposite():
        for component in g.components:
            add(component.glyphName)
add('.notdef')
for name in all_names:
    add(name)
cmap = {0xE000 + i: n for i, n in enumerate(all_names)}
chars = {n: chr(cp) for cp, n in cmap.items()}
builder = FontBuilder(1000, isTTF=True)
builder.setupGlyphOrder(list(glyf)); builder.setupCharacterMap(cmap); builder.setupGlyf(glyf)
builder.setupHorizontalMetrics(metrics); builder.setupHorizontalHeader(ascent=1320, descent=-560)
builder.setupOS2(sTypoAscender=1320, sTypoDescender=-560, usWinAscent=1320, usWinDescent=560)
builder.setupNameTable({'familyName': 'Read-only measurement view', 'styleName': 'Regular'})
builder.setupPost(); builder.setupMaxp()
memory = BytesIO(); builder.save(memory)
probe_font = ImageFont.truetype(BytesIO(memory.getvalue()), 1000)
cache = {}
def glyph(name):
    if name in cache:
        return cache[name]
    canvas = Image.new('L', (W, H), 0)
    ImageDraw.Draw(canvas).text((ORIGIN_X, BASELINE), chars[name], font=probe_font, anchor='ls', fill=255)
    mask = np.asarray(canvas) > 127
    ys, xs = np.where(mask)
    boundary = mask & ~binary_erosion(mask, structure=np.ones((3, 3)))
    by, bx = np.where(boundary)
    cloud = np.column_stack((xs - ORIGIN_X, BASELINE - ys))
    edge = np.column_stack((bx - ORIGIN_X, BASELINE - by))
    g = font['glyf'][name]
    result = {'mask': mask, 'cloud': cloud, 'edge': edge, 'tree': cKDTree(cloud) if len(cloud) else None,
              'bbox': [g.xMin, g.yMin, g.xMax, g.yMax] if len(cloud) else None,
              'area': int(mask.sum())}
    cache[name] = result
    return result
def depth(name):
    g=glyph(name)
    if 'depth' not in g:
        g['depth']=distance_transform_edt(g['mask'])
    return g['depth']
def pair_gap(first, second, first_x, first_y=0):
    a, b = glyph(first), glyph(second)
    points = a['edge'] + [first_x, first_y]
    distances, indices = b['tree'].query(points)
    i = int(np.argmin(distances))
    return {'pixel_centre_gap_units': round(float(distances[i]), 3),
            'nearest_first_xy': points[i].tolist(),
            'nearest_second_xy': b['cloud'][indices[i]].tolist()}
def shift_mask(mask, dx):
    dx = int(round(dx)); result = np.zeros_like(mask)
    if dx >= 0:
        result[:, dx:] = mask[:, :W-dx]
    else:
        result[:, :dx] = mask[:, -dx:]
    return result
def depth_at(name, xy):
    return round(float(depth(name)[BASELINE-round(xy[1]), ORIGIN_X+round(xy[0])]), 3)

reference_rows = []
for r in photo['known_pairs']:
    if r['interword']:
        continue
    height = sum(b[3]-b[1] for b in r['bboxes'])/2
    observations = []
    for o in r['observations']:
        gap = o['nearest_ink_pixel_centres_px']
        observations.append({**o, 'gap_over_mean_base_height': round(gap/height, 6),
            'pixel_cell_lower_bound_over_mean_base_height': round(max(0, gap-math.sqrt(2))/height, 6)})
    reference_rows.append({'logical_pair':r['logical_pair'], 'mean_base_height_px':height,
                           'bboxes':r['bboxes'], 'observations':observations})
lower_bound = min(o['pixel_cell_lower_bound_over_mean_base_height'] for r in reference_rows for o in r['observations'])
# Round down: a modest hypothesis, not a prescription or copied average spacing.
candidate_ratio = math.floor(lower_bound * 100)/100
def target_gap(first, second):
    heights = [glyph(n)['bbox'][3]-glyph(n)['bbox'][1] for n in [first, second]]
    return 2*math.ceil((candidate_ratio*sum(heights)/2)/2)
def minimum_extra(first, second, original_x, target):
    for extra in range(0, 241, 2):
        if pair_gap(first, second, original_x+extra)['pixel_centre_gap_units'] >= target:
            return extra
    return None

# Own-ink geometric lower-left anchor, not a claimed pen exit or copied tutorial.
tail_anchors = {}
for name in ['uni0789', 'uni0789.hand']:
    g = glyph(name); x0,y0,x1,y1 = g['bbox']; points=g['cloud']
    eligible = points[(points[:,0] <= x0 + .20*(x1-x0)) & (points[:,1] <= (y0+y1)/2)]
    depths = depth(name)[BASELINE-eligible[:,1], ORIGIN_X+eligible[:,0]]
    idx = int(np.argmax(depths)); anchor = eligible[idx].tolist()
    tail_anchors[name] = {'xy':anchor, 'ink_depth_units':round(float(depths[idx]),3),
                         'method':'deepest own-ink pixel in leftmost 20% and lower half; geometric anchor only'}

measurements = []
for r in connections['glyphs']:
    first, second, first_x = r['first'], r['second'], r['first_x']
    a, b = glyph(first), glyph(second)
    aa = shift_mask(a['mask'], first_x); bb = b['mask']; union = aa | bb
    current = pair_gap(first, second, first_x); target=target_gap(first,second)
    extra = minimum_extra(first, second, first_x, target)
    normal_second = second.removesuffix('.hand'); alternatives=[]
    for variant in [normal_second, normal_second+'.hand']:
        new_target = target_gap(first, variant)
        alternatives.append({'second':variant, **pair_gap(first, variant, first_x),
             'candidate_target_gap_units':new_target,
             'minimum_extra_advance_units':minimum_extra(first, variant, first_x, new_target)})
    stroke_name = r['name'].replace('conn.lig.', 'conn.stroke.')
    stroke = glyph(stroke_name)['mask']; gained=stroke & ~union
    s,e = r['bridge_start'], r['bridge_end']; dx,dy=e[0]-s[0],e[1]-s[1]
    tail=tail_anchors[first]['xy']; lower_start=[first_x+tail[0],tail[1]]
    ldx,ldy=e[0]-lower_start[0],e[1]-lower_start[1]
    _,component_count=label(union,np.ones((3,3)))
    widths=sorted(set(row[4] for row in optical['rules'] if row[0]==0x789 and row[2]==int(second[3:7],16)))
    measurements.append({**r,'first_bbox':a['bbox'],'second_bbox':b['bbox'],
       'first_advance':metrics[first][0],'second_advance':metrics[second][0],
       'current_base_geometry':{**current,'overlap_pixels_at_1000px':int((aa&bb).sum()),
          'union_ink_components':int(component_count),
          'gap_over_mean_base_height':round(current['pixel_centre_gap_units']/((a['bbox'][3]-a['bbox'][1]+b['bbox'][3]-b['bbox'][1])/2),6)},
       'bridge_geometry':{'chord_angle_from_right_degrees':round(math.degrees(math.atan2(dy,dx)),2),
          'absolute_slope_degrees':round(math.degrees(math.atan2(abs(dy),abs(dx))),2),
          'first_anchor_ink_depth_units':depth_at(first,[s[0]-first_x,s[1]]),
          'second_anchor_ink_depth_units':depth_at(second,e),
          'added_visible_ink_pixels_at_1000px':int(gained.sum()),
          'added_visible_ink_over_base_ink':round(float(gained.sum())/union.sum(),6)},
       'separate_ink_candidate':{'status':'measurement only; no font change','target_ratio':candidate_ratio,
          'target_gap_units':target,'minimum_extra_advance_units':extra,'following_existing_form_options':alternatives},
       'lower_tail_counterfactual':{'start':lower_start,'end':e,'length_units':round(math.hypot(ldx,ldy),2),
          'dx':ldx,'dy':ldy,'heads_back_right':bool(ldx>0),
          'angle_from_right_degrees':round(math.degrees(math.atan2(ldy,ldx)),2),
          'status':'not proposed as a ready join; unchanged recipient entry and own-ink lower terminal only'},
       'current_pair_kerning_adjustments_units':widths})

# Actual default shape of the identified photographed passage, in logical pairs.
text=photo['known_text']; hf=hb.Font(hb.Face(font_bytes));hf.scale=(1000,1000)
buf=hb.Buffer();buf.add_str(text);buf.direction='rtl';buf.script='Thaa';buf.language='dv'
hb.shape(hf,buf,{'calt':True,'kern':True,'ss01':False,'ss02':False,'ss03':False,'ss04':False})
pen=0;bases=[]
for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
    name=order[info.codepoint]
    if name.startswith('uni') and 0x780<=int(name[3:7],16)<=0x7a5:
        bases.append({'name':name,'cluster':info.cluster,'character':text[info.cluster],
                      'x':pen+pos.x_offset,'y':pos.y_offset})
    pen+=pos.x_advance
bases.sort(key=lambda r:r['cluster']);reference_font=[]
for a,b in zip(bases,bases[1:]):
    if ' ' in text[a['cluster']:b['cluster']]:continue
    gap=pair_gap(a['name'],b['name'],a['x']-b['x'],a['y']-b['y'])
    heights=[glyph(n)['bbox'][3]-glyph(n)['bbox'][1] for n in [a['name'],b['name']]]
    reference_font.append({'logical_pair':a['character']+b['character'],'first':a,'second':b,**gap,
          'gap_over_mean_base_height':round(gap['pixel_centre_gap_units']/(sum(heights)/2),6)})

reference_candidates=[]
for r in reference_font:
    first_name=r['first']['name'];second_name=r['second']['name']
    first_base=first_name.removesuffix('.hand');second_base=second_name.removesuffix('.hand')
    candidates=[];x=r['first']['x']-r['second']['x'];y=r['first']['y']-r['second']['y']
    for a in [first_base,first_base+'.hand']:
        for b in [second_base,second_base+'.hand']:
            if a not in chars or b not in chars:continue
            target=target_gap(a,b)
            candidates.append({'first':a,'second':b,**pair_gap(a,b,x,y),
               'target_gap_units':target,'minimum_extra_advance_units':minimum_extra(a,b,x,target),
               'outline_changes_from_current':int(a!=first_name)+int(b!=second_name),
               'advances_unchanged':metrics[a][0]==metrics[first_name][0] and metrics[b][0]==metrics[second_name][0]})
    reference_candidates.append({'logical_pair':r['logical_pair'],'actual_first':first_name,
       'actual_second':second_name,'first_relative_x':x,'candidates':candidates})

raa=next(r for r in bases if r['character']=='ރ')
raa_index=bases.index(raa);prev,next_base=bases[raa_index-1],bases[raa_index+1]
raa_neighborhood=[]
for replacement in ['uni0783','uni0783.hand']:
    raa_neighborhood.append({'replacement':replacement,
       'before_pair':pair_gap(prev['name'],replacement,prev['x']-raa['x']),
       'after_pair':pair_gap(replacement,next_base['name'],raa['x']-next_base['x'])})

result={'canonical_font':str(FONT_PATH.relative_to(ROOT)),'font_sha256':font_hash,
 'status':'Research measurements and candidate specification only. Canonical font/source outlines unchanged.',
 'method':{'grid':'Pillow FreeType in-memory unmodified glyph view at 1000 px/em; >127 ink threshold',
  'distance':'nearest pixel centres, not analytical Bezier clearance; around 1–2 units raster uncertainty',
  'reference_uncertainty':'At original resolution, subtract sqrt(2)px from centre distance for a conservative two-pixel-cell bound; divide by mean base bbox height.',
  'candidate_floor':'Minimum lower bound across eight known pairs and four thresholds, rounded down to two decimals; modest design hypothesis, not handwriting rule.',
  'no_hypothetical_font_written':True},
 'reference_normalized_observations':reference_rows,'reference_lower_envelope_ratio':lower_bound,
 'candidate_clearance_ratio':candidate_ratio,'mapped_passage_actual_font':reference_font,
 'mapped_passage_existing_form_candidates':reference_candidates,
 'raa_existing_form_neighborhood':raa_neighborhood,
 'meemu_lower_terminal_geometric_anchors':tail_anchors,'pair_measurements':measurements,
 'summary':{'visual_forms':len(measurements),
  'unjoined_forms_with_overlap':sum(r['current_base_geometry']['overlap_pixels_at_1000px']>0 for r in measurements),
  'unjoined_forms_with_one_ink_component':sum(r['current_base_geometry']['union_ink_components']==1 for r in measurements),
  'added_bridges':sum(r['bridge_added'] for r in measurements),
  'added_bridges_slope_below_15_degrees':sum(r['bridge_added'] and r['bridge_geometry']['absolute_slope_degrees']<15 for r in measurements),
  'lower_tail_replacements_heading_back_right':sum(r['lower_tail_counterfactual']['heads_back_right'] for r in measurements)},
 'sources':{'font_design':'handwriting_v05/source/data/connected-pairs.json',
  'bridge_construction':'handwriting_v05/source/apply_connections.py',
  'contextual_selection':'handwriting_v05/source/outline-layout.fea',
  'photo_contact_report':str(CONTACT_PATH.relative_to(ROOT)),
  'ductus_context':'work/research_v05/history/ulapps-ductus-evidence.json'}}
HERE.mkdir(parents=True,exist_ok=True)
(HERE/'candidate-geometric-measurements.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
assert hashlib.sha256(FONT_PATH.read_bytes()).hexdigest()==font_hash
print(json.dumps({'summary':result['summary'],'reference_lower_envelope_ratio':lower_bound,
 'candidate_clearance_ratio':candidate_ratio,'reference_font_gaps':[{k:r[k] for k in ['logical_pair','pixel_centre_gap_units','gap_over_mean_base_height']} for r in reference_font],
 'pair_summary':[{'name':r['name'],'gap':r['current_base_geometry']['pixel_centre_gap_units'],
  'target':r['separate_ink_candidate']['target_gap_units'],'extra':r['separate_ink_candidate']['minimum_extra_advance_units'],
  'normal_second_extra':r['separate_ink_candidate']['following_existing_form_options'][0]['minimum_extra_advance_units'],
  'hand_second_extra':r['separate_ink_candidate']['following_existing_form_options'][1]['minimum_extra_advance_units']}
 for r in measurements]},ensure_ascii=False,indent=2))
