# Connected handwriting: design and implementation

Version 0.5 retains an **optional experimental** OpenType stylistic set, `ss04`, named **Connected handwriting (experimental)**. The selected pairs are **Meemu–Noonu, Meemu–Alifu, Meemu–Gaafu and Meemu–Haa**: U+0789 followed by U+0782, U+0787, U+078E or U+0780 in logical order.

These remain prototype geometry decisions. The reviewed photo samples do not justify extending the physical-join inventory. Per-pair evidence is in data/connected-pairs.json; no outside glyph style is imported. Research supports designer-selected Thaana ligatures and correct mark handling; it does not establish these four pairs as universally prescribed connections. This feature does not define an Arabic-style joining alphabet.

## Eligibility and ordering

1. The application must enable `ss04`; it is off by default.
2. The two consonants must be consecutive within a word, apart from combining fili. Spaces and punctuation interrupt substitution. Soft hyphen, zero-width space, ZWNJ, ZWJ, LRM and RLM are guarded in the tested contexts. The unsupported-glyph fallback covers the additional cases reported by the direct HarfBuzz gate, not every invisible character in every application.
3. Smart `ss01`/`ss02` restoration completes before the design features run. `calt` selects normal/`.hand` variants before connection. Each pair has all four variant combinations.
4. Substitution changes glyphs in a shaping run, not Unicode text. No JavaScript word replacement is used by the playground's connected-style checkbox.

A contextual lookup selects eligible pairs and invokes a two-component GSUB ligature lookup with `IgnoreMarks`. The control guard is necessary because an unguarded lookup can skip a join control in some shapers, leaving intervening marks associated with the wrong component.

## Original geometry

`data/connected-pairs.json` contains the editable pair inventory and endpoints. The first logical letter, Meemu, is on the right. The second is on the left at x=0; the first is translated by the second glyph's advance. Ligature advance equals the sum of the component advances. Internal pair spacing remains fixed. Version 0.5 recovers outside spacing only in explicitly eligible ordinary-base/ligature contexts.

New short strokes lie in the upper base-letter zone. Their centerline curves gently, with 42-unit ends and a 36-unit neck at 1000 units per em. Each normal/handwritten component has its own endpoint, inset into actual ink for continuous contact. The `.hand` Meemu terminal is lower than the normal terminal, so its endpoint is adjusted accordingly.

There are 16 visual ligature forms and 16 identical-outline eligibility copies. Fourteen visual forms receive new strokes. The alternate Noonu already touches either Meemu form, so the two corresponding ligatures preserve the existing junction without extra bridge ink. Several other unjoined component contours can already touch elsewhere; the selected upper connection can still add ink. The proof highlights only gained ink.

Existing outlines and metrics are not edited. A composite ligature references both original glyphs and, where needed, an independently designed bridge. Its first component carries `OVERLAP_COMPOUND`; fractional component placement is not rounded to the grid. With `ss04` off, the prior glyphs and checked version 0.4 rendering are retained.

## Fili, GDEF and carets

Each new ligature is GDEF class 2. Its mark-to-ligature GPOS record has two components in **logical writing order**: right Meemu first, then the left consonant. First-component anchors are translated by the second-component advance. Existing mark classes and attachment coordinates are preserved, including the proof glyphs created by the smart compiler.

The new mark-to-ligature lookup runs after mark-to-base and before mark-to-mark positioning. An internal GDEF caret is supplied at the component boundary. Applications decide whether to expose this caret to users.

Added stroke bounds are disjoint from all 11 regular fili at both component anchors. The smallest conservative bounding-box clearance in the checked design is 8 font units; actual curved-ink separation can be larger. This does not establish collision freedom for every possible repeated-mark sequence or adjacent word layout.

## Fully marked eligibility and outside spacing

After smart/proof glyphs exist, `apply_connection_outer_kerning.py` creates 16 outline/metric/anchor-identical eligibility copies, named with a final `f`. A contextual selector precedes fallback joining and selects them only from `A + one regular fili + B + one regular fili`. Extra-mark/control guards reject ambiguous sequences. A lone second-component fili therefore cannot masquerade as the first component's mark.

The optical data supplies 632 ordinary-to-ligature and 2,511 ligature-to-ordinary contexts. Irrelevant component fili use classes. The ordinary neighbor must also have exactly one fili. Extra marks, guarded controls, missing/ambiguous fili and ligature-to-ligature edges are excluded. Adjustments precede mark positioning; component anchors and ordinary-neighbor marks are checked after adjustment.

Insertions remap nested lookup references and feature indices. GPOS ligature coverage and GDEF carets are sorted by glyph ID. The fixed-font stage refuses FeatureVariations. Boundary checks cover all five positions around a two-base cluster; outside-spacing checks also cover controls/extra marks at all seven positions of three-base contexts, with proofing off and on. A preceding control permits a fresh pair, while guarded internal/following positions suppress it. This conservative policy is not normative Unicode joining behavior.

## Build

`rebuild.py` imports the vector outline master, applies optical spacing, then calls `apply_connections.apply_font`. The smart compiler preserves `calt`, `ss04` and their complete lookup dependencies after temporary smart glyphs are restored. Final GPOS/GDEF include component anchors and carets; the Unicode cmap is unchanged.

```sh
python source/rebuild.py --output-dir rebuilt
```

The standalone script can also add the feature to a compiled version 0.3 font for a rapid design pilot. This pilot has different glyph ordering from the canonical pre-smart build:

```sh
python source/apply_connections.py INPUT.ttf OUTPUT.ttf
```

The ordinary rebuild needs fontTools and Brotli, with no reference image or network. Raster reconstruction from the original photograph is a separate optional process.

## Verification

- `validation/check_connections.py` checks component anchors, kern-on marks, boundary/control guards, carets, selected Careful/Explore rules and structural proofing.
- `validation/check_connected_appearance.py` checks one continuous base-ink component for all 16 variants at 48, 96, 256 and 1000 px, fili clearance, default preservation and TTF/WOFF2 parity. `--baseline PATH_TO_V03.ttf` enables comparisons with a preserved version 0.3 release.
- `validation/check_connection_boundaries.py` checks control positions and default-off preservation.
- `validation/check_connection_outer_kerning.py` checks eligibility, exact adjustments, transformed marks and connector/neighbor clearance.
- `validation/release_checks.py` reruns the existing smart compiler gate with connections off by default.

The JSON reports identify their exact font hash. The continuity proof isolates the base contours to measure the new junctions; the actual font retains all fili. These are mechanics and geometry tests, not a substitute for native reading or application interoperability review. Broader connections should be added only after further visual and linguistic review.
