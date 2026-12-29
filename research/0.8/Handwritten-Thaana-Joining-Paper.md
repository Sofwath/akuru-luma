# Handwritten Thaana: Evidence and Rules for Akuru Luma

**Working paper · Version 1.0 · 29 December 2026**

**Prepared for Chopey · Akuru Luma project**

**Status:** research baseline for subsequent font development. No new font build or newly authenticated joining pair is claimed.

## Abstract

Akuru Luma aims to reproduce the fluent, informal character of a user-selected Thaana reference, with contextual behaviour contained in an installable font. Earlier experiments added four Meemu-led connections, but their small visual impact and uncertain historical basis prompted a wider investigation. This paper consolidates inspection of twelve source units: historical manuscript reproductions, official documents, creator-attributed handwriting, typographic discussions, and modern design controls. These are twelve source groups, not twelve independently identified scribal hands.

The evidence supports studying word spacing, distinctive heads, variable tails, separate fili, and selective contacts together. Eight previously mapped internal adjacencies in the target passage remain detached in the recorded threshold tests. A school-handwriting candidate shows more robust lower-body image contact, but its complete word and letter pair remain unconfirmed. Archival examples expose additional risks from ruling, underpassing tails, mixed Arabic, reproduction methods, and uncertain dates. No additional historical pair rule is authenticated.

The paper establishes ten font requirements, a staged admission protocol, and an implementation and proof specification. Its central decision is to make wider default joining depend on complete-word readings, repeated occurrences, detached counterexamples, and independent Dhivehi review. OpenType can deliver contextual shapes and mark positioning inside a standalone TTF; historical validity and successful operation in a particular application remain separate questions.

## 1. Purpose and research questions

The desired outcome is a font that feels close to handwriting in ordinary paragraphs, particularly through attractive akuru relationships. A larger number of ligatures is not an adequate definition of success. The user's reference has a recognizable texture: strong slant, compact bodies, expressive tails, independent marks, and clear differences between internal and interword spacing. Any new connection should contribute to that texture while retaining readable letters and fili. [1]

Three questions organize this study. First, what does the selected material actually show about neighbouring Thaana bodies? Second, when does an observation justify a conditional font rule? Third, how can the resulting behaviour work through ordinary font selection without a helper application?

The word **joining** needs a controlled meaning. This paper distinguishes visual flow from physical contact; a tail extending below a neighbour from a bridge meeting it; and an image connection from a demonstrated uninterrupted pen movement. It also distinguishes a writer-specific habit from a general script convention. These distinctions make the design problem more precise rather than forbidding stylistic invention.

The current four Meemu-led combinations—Meemu followed by Noonu, Alifu, Gaafu, or Haa—remain experimental font interpretations. They cannot validate themselves by appearing in a successful software preview. This paper supersedes the earlier permissive direction of expanding design-only bridges as the main response to subtle previews. The new default-joining baseline is evidence-led: investigate and document eligible contexts before increasing the inventory. Original artistic experiments can remain clearly labelled experiments. [23,25]

The intended style is also bounded. “Old Thaana” is not one uniform hand. A typeface close to the user's chosen sloping reference need not imitate the upright shapes of every older manuscript. Historical comparison should explain choices and expose alternatives, while a declared target keeps the final design coherent.

## 2. Corpus, provenance, and actual inspection

### 2.1 Twelve visually inspected source units

Table 1 records the consolidated visual corpus. A unit can contain several pages or figures; it is not a count of writers. The source inventory and independent audit retain finer distinctions between newly inspected images, earlier project observations, metadata checks, and uninspected leads. [20,26]

| Unit | Material | Inspection used here | Date and provenance limit |
|---|---|---|---|
| U1 | User's selected reference photograph | Existing passage crops, mapping and contact records | Writer, writing date and reproduction method unknown; reading inherited from the project. [1] |
| U2 | Hameed school handwriting | Full original 1304 × 1600 image; native contact region | Creator attributes it to his school years; exact year unknown. [2,21] |
| U3 | Funa stencil sample | Full 1200 × 742 image and context | Associated font source issue is 19 September 1968; displayed sample itself remains undated. [3] |
| U4 | Hameed conference paper | All 35 pages screened as thumbnails; enlarged PDF pages 3, 8, 11, 25–29 | Conference 19–20 July 2000; scan metadata 2015; individual snippets are not all dated. [4] |
| U5 | Christopher/Wilson letter plate | PDF page 2; adjacent alphabet/text context | Published 1841; original letter's writer/date unknown; printed facsimile. [5] |
| U6 | Raadhavalhi C, page 2 | Gippert PDF page 25 / printed 37, Figure 15 | Scholarly identification places specimen in late eighteenth century; same page as 2004 Figure 5. [6] |
| U7 | Majlis 1932 throne speech | PDF pages 1, 3, 6 | Catalogue gives 22 December; linked filename gives 27 December 1932. [7] |
| U8 | Majlis 1942 constitution | PDF pages 1, 3, 4, 6, 9, 13 | Catalogue date 23 April 1942; date of this particular physical copy unverified. [8] |
| U9 | Dhivehi Digest 48 | PDF pages 21 and 24 in this pass; earlier register spot-check retained separately | Magazine published 1 February 2016; reproduced register's writing date unresolved. [9,20] |
| U10 | Roanu designer account | Historical-reference collage and physical/digital process figure | Article published 18 January 2024; original magazine dates/hands unresolved. [10] |
| U11 | Athireege/Vadifathi chart | Creator-hosted original chart reproduction | Design associated with 1960s; reported sheet transfer in March 1970; reform lettering. [11] |
| U12 | One-line Thaana reform | Detached and cursive handwritten examples | Published 17 March 2021; deliberate modern reform, not conventional historical body writing. [12] |

The 1841 download begins at printed page 44 and contains 34 PDF pages. Its bibliographic article range, 42–76, must not be presented as locally inspected coverage. Likewise, thirty-five pages of a conference paper do not amount to thirty-five manuscript specimens. The Majlis supplement independently examines seven supplied page rasters within the larger consolidated page scope above. [5,20,26]

### 2.2 Dates, copies, and repeated illustrations

Writing, copying, printing, scanning, and uploading are separate events. The 2024 directory in the Hameed image URL does not date the handwriting. Funa's creator describes the displayed sample as another writing by the hand associated with the named 1968 issue; transferring that issue date onto the picture would overstate the evidence. [2,3]

Two important duplicates were identified. The 2004 and 2024 reproductions of Raadhavalhi C show the same page. The five-stage lettering chart at the upper left of Roanu Figure 1 also appears at the right of Hameed's Figure 7, PDF page 11 / printed page 66. Neither repetition supplies another independent hand. [4,6,10,20]

Metadata-only discoveries remain outside the visual corpus. A catalogue can describe an old text preserved in a later copy, or a Thaana translation of an older Dhives Akuru document. Such records are valuable acquisition leads but cannot establish letter contacts without an inspectable image. Access failures and restrictions are recorded rather than replaced with imagined reconstructions. No MAHS manuscript-viewer images were acquired or analysed under the restriction documented in the earlier review. [20]

### 2.3 What comparative sources can contribute

The corpus intentionally includes controls that should not generate historical joining rules. Athireege lettering is a deliberate redesign. The 2021 cursive example relocates fili to the body line. Roanu documents contemporary design choices. These sources help distinguish a historical observation from a modern solution to a different problem. They also show why a photograph labelled “Thaana handwriting” needs closer classification before becoming a model. [10–12]

A scholarly discussion requires equal care. Field dates composition of *Thaana Liumuge Qawā'id* to 1890 and its printing to 1930. In the relevant discussion, continuous script concerns the absence of spaces. It cannot be cited as proof that adjacent letters were drawn with connected ink. The paper uses this as a terminology control, not an additional inspected manuscript hand. [13]

![Selected historical forms](figures/Historical-Forms-Comparison.png)

*Figure 1. The first two lines of Raadhavalhi C, page 2, as reproduced by Gippert, and the first two lines of the 1841 letter plate. These compare silhouette, tails and marks; they do not establish an evolutionary sequence. The former specimen has a scholarly late-eighteenth-century attribution; 1841 dates publication of the latter, not its original writing. [5,6]*

## 3. Method: from a page to a defensible observation

The unit of analysis is a **complete marked word in page context**. A two-shape crop is useful for measurement but insufficient for reading. It can remove a fili, hide a word boundary, or separate parts of one multi-stroke letter. Each candidate therefore needs an uncropped page reference, a line context, a whole-word crop, and a detail region with explicit coordinates. [20,25]

The first operation is script classification. Thaana, Arabic and Dhives Akuru are not interchangeable historical “Dhivehi writing.” Mixed pages require region-level labels. Names and formulae written in Arabic must be excluded before measuring Thaana contact. Coloured ruling, borders, punctuation, stains and underlines receive separate labels so that a continuous line on the page is not silently treated as a connector.

Transcription is a second operation, independent of geometry. A diplomatic reading should preserve the visible forms and uncertainty; a normalized modern rendering can accompany it but must not replace it. Every relevant base and fili needs identification. An unfamiliar old allograph should not be converted automatically to the nearest modern glyph. A proposed Unicode sequence remains provisional until independently reviewed by a competent Dhivehi reader.

Visual classification then separates detached bodies, near-touch, overlap, apparent bridge, underpassing tail, base-to-mark contact, and unresolved contact. This vocabulary allows positive and negative evidence to coexist. A long stroke can be an expressive part of one letter while remaining detached from its neighbour. A connected image component can consist of strokes made at different times.

Measurements use the native raster with documented dimensions and hash. In the native analysis, Pillow’s 8-bit grayscale runs from 0 (black) to 255 (white); a pixel is included only when its value is strictly less than the stated threshold. Enlargements expose pixels; they do not add detail. Threshold sensitivity is reported rather than selecting one flattering binary image. Four-connected components require side-sharing pixels; eight-connected components also admit diagonal neighbours. Region-edge flags indicate whether a measured component may extend into excluded content. No smoothing, dilation or closing was used to create the Hameed connection. [21]

Comparisons across pages need local scale and context. Raw pixel widths from different screenshots are not comparable pen widths. Body-height normalization can assist inspection, but only if the body regions and resolution are meaningful. Different writers, ink spread and reproduction processes remain confounders even after normalization.

Finally, observations are grouped by source hand where identification permits. Repeated instances, including detached counterexamples, matter more than a large collection of attractive isolated contacts. A specimen reused in another book remains the same observation. The study records what was inspected and what remains unknown so that future researchers can strengthen a claim without silently changing its evidential status.

| Evidence state | What it establishes | What it does not establish |
|---|---|---|
| Lead | A source worth obtaining | An observed contact |
| Visual observation | A shape, gap or contact in an identified image | A securely named pair |
| Identified occurrence | Reviewed word, bases, fili and location | A general rule |
| Repeated hand pattern | A bounded preference of one hand | A cross-writer tradition |
| Corroborated style pattern | Agreement among independent hands of a defined style | Universal Thaana behaviour |
| Designed interpretation | A documented font choice | Historical authenticity beyond its evidence |

## 4. Findings about handwritten relationships

### 4.1 The target's flow is not continuous joining

The project previously mapped the reference passage as **ދިވެހިރާއްޖެގެ އެންމެ**. This is a prior project reading, not a new independent native transcription. Its eight mapped internal pairs are `ދވ`, `ވހ`, `ހރ`, `ރއ`, `އޖ`, `ޖގ`, `އނ`, and `ނމ`. Their body ink remains detached at the recorded grayscale thresholds 90, 110, 132 and 150. [1]

Minimum internal pixel-centre gaps span approximately **2.828–6.708 pixels**, while the selected word boundary spans **16.763–18.248 pixels** across the measurements. These are image-specific distances, not font-unit prescriptions. They support compact internal fitting and a distinct word gap in this passage. They do not demonstrate that the writer never joins elsewhere. [1]

The design consequence is substantial. A font can become visibly closer to the target by coordinating shape, slope, tail reach and spacing before adding a bridge. If every close pair is forced to touch, the result may lose the open rhythm that made the original attractive.

![Reference passage and measured separation](figures/Reference-Passage-Evidence.png)

*Figure 2. The reference passage is a detached-control example. The text labels follow the project's earlier mapping; the reading was not independently confirmed in this pass. Measurements describe the supplied image, not a universal spacing rule. [1]*

### 4.2 A robust contact candidate lies low in the bodies

The strongest retained candidate is in Hameed's school page. The new native analysis uses region `[740,633,810,660]`, a 70 × 27-pixel portion of the original. Fixed dark pixels in two annotated bodies are separate at strict thresholds below 50, 70, 90 and 100. Eight-connected contact first occurs at **104**; four-connected contact first occurs at **117**. Both are connected at **120, 130 and 150**, without the component reaching the analysis-region border at those thresholds. [21]

The threshold-controlling pixels lie at y=652–654, low in the earlier annotated body box. At sampled thresholds 170, 190 and 210, the component reaches a region edge, making that lighter-threshold result less specific. The finding is consistent with a lower curved tail meeting a bowl beneath separate upper material. It is stronger than a claim based solely on one enlarged diagonal pixel. [21]

The letters and full word remain unresolved. A tentative Noonu identification for the right body is not an accepted pair transcription. JPEG artefacts, scan quality and manual region selection remain relevant. The result supports a local image-contact hypothesis; it does not recover pen lifts, establish intention, or authorize the same shape with other fili.

### 4.3 Existing font bridges occupy a different region

The current four experimental pair families have sixteen component-form combinations, comprising fourteen distinct drawings in the inspected font. Their added connectors lie within the upper **41%** of the combined component-body bounding height. The manuscript candidate's controlling pixels lie much lower in its manually annotated body region. These are different measurements in different hands and coordinate systems; they are not an equation for moving an anchor. [21–23]

The useful conclusion is qualitative: the existing shoulder bridges do not reproduce the observed lower contact merely because both connect two shapes. Moving one endpoint down while leaving the receiving form unchanged can create awkward rising curves or reversals. A credible contextual form may require changes to both bodies, their spacing and their attachment anchors.

![Observed contact compared with existing font geometry](figures/Observed-Contact-and-Font-Geometry.png)

*Figure 3. The manuscript candidate and current font construction have different contact locations. The candidate is untranscribed; the font forms are experimental. The comparison is not a recovered ligature or a formula for converting manuscript coordinates to font anchors. [21,22]*

### 4.4 Archival controls expose false connections

The selected 1932 pages show compact, strongly slanted writing on blue ruled paper. A paper rule can pass through successive bodies and resemble connecting ink after reduction or grayscale conversion. The page-6 endpoint detail retains a visible gap between a long dark body stroke and its neighbour. Another small region remains an unresolved near-touch, not an accepted pair. The catalogue/filename day discrepancy remains open. [7,26]

The selected 1942 pages provide more open-looking body rows and conspicuous tails with surrounding gaps. PDF page 9 places connected Arabic beside separated Thaana; page 13 supplies another clear script-boundary control. Their visual differences from the 1932 reproduction are not measurements of two writers' stroke weights. No new scribe identification or exact pair reading is supplied. [8,26]

![Archival controls for script and ruling](figures/Archival-Script-and-Ruling-Controls.png)

*Figure 4. Selected archival details distinguish paper ruling, Arabic connections and detached Thaana tails. The unresolved near-touch is documented separately in the supplement. Their value is diagnostic: a wide or continuous-looking stroke cannot be counted as a Thaana bridge without identifying its components. [7,8,26]*

### 4.5 Historical variety does not collapse into one joining alphabet

Raadhavalhi C supplies relatively upright forms, long black tails and mixed red Arabic material. A tail passing beneath another body is not automatically a bridge. The Christopher/Wilson plate presents further older allographs in a printed facsimile. Together these sources broaden the design vocabulary, but neither yielded a newly accepted base-plus-fili pair in this study. [5,6]

Funa demonstrates a different production process: stencil handwriting. Hameed's paper juxtaposes styles and typographic alternatives, but its scanned native-language discussion was not fully independently translated here. Digest reproductions add historical document context without establishing the register's original date. These materials should remain useful comparisons without receiving stronger pair claims than their readings support. [3,4,9]

The cumulative result is **zero newly authenticated pair rules**, not a finding that Thaana joining never existed. It identifies the present bottleneck: dependable readings of complete contacts, repeated in controlled contexts, rather than additional examples that merely look cursive.

## 5. Ten requirements for the next Akuru Luma design

The following requirements translate the evidence into a usable specification. They are project design decisions, not claims of newly discovered historical laws.

**R1 — Declare the target style.** Define the release as a sloping handwriting interpretation close to the user's reference. Maintain a small, named reference set for shape decisions. Older upright forms can inform alternatives without being mixed indiscriminately into the default paragraph texture.

**R2 — Fit complete words.** Judge spacing with all bases and fili present. Internal rhythm and word gaps must remain distinguishable. Use local, context-aware adjustments where justified; uniform negative tracking cannot compensate for every bowl, hook, tail and mark combination. Retain the reference's detached controls in the proof set.

**R3 — Design both sides of a contact.** Treat an outgoing tail and receiving body as a coordinated drawing problem. Preserve recognizable heads and open counters. A connector should emerge from credible contours rather than appearing as a patch between unchanged outlines. Compare entry, exit and width together.

**R4 — Preserve fili ownership.** Every visible fili must remain associated with the intended logical base. A joined body must not make a mark seem to belong to its neighbour. Test upper and lower contexts separately, including sukun and marks near long tails. Moving a contour requires reconsidering its anchors.

**R5 — Keep gaps and underpasses where appropriate.** Detached forms are positive design resources, not incomplete joins. A long tail may pass beneath a neighbour with clear air between them. Preserve those constructions when they match the chosen style; do not maximize connected-component counts as a quality measure.

**R6 — Scope eligibility to evidence.** An observed pair with a particular fili pattern and word position does not authorize every occurrence of the two bare bases. Record both allowed contexts and exceptions. Broader classes require additional readings and comparisons, not just similar endpoint geometry.

**R7 — Respect boundaries.** Spaces, punctuation, line boundaries, script changes and explicit nonjoining controls must prevent unintended continuation. A final flourish must not imply a connection to the next word. Mixed Arabic must retain its own shaping behaviour without borrowing the Thaana rule set. The font controls encoded context; soft wrapping and any required reshaping remain responsibilities of the host layout engine.

**R8 — Use purposeful finite variants.** Variation can make repeated letters less mechanical when each alternate has a role: fitting a neighbour, shortening a tail, opening a counter, or accommodating a fili. Deterministic choices make behaviour reproducible. Arbitrary baseline wobble is neither evidence of history nor a substitute for good forms.

**R9 — Review body and display sizes separately.** A large attractive ligature can become a dark knot in a paragraph. Body text must retain recognition and word rhythm; display alternates can be more expansive if clearly documented. The normal-size page is the decisive test for the user's stated goal.

**R10 — Separate historical status from test status.** Each feature needs two records: why its form is justified and whether its implementation works. A historical candidate may fail rendering tests; a mechanically perfect ligature may lack historical support. Neither result should be used to conceal the other.

These requirements favour visible paragraph-level improvement without equating improvement with density. The old four pairs occur only **15 times among 291 within-word base adjacencies** in the 89-word body of the project's news-summary specimen, excluding its headline and label, before feature eligibility. This small sample helps explain a subtle preview. It is not the full Mihaaru article or a language-frequency study, and it supplies no joining permission. [24]

## 6. Admission protocol for new default joins

The proposed gate is deliberately concrete. It is a project safeguard, not a scientific law about how many specimens prove a tradition. Under this proposed project gate, a candidate needs at least **three identified occurrences in at least two word contexts within the same hand**, together with a search for detached counterexamples. A claim covering a broader style should add independent hands belonging to that declared style. Quantity alone cannot compensate for an unreadable word, uncertain script or duplicated specimen. [20,25]

**Stage A: establish the object.** Record collection or creator, stable URL or identifier, page, dates, reproduction method, dimensions and hash. State whether this is an original, a copy, a facsimile, or a printed design. Retain the source date's precision: a late-century attribution must not become an exact year. The record must make it possible to find the same pixels again.

**Stage B: establish the reading.** Retain complete words, every fili, adjacent context and uncertainty. Obtain an independent competent Dhivehi reading rather than treating geometric annotation as transcription. Where historical allographs are difficult, seek a second specialist reading or retain the candidate as unresolved. A null transcription is preferable to a confident invented pair. Keep the original visible spelling separate from any modern normalization used for a typing demonstration.

**Stage C: classify the appearance.** Separate contact from near-touch, overlap and underpass. Inspect ruling, Arabic, damage, mark contacts and crop borders. Record the threshold method only when resolution and segmentation make it meaningful. The blurred Majlis near-touch is an example where a binary test would not resolve the essential ambiguity. An image result should never overrule an unresolved component boundary merely because a tool reports one connected region.

**Stage D: test repetition and exceptions.** Compare the same pair in different words, marks and positions within the hand. Record when it remains detached and whether those cases suggest a contextual condition. Contradictions are useful: they may reveal a short-tail variant, mark clearance, word-final treatment, or flexible writing. Do not erase them to create a cleaner rule. Sampling should include ordinary rows, not only decorative or especially successful instances.

**Stage E: state the narrowest design interpretation.** This might be spacing, a contextual body form, a two-letter ligature, or no change. Specify which observations support it and which parts are artistic adaptation. A low connection in one specimen does not define a class of all low-tailed letters. Keep a named source occurrence attached to the proposed input pattern and retain an explanation of why broader contexts remain excluded.

**Stage F: review before default admission.** The same complete words must remain legible to an independent reader. Boundary guards, mark ownership and application shaping must pass the tests below. Store evidence state and software state separately, and retain source IDs in the feature record. A rejected drawing can be revised without rewriting the source observation; a corrected transcription can invalidate a feature even if its code still passes.

The current Hameed candidate has not passed Stage B; the existing four Meemu-led constructions are design experiments. No record should skip stages because an outline already exists or an enlarged preview is attractive. The gate makes expansion cumulative: each admitted rule has a readable scope, source trail, exception record and reproducible proof.

## 7. Implementation inside a standalone font

### 7.1 Characters, glyphs, and contextual forms

A TTF can contain OpenType layout tables in addition to outlines. The input remains ordinary Unicode Thaana. Glyph substitution, **GSUB**, selects different drawn forms or combines glyphs into a ligature according to specified context. The `calt` feature is intended for contextual alternates, including optional cursive styles; its registry recommends default activation, while applications retain control over discretionary features. [16,18]

For Akuru Luma, a feature record should describe explicit base-plus-fili clusters, not just a bare base pair. Its implementation can match the relevant glyph context and choose shorter tails, receiving forms or a ligature. Keep logical text separate from drawing order and preserve the component information needed for marks. A lookup that ignores marks indiscriminately can apply a form beyond its reviewed context.

**GPOS** controls placement and advance adjustments. Pair or contextual positioning can improve spacing without creating contact. Mark-to-base attachment places a fili relative to its base; mark-to-ligature attachment associates marks with components of a ligature. Substitution and positioning may therefore both be needed. The Microsoft Thaana guidance describes kerning and mark attachment and permits designer-chosen ligatures. [15,17]

The architecture should retain a plain, readable fallback form for each supported base. Every contextual variant needs compatible spacing, anchors and boundary behaviour. Test lookup order, since an earlier substitution changes the glyph context seen by later rules. Keep eligibility in structured source data so reviewers can inspect the intended rule without reverse-engineering a compiled font.

An illustrative feature record would name two bases, their permitted fili, neighbouring restrictions, source occurrences, substituted outlines, attachment components and expected boundaries. This is a schema, not permission for a new pair. The source record determines the allowed context; the shaping code implements that decision. If a wider input pattern is technically convenient, it still requires separate design and reading review before use.

### 7.2 Default behaviour and application responsibility

The user's expectation is reasonable: select the font, type normal Thaana, and see its intended default handwriting behaviour. The font should carry that behaviour and should not require a helper app or manual selection of obscure stylistic sets for its core identity. The host still has to shape text and apply the relevant features. A recommended default does not guarantee identical support in every app. [15,18]

A release claim should name tested environments. HarfBuzz output demonstrates one shaping path. A native Core Text test demonstrates an Apple text-engine path; it does not establish that the Pages interface, document import or export used the same settings. Pages needs a practical test with the exact installed file. Core Text is a framework, whereas an application's document behaviour is an additional layer. [19]

Font naming and versioning must prevent mistaken comparisons with cached older builds. Record installed family/style names, internal version and file hash in each test. Judge core handwriting behaviour in a new document before changing optional controls. A feature that activates only after a hidden setting has been changed should be documented as such, rather than described as automatic for ordinary font selection.

### 7.3 What smart fili means here

Context-sensitive fili positioning can be a font feature. General spelling correction is a different task. A substitution can visually supply or change a glyph for a finite pattern without correcting the underlying character sequence. Such behaviour must not be marketed as understanding arbitrary words or validating spelling. The present priority is legible, evidence-scoped joining with correct mark ownership. [15,16]

Unicode's ordinary noncursive classification does not forbid an optional handwriting interpretation. Conversely, it does not supply a historical connection inventory. Script encoding, stylistic drawing and lexical correction should remain separate responsibilities in implementation and public description. A successful font should make clear what is visual adaptation and what remains the user's actual text. [14]

## 8. Proof, testing, and acceptance

### 8.1 Controlled visual comparisons

The proof must make a real difference inspectable. Compare baseline and candidate using **identical Unicode text, font size, page width, line breaks and rendering scale**. One version must not look more flowing merely because it is larger or more tightly tracked. Include a marked close-up explaining exactly what changed and an unannotated paragraph showing whether the change survives ordinary reading size.

The corpus should contain admitted contexts, detached controls, repeated letters, upper and lower fili, word endings, punctuation, numbers and mixed-script boundaries. Add inputs immediately outside each rule's eligibility. These negative controls reveal whether a substitution spills into unreviewed contexts. Include both source-matched words and ordinary prose so the feature is not optimized only for its demonstration.

Reading review asks whether letters remain identifiable, marks have clear owners, counters stay open, and word boundaries survive. Fidelity review asks whether the result resembles the declared target's slant, tail rhythm and density. Neither can be reduced to a glyph count. Coverage is reported separately as eligible occurrences that actually changed, with the corpus identified and unchanged cases visible.

### 8.2 Mechanical and application checks

Mechanical checks confirm expected substitutions, component anchors, mark counts and boundary guards. Inspect missing or duplicate fili and collisions around neighbouring shapes. A successful shaping trace proves that a lookup fired; it does not establish that a native reader accepts the result or that the manuscript supports it. Record these conclusions in separate columns rather than treating one pass/fail label as sufficient.

Application acceptance needs a reproducible record: font hash/version, operating system, app version, exact input, default settings, screenshot and export where relevant. For Pages, select the installed family in a fresh document, compare its default result with the controlled proof, save and reopen, and inspect a PDF export. Record any manual typography setting needed. A core feature requiring intervention has not met the default-use goal.

Copied text should retain the intended Unicode sequence. A visual feature should not depend on a specially altered demonstration string while being advertised for ordinary typing. Compare the text before and after document operations, especially when a demonstration includes any visual fili substitution. Selection, editing and line breaking should remain usable around the changed group.

### 8.3 Release decision

Promotion requires visible improvement in an ordinary paragraph without a material reading regression. If only the close-up reveals the change, the result may be mechanically correct but insufficient for this user's objective. If the page is striking but ambiguous, expansion should pause. Both outcomes are useful findings, and neither should be hidden behind the word “smart.”

The release record should summarize admitted rules, their evidence states, known exceptions, tested applications and remaining limits. It should also retain a baseline proof so the next iteration can distinguish genuine progress from changes in screenshot size, export settings or sample text. A small well-supported improvement is a valid release; it should be described in proportion to what readers can actually see.

## 9. Limits, reproducibility, and conclusion

This AI-assisted working paper has not received external peer review or independent specialist sign-off on the unresolved historical readings. It is not a census of surviving Thaana manuscripts. It combines different periods, purposes and reproduction methods, with incomplete writer attribution. Many candidate readings remain unresolved. The target passage's transcription is inherited from earlier work. The Hameed contact has new native-pixel analysis but no newly accepted word reading. These limits prevent a universal pair inventory; they do not make the observed shapes irrelevant.

There is no statistical claim that a particular percentage of historical Thaana letters joined. The pages were selected for relevance and availability, not through random sampling. The number of inspected pages cannot stand in for the number of readable pair occurrences. Likewise, an absence of accepted new pairs reflects this study's evidence threshold and unresolved readings, not a measured absence of historical connections.

The registers preserve URLs, hashes, dimensions, dates, inspection scope and coordinates. Working originals remain separate from release artifacts. Bounded figures serve explanation; their existence does not grant redistribution rights over whole source documents or third-party font outlines. No third-party font outlines were imported for this study. Scripts and measurements permit later review against the same inputs. [20–22,26]

The most valuable next evidence is a securely read contact repeated within a known hand, accompanied by detached instances of the same pair. Better transcription and context would answer more than additional uninspected catalogue entries. Independent hands are then needed to broaden a writer-specific observation into a style claim. A suitable writing demonstration could answer pen-movement questions that a static image cannot resolve.

Akuru Luma should proceed as a coordinated handwriting system: distinctive bodies, fitted words, expressive detached tails, legible fili and selective evidence-scoped connections. The current material supports that direction and supplies concrete admission and testing rules. It does not authenticate a new default pair today. This baseline holds wider joining expansion until the missing readings and repetitions are obtained, while preserving a clear route from a verified occurrence to a useful standalone font feature.

## References and project records

1. **User-reference project records.** [reference-source-mapping.json](../reference-source-mapping.json); [reference-contact-observations.json](../reference-contact-observations.json); [source-evidence-index.json](../source-evidence-index.json). Original user-selected image and prior project mapping; dates and writer unresolved.
2. **Hassan Hameed, Thaana Fonts.** Creator account: [creator's account](https://hassanhameed.com/thaana-fonts/) . School image: [source image](https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg) .
3. **Hassan Hameed, MV Funa: A much demanded font in four weights.** [creator's account](https://hassanhameed.com/thaana-fonts/mv-funa-a-much-demanded-font-in-four-weights/) . Sample: [source image](https://hassanhameed.com/wp-content/uploads/2026/01/Sample-funa-text-from-Viyafaari-Miadhu.jpg) .
4. **Hassan Hameed, Gabulhi Thaana: A challenge for information technology.** NCLHR Writers' Conference, Dharubaaruge, Malé, 19–20 July 2000, scanned printed pages 56–90. [source PDF](https://hassanhameed.com/wp-content/uploads/2015/08/14-11-15...pdf) . Attribution and conference context in [2].
5. **W. Christopher and John Wilson, Vocabulary of the Maldivian Language.** *Journal of the Royal Asiatic Society*, 6(11), January 1841, pp.42–76. [DOI 10.1017/S0035869X00142613](https://doi.org/10.1017/S0035869X00142613) . Partial accessible scan: [source PDF](https://www.hassanhameed.com/wp-content/uploads/2025/11/Wilson-VocabularyMaldivianLanguage-1841.pdf) .
6. **Jost Gippert, Written Artefacts from the Maldives: 1,500 Years of Mixing Languages and Scripts**, 2024, Figure 15, printed p.37. [publisher PDF](https://www.degruyterbrill.com/document/doi/10.1515/9783111380544-002/pdf) . Compare *Scripts of Maldives*, revised 2004, Figure 5: [source PDF](https://www.qaumiyyath.gov.mv/docs/whitepapers/history/Scripts%20of%20Maldives.pdf) ; inspected facsimile mirror in prior work: [source PDF](https://twothousandisles.com/wp-content/uploads/2017/09/scripts-of-maldives.pdf) .
7. **People's Majlis archive, 1932 throne speech, item 504.** Catalogue: [archive catalogue](https://archive.majlis.gov.mv/handle/123456789/504) . Linked PDF: [source PDF](https://archive.majlis.gov.mv/bitstream/123456789/504/3/rb_1_%20shamshudheenIII_27-12-1932.pdf-2.pdf) . Catalogue/filename day conflict retained.
8. **People's Majlis archive, 1942 constitution, item 742.** Catalogue: [archive catalogue](https://archive.majlis.gov.mv/handle/123456789/742) . Linked PDF: [source PDF](https://archive.majlis.gov.mv/bitstream/123456789/742/1/constitution_Qaanoonuasaasy1942_23-04-1942.pdf.pdf) .
9. **Dhivehi Digest, issue 48**, Novelty, 1 February 2016. [source PDF](https://books.novelty.com.mv/v2/downloads/dhivehidigest48.pdf) . Register writing date unresolved; see [historical-spot-check.json](../historical-spot-check.json) for the earlier bounded observation.
10. **Hussain Waheed, Crafting Roanu: A Maldivian Script Typeface**, 18 January 2024. [creator's account](https://kreatifbeats.com/2024/01/18/crafting-roanu-a-maldivian-script-typeface/) . Figures 1–2 inspected.
11. **Hassan Hameed, MV Thuththu.** [creator's account](https://hassanhameed.com/thaana-fonts/mv-thuththu/) . Chart reproduction: [source image](https://hassanhameed.com/wp-content/uploads/2017/12/vadaankashi_thaana_high_resoln.jpg) .
12. **thatmaldivesblog, Fixing Thaana Part 2: Solutions**, 17 March 2021. [creator's account](https://thatmaldivesblog.wordpress.com/2021/03/17/fixing-thaana-part-2-solutions/) . Modern one-line reform; detached and cursive handwritten samples inspected.
13. **Garrett Field, Poetry for linguistic description: The Maldives inside and outside the Arabic cosmopolis in 1890.** *Modern Asian Studies* 56(6), 2022, pp.1951–1982. [DOI 10.1017/S0026749X21000603](https://doi.org/10.1017/S0026749X21000603) . Publisher text: [publisher article](https://www.cambridge.org/core/journals/modern-asian-studies/article/poetry-for-linguistic-description-the-maldives-inside-and-outside-the-arabic-cosmopolis-in-1890/B794204AAD26BF17E191DE3646F28569) .
14. **Unicode Consortium, Unicode 17.0 Core Specification, Chapter 13, Thaana.** [Unicode specification](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-13/) .
15. **Microsoft, Developing OpenType Fonts for Thaana Script.** [official specification](https://learn.microsoft.com/en-us/typography/script-development/thaana) .
16. **Microsoft, OpenType specification: GSUB — Glyph Substitution Table.** [official specification](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub) .
17. **Microsoft, OpenType specification: GPOS — Glyph Positioning Table.** [official specification](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos) .
18. **Microsoft, OpenType registered features, a–e: Contextual Alternates (`calt`).** [official specification](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae#tag-calt) .
19. **Apple, Core Text documentation.** [Apple documentation](https://developer.apple.com/documentation/coretext) ; accessible documentation text: [Apple documentation](https://developer.apple.com/documentation/coretext.md) . A framework reference, not a Pages test report.
20. **Current project corpus and audit.** [MALDIVIAN-HANDWRITING-CORPUS.md](MALDIVIAN-HANDWRITING-CORPUS.md); [maldivian-author-source-register.json](maldivian-author-source-register.json); [HISTORICAL-EVIDENCE-AUDIT.md](validation/HISTORICAL-EVIDENCE-AUDIT.md); [evidence-register.json](validation/evidence-register.json); [WORK-CACHE-NOTICE.md](WORK-CACHE-NOTICE.md).
21. **Native contact analysis.** [HAMEED-NATIVE-PIXEL-FINDINGS.md](../../source/flow_v08/HAMEED-NATIVE-PIXEL-FINDINGS.md); [contact_inspector.py](../../source/flow_v08/contact_inspector.py); [hameed-contact-manifest.json](../../source/flow_v08/hameed-contact-manifest.json); [hameed-contact-native-analysis.json](engineering/hameed-contact-native-analysis.json).
22. **Current font connector geometry.** [current-connector-band-analysis.json](engineering/current-connector-band-analysis.json); [Observed-Contact-and-Font-Geometry.json](figures/Observed-Contact-and-Font-Geometry.json).
23. **Existing joining implementation and earlier review.** [connected-pairs.json](../../source/data/connected-pairs.json); [HANDWRITTEN-JOINING.md](../0.7/HANDWRITTEN-JOINING.md); [engineering-audit.md](../0.6/work/research_v06/engineering/engineering-audit.md).
24. **Project paragraph specimen and bounded coverage count.** [news-summary.json](../../examples/news/news-summary.json); count reported in [MALDIVIAN-HANDWRITING-CORPUS.md](MALDIVIAN-HANDWRITING-CORPUS.md). Original summary, not the full linked news article.
25. **Research admission records.** [RESEARCH-GATE.md](../../source/flow_v08/RESEARCH-GATE.md); [pair-observation-template.json](validation/pair-observation-template.json).
26. **Majlis image supplement and provenance.** [MAJLIS-SPECIMEN-SUPPLEMENT.md](validation/MAJLIS-SPECIMEN-SUPPLEMENT.md); [majlis-observations.json](validation/majlis-observations.json); [build_majlis_observations.py](validation/build_majlis_observations.py).

External references were checked or incorporated from the documented team inspection on 29 December 2026. Project records distinguish earlier observations from current reinspection. Reference images and font behaviour are not substitutes for independent historical transcription.
