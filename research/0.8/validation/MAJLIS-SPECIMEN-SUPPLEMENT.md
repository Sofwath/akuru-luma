# Majlis manuscript-image supplement

Independent visual review, 29 December 2026. This supplement adds two catalogued Majlis documents to the [historical evidence audit](HISTORICAL-EVIDENCE-AUDIT.md). It covers seven supplied page-image rasters, not the complete documents or every word on those pages. It does not establish a new named Thaana joining pair.

## What the additional material establishes

The selected 1932 pages show a compact, strongly slanted Thaana hand with repeated long horizontal body strokes, variable spacing and detached upper marks. The paper's blue horizontal rules pass through the writing and can resemble connecting ink when the image is reduced or converted to grayscale. The selected 1942 pages show a more open presentation with relatively substantial body strokes, conspicuous horizontal tails and many visible gaps between adjacent Thaana bodies. Differences in reproduction, scale and ink also affect this comparison; it is not a measurement of two writers' stroke weights.

Both documents mix Thaana and Arabic. Several of their most conspicuously connected stretches are Arabic words or titles. Those stretches are useful exclusion controls, not evidence that neighboring Thaana letters should receive the same joining treatment. In the retained Thaana detail crops, a long horizontal stroke does not automatically connect two identified letters.

The two objects are additional historical source groups. Seven reviewed pages are **not seven independent hands**. No scribe attribution, count of distinct writers, exact Thaana word transcription or pair permission is newly authenticated here.

## Catalogue and dating controls

| Object | Primary catalogue evidence | Limits retained in this review |
|---|---|---|
| 1932 throne speech, item 504 | The Majlis catalogue gives **22 December 1932** and names Sultan Muhammad Shamsudheen III as submitting party. Its linked filename contains **27-12-1932**. [1] | The day conflict remains unresolved. A submitting party is not necessarily the person who wrote the surviving sheet. Page 6 has an Arabic-script closing/date area, but this review does not force a calendar reading or use it to silently resolve the catalogue conflict. |
| 1942 constitution, item 742 | The catalogue gives **23 April 1942**, matching the year/date represented by the linked filename. [2] | This dates the catalogued constitutional document; it does not independently establish when this particular physical copy or reproduction was made. Page 13 includes an Arabic-script date line containing 1942, but no new diplomatic transcription of that line is supplied here. |

The current inputs are page screenshots/raster exports supplied by the main study. Their hashes and dimensions are in [majlis-observations.json](majlis-observations.json). Coordinates below refer to those exact rasters. They are not coordinates in an original manuscript photograph or a scale-independent PDF coordinate system.

## Exact inspection locations

Coordinates use `[left, top, right, bottom]`, with the right and bottom edges excluded. `pN` is the supplied PDF-page image identifier. The 1942 page images visibly bear printed page numbers 3, 5, 8 and 12 on PDF pages 4, 6, 9 and 13 respectively. The complete page was viewed for context before examining each crop. Enlargements use nearest-neighbor pixel repetition; no sharpening, cleanup, interpolation or generated reconstruction has been applied.

| Observation | Page image and crop box | Bounded finding | Evidence status |
|---|---|---|---|
| M32-01 | `majlis-1932-p1.jpg`, `[235,268,1018,410]` | Mixed-script opening. The larger connected Arabic spans coexist with smaller Thaana runs. The lower Thaana row crosses a blue paper rule. Script must be classified before counting contact. | Mixed-script/ruling exclusion control. No named pair. |
| M32-02 | `majlis-1932-p3.jpg`, `[140,398,640,448]` | Two small writing lines with a horizontal rule at each body level. Many bodies and upper marks remain visibly distinct. The native image is only 791×1024; tiny ambiguous contact pixels cannot support a letter-pair claim. | Spacing observation; small-scale contact unresolved. |
| M32-03 | `majlis-1932-p6.jpg`, `[800,280,990,325]` | A long horizontal Thaana body stroke near the right of this detail remains visibly separate from the curved neighboring body. The rule continues through and beyond both. Detachedness is clearest at the actual dark stroke endpoints, not in a grayscale impression of the ruled line. | Detached-tail observation, not a two-letter bridge. |
| M32-04 | `majlis-1932-p6.jpg`, `[210,580,565,636]` | Another long tail appears around the middle of the crop with distinct neighbors and separate upper marks. The dense small cluster at `[247,598,274,623]` is retained as an **unresolved near-touch**, because the rule and blurred few-pixel strokes obstruct a reliable component boundary. | Tail/spacing observation plus an unaccepted near-touch candidate. Neither base sequence nor contact intention is established. |
| M42-01 | `majlis-1942-p4.jpg`, `[290,1080,1000,1165]` | Thaana row with a conspicuous horizontal tail near the middle, varied loop/head shapes and visible surrounding gaps. The long stroke belongs to an untranscribed body form; it must not be counted as a join just because it is wide. | Detached-tail and form-variation observation. |
| M42-02 | `majlis-1942-p6.jpg`, `[180,580,890,655]` | Thaana detail with repeated separate bodies, sloping descending strokes, distinct fili and an extended horizontal form. Both proximity and tail length vary within one row. | Within-page shape/spacing observation. No prescribed pair rule. |
| M42-03 | `majlis-1942-p9.jpg`, `[55,260,820,353]` | Strong side-by-side control: a connected Arabic title occupies the right portion; adjacent Thaana bodies at the left remain separated, including a long horizontal body stroke. | Arabic connections excluded; Thaana gaps retained. |
| M42-04 | `majlis-1942-p13.jpg`, `[95,620,720,720]` | A short Thaana run at the left sits beside a connected Arabic title at the right. Most writing elsewhere on this page is Arabic script, including the conspicuous long curves and the closing/date material. | Script-boundary control. The Arabic curves are not Thaana connection samples. |

### Representative retained details

**1932, page 6: long stroke, visible neighboring gap, blue rule.** The enlargement makes the original pixels visible; it adds no new pen information.

![1932 page 6 tail and ruling detail](majlis-crops/1932-p6-tail-endpoints.png)

**1942, page 4: long horizontal form within a detached Thaana row.** The tall and low shapes around it do not justify treating every nearby stroke as a component of a ligature.

![1942 page 4 detached Thaana row](majlis-crops/1942-p4-thaana-tail.png)

**1942, page 9: mixed scripts.** Connected Arabic on the right and separated Thaana on the left are part of the same line. They require different evidence labels.

![1942 page 9 Arabic and Thaana contrast](majlis-crops/1942-p9-mixed-script.png)

## Contact candidates and exclusions

The near-touch region in M32-04 is a question to investigate, not a positive instance. A better-resolution source and a dependable reading of its complete word are needed before separating letter components. This review did not perform threshold connectivity tests on that blurred/rule-crossed cluster: a threshold result alone would not identify the letters or distinguish ink from the colored paper line. No exact Unicode pair is recorded for it.

M32-03 and M42-01–03 provide useful detached controls. They show why **tail reach**, **body overlap**, **pixel contact** and **a deliberately joined two-letter form** should be different fields in the register. This does not demonstrate that the writers never joined elsewhere. It limits only the conclusion that can be drawn from the particular reviewed locations.

The 1932 blue rules, the 1942 vertical page borders, Arabic names/titles, punctuation, and the Arabic closing text are excluded from Thaana body-contact counts. Long strokes in Arabic do not become evidence for Thaana joins because both scripts share a line. A continuous dark patch in any scan still cannot reveal whether the pen was lifted.

## Consequences for Akuru Luma

The following are **design interpretations**, not recovered historical laws:

1. Preserve expressive isolated tails as well as designed joins. Long strokes and variable reach are visible characteristics of these sources even where the bodies remain separated.
2. Work on word fitting, slant, head/body alternatives and fili placement together. A dense handwritten texture can arise from coordinated placement without joining every adjacent pair.
3. Do not copy Arabic baseline connections into Thaana. Segment mixed-script source material before extracting shapes or measuring connection frequency.
4. Keep any newly drawn two-letter connection labeled as an original typeface design until its exact pair, complete word, repeated occurrences, detached counterexamples and writer/style context have been reviewed.

The selected pages strengthen the design case for a less rigid handwritten texture. They do not yet supply an authenticated general table of which Thaana letters must connect, and they do not validate the currently implemented Meemu-led upper-shoulder bridges as traditional manuscript forms.

## Reproduction and reproducibility

Only eight bounded detail crops are retained here. Full source PDFs and complete page images are not bundled in this supplement. Each crop record includes its input hash, image dimensions, page identifier, pixel box, enlargement factor, output dimensions and output hash. The [crop builder](build_majlis_observations.py) checks the exact expected input before producing a derivative; a differently sized replacement cannot silently reuse these coordinates.

## Primary sources

1. People's Majlis archive, [1932 throne speech, item 504](https://archive.majlis.gov.mv/handle/123456789/504), catalogue checked 29 December 2026. [Linked PDF](https://archive.majlis.gov.mv/bitstream/123456789/504/3/rb_1_%20shamshudheenIII_27-12-1932.pdf-2.pdf).
2. People's Majlis archive, [1942 constitution, item 742](https://archive.majlis.gov.mv/handle/123456789/742), catalogue checked 29 December 2026. [Linked PDF](https://archive.majlis.gov.mv/bitstream/123456789/742/1/constitution_Qaanoonuasaasy1942_23-04-1942.pdf.pdf).
