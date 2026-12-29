# Akuru Luma 0.710: bounded handwritten joining

This build changes the four existing experimental Meemu-led pair ligatures:
Meemu–Noonu, Meemu–Alifu, Meemu–Gaafu and Meemu–Haa. It is a bounded stylistic
design, not a claim that these pairs must join in traditional Thaana handwriting.

## Installable profiles

`Akuru Luma 071 Joined` requests the guarded connections through both standard
`calt` and `liga`. Selecting this font is enough in a supporting OpenType layout
engine; no helper app or optional stylistic-set menu is required. The same GSUB
lookups are shared with `ss04`; their outputs cannot match the input pairs again.

`Akuru Luma 071` keeps joining off by default and is the clear opt-out. It exposes
the same shapes through `ss04`, labelled **Flowing joins**. In Joined, setting
`ss04=0` alone does not disable the standard default routes. Disabling both
`calt` and `liga` does, unless `ss04` is explicitly enabled.

Completion (`ss01`/`ss02`), bounded orphan/duplicate-fili proofing (`ss03`), all-fili
colour focus (`ss05`), and equal-width figures (`tnum`) remain optional. This is
not a spellchecker, and no feature rewrites stored Unicode. Actual Pages results
must be established by the separate native-app test, not inferred from these
Linux rendering tests.

## Shape changes

The source base letters and fili are reused unchanged. Pair-specific curved,
tapered ribbons replace the old near-straight bridges. They have real quadratic
TrueType curve points, deliberately overlapping their letter endpoints. The
composites retain the `OVERLAP_COMPOUND` flag.

Internal pair fitting opens the accidental Alifu double-connection loop. The
wide `.hand` Noonu receiver is replaced by the existing normal Noonu only within
these ligatures, removing its old heavy overlapping contact. This yields sixteen
input-form combinations but fourteen distinct drawings. Each logical component
keeps its original mark anchors, transformed by its new placement; the normalized
Noonu receiver retains the original form's fili fitting to preserve clearance
with outside neighbours. Carets are updated
within the new advance. Unlisted pairs and existing control/boundary guards keep
the previous decisions.

These upper-shoulder connections are designed ligatures. They are not a recovered
handwriting pen path: the available Meemu teaching model exits elsewhere. The
first-person [Roanu design account](https://kreatifbeats.com/2024/01/18/crafting-roanu-a-maldivian-script-typeface/)
is methodological context for individually drawn, bounded ligature sets; it does
not validate this font's particular pairs.

## Rebuild and validate

Use the pinned environment from `source/smart_v071/requirements.txt`. CairoSVG,
NumPy and SciPy are used by the geometry proofs. The 0.700 input TTF is
hash-pinned by `build.py`; all outputs are deterministic under the recorded
dependencies.

```sh
python source/smart_v071/build.py
python source/smart_v071/validate.py
python source/smart_v071/validate_component_fili.py
python source/smart_v071/proof_geometry.py
python source/smart_v071/proof_body.py
```

The validation covers original non-joining outline and layout preservation,
default/optional-route equivalence, positive ligature activation, idempotence,
all 11×11 fili combinations over the four pairs, component anchors, focus and
webfont parity, controls and unsupported pairs, endpoint contacts, open counters,
and body-size raster continuity. Raster continuity is reported at explicit
antialias thresholds; it is not a universal readability guarantee.

The proof images are generated from actual font outlines or HarfBuzz/FreeType
shaping. The pixel enlargement uses nearest-neighbour scaling with no sharpening.
The regular and Joined family names, versions, PostScript names, and hashes are
recorded in `fonts/0.7.1/build-metadata.json`.

The collision review checks for regressions against 0.700. After retaining the
original receiver anchors and discarding the negative spacing experiments, it
found no new collisions in all 1,936 component/mark combinations and the bounded
neighbour sweep. Existing source-font overlaps remain; this is not universal
collision-free placement. `validate_collisions.py` reproduces the longer actual
HarfBuzz neighbour sweep separately. The saved neighbour review binds its
in-memory candidate to the final TTFs by comparing the exact `glyf`, `hmtx`,
`GPOS` and `GDEF` table bytes.

The final neck widths are 30 units for Noonu, Alifu and Gaafu and 34 for Haa.
All sixteen geometry forms remain continuous at 24 and 32 px at half-opacity in
the supplied raster check. At 20 px, five forms depend on lighter antialias
pixels for continuity. Inspect the actual text-size proof and target application
instead of treating a vector connection as a guarantee at every small size.
