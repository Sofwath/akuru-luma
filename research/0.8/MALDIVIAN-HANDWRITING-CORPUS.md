# Maldivian author and collection strand: handwriting and contact evidence

Research date: 29 December 2026. This is one strand of the broader Akuru Luma historical study. Official archival documents and the independent evidence audit are recorded separately.

## Findings

The inspected material supports a handwriting direction with compact, sloping bodies, distinct fili, variable tails, and selective physical contacts. It does **not** establish a universal historical table saying which Thaana letters must join. No additional Unicode pair is authenticated for the font's default joining list by this strand.

The strongest contact candidate here occurs low in the bodies in Hassan Hameed's school handwriting. Original-raster inspection and the engineering agent's pixel analysis support image-level contact between two annotated bodies, subject to scan and segmentation uncertainty. The complete word and left-hand letter remain unconfirmed. This is a **contact-shape observation**, not a named pair rule. The previously mapped project reading of the user's original reference, not independently transcribed in this pass, supplies complementary evidence: its eight mapped within-word adjacencies are detached. Both observations can coexist in a handwriting tradition.

The study identified substantial false-positive risks: connected Arabic words inside Thaana documents; display lettering mixed with body text; modern script reform that relocates fili; repeated artwork counted as independent evidence; and confusion between writing, publication, reproduction, and upload dates.

## Exact inspection scope

This strand covers **seven source units**: two creator-hosted handwriting pages; a 2000 conference paper; a letter facsimile in an 1841 publication; a modern designer account with two figures; a historical letter-reform chart; and a modern script-reform account with two handwritten examples.

Actual visual inspection included seven standalone image assets, eight enlarged Hameed PDF pages (3, 8, 11, 25, 26, 27, 28, 29), and one enlarged 1841 letter plate (PDF page 2). All 35 Hameed PDF pages were screened as thumbnails to identify figures. The existing user-reference passage and contact records were also inspected. Rendered but unviewed pages are not counted as analysed.

The downloaded 1841 file has 34 PDF pages, but begins at printed page 44: printed pages 42–43 of the bibliographic article are absent. Its plate is one facsimile specimen, not 34 handwritten documents. The Hameed paper is likewise not 35 independent manuscript pages. Distinct hands cannot reliably be counted from this material, so no hand count is claimed.

This is a bounded corpus, not an exhaustive survey. Source inclusion does not imply that writing date, writer, full transcription, reproduction method, and rights are all resolved.

## Source register

Detailed URLs, hashes, image sizes, inspection scope and regions are in `maldivian-author-source-register.json`. Originals and working renders are under `work/`, which is research cache material and must not be published automatically.

| ID | Source | Supported dating | Uncertainty and role |
|---|---|---|---|
| MA01 | [Hameed creator account](https://hassanhameed.com/thaana-fonts/) and [school handwriting](https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg) | Creator identifies school-time handwriting; URL upload directory is 2024. | Exact writing year unknown. Actual pen handwriting; primary contact specimen. |
| MA02 | [Funa creator account](https://hassanhameed.com/thaana-fonts/mv-funa-a-much-demanded-font-in-four-weights/) and [stencil sample](https://hassanhameed.com/wp-content/uploads/2026/01/Sample-funa-text-from-Viyafaari-Miadhu.jpg) | Font source issue identified as *Viyafaari Miadhu*, 19 September 1968. | Displayed image is another writing by the same hand, not securely dated to that issue. Writer attribution is tentative. |
| MA03 | Hameed, *Gabulhi Thaana: A challenge for information technology*, linked from the [creator page](https://hassanhameed.com/thaana-fonts/) | Conference 19–20 July 2000; PDF metadata records a 2015 scan. | Individual snippets lack verified dates/identities here. Primary typographic discussion, not an autograph corpus. |
| MA04 | [Christopher/Wilson article](https://doi.org/10.1017/S0035869X00142613) and [scan](https://www.hassanhameed.com/wp-content/uploads/2025/11/Wilson-VocabularyMaldivianLanguage-1841.pdf) | Publication 1841. | Original letter's writer/date and facsimile fidelity unresolved. Older Thaana comparison. |
| MA05 | Hussain Waheed, [Crafting Roanu](https://kreatifbeats.com/2024/01/18/crafting-roanu-a-maldivian-script-typeface/), Figures 1–2 | Article 18 January 2024. | Dates/writers of magazine fragments unresolved. Contemporary first-person process and visual leads. |
| MA06 | [MV Thuththu account](https://hassanhameed.com/thaana-fonts/mv-thuththu/) and [Athireege/Vadifathi chart](https://hassanhameed.com/wp-content/uploads/2017/12/vadaankashi_thaana_high_resoln.jpg) | Account places design in 1960s and reports a sheet given to Abdurraheem Abdulmajeed in March 1970. | Exact production date unresolved. Deliberate letter reform, not ordinary running handwriting. |
| MA07 | [Fixing Thaana Part 2](https://thatmaldivesblog.wordpress.com/2021/03/17/fixing-thaana-part-2-solutions/), detached/cursive examples | Published 17 March 2021. | Writing day unknown. Modern one-line reform; excluded from historical conventional pair rules. |

### De-duplication and exclusions

Roanu Figure 1's upper-left five-stage lettering chart is the **same artwork** as the right half of Hameed 2000, Figure 7, PDF page 11 / printed page 66. This was visually checked and independently confirmed by the validation agent. It is not another hand or independent corroboration. The Athireege chart also appears in the Hameed paper's thumbnail sequence; a reform alphabet and seal do not establish ordinary pair rules.

The Ministry of Education 1968 PDF lead could not be opened: direct download returned HTTP 403 and no usable web PDF view was obtained. No page was inspected; it is excluded from counts. Official Majlis alternatives are covered elsewhere.

MAHS manuscript-viewer images were not acquired or analysed, following the restriction recorded in the prior evidence review. Dhives Akuru/Lomafanu material must remain separate from Thaana regardless of its historical value.

## Observation records

### O01: the user's target includes detached within-word letters

`research/reference-contact-observations.json` contains the previously mapped project reading `ދިވެހިރާއްޖެގެ އެންމެ`, not independently transcribed in this pass. Its eight mapped internal pairs are `ދވ`, `ވހ`, `ހރ`, `ރއ`, `އޖ`, `ޖގ`, `އނ`, and `ނމ`. Their base ink remains detached at thresholds 90, 110, 132 and 150. Approximate internal pixel-centre gaps are 2.8–6.7 px, versus 16.8–18.2 px at the selected word boundary.

This narrow passage shows that the desired handwritten impression does not require every body to touch. It does not prove that other words or other hands are detached. Static images cannot establish pen order or lifts. Improving shapes and word rhythm alongside selective connections is therefore a defensible design direction; universal bridges are not supported by this target passage.

### O02: Hameed school handwriting — low-body contact

Original image: 1304 × 1600 px. Previously annotated contact region `[742, 635, 806, 657]`; context region `[600, 600, 930, 675]`, in unscaled original coordinates. The new engineering analysis uses the slightly larger ROI `[740, 633, 810, 660]`. The full page must accompany any cropped reading because neighbours and fili matter.

A curved lower tail appears to meet a neighbouring bowl while upper identifying portions and fili remain distinct. Engineering's native-pixel analysis reports eight-connected contact beginning at threshold 104, four-connected at 117, and both at 120/130/150. The JSON was checked: at all three of those thresholds the relevant component does not reach the engineering ROI border, for both connectivity definitions. The bottleneck lies around y=652–654, low in the annotated body band. At the sampled thresholds 170, 190 and 210 it reaches a region border, weakening isolated-contact interpretation.

This supports a static image contact beyond a corner-only diagonal pixel, but not intentional pen movement or an obligatory ligature. JPEG artefacts, scanning, ruled paper, segmentation and touching strokes remain potential confounders; a threshold is not a truth score. The right letter was tentatively called Noonu in prior work; the left letter and full word remain unconfirmed. Do not promote that tentative reading into an encoded pair. Engineering findings: `source/flow_v08/HAMEED-NATIVE-PIXEL-FINDINGS.md`; numerical results: `research/0.8/engineering/hameed-contact-native-analysis.json`.

The useful design hypothesis is **low-tail exit plus receiving-body adaptation**, preserving separate heads and marks. A uniform shoulder-height connector is not justified by this specimen.

### O03: Funa — script mixing and production method

The 1200 × 742 px sample has thin, sloping Thaana runs interspersed with Arabic words/names. Ordinary Thaana bodies remain compact with separate fili. Many conspicuous long horizontal strokes belong to the Arabic runs. The creator describes stencil/stylus production; it should be distinguished from direct pen-on-paper material. The displayed image remains undated despite the associated account naming a 1968 source issue.

Classify script before measuring contact. Learn density and stroke texture from comparable body writing; do not transfer an Arabic baseline join into a Thaana rule. No exact new pair was securely read and authenticated here.

### O04: the 1841 facsimile needs its own reading

The plate, titled *Maldivian Letter*, differs visibly from the user's target: generally more upright bodies, different bowls/hooks, and long descenders. Arabic `سلام` occurs among Thaana lines and is excluded from joining evidence. Close or apparently continuous contours are candidates, but exact letters, complete words, fili and reproduction effects remain unresolved.

A modern glyph atlas alone cannot safely identify every older allograph. The plate should be read with its contemporary alphabet table and an independent specialist. Do not silently map an unfamiliar historical contour to the nearest modern glyph.

### O05: Hameed's figures are not automatically a historical rule table

PDF page 8 / printed 63, Figure 4, juxtaposes three text appearances; the middle has particularly thin, long, sloping strokes. PDF page 3 / printed 58 includes a mixed-script fragment and numeral chart. Pages 25–29 / printed 80–84 contain boxed alternatives involving letters, marks and text. These were visually inspected, but the native-language prose was not fully independently translated in this strand.

Illustrated alternatives alone do not authenticate historical base-to-base rules. A claim about the author's intended recommendation requires a verified reading of its accompanying prose. No such rule is inferred here from a diagram alone.

### O06: modern display and script-reform controls

Roanu's figures distinguish physical experiments, digital outline development and magazine references. The collage mixes decorative large lettering and small running text. Successful display forms are not automatically legible body forms. The first-person process supports contemporary design observations, not dated traditional pair rules.

The 2021 examples explicitly redesign fili onto the body line, then compare detached and more cursive handwriting. Those connecting points do not transfer directly to conventional upper/lower-fili Thaana. They are a useful warning against counting all visually impressive cursive samples as historical evidence for the current project.

## Proposed design work, clearly distinguished from historical findings

| Treatment | Reason to investigate | Limit |
|---|---|---|
| Pair-specific spacing | The target has tighter internal rhythm than word gaps. | One negative tracking value cannot fit every pair. |
| Low-tail exit alternatives | The robust Hameed contact lies low. | An unnamed pair cannot authorize an entire joining class. |
| Receiving-body alternatives | Contact must preserve letter identity and counters. | Pasted bridges can create accidental blobs. |
| Context-sensitive fili positioning | Marks remain a distinct reading layer. | A connection must not make a fili appear attached to the wrong base. |
| Finite contextual variation | Can make ordinary paragraphs visibly handwritten. | Random wobble is not historical evidence. |
| Separate body/display evaluation | Source material mixes these uses. | Headline success does not establish body-size legibility. |
| Retained detached combinations | The target's mapped pairs are detached. | Continuous texture is not an end in itself. |

These are original design proposals. No speculative new pair should enter the default font merely because it fits a geometric class.

The old four Meemu-led pairs account for 15 of 291 within-word base adjacencies in the project's 89-word news-summary specimen, before feature eligibility. That helps explain their small paragraph-level impact. This is the project's original summary, **not the full Mihaaru article and not representative language statistics**. Frequency prioritizes future validation; it cannot establish a legitimate join.

## What a future pair record must contain

1. Source identity, original dimensions, page and region coordinates.
2. Separate writing, publication, reproduction and upload dates.
3. Complete word, exact fili, neighbouring context, and confidence-labelled transcription.
4. Script classification and exclusion of Arabic, ornaments, underlines, mark contacts and scan defects.
5. Threshold-robust contact with no artificial component truncation at a crop border.
6. Repeated examples and counterexamples in the same hand, then an independent hand where available.
7. A proposed font rule no broader than the evidence supports.

Retain detached and failed examples. Selecting only attractive contacts would manufacture a false impression of universal cursivity.

## Proof criteria and remaining gaps

The next proof should compare unchanged Unicode text at identical size, width, line breaks and scale. Include ordinary paragraphs, enlarged words, upper/lower fili, repeated letters, boundaries, numbers and punctuation. Mark actual contacts, then inspect the unannotated page at normal reading size. Success needs both a visible difference and preserved reading: identifiable bases, clear mark ownership, open counters and surviving word gaps.

Research does not demonstrate application compatibility. Contextual substitutions and positioning can live in a standalone TTF, but default activation and mark handling need real rendering tests. A HarfBuzz rendering is not a Pages test. This document claims neither a new font build nor new Pages verification.

The chief gap is secure transcription. A specialist reading of the complete Hameed contact word and independently dated archival words would move the project from contour observations to pair rules. The same pair occurring joined and detached is particularly useful for learning context. The archival strand should supply those dated sequences, without merging copies, scripts or production methods.
