# Akuru Luma: handwritten joining research and design brief

Reviewed: 29 December 2026. Scope: the user's original handwriting reference, the archived 0.5/0.6 research, the current four experimental pairs, and primary accounts of Thaana type design. This is a research and design recommendation; it does not assert that a new font build has passed validation.

## Decision

**Make joining a visible design priority by refining the four existing pair ligatures into more fluid, individually fitted forms.** Keep their status as original experimental designs. The research supports making a deliberately connected Thaana style; it does not establish a universal list of traditionally required joins.

The most useful immediate change is to replace the shared, almost horizontal bridge recipe with pair-specific curved and tapered transitions, preserving recognizable heads and separately placed fili. First improve the existing four pairs, show them at reading size in whole words, and then expand the inventory when a new pair has either a confirmed handwriting example or a clearly documented original design rationale. More substitutions alone would not improve the handwriting.

For the user's Pages workflow, an explicitly named connected font profile can activate those selected ligatures by default. That would remove dependence on locating a stylistic-set menu. It is a packaging decision for a designed handwriting style, not a newly discovered script rule. The normal profile can retain the established separated appearance.

## 1. What the sources establish

### Observed: ordinary Thaana and individual handwritten contacts

Unicode describes ordinary Thaana as right-to-left and not cursive. This classification does not prohibit a writer's occasional touching strokes or a designer's optional connected style. It gives no basis for importing Arabic's mandatory initial, medial and final joining behavior. [1]

Microsoft's Thaana implementation guidance explicitly accommodates designer-chosen ligatures and mark-to-ligature attachment. Those are mechanisms for implementing a design; the specification supplies no traditional letter-pair inventory. [2]

The original user photograph remains the visual authority for Akuru Luma's slant, compact bodies, stroke character and rhythm. The archived contact audit identifies eight within-word pairs in the securely mapped passage `ދިވެހިރާއްޖެގެ އެންމެ`: **`ދވ`, `ވހ`, `ހރ`, `ރއ`, `އޖ`, `ޖގ`, `އނ`, `ނމ`**. Their base ink remains separated at all four audited grayscale thresholds. Four additional Meemu-neighbor candidates are also separated, but their neighboring letter identities were not confirmed. This is evidence about that small mapped sample, not every pair on the page. [A1–A2]

Hassan Hameed's school-handwriting specimen contains a stronger static contact candidate: a descending-left tail meets the lower bowl of its left neighbor, with separate heads and upper marks. The prior independent review compared an isolated occurrence of the left-hand body on the same line and checked the contact at several raster thresholds. In this review, the enlarged archived crop again visibly shows a lower curved contact, rather than the short upper shoulder link used by the present Meemu ligatures. The right base remains tentatively Noonu; the left base and complete word are unconfirmed. **It cannot yet be assigned a Unicode pair.** A static contact also cannot prove uninterrupted pen movement. [3, A3]

Hameed's account of MV Funa links its source hand to the 19 September 1968 anniversary issue of *Viyafaari Miadhu*, and shows another sample by the same writer. That reference is useful for compact handwriting rhythm. The displayed sheet itself is not securely dated and does not authenticate the four current Meemu pairs. No external font outlines are needed or imported. [4, A4]

### Designed: a direct precedent for a connected Thaana typeface

Hussain Waheed's first-person account of **Roanu** is particularly relevant. He describes drawing from handwriting and magazine references, experimenting on paper, using pressure-based strokes, and creating individual ligatures to coordinate letters and fili. He deliberately bounded the set to preserve legibility. Figure 1 presents old magazine lettering; Figure 2 shows physical experiments beside digital forms. The figures demonstrate a design process for a connected style, not a transcribed joining grammar. In Figure 1, elaborate headings also coexist with more separated paragraph writing. [5]

The practical lesson for Akuru Luma is to design each small connected group as a coherent shape, including its fili space, instead of connecting every glyph using a common connector. This recommendation follows the methodology; it does not copy Roanu's outlines or assert that its pair choices are traditional.

The author of *Amateur Calligraphy and a Bad Camera* likewise distinguishes their own classic-style examples from work influenced by Arabic, Latin or Kannada. Their connected Arabic-style example supports deliberate experimentation, while its own caption prevents treating it as evidence of an ordinary Thaana joining rule. [6]

### Unknown

No reviewed source establishes that the four existing Meemu pairs must traditionally join, or that every eligible occurrence should join. The exact Hameed contact pair, its word, its stroke order and its prevalence remain unresolved. The original user's photograph has no established writer, manuscript date or reproduction method. These limits do not prevent original ligature design; they limit historical and linguistic claims.

## 2. Audit of the four existing joins

The machine-readable inventory already labels every pair `experimental_design` and `specific_pair_rule_attested: false`. That remains the correct status. [A5]

| Pair in logical order | Existing specimen | What is defensible now | Priority for the next drawing pass |
| --- | --- | --- | --- |
| Meemu–Noonu, `މނ` | `މިނި` | An original selective ligature. Two of its four component variants already overlap before an extra bridge; this is font geometry, not evidence of a traditional join. | Keep the two heads readable and avoid a dark lump at the pre-existing contact. Inspect normal and hand variants separately. |
| Meemu–Alifu, `މއ` | `މައި` | An original selective ligature. Compact source geometry makes it a reasonable short-link design candidate. Two raw component combinations also overlap. | Fit the transition to Alifu's actual contour and preserve its identifying shape. Avoid a horizontal bar between unrelated terminals. |
| Meemu–Gaafu, `މގ` | `މަގު` | An original selective ligature, without a verified manuscript pair. | The longer gap makes a common bridge especially visible. Redraw curvature and width for the receiving Gaafu rather than stretching the Alifu solution. |
| Meemu–Haa, `މހ` | `މަހަ` | An original selective ligature, without a verified manuscript pair. | Preserve Haa's angled body and clear fili space. Prevent the connector from turning it into an indistinct extension of Meemu. |

There are **16 visual component combinations** across these pairs and 16 matching eligibility copies. Fourteen combinations add a connector; two Meemu–Noonu combinations preserve an existing contact. The old recipe uses 42-unit ends, a 36-unit neck and a 6-unit bend. Nine of the fourteen added bridges have chord slopes below 15 degrees. These are recorded design choices, not measurements from a writer. The archived large comparison visibly confirms the flat linking effect, particularly in Meemu–Alifu and Meemu–Gaafu. [A5–A7]

All fourteen added connectors leave Meemu's short upper-left shoulder. In the ULapps teaching implementation, that shoulder is an entry and the long lower-left tail is an exit. The tutorial does not show contextual pair connections and represents one teaching model. It therefore challenges the claim that the current shoulder is an authenticated pen exit, without ruling out a deliberately redesigned contextual form. [7, A8]

**Moving every bridge endpoint to the lower tail is not a sufficient fix.** The previous geometric audit found that this would produce steep routes toward the current receiving anchors, including three rightward reversals. A plausible tail-led ligature needs both components and the transition designed together. [A6]

## 3. Concrete improvements to implement now

### A. Redraw the existing pair transitions

Use the original component contours and individually adjust the connector's curvature, tangent direction and thickness. Blend into both bodies, avoid visible caps and sudden kinks, and retain head distinctions. The bridge may be lighter than the body, but its narrowest part must survive normal reading sizes. A shared mathematical stroke can be a starting construction, not the final appearance of all four pairs.

For the two already-touching Noonu variants, inspect and refine the junction only if needed; adding a second connector would make a blot. A good result can include brief contacts and partially overlapping tails as well as clearly drawn links. Continuous ink is not the sole aesthetic target.

Describe this work as **refined experimental handwritten ligatures**. Reserve “verified handwritten pair” for a source record with a confirmed transcription. This is a practical design path supported by the first-person type-design evidence. [5]

### B. Fit the whole marked cluster and its neighbors

Retain a separate mark attachment for each logical component. Changes to advance or internal component position must move that component's anchors coherently. Keep the existing two-component carets so text selection and editing remain intelligible. Inspect the left and right neighbor, upper fili and lower fili together; a pleasing isolated bridge can still make a poor word.

Preserve the existing control guards and eligibility limits. The current spacing strategy deliberately excludes missing or ambiguous fili, extra marks, guarded controls and ligature-to-ligature edges. The 0.6 research tried a broader all-fili rule set and rejected it after finding internal-control failures and new neighboring ink contacts. Reintroducing generic matching would discard useful evidence. [A5–A6, A9]

### C. Make joining easy to see and test

Provide a clearly named connected profile plus the optional `ss04` behavior in the general profile. The connected profile should call the existing guarded substitution logic, not implement a looser duplicate. It must produce the same selected pairs when the user simply chooses the font in a supporting app.

Show three synchronized rows in the specimen: regular, previous connected forms, refined connected forms. Use the four labeled words above, then short natural sentences and a paragraph. Mark the changed junctions in enlarged details and show the same words without annotations at ordinary size. This lets the user judge actual improvement rather than infer it from a feature name.

HarfBuzz and native Core Text checks are valuable. A Core Text result is not a test of the Pages application itself; claim Pages compatibility only after an actual Pages run and export.

## 4. Acceptance checks for this joining work

| Check | Required result |
| --- | --- |
| Pair inventory | Only the four documented pairs activate unless a new pair receives its own record and review. All sixteen component variants are covered. |
| Geometry | The intended junction is continuous, with no detached cap, new counter filling or unintended neighboring contact. Inspect enlarged outlines and small rendered words. |
| Fili ownership | Each original mark attaches to the same logical component. Unchanged component positions give unchanged anchors; deliberate fit changes have corresponding anchor updates. |
| Boundaries | Spaces, punctuation, unsupported glyphs and the existing guarded controls prevent the relevant cross-boundary substitutions. No accidental joining into the next word. |
| Difficult contexts | Missing fili, duplicate/extra fili, lower-fili combinations, adjacent eligible pairs and mixed Latin/numeric content retain the established fallback behavior. |
| Existing appearance | The normal profile with joining off preserves its established outlines and the bounded 0.6 spacing corrections. |
| App activation | Explicit `ss04` in the general font and default activation in the connected profile shape the intended glyphs using the actual selected font, without fallback. |
| Reading-size review | Compare 12, 16, 24 and 48 pt, including a paragraph. Reject a technically connected form if a head becomes ambiguous or the junction disappears into a dark blob. |
| Text integrity | Underlying Unicode stays unchanged; copying, searching and cursor movement are checked separately from the appearance. |

These checks establish mechanical and visual behavior. They do not establish historical authenticity. A new pair can be admitted as **observed** after its source image, complete word, exact letter/fili sequence, neighboring context and confirming transcription are recorded. A further occurrence or a short writing demonstration would strengthen that record. An openly **designed** pair can also be added following the same visual and engineering checks, without waiting for a historical claim.

## Primary sources

1. Unicode Consortium, [Unicode 17.0, section 13.1: Thaana](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-13/). Script classification and encoding behavior; not a handwriting manual.
2. Microsoft, [Developing OpenType Fonts for Thaana Script](https://learn.microsoft.com/en-us/typography/script-development/thaana). Designer ligatures and mark attachment mechanisms.
3. Hassan Hameed, [school handwriting image](https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg). Attribution and provenance are recorded in the archived study from the author's [Thaana fonts page](https://hassanhameed.com/thaana-fonts/). Image coordinates in A3 refer to the 1304 × 1600 original. The upload year is not the manuscript date.
4. Hassan Hameed, [MV Funa — a much-demanded font in four weights](https://hassanhameed.com/thaana-fonts/mv-funa-a-much-demanded-font-in-four-weights/). Author's account of the source handwriting and 1968 issue.
5. Hussain Waheed, [Crafting Roanu: A Maldivian Script Typeface](https://kreatifbeats.com/2024/01/18/crafting-roanu-a-maldivian-script-typeface/), 18 January 2024, updated 23 August 2024. First-person design methodology. [Figure 1](https://kreatifbeats.com/wp-content/uploads/2024/01/roanu-hussain-type-1-1024x656.png) and [Figure 2](https://kreatifbeats.com/wp-content/uploads/2024/01/roanu-hussain-type-2-1024x456.png) were visually inspected during this review. The author's broader priority claims were not independently verified and are not adopted here.
6. thatmaldivesblog, [Amateur Calligraphy and a Bad Camera](https://thatmaldivesblog.wordpress.com/2016/07/30/amateur-calligraphy-and-a-bad-camera/), 30 July 2016. Primary account of the author's own experimental lettering; useful precisely because the influences are labeled.
7. ULapps, [Thaana Letters Writing](https://www.ulapps.com/thaana-letters-writing/). One teaching implementation of stroke order; the page acknowledges differences between sources.

## Audited project evidence

- **A1:** [Original reference mapping](../reference-source-mapping.json). Source SHA-256: `5035a6e30637c9d78625052d3ae2d265f1bb5a725ba4df90fc4a9f063372effc`.
- **A2:** [Original reference contact observations](../reference-contact-observations.json). Eight mapped within-word pairs plus a word boundary; no detected base contact in those samples.
- **A3:** [Independent school-hand contact review](../0.6/work/research_v06/ductus/ductus-independent-contact-review.md) and [enlarged contact crop](../0.6/work/research_v06/report/figures/hameed-contact-candidate.png). The crop was visually inspected again for this review.
- **A4:** [Historical specimen findings](../0.6/work/research_v06/history/history-findings.md). Earlier screening also includes Raadhavalhi C, the 1841 printed letter plate and Hameed's conference paper; none supplies an accepted new pair rule.
- **A5:** [0.5 connected-pair inventory and constraints](../0.6/handwriting_v05/source/data/connected-pairs.json).
- **A6:** [0.6 engineering geometry audit](../0.6/work/research_v06/engineering/engineering-audit.md).
- **A7:** [Existing optional-join specimen](../0.6/output/akuru-luma-v06/Akuru-Luma-06-Optional-Joins.png). Visually inspected again for this review.
- **A8:** [ULapps stroke metadata and interpretation](../ulapps-ductus-metadata.json).
- **A9:** [0.6 handwriting study and bounded corrections](../0.6/work/research_v06/report/Akuru-Luma-06-Handwriting-Study.md).

No font outlines or feature code were changed by this research pass.
