# Akuru Luma 0.700 build

This experiment starts from the exact published `FiliManuscriptResearch06-Regular.ttf`
whose SHA-256 is pinned in `build.py`. The earlier research font is retained
unchanged. The post-processing recipe preserves its outlines, Unicode mapping,
existing advances and existing substitution lookups.

From the repository root:

```sh
python -m venv .venv
.venv/bin/python -m pip install -r source/smart_v07/requirements.txt
.venv/bin/python source/smart_v07/build.py
.venv/bin/python source/smart_v07/validate.py
```

Outputs go to `fonts/0.7/`. The build writes TTF, WOFF2 and a metadata manifest.
The validation command writes `fonts/0.7/validation.json` and exits unsuccessfully
if a check fails. The validation counts represent implementation checks, not
Dhivehi language accuracy or certification in a desktop application.

## Profiles

| Font family | Default behavior |
| --- | --- |
| Akuru Luma 07 | Existing contextual handwriting and positioning; optional completion off |
| Akuru Luma 07 Careful | Existing contextual handwriting plus the existing Careful visual-fili rules, both through `calt` |

The Careful family is an explicitly named experiment for applications that make
stylistic sets difficult to select. It uses an ordinary optional OpenType
feature; it does not force vowel inference through `rlig`. If an application
disables `calt`, the Careful behavior is also disabled. Actual Pages activation
and persistence still require a native application test.

Use the regular family when testing Explore mode. Completion modes should not
be combined. The `ss01`/`ss02` completion rules and their coverage have not been
expanded in this build. Unsupported or ambiguous bare words can remain unchanged.

## New optional features

`ss05` (**Fili focus**) colors every supported fili, including both typed and
inferred signs. It does not identify which signs were inferred. The 22 mark
aliases use the exact source outlines and advances, and duplicate their GDEF
classification, attachment records and contextual GPOS classes/coverage. COLR
version 0 supplies blue or gold palette layers. Each alias also has a real
monochrome outline, so lack of color rendering does not hide a sign.

`tnum` (**Tabular figures**) substitutes 20 separate digit glyphs, covering
European and Arabic-Indic numerals. Their original drawings are centered in a
shared 560-unit cell. The baseline European digits already have equal 419-unit
advances; Arabic-Indic digits have varying advances. The new set makes both
scripts share one width. Default metrics remain unchanged when `tnum` is off.
The font does not reverse numeric strings; bidirectional order remains the
application's responsibility.

`ss01` through `ss05` have actual stylistic-set UI labels in the `name` table.
The earlier compiler is also corrected to compile `name` along with GSUB, so a
future source rebuild does not discard its existing `featureNames` blocks.

## Retained scope

`ss03` remains structural fili proofing, and `ss04` remains four experimental
pair joins. Neither is a general spellchecker or a universal Thaana joining
system. All features affect the glyph display only: copying, search and saved
Unicode still use the original characters. Existing notices and attribution
requirements continue to apply; see the repository's `NOTICE.md` and research
notices.
