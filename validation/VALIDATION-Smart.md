# Fili Manuscript 0.5 validation

Canonical TTF SHA256: `822231c0e70800c7b20ed38b7521cc15fe626d2d2d186d23ba78134acfc7ed8e`.

The five current font gates completed **593,974 checks with 0 failures**. These are compiler, preservation, positioning and bounded geometry checks. They are not a linguistic accuracy score or a certification that the optional bridges reproduce authentic pen movement.

| Current report | Passed | Failed | Main scope |
| --- | ---: | ---: | --- |
| release-validation.json | 103,979 | 0 | Smart rules, conflict guards, typed-word preservation, structural proofing |
| connections-shaping-validation.json | 19,934 | 0 | Component attachment, selected forms, carets, smart/proof interaction |
| connections-appearance-validation.json | 6,289 | 0 | Existing outlines/metrics, default shaping, ink continuity and WOFF2 parity |
| connection-boundary-validation.json | 34,226 | 0 | Explicit mapped blockers and separately identified unmapped controls |
| connection-outer-kerning-validation.json | 429,546 | 0 | Exact qualified outer adjustments, anchors, invalid-context abstention and clearance |

## Source and default preservation

All **785 v0.4 glyphs** retain their exact outlines and metrics. The character map is unchanged. **3,968 checked ordinary and smart shapes with ss04 off** match the preserved v0.4 baseline, whose TTF SHA256 is `a6533d1c15fa9208713f7735fc6adc7835f56c34e5e183fab50516100e938e04`.

There are still four experimental pairs and sixteen visual connected designs. Sixteen identical-outline eligibility copies support narrowly qualified outside spacing. Those extra glyph identities do not add sixteen new calligraphic designs. The existing added strokes and internal spacing are unchanged.

All 32 ligature glyphs carry the correct GDEF class, two-component mark records and exact internal caret positions. The tests check 192 component anchor transforms. The font provides caret metadata; actual caret navigation in individual applications has not been verified.

## Connections and marks

All 121 fili combinations are exercised on each selected pair with contextual variants. The shaping gate includes 968 kern-on component attachment checks and 1,936 outside-mark checks, plus 300 Careful and 300 Explore examples with connected forms. Repeated and orphan fili are also exercised with proofing enabled.

The appearance gate performs **64 raster continuity checks**, covering every visual form at 48, 96, 256 and 1000 px. It performs **616 added-stroke/fili bounding-box checks**, including the eligibility copies, with a minimum conservative gap of **8 font units**. Bounding-box separation is a sufficient condition for separation in those tested component contexts; it does not establish that every arbitrary line or repeated-mark sequence is collision-free.

## Bounded outer spacing

The helper compiles **632 ordinary-base→ligature** and **2,511 ligature→ordinary-base contexts**, a total of **3,143**. Eligibility requires exactly one recognized regular fili on each component and the ordinary neighbor. Logical component identities select the measured adjustment. Internal ligature spacing remains fixed, and ligature↔ligature edges receive no new spacing.

The focused gate checks **110,858 exact outer adjustments**, **110,858 ligature-mark positions** and **110,858 ordinary-neighbor mark positions**. All seven insertion positions around three-base contexts are covered with extra marks or controls, with proofing off and on. Ambiguous, missing, repeated and guarded contexts receive no new outer adjustment. Existing ordinary-prefix kerning can remain in a blocked sequence; the ss04-on/off comparison distinguishes that retained behavior from new outer spacing.

**69,440 conservative added-stroke/neighbor checks** cover normal and contextual variants. The minimum resulting gap is **25 font units**. Checked adjusted advances remain positive, with a minimum of **216 units**. The helper places new adjustments before mark positioning and remaps nested lookup references. It sorts ligature/caret coverage by glyph ID and explicitly refuses unsupported FeatureVariations rather than silently remapping only part of a variable font.

`outer-spacing-proof.png` is a same-font rendered comparison of the reference setting, optional connections with spacing off, and optional connections with spacing on. It was visually inspected for clipping, obvious mark displacement and unintended ink contact. Its adjacent JSON identifies the exact TTF and specimens. The examples illustrate shaping behavior; they are not a spelling exercise.

## Controls and boundaries

The explicit mapped control policy covers U+00AD SOFT HYPHEN, U+200B ZERO WIDTH SPACE, U+200C ZWNJ, U+200D ZWJ, U+200E LRM and U+200F RLM. The font additionally uses a bounded unsupported-glyph guard. No new control mapping was added.

The boundary report identifies **20 tested controls**, with five insertion positions around a pair and both contextual settings. It records **8,800 default-off comparisons** against v0.4, **8,800 policy checks**, **8,800 mark-coordinate checks**, and **7,040 blocked-shape preservation checks**. A blocker before a fresh pair does not suppress that pair; a blocker between the selected bases or immediately after the second base across marks suppresses joining. This is a font-specific design policy for the explicit test scope, not a rule about all invisible characters.

These results come from direct HarfBuzz shaping. They do not reproduce every application's bidi preprocessing, text-run segmentation or control filtering.

## Smart rules and editor

The final smart gate rechecks all **10,002 Careful** and **26,002 Explore** context rows, all **17,261 Careful** and **27,894 Explore** conflicting-neighbor guards, 3,000 representative rules per mode with contextual alternates both off and on, and 5,000 retained fully spelled words in each mode. Ambiguous examples, valid base/fili pairs, orphan fili and consecutive fili also pass.

The complete editor spelling engine and compressed language model are byte-identical to v0.4; their hashes are in `baseline-metadata.json`. The earlier editor engine run reported 100,524 passing checks, but it is historical evidence rather than a new v0.5 browser test.

`editor-build-verification.json` identifies the current HTML and verifies that its embedded TTF and WOFF2 match the canonical release. It also checks that the connected option starts off and that the Reference style example restores contextual handwriting with connections and font assistance off. The connected checkbox changes only the font setting; stored Unicode is unchanged.

## Limits and historical evidence

The original photo remains the visual authority. Reviewed source samples had separated base ink, so no extra physical pair was introduced. The four retained optional bridges remain experimental; the reviewed teaching ductus does not authenticate their upper-left Meemu attachment. Technical continuity is distinct from historically justified handwriting.

Current reports are the five reports in the table, the editor bundle report and the proof metadata. `HISTORY.md` and `baseline-metadata.json` distinguish earlier results, including the preserved **641,118-pass / 102-failure** pre-fix exhaustive run. That run is not presented as a successful current release gate. The later compiler boundary fix and focused reruns are described without claiming the entire expensive exhaustive suite was repeated.

Interactive browser, CoreText, DirectWrite and native application interoperability have not been verified in this environment. Some applications split shaping at spaces or do not expose stylistic sets. No held-out linguistic accuracy, universal joining standard, or native-reader quality certification is claimed.
