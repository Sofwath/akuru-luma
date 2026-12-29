"""Original bounded ligature design for Akuru Luma 0.710.

These are stylistic pair ligatures, not reconstructed pen paths or traditional
Thaana joining rules. The existing letter drawings are reused unchanged.
"""
from __future__ import annotations
import copy
import math
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent

PAIR_DESIGNS = {
    "0789_0782": {"label": "Meemu-Noonu", "delta": [10, 0], "bend": 22,
                   "neck": 30, "ends": [40, 38], "receiver_normal": True,
                   "end": [(444, 365), (444, 365)]},
    "0789_0787": {"label": "Meemu-Alifu", "delta": [34, 6], "bend": 24,
                   "neck": 30, "ends": [40, 38], "receiver_normal": False,
                   "end": [(311, 346), (300, 331)]},
    "0789_078E": {"label": "Meemu-Gaafu", "delta": [0, 0], "bend": 28,
                   "neck": 30, "ends": [40, 36], "receiver_normal": False,
                   "end": [(276, 372), (266, 366)]},
    "0789_0780": {"label": "Meemu-Haa", "delta": [0, 0], "bend": 18,
                   "neck": 34, "ends": [40, 36], "receiver_normal": False,
                   "end": [(277, 333), (255, 341)]},
}
FIRST_ANCHORS = [(101, 381), (114, 340)]


def ribbon(start, end, bend, neck, ends):
    """A smooth, variable-width ribbon around a cubic centerline.

    Boundary derivatives are fitted as short cubic Hermite segments, then
    converted to actual quadratic TrueType curves to 0.35-unit error.
    """
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = math.hypot(dx, dy)
    nx, ny = -dy / length, dx / length
    points = [start,
              (start[0] + dx / 3 + nx * bend, start[1] + dy / 3 + ny * bend),
              (start[0] + 2 * dx / 3 + nx * bend * 0.8,
               start[1] + 2 * dy / 3 + ny * bend * 0.8), end]

    def boundary(t, side):
        u = 1 - t
        x = u**3*points[0][0] + 3*u*u*t*points[1][0] + 3*u*t*t*points[2][0] + t**3*points[3][0]
        y = u**3*points[0][1] + 3*u*u*t*points[1][1] + 3*u*t*t*points[2][1] + t**3*points[3][1]
        vx = 3*u*u*(points[1][0]-points[0][0]) + 6*u*t*(points[2][0]-points[1][0]) + 3*t*t*(points[3][0]-points[2][0])
        vy = 3*u*u*(points[1][1]-points[0][1]) + 6*u*t*(points[2][1]-points[1][1]) + 3*t*t*(points[3][1]-points[2][1])
        norm = math.hypot(vx, vy)
        width = neck + (ends[0]-neck)*max(1-2*t, 0)**2 + (ends[1]-neck)*max(2*t-1, 0)**2
        return x - side*vy/norm*width/2, y + side*vx/norm*width/2

    def derivative(t, side):
        h = 1e-5
        lo, hi = max(0, t-h), min(1, t+h)
        p, q = boundary(lo, side), boundary(hi, side)
        return (q[0]-p[0])/(hi-lo), (q[1]-p[1])/(hi-lo)

    raw = TTGlyphPen(None)
    pen = Cu2QuPen(raw, max_err=0.35, all_quadratic=True)
    pen.moveTo(boundary(0, 1))
    segments = 4
    for side, grid in [(1, [i/segments for i in range(segments+1)]),
                       (-1, [1-i/segments for i in range(segments+1)])]:
        if side == -1:
            pen.lineTo(boundary(1, side))
        for t0, t1 in zip(grid, grid[1:]):
            p, q = boundary(t0, side), boundary(t1, side)
            d0, d1 = derivative(t0, side), derivative(t1, side)
            span = (t1-t0)/3
            pen.curveTo((p[0]+span*d0[0], p[1]+span*d0[1]),
                        (q[0]-span*d1[0], q[1]-span*d1[1]), q)
    pen.closePath()
    glyph = raw.glyph()
    return glyph, {"centerline": points, "chord_length": round(length, 3),
                   "neck": neck, "end_widths": ends, "bend_control": bend,
                   "quadratic_offcurve_points": sum(not (flag & 1) for flag in glyph.flags)}


def refine(font):
    anchors = {}
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for wrapper in lookup.SubTable:
            table = getattr(wrapper, "ExtSubTable", wrapper)
            if hasattr(table, "BaseCoverage"):
                anchors.update({name: record.BaseAnchor for name, record in
                                zip(table.BaseCoverage.glyphs, table.BaseArray.BaseRecord)})
    records = []
    for pair, design in PAIR_DESIGNS.items():
        for ai in (0, 1):
            for bi in (0, 1):
                suffix = f"{ai}{bi}"
                name = f"conn.lig.{pair}.{suffix}"
                stroke = f"conn.stroke.{pair}.{suffix}"
                original = font["glyf"][name]
                source_second, source_first = original.components[:2]
                a = source_first.glyphName
                b = source_second.glyphName
                if design["receiver_normal"]:
                    b = b.removesuffix(".hand")
                delta = design["delta"][ai]
                b_advance = font["hmtx"][b][0]
                first_x = b_advance + delta
                advance = first_x + font["hmtx"][a][0]
                start = (first_x + FIRST_ANCHORS[ai][0], FIRST_ANCHORS[ai][1])
                end = design["end"][bi]
                bridge, measurements = ribbon(start, end, design["bend"], design["neck"], design["ends"])
                font["glyf"][stroke] = bridge
                bridge.recalcBounds(font["glyf"])
                font["hmtx"][stroke] = (0, bridge.xMin)
                ligature = Glyph()
                ligature.numberOfContours = -1
                ligature.components = []
                for index, (part, x) in enumerate([(b, 0), (a, first_x), (stroke, 0)]):
                    component = GlyphComponent()
                    # The connector deliberately overlaps both letter outlines.
                    # Preserve OVERLAP_COMPOUND on the first component so a
                    # rasterizer can apply the correct overlap treatment.
                    component.glyphName, component.x, component.y = part, x, 0
                    component.flags = 0x4 | (0x400 if index == 0 else 0)
                    ligature.components.append(component)
                ligature.recalcBounds(font["glyf"])
                first_anchors = copy.deepcopy(anchors[a])
                for anchor in first_anchors:
                    if anchor:
                        anchor.XCoordinate += first_x
                # Keep the receiver's original mark fitting when substituting
                # the normal Noonu drawing. Moving its marks with the smaller
                # drawing would reduce clearance to the following neighbour.
                # This retains the same logical letter's prior fili placement.
                anchor_b = source_second.glyphName
                second_anchors = copy.deepcopy(anchors[anchor_b])
                for glyph_name in (name, name+"f"):
                    font["glyf"][glyph_name] = copy.deepcopy(ligature)
                    font["hmtx"][glyph_name] = (advance, ligature.xMin)
                    for lookup in font["GPOS"].table.LookupList.Lookup:
                        for wrapper in lookup.SubTable:
                            table = getattr(wrapper, "ExtSubTable", wrapper)
                            if hasattr(table, "LigatureCoverage") and glyph_name in table.LigatureCoverage.glyphs:
                                index = table.LigatureCoverage.glyphs.index(glyph_name)
                                components = table.LigatureArray.LigatureAttach[index].ComponentRecord
                                components[0].LigatureAnchor = copy.deepcopy(first_anchors)
                                components[1].LigatureAnchor = copy.deepcopy(second_anchors)
                    carets = font["GDEF"].table.LigCaretList
                    index = carets.Coverage.glyphs.index(glyph_name)
                    carets.LigGlyph[index].CaretValue[0].Coordinate = b_advance + round(delta/2)
                records.append({"glyph": name, "pair": pair, "label": design["label"],
                                "variant": suffix, "first": a, "second": b,
                                "original_receiver": source_second.glyphName,
                                "second_anchor_source": anchor_b,
                                "first_x": first_x, "advance": advance, "spacing_delta": delta,
                                "start": start, "end": end, **measurements})
    return records
