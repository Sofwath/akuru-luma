# Akuru Luma 0.800 source

This builder produces **Akuru Luma 080** with default guarded joins, and **Akuru Luma 080 Separate** with the same forms available through optional `ss04`. It starts from the pinned 0.710 Regular font.

## Scope

The four existing experimental Meemu pairs are redrawn across sixteen input-form combinations. Local edits coordinate lower terminals while retaining upper heads. Standalone letters and fili, pair advances, component placements and mark anchors retain the previous fitting. No new historically authenticated pair is added.

[DESIGN.md](DESIGN.md) records the drawing decisions and rejected pilot. [Build metadata](../../fonts/0.8/build-metadata.json) records input/output hashes, glyph names and exact parameters. The [research paper](../../research/0.8/Handwritten-Thaana-Joining-Paper.md) remains the evidence foundation; the [implementation review](../../research/0.8/implementation-review.md) explains what was implemented and what remains unresolved.

## Build and validate

From the repository root, use Python with the pinned dependencies in `requirements.txt`:

```sh
python -m pip install -r source/smart_v080/requirements.txt
python source/smart_v080/build.py
python source/smart_v080/proof_geometry.py
python source/smart_v080/validate.py --rebuild
```

The builder rejects a changed 0.710 source hash. Outputs are written to `fonts/0.8/`. The geometry proof uses the compiled font outlines. The validator compares default and optional routes, source preservation, marks, controls, geometry, scoped collisions and reproducibility.

## Recorded results

[validation.json](../../fonts/0.8/validation.json) binds to the four delivered binary hashes and records **68,264 passing assertions, zero failures** under HarfBuzz 15.0.0. It includes 484 fully marked pair cases and byte-identical TTF/WOFF2 rebuilds.

The collision sweep reports no new intersections in 55,704 scoped comparisons. Source overlaps remain; five existing intersections increase by one pixel at 1000 ppem. Raster continuity and collision findings are conditional on the recorded sizes and alpha thresholds. They do not prove readability or all possible neighbouring strings.

## Native macOS diagnostic

The [workflow](../../.github/workflows/font-native-v080.yml) builds and runs [native_coretext_v080.swift](../../validation/native_coretext_v080.swift). Its [candidate run](https://github.com/Sofwath/akuru-luma/actions/runs/52538451785) ended with the job cancelled before runner assignment and before any steps executed. No native pass/fail test report exists for this candidate. **Core Text remains unconfirmed; Pages GUI remains untested.**

Do not treat a Core Text check as a Pages GUI check. If the font is changed, regenerate proofs and validation against the new hashes before making new compatibility claims.

## Specimens

The published [clean A4 page](../../examples/news/v080/Akuru-Luma-080-A4-Article.png), [marked A4 page](../../examples/news/v080/Akuru-Luma-080-A4-Joins-Marked.png) and [before/after](../../examples/smart-font/Akuru-Luma-080-Before-After.png) show the final font. The A4 text is an original 339-word sample article, with 34 joined body glyphs marked; it is not the full Mihaaru article.

The TTF handles visual shaping. It does not rewrite saved Unicode, provide a general spellchecker or require a helper application. Host OpenType support remains necessary.
