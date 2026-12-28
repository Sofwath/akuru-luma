# Akuru Luma 0.5

Prepared 28 December 2026. Font family: Fili Manuscript, Version 0.500.

## Design direction

Chopey's supplied handwriting photograph is the visual reference. The main style retains the existing source-derived letterforms, slant, close spacing and optical fili positions. New primary-source research did not authenticate an additional base-to-base pair for this style. Four Meemu-leading connections therefore remain optional experiments with per-pair evidence records.

## Implemented changes

- Expanded audited control guards, including zero-width space and soft hyphen.
- 3,143 measured ordinary-letter/ligature outer-spacing contexts, requiring exactly one regular fili on each involved base.
- Sixteen internal eligibility copies of the existing sixteen visual designs. These are implementation states, not additional visible designs.
- Preserved the existing cmap, outlines, advances, component fili anchors, carets and default shaping in the tested contexts.
- Reference style is the playground's first example; experimental connections start off.

## Evidence and validation

The ten-page report, 24 source links and compact audit records are in `research/`. Actual-font comparisons and the reference-style news summary are in `examples/`.

The five final font gates pass 593,974 checks with zero failures. Their scope is shaping, positioning and bounded geometry, not native-reader approval or every application. The editor embedding also passes. A clean rebuild without the photograph produced a byte-identical TTF. All decoded WOFF2 outline and shaping tables matched; its export timestamp and checksum differed. See `validation/clean-source-rebuild.json`.

The independent short review in `validation/pilot-independent-review.json` applies to the earlier pilot hash, explicitly recorded in that file. Final canonical results have their own font hash. Historical validation summaries remain clearly labeled, including the old pre-fix failed compiler run.

## Source package

Build the current font from `source/FiliManuscript-Outlines.ttx` with `python source/rebuild.py --output-dir rebuilt`. This needs fontTools and Brotli. Normal rebuilding does not need a photo or network access. Research audit reproduction needs the separately supplied original photograph or licensed public font archives identified in the evidence records; those assets are excluded.

The main remaining visual work is refinement of stroke taper and the five provisional rare-letter structures, plus native handwriting review of any proposed connections. The font's built-in supported fili suggestions change display, while explicit correction of stored words remains a separate review action.

## GitHub specimen additions

The repository also includes the experimental connected-style news page, its feature-on/off shaping record, and the marked version identifying all 19 visible pair connections. These examples were added after the initial 0.5 source ZIP; the canonical font binaries are unchanged. `SHA256SUMS.txt` covers this repository snapshot.
