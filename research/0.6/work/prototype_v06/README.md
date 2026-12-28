# Fili Manuscript Research 06

**Version 0.600 research prototype. This is not a production release.**

This study improves the fit of a few adjacent source-derived forms while keeping every existing outline, advance metric, Unicode mapping, mark anchor and experimental bridge drawing intact. Its family name is **Fili Manuscript Research 06**, so it can be installed beside **Fili Manuscript** 0.5.

## What changes

The rules apply only to the following demonstrated fili and neighboring-letter contexts. Other valid combinations retain v0.5 behavior.

| Exact supported context | Research behavior | Purpose |
| --- | --- | --- |
| `ހިރާއް` when original calt selected Raa.hand | Use existing normal Raa | The photographed passage's base gap increases from 9.43 to 43.93 units without widening; preceding Haa remains separated |
| Word-initial `މައި` | Use existing Meemu.hand | Opens the base contact at unchanged advance |
| `މިނި` at word end or continuing as `މިނިސް` | Use existing normal Noonu | Avoid the wide alternate's accidental overlap |
| `މިނި` with normal Noonu | Add 20 units after normal Meemu, or 6 after Meemu.hand | Preserve a small base-ink gap |
| `މަން` with Meemu.hand and normal Noonu | Add 6 units | Bounded spacing in the existing project specimen |
| `މައި` retaining normal Meemu | Add 32 units with normal Alifu, or 34 with Alifu.hand | Caltoff or interior-context spacing fallback |

The wider initial experiment was rejected: some form changes brought neighboring fili into contact, and internal invisible controls needed explicit guards. The current study therefore uses an exact supported-context list instead of claiming all-fili coverage for the corrections.

The positive spacing is in `kern`, so the renderer must enable normal kerning. Contextual source-form selection is in `calt`. The main preview setting is `calt=1, kern=1, ss04=0`.

The ordinary glyph metrics are unchanged; positioned advances can differ in the qualified contexts. Typed fili use the selected form's existing optical anchor. No new glyph is drawn or added.

## What remains experimental

The same four Meemu-leading `ss04` pairs remain available and **off by default**. No new traditional pair is claimed. Their bridge shapes are unchanged, but the new contextual choices can select a different existing connected variant. The new ordinary-base spacing rules do not act inside a ligature.

The conservative gap floor is a design hypothesis derived from a small photograph sample, not a universal spacing rule. The photograph does not establish pen order. Moving a bridge to the low Meemu tail alone is not justified; counterfactual paths can turn steeply upward or back to the right without an authenticated receiving form.

Extra or guarded fili contexts retain prior fitting behavior, as do missing or unsupported combinations. Some unqualified combinations and optional connected forms can still touch by design. This study does not claim every possible string is collision-free or that every application behaves identically.

## Reproduce

Install Python packages `fonttools` and `brotli`, then use the exact canonical v0.5 TTF:

```sh
python build_prototype.py --source-font /path/to/FiliManuscript-Regular.ttf --output-dir rebuilt
```

The required input SHA256 is `822231c0e70800c7b20ed38b7521cc15fe626d2d2d186d23ba78134acfc7ed8e`. The build refuses a different input and never overwrites it. It emits TTF, WOFF2, exact GSUB/GPOS feature fragments and `build-summary.json`.

Before running source validation, run `python prepare_sources.py` from the standalone research bundle root (or `python ../../prepare_sources.py` from this directory). It restores the packaged rule data with size and SHA-256 verification; differing existing data is not overwritten.

`validate_prototype.py` is the focused development gate. Its source/baseline paths refer to the shared workspace. It checks actual shaping, fili attachment, scoped controls and malformed marks, unchanged words, preserved tables and selected neighboring ink geometry. Read `validation.json` for the completed result and limits; a preview image alone is not validation.

Retain the licenses and notices from the complete v0.5 package. No external typeface or tutorial artwork is imported by this prototype.

## Specimens

These are existing project text or diagnostic clusters, not a new linguistic accuracy benchmark:

- `ދިވެހިރާއްޖެގެ އެންމެ` — photographed passage; inspect Raa–Alifu.
- `މިނިސްޓްރީ` — inspect Meemu–Noonu.
- `މައި` — inspect Meemu–Alifu.
- `އެންވަޔަރްމަންޓް` — inspect the other Meemu–Noonu context.

All font features affect drawing only. Stored Unicode remains unchanged. The separate optional editor continues to handle reviewed changes to stored spelling; this font is not a general spelling or grammar checker.

## Completed validation

The final TTF SHA256 is `e239306a8db5054df1d015720f96d3658ff47b293da0be8232dffa01953606c9`. Both current reports identify that hash.

- Focused shaping, boundaries, geometry and preservation: **38,645 passed, 0 failed**.
- Preserved smart-rule regression: **103,979 passed, 0 failed**.
- **15,588** cross-cluster comparisons found **zero new ink contacts** in the checked cases. The minimum changed base gap was **28.284 units**. Existing unqualified contacts remain; this is not a claim that every string is separate.
- **5,808** attachment checks, **3,000** unchanged-word comparisons, explicit internal-control tests and eight WOFF2 table-parity checks passed.

The all-fili matrix tests both the supported changes and unchanged unsupported contexts. It does not broaden the exact context list. The smart gate requires the complete preserved v0.5 source data in the shared project layout.
