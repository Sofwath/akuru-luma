# Akuru Luma
## Handwritten Thaana and letter connections

**Research extension and 0.600 prototype**  
Prepared for Chopey / 28 December 2026

**The useful next step is context-sensitive handwriting:** choose a letter form that fits its neighbors and fili, preserve the distinctive heads and sweeping tails, and add physical connections where an exact written example supports them.

![Your reference remains the visual target. This enlarged crop is from the previously mapped passage; the pixels have not been redrawn. [P01]](figures/reference-passage.png)

This pass extended the earlier research with seven additional Academy Avas entries, a close stylistic match reproduced by Hassan Hameed, his school handwriting, two historical specimen pages, and a visual screening of his 35-page conference paper. It also audited the current font's actual shaped geometry.

### Concrete result

The new research font improves existing-form selection in three marked neighborhoods: Raa before Alifu, Meemu before Noonu, and Meemu before Alifu. Eligibility is deliberately narrow. The installed font performs these changes without a companion app. The final build passed both the focused layout gate and the preserved smart-rule regression.

The research found a strong real-world contact candidate with an isolated comparison form on the same handwritten line. Its exact pair transcription remains unresolved. **No new traditional pair permission was authenticated.** The existing four connected pair designs remain optional experiments, initially off.

| Observation | Meaning |
| --- | --- |
| Close spacing | Separate ink can look continuous at small size; overlapping bounds are not sufficient evidence of contact. |
| Contextual form | A letter changes shape to fit a neighbor, without necessarily connecting. |
| Base-to-fili fusion | A mark touches its own letter; this differs from connecting two consonants. |
| Base-to-base contact | Two bodies meet in the image, potentially from separate strokes. |
| Continuous pen movement | Requires a trustworthy demonstration or stroke record; a still image cannot establish it. |

<!-- PAGE -->

# 1. A real-handwriting contact

Hassan Hameed identifies a ruled-paper page as his school handwriting. The candidate at original coordinates [742, 635, 806, 657] appears to connect a descending-left tail with the lower bowl of its neighbor. The original is 1304 x 1600 pixels. [N02]

![Enlarged original pixels from the candidate. Separate upper marks remain visible. The exact base sequence is not accepted yet. [N02, P03]](figures/hameed-contact-candidate.png)

The same bowl-and-hook form appears isolated nearby on the same line, at [664, 613, 701, 662]. There it ends in a short upward terminal. In the candidate it meets the neighboring tail. Independent visual review supports two contacting bodies, rather than two strokes of one letter, a ruled line, or fili fusion. [P03]

Original-pixel components connect at thresholds 110, 130 and 150; stricter thresholds 70 and 90 fragment the thin contact. This supports continuity in the reproduction, not a particular pen movement. The left base remains unconfirmed, so no Unicode pair is assigned.

### A close stylistic comparison

Hameed's MV Funa account relates its source hand to pages of *Viyafaari Miadhu*'s 12th-anniversary issue, dated 19 September 1968. He calls the displayed photograph another sample by that writer. This sheet itself is not securely dated; the writer is unidentified. [N01]

![Detail of the stencil hand. Its compact slant is relevant to our reference; its outlines are not used as a replacement master. [N01]](figures/stencil-hand-detail.png)

Hameed emphasizes distinguishing upper shapes when discussing readability. Our design inference is to protect those shapes when changing tails or adding a connector. The wider specimen contains Arabic words; their conspicuous connections were excluded from the Thaana inventory. [N01]

<!-- PAGE -->

# 2. What the wider survey added

The remaining seven entries in the Academy's 2024 Avas top-ten gallery were inspected: Ansar, Abdulla Jameel, Maryam Aboobakuru, Shiufa, Siyama, Ukashath and Zuhudha. The gallery was published on 25 August 2025; earlier work covered its other three entries. Poster images are about 940 pixels wide, with much smaller handwriting areas. They support visual comparison but not dependable transcription of every tiny contact. [N03]

![Detail from Ukashath's entry. Ruled lines and limited original pixels complicate contact attribution. [N03]](figures/avas-ukashath-detail.png)

![Detail from Zuhudha's entry. The handwriting itself remains the object of study. [N03]](figures/avas-zuhudha-detail.png)

The previously inspected Academy Avas rubrics recognize connections alongside spacing. This establishes a real handwriting practice, without supplying a complete allowed-pair table. [B01-B02]

### Historical comparisons

Raadhavalhi C, page 2, appears in the NCLHR essay *Scripts of Maldives* and Jost Gippert's 2024 study. These reproduce the same page, counted once. Its upright old Thaana differs from our target. Arabic names and numerals coexist with Thaana; underpassing tails must not automatically become bridges. [N04]

The *Maldivian Letter* plate published with Christopher and Wilson in 1841 supplies a distinct slanted hand, long diagonal tails and many separate bodies. It is a printed facsimile: its publication date is reliable while its original writer, writing date and reproduction fidelity remain unresolved. [N05]

All 35 pages of Hameed's 2000 conference paper were visually screened, with larger inspection of PDF pages 3, 8 and 23-29. No explicit joining instruction was positively authenticated. The boxes on printed pages 80-84 need native interpretation before becoming descriptive conventions or font rules. This is a reading limit, not proof that the paper contains no relevant discussion. [N06]

<!-- PAGE -->

# 3. Evidence that needs qualification

### Personal experiments

A 2016 first-person calligraphy post labels classic, connected Arabic-style and angular experiments. A later post proposes a redesigned one-line Thaana system. These establish the author's design intentions, not customary connections for the hand in your photo. No outlines were imported. [N07-N08]

### Teaching animations

Handhuvaree Velaa links Haa and Kaafu formation videos, but the media was not inspected. A Jean Pelser beginner video was located; metadata was retrieved but media access failed. Neither supplies a newly verified contextual pen path. [N09-N10]

Meshk says its worksheet stroke order is generated from rules rather than copied from a school standard. Its counts differ from the earlier ULapps implementation. This does not settle traditional practice; it demonstrates why an animation alone cannot authenticate a connector. [N11, B03]

The Academy's nine-page handbook was rechecked. Its embedded scans are only 526-557 pixels wide. Enlargement cannot recover missing detail or make uncertain prose certain. No dependable new joining table was obtained. [B04]

### Access limits

The MAHS viewer's terms disallow its data as generative-AI inputs, so its scans were not used. The National Archives catalogue was inaccessible during this pass. The Royal Asiatic Society lead supplied metadata without a usable public scan. These were not counted as inspected image evidence.

### Encoding and handwriting

Unicode describes ordinary Thaana as non-cursive, without exhausting optional Avas practice. Microsoft permits designer-chosen ligatures and attachment of fili to bases or ligature components. Neither source specifies a traditional pair-permission inventory. Arabic and Dives Akuru must remain distinct when reviewing historical documents. [B05-B06]

The appropriate design unit is therefore a marked letter in word context. Evidence for one writer, pair or style should not silently become a universal rule. The remaining questions are specific: exact bases and fili, natural entry and exit, neighboring shapes, and native reading acceptance.

<!-- PAGE -->

# 4. What the font audit revealed

The earlier audit mapped ten clusters and eight within-word adjacencies in the supplied photo. All eight stayed separate at thresholds 90, 110, 132 and 150, using eight-connected pixels without dilation. This applies to the mapped passage, not the whole page or every handwritten style. [P01]

The new measurements normalize gaps by neighboring base heights. A conservative pixel-cell lower bound is approximately 0.113 times mean base height. A rounded 0.11 is used as a modest prototype clearance hypothesis, not a universal calligraphic constant. [P02]

### An alternate chosen without enough context

Version 0.5 triggers alternates using a fixed eight-letter class derived from every third core codepoint. This supplies variation without measuring the next letter's fit. In the reference passage, Raa.hand before Alifu has only 9.43 units of base-ink separation at a 1000-pixel em. The existing normal Raa yields 43.93 units at unchanged advance; preceding Haa also stays separate. [P02]

Four of sixteen unjoined component combinations associated with optional pair designs already overlap at the measured nominal placements. Meemu can trigger a Noonu alternate with 142 units of right overhang, versus 65 for normal Noonu at the same advance. This accidental contact should not be advertised as authenticated cursive behavior. [P02]

Nine of fourteen added bridge chords lie within 15 degrees of horizontal. This does not prove they are wrong, but geometry cannot establish a natural pen path. Moving each bridge to the lower tail is also insufficient: some resulting paths turn back or require a different recipient shape. [P02]

### Implemented scope

Raa changes only in the supported Haa-Ibifili / Raa-Aabaafili / Alifu-Sukun sequence. Meemu.hand is selected for word-initial Meemu-Abafili / Alifu-Ibifili. Normal Noonu is selected for Meemu-Ibifili / Noonu-Ibifili at word end or continuing with Seenu-Sukun. Qualified Noonu spacing adds 20 units after normal Meemu, or 6 after Meemu.hand; the existing Meemu-Abafili / Noonu-Sukun case with Meemu.hand also gets 6. A 32/34-unit fallback handles the qualified normal-Meemu/Alifu case when the alternate is not selected. Other fili and unqualified neighborhoods retain prior behavior.

The initial broader prototype was rejected after boundary and surrounding-ink failures. The final rules guard internal controls and extra marks. The exact Unicode context list is supplied in the build data and README. The all-fili test matrix includes both supported changes and unchanged unsupported combinations.

No new connector or borrowed outline is added. The four existing pair designs stay experimental and initially off. Upstream contextual choices can select a different existing joined variant.

Distances are nearest raster-pixel centres at 1000 pixels per em, with about 1-2 units of uncertainty. They are not analytical curve clearances or a guarantee at every display size. Surrounding ink and actual mark attachment must be checked as well as the pair's internal gap.

<!-- PAGE -->

# 5. Actual-font comparison and checks

![Identical marked sequences rendered from versions 0.5 and 0.600. Boxes identify changed bases; no strokes were painted onto the output. [P04-P05]](figures/prototype-comparison-report.png)

| Validation gate | Passed | Failed |
| --- | --- | --- |
| Focused fitting, marks, boundaries and geometry | 38,645 | 0 |
| Preserved smart-rule regression | 103,979 | 0 |
| Combined | 142,624 | 0 |

These are implementation checks, not native readability or historical-authenticity scores. Version 0.5's test totals are not reused as if they verified this different binary.

No glyphs were added or redrawn. Outline, advance-metric, character-map, GDEF and vertical-metric tables are preserved; positioned advances change only in qualified contexts. The focused gate includes 5,808 mark-attachment checks, 3,000 unchanged-word comparisons and 15,588 cross-cluster ink comparisons with no new contacts in that scope.

**Prototype TTF SHA-256**  
`e239306a8db5054df1d015720f96d3658ff47b293da0be8232dffa01953606c9`

The family is **Fili Manuscript Research 06**, allowing side-by-side installation. PNG and self-contained HTML specimens show actual font output. Feature controls alter rendering only; they do not rewrite the underlying text.

<!-- PAGE -->

# 6. Building authentic connected forms

### Confirm exact examples

The school-hand contact is a useful starting point. Record its unaltered crop, exact letters and fili in logical Unicode order, neighbors and intended word. A native reader should confirm the transcription before a substitution input is created. This record intentionally leaves the pair unresolved.

A contextual demonstration should show the word at normal and slower speed, with visible pen lifts and the order of bases and fili. Several occurrences help establish whether a recipient changes shape and whether contact is deliberate.

### Design the local gesture

An authenticated connection may need adapted entry and exit forms. Preserve distinguishing heads, counters, thickness and taper; keep separate fili anchors for each component. Check preceding and following letters as well as the pair. The target remains the hand Chopey selected.

| Evaluation | Acceptance question |
| --- | --- |
| Native reading | Are the intended bases and fili recovered without extra errors? |
| Handwriting preference | Do writers familiar with that style find the form natural? |
| Reference fidelity | Are the chosen slant, proportions and rhythm retained? |
| Layout | Are surrounding gaps and fili clear in real words and lines? |
| Text integrity | Do copying, searching and saved Unicode retain the input? |

This is a proposed project study, not a published standard. A pilot can use several writers, repeated words, upper and lower fili, word positions and text sizes. Hide version labels in preference review and report reading errors separately from visual preference and software pass counts.

### Standalone behavior and limits

The contextual forms, spacing and optional pair substitutions live in the font and work in a compatible renderer without a companion app or network call. A font is still not a general spellchecker: visual fili suggestions do not silently rewrite copied or saved text. [B06]

Five rare or unclear letters retain earlier provisional adapted structures. This pass does not resolve their fidelity or certify every iOS, macOS, Windows and design application. The research build is a reviewable improvement with documented boundaries.

<!-- PAGE -->

# 7. New sources

Inspected 28 December 2026. Publication and upload dates are distinguished from handwriting dates.

| ID | Source and inspected scope |
| --- | --- |
| N01 | Hassan Hameed, [MV Funa account and stencil image](https://hassanhameed.com/thaana-fonts/mv-funa-a-much-demanded-font-in-four-weights/). Original image 1200 x 742. |
| N02 | Hameed, [attribution](https://hassanhameed.com/thaana-fonts/) and [school handwriting](https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg). Original image 1304 x 1600; contact and isolated control recorded. |
| N03 | Academy, [2024 Avas top-ten gallery](https://dba.gov.mv/22249), published 25 August 2025. Seven additional entries inspected. |
| N04 | Jost Gippert, [Written Artefacts from the Maldives](https://www.degruyterbrill.com/document/doi/10.1515/9783111380544-002/pdf), 2024, printed p.37, Fig.15. Raadhavalhi C p.2 also appears in the [NCLHR essay reproduction](https://twothousandisles.com/wp-content/uploads/2017/09/scripts-of-maldives.pdf), p.5. Counted once. |
| N05 | Christopher/Wilson, [Vocabulary of the Maldivian Language](https://www.hassanhameed.com/wp-content/uploads/2025/11/Wilson-VocabularyMaldivianLanguage-1841.pdf), 1841, PDF p.2, letter plate; [publisher record](https://doi.org/10.1017/S0035869X00142613). |
| N06 | Hameed, [Gabulhi Thaana conference paper](https://hassanhameed.com/wp-content/uploads/2015/08/14-11-15...pdf), 19-20 July 2000; 35 scanned pages. [Author's context](https://hassanhameed.com/thaana-fonts/). |
| N07 | [Amateur Calligraphy and a Bad Camera](https://thatmaldivesblog.wordpress.com/2016/07/30/amateur-calligraphy-and-a-bad-camera/), 2016. First-person artwork and style labels. |
| N08 | [Fixing Thaana, part 2](https://thatmaldivesblog.wordpress.com/2021/03/17/fixing-thaana-part-2-solutions/), 2021. Explicit script-reform proposal. |
| N09 | Handhuvaree Velaa, [formation resources](https://handhuvareevelaa.com/traceable-letters/). Linked video media not inspected. |
| N10 | Jean Pelser, [beginner writing video](https://www.youtube.com/watch?v=qYmdcUhaFAY). Metadata only; no newly observed pen movement. |
| N11 | Meshk, [Thaana worksheet](https://trymeshk.com/worksheets/thaana). Generated-order disclaimer; excluded as traditional pen-order authority. |

<!-- PAGE -->

# 8. Baseline evidence and reproducibility

| ID | Source or project evidence |
| --- | --- |
| B01 | Academy [2024 rules](https://www.dba.gov.mv/wp-content/uploads/2024/04/athuliyumugemubaaraathugeqavaidhu.pdf), printed p.2, Avas rubric. Previously inspected copy. |
| B02 | Academy [2025 rules](https://www.dba.gov.mv/wp-content/uploads/2025/04/athuliyun-mubaraai-2025-12.4.2025.pdf), printed p.3. Older scoring is not relabelled as current. |
| B03 | [ULapps writing practice](https://www.ulapps.com/thaana-letters-writing/). Five animations inspected in v0.5; no contextual pair demonstration. |
| B04 | Academy [handwriting handbook](https://dba.gov.mv/wp-content/uploads/2026/09/Reethikoh-liyan-dhaskohdhey-kulaahuge-aimathee-foi-Thaana-aai-Naskhuliyun-1.pdf). Nine pages, rechecked at embedded resolution. |
| B05 | [Unicode 17 chapter 13.1](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-13/). Ordinary Thaana encoding. |
| B06 | Microsoft, [OpenType fonts for Thaana](https://learn.microsoft.com/en-us/typography/script-development/thaana). Substitutions, optical spacing and fili attachment. |
| P01 | User photograph and v0.5 passage mapping/contact audit. Source SHA-256 begins 5035a6e30637c9d7. No full-page transcription. |
| P02 | v0.6 geometry: reference ratios, shaped passage, alternatives, bridge chords and component overlaps. |
| P03 | Independent contact review, isolated comparison and original-pixel measurements. Exact pair and pen order unverified. |
| P04 | v0.6 build source, font hash and focused validation records. |
| P05 | Actual-font PNG/HTML renderer, strings, settings and hashes. |

### Reproduction package

The prototype bundle includes its patch/build script, required baseline, font binaries, measurements, validation, specimen renderer and research notes. It preserves provenance and identifies the binaries used. External reference outlines were not imported in this revision.

Small attributed details in this report support visual analysis. Full external manuscripts, competition posters and the full user photograph are not bundled. The source survey records what was inspected and what remained inaccessible or unreadable.

The objective is a coherent handwritten Thaana font. This work improves supported contextual fit and makes the remaining joining questions specific enough for native reading and pen demonstration, without presenting guesses as established tradition.
