"""Original low-contact designs for the four existing experimental pairs.

The research motivates lower contact and independent letter heads. It does not
authenticate these Unicode pairs or reconstruct a manuscript pen path.
"""
from __future__ import annotations
import copy
import math
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent

PAIR_DESIGNS = {
    "0789_0782": {"label": "Meemu-Noonu", "delta": [10, 0], "receiver_normal": True,
        "end": [(323, 287), (323, 287)], "receiver_zone": [80, 55],
        "receiver_shift": [10, -4], "neck": 28, "sag": 12},
    "0789_0787": {"label": "Meemu-Alifu", "delta": [34, 6], "receiver_normal": False,
        "end": [(222, 190), (229, 205)], "receiver_zone": [55, 55],
        "receiver_shift": [9, -3], "neck": 26, "sag": 10},
    "0789_078E": {"label": "Meemu-Gaafu", "delta": [0, 0], "receiver_normal": False,
        "end": [(198, 236), (206, 224)], "receiver_zone": [65, 55],
        "receiver_shift": [10, -3], "neck": 30, "sag": 13},
    "0789_0780": {"label": "Meemu-Haa", "delta": [0, 0], "receiver_normal": False,
        "end": [(178, 249), (174, 276)], "receiver_zone": [90, 60],
        "receiver_shift": [10, -3], "neck": 26, "sag": 12},
}
MEEMU_TERMINALS = [(24, 223), (24, 170)]
MEEMU_RISE = [0, 0]
MEEMU_ZONE = [90, 60]
MEEMU_SHIFTS = [[-16, -4], [-16, 39]]

def local_point(point, center, radii, delta):
    """Compact terminal edit; points outside the ellipse are unchanged."""
    x, y = point
    r2 = ((x-center[0])/radii[0])**2 + ((y-center[1])/radii[1])**2
    influence = max(0.0, 1.0-r2)**2
    return round(x+delta[0]*influence), round(y+delta[1]*influence)

def contextual_part(font, source, name, center, radii, delta):
    original = font["glyf"][source]
    if original.isComposite():
        raise ValueError("A contextual source must be a simple letter outline")
    glyph = copy.deepcopy(original)
    for i, point in enumerate(glyph.coordinates):
        glyph.coordinates[i] = local_point(point, center, radii, delta)
    glyph.recalcBounds(font["glyf"])
    font["glyf"][name] = glyph
    font["hmtx"][name] = (font["hmtx"][source][0], glyph.xMin)

def low_ribbon(start, end, sag, neck):
    """Tapered cubic ribbon with monotonic horizontal travel and low sag."""
    dx, dy = end[0]-start[0], end[1]-start[1]
    if dx >= -20:
        raise ValueError("A right-to-left contact needs a natural transition")
    points = [start, (start[0]+dx*.33, start[1]+dy*.20-sag),
              (start[0]+dx*.72, start[1]+dy*.75-sag), end]
    ends = [34, 32]
    def boundary(t, side):
        u = 1-t
        x = u**3*points[0][0]+3*u*u*t*points[1][0]+3*u*t*t*points[2][0]+t**3*points[3][0]
        y = u**3*points[0][1]+3*u*u*t*points[1][1]+3*u*t*t*points[2][1]+t**3*points[3][1]
        vx = 3*u*u*(points[1][0]-points[0][0])+6*u*t*(points[2][0]-points[1][0])+3*t*t*(points[3][0]-points[2][0])
        vy = 3*u*u*(points[1][1]-points[0][1])+6*u*t*(points[2][1]-points[1][1])+3*t*t*(points[3][1]-points[2][1])
        length = math.hypot(vx, vy)
        width = neck+(ends[0]-neck)*max(1-2*t, 0)**2+(ends[1]-neck)*max(2*t-1, 0)**2
        return x-side*vy/length*width/2, y+side*vx/length*width/2
    def tangent(t, side):
        h = 1e-5
        lo, hi = max(0, t-h), min(1, t+h)
        a, b = boundary(lo, side), boundary(hi, side)
        return (b[0]-a[0])/(hi-lo), (b[1]-a[1])/(hi-lo)
    raw = TTGlyphPen(None)
    pen = Cu2QuPen(raw, max_err=.35, all_quadratic=True)
    pen.moveTo(boundary(0, 1))
    for side, grid in [(1, [0, .25, .5, .75, 1]), (-1, [1, .75, .5, .25, 0])]:
        if side == -1:
            pen.lineTo(boundary(1, side))
        for t0, t1 in zip(grid, grid[1:]):
            a, b = boundary(t0, side), boundary(t1, side)
            va, vb = tangent(t0, side), tangent(t1, side)
            k = (t1-t0)/3
            pen.curveTo((a[0]+va[0]*k, a[1]+va[1]*k),
                        (b[0]-vb[0]*k, b[1]-vb[1]*k), b)
    pen.closePath()
    return raw.glyph(), {"centerline": points, "neck": neck, "end_widths": ends,
                         "sag": sag, "horizontal_direction": "strictly decreasing"}

def refine(font):
    original_order = list(font.getGlyphOrder())
    base_anchors, ligature_anchors = {}, {}
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for wrapper in lookup.SubTable:
            table = getattr(wrapper, "ExtSubTable", wrapper)
            if hasattr(table, "BaseCoverage"):
                base_anchors.update(dict(zip(table.BaseCoverage.glyphs,
                    [r.BaseAnchor for r in table.BaseArray.BaseRecord])))
            if hasattr(table, "LigatureCoverage"):
                ligature_anchors.update(dict(zip(table.LigatureCoverage.glyphs,
                    table.LigatureArray.LigatureAttach)))
    records, new_names = [], []
    for pair, design in PAIR_DESIGNS.items():
        for ai in (0, 1):
            for bi in (0, 1):
                suffix = f"{ai}{bi}"
                name = f"conn.lig.{pair}.{suffix}"
                stroke = f"conn.stroke.{pair}.{suffix}"
                old_second, old_first = font["glyf"][name].components[:2]
                a, b = old_first.glyphName, old_second.glyphName
                if design["receiver_normal"]:
                    b = b.removesuffix(".hand")
                first_part, second_part = f"flow.part.{pair}.{suffix}.a", f"flow.part.{pair}.{suffix}.b"
                new_names.extend([first_part, second_part])
                contextual_part(font, a, first_part, MEEMU_TERMINALS[ai], MEEMU_ZONE, MEEMU_SHIFTS[ai])
                contextual_part(font, b, second_part, design["end"][bi], design["receiver_zone"], design["receiver_shift"])
                delta = design["delta"][ai]
                b_advance = font["hmtx"][b][0]
                first_x, first_y = b_advance+delta, MEEMU_RISE[ai]
                advance = first_x+font["hmtx"][a][0]
                terminal = local_point(MEEMU_TERMINALS[ai], MEEMU_TERMINALS[ai], MEEMU_ZONE, MEEMU_SHIFTS[ai])
                start = (first_x+terminal[0], first_y+terminal[1])
                end = local_point(design["end"][bi], design["end"][bi], design["receiver_zone"], design["receiver_shift"])
                bridge, measurements = low_ribbon(start, end, design["sag"], design["neck"])
                bridge.recalcBounds(font["glyf"])
                font["glyf"][stroke] = bridge
                font["hmtx"][stroke] = (0, bridge.xMin)
                ligature = Glyph()
                ligature.numberOfContours = -1
                ligature.components = []
                for i, (part, x, y) in enumerate([(second_part, 0, 0), (first_part, first_x, first_y), (stroke, 0, 0)]):
                    component = GlyphComponent()
                    component.glyphName, component.x, component.y = part, x, y
                    component.flags = 0x4 | (0x400 if i == 0 else 0)
                    ligature.components.append(component)
                ligature.recalcBounds(font["glyf"])
                first_anchors = copy.deepcopy(base_anchors[a])
                for anchor in first_anchors:
                    if anchor:
                        anchor.XCoordinate += first_x
                        anchor.YCoordinate += first_y
                # Keep 0.710 receiver fitting, including normalized Noonu.
                second_anchors = copy.deepcopy(ligature_anchors[name].ComponentRecord[1].LigatureAnchor)
                for target in (name, name+"f"):
                    font["glyf"][target] = copy.deepcopy(ligature)
                    font["hmtx"][target] = (advance, ligature.xMin)
                    for lookup in font["GPOS"].table.LookupList.Lookup:
                        for wrapper in lookup.SubTable:
                            table = getattr(wrapper, "ExtSubTable", wrapper)
                            if hasattr(table, "LigatureCoverage") and target in table.LigatureCoverage.glyphs:
                                index = table.LigatureCoverage.glyphs.index(target)
                                components = table.LigatureArray.LigatureAttach[index].ComponentRecord
                                components[0].LigatureAnchor = copy.deepcopy(first_anchors)
                                components[1].LigatureAnchor = copy.deepcopy(second_anchors)
                    carets = font["GDEF"].table.LigCaretList
                    index = carets.Coverage.glyphs.index(target)
                    carets.LigGlyph[index].CaretValue[0].Coordinate = b_advance+round(delta/2)
                records.append({"glyph": name, "pair": pair, "label": design["label"],
                    "variant": suffix, "first": a, "second": b,
                    "first_part": first_part, "second_part": second_part,
                    "first_x": first_x, "first_y": first_y, "advance": advance,
                    "spacing_delta": delta, "start": start, "end": end,
                    "contact_bbox": [bridge.xMin, bridge.yMin, bridge.xMax, bridge.yMax],
                    "first_terminal_edit": {"center": MEEMU_TERMINALS[ai], "radii": MEEMU_ZONE, "delta": MEEMU_SHIFTS[ai]},
                    "receiver_edit": {"center": design["end"][bi], "radii": design["receiver_zone"], "delta": design["receiver_shift"]},
                    "first_anchor_source": a, "receiver_anchor_source": "0.710 ligature component 1",
                    "evidence_status": "original design hypothesis; existing experimental pair", **measurements})
    font.setGlyphOrder(original_order+new_names)
    return records
