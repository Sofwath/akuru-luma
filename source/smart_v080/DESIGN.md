# Akuru Luma 0.800 drawing record

This is the first implemented design experiment following the handwritten
Thaana working paper. It changes the four existing experimental Meemu pairs;
it does not add a historically authenticated Unicode-pair rule. The paper's
unresolved word readings remain unresolved.

## What changed in the actual font

The previous pair drawings connect upper shoulders. This revision preserves
separate upper heads and connects the lower Meemu terminal to a coordinated
receiving region. Both sides are changed within the same ligature: a local
Meemu tail edit, a local receiver edit, retained pair-specific fitting, and a tapered
contact curve. The receiving regions differ for Noonu, Alifu, Gaafu and Haa.
They are design coordinates selected from these font outlines, not coordinates
copied from a historical page.

The standalone letter and fili outlines are retained. The changed component
forms exist only inside the selected ligatures. Each of sixteen input-form
combinations has two named contextual components. Its eligibility copy uses
the same drawing. No new standalone Unicode character or private-use encoding
is introduced.

`design.py` records the control parameters. The bounded edits use a compact
elliptical weighting function; contour points outside the specified ellipse
are unchanged. The edits lengthen Meemu's lower terminal slightly to the left
and extend the receiver towards the contact. Upper heads retain their source
form outside those bounded regions. The main curve travels monotonically from
right to left, avoiding the reversals found when the earlier pilot moved only
one endpoint and left the receiver at its upper shoulder.

The existing `Meemu.hand` drawing has a lower terminal than the normal form.
Only its bounded lower-terminal region is raised for the new contact, using a
39-unit peak displacement parameter weighted at each contour point. Its head and fili
keep their original positions. Both component placements, pair advances and
component-specific fili anchors retain the 0.710 fitting, including the prior
choice to use normal Noonu with the original contextual Noonu anchor set. A
complete word therefore retains two logical fili components.

An initial pilot raised the whole Meemu.hand component and its marks. Although
it introduced no new collision category, it enlarged some existing mark
overlaps. That approach was rejected in favour of the local tail edit. The
Gaafu contact neck was also increased from 26 to 30 units after two hand forms
lost half-opacity continuity at 32 px. Noonu uses 28 units; Alifu and Haa use
26. Real-size continuity is a measured result at specific raster conditions,
not a guarantee across every renderer and pixel phase.

The input pair inventory, existing contextual eligibility, joining-control
guards, ordinary word boundaries and optional completion/proofing features
are unchanged. Local drawing changes do not authorize a wider linguistic rule.

## Font profiles

- **Akuru Luma 080** requests these guarded joins by default through `calt` and
  `liga`. The font uses the same lookup objects for both routes, so the outputs
  cannot be joined again. Selecting this family is the ordinary use path.
- **Akuru Luma 080 Separate** leaves the connections off by default. Its `ss04`
  feature exposes the same new ligatures for controlled comparison.

All behavior is visual. The font does not insert characters into the saved
document, provide a general spellchecker, or require a companion application.
The host must apply OpenType shaping. A Core Text diagnostic and an actual
Pages GUI check are separate validation claims.

## Rebuild and inspect

Use `requirements.txt`, which retains the exact dependencies of the 0.710
builder. `build.py` checks the SHA-256 of the 0.710 Regular input before making
any changes. The main and Separate TTF and WOFF2 outputs have new family and
PostScript identities; the old version remains separately installable.

```sh
python source/smart_v080/build.py
python source/smart_v080/proof_geometry.py
python source/smart_v080/validate.py
```

`fonts/0.8/build-metadata.json` records source/output hashes, exact component
names, transformations, per-pair parameters and the contact bounding boxes.
`proof_geometry.py` renders the actual compiled font outlines. Its high-scale
measurement uses one pixel per font unit and alpha >= 128, with separate masks
for the receiving component, Meemu and contact. That measurement checks ink
contact and accidental holes; it is not a pen-motion, readability or historical
authenticity test. Small text must be evaluated at its real raster size and in
the intended application.

The final validation record must bind to the delivered font hashes. A proof
from an earlier candidate is not evidence for a changed binary.
