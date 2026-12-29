# Historical Thaana evidence audit

Reviewed 29 December 2026. This is an audit of the project's accumulated evidence, not a claim to have inspected every surviving Thaana manuscript. No font outlines, joining permissions or existing research files were changed.

## Finding

The existing repository establishes useful handwriting characteristics and one strong **unnamed static-contact candidate**. It does not yet establish a transcribed, repeatable historical rule for any additional letter pair. Its four implemented Meemu-led joins remain original typeface experiments. They are not independent evidence of traditional practice.

The distinction matters because a word can look fluent through slant, close fitting, long tails and varied letter forms while most adjacent bodies remain detached. Conversely, one continuous patch of dark pixels is not sufficient to infer a pen stroke, identify both letters or authorize the same connection in every context.

## Evidence inventory and dating

The accompanying [evidence register](evidence-register.json) separates source type, original date, reproduction date, transcription and current inspection scope. Older full scans were intentionally excluded from the repository; their historical review records must not be described as new full-document inspections in this pass.

| Material | What the accumulated record supports | Principal limit |
|---|---|---|
| User's reference photograph | A mapped ten-base passage, detached marks, compact slant and eight sampled within-word gaps | Writer, writing date and reproduction method are unknown; mapped text is a prior project reading, not independently confirmed here |
| Hameed school page | Author attribution and a plausible lower-body contact under separate upper marks | No exact writing year or confirmed full-word transcription; the URL's 2024 directory is an upload date |
| Raadhavalhi C, page 2 | Prior scholarly identification of the late-eighteenth-century specimen | The 2004 and 2024 reproductions show the same specimen; they are not two independent hands |
| Christopher/Wilson letter plate | A historical printed handwriting facsimile associated with the January 1841 journal issue | Publication date is not the original writer's date; the printed plate is not original-ink photography |
| Thaana Liumuge Qawā'id as reproduced by Field | Composition in 1890, printing in 1930; discussion of unspaced text | Do not date the reproduced print as an 1890 ink manuscript or interpret absent spaces as joined ink |
| Viyafaari Miadhu/Funa source | Designer-associated stencil handwriting and useful head/tail variation | The displayed sample is not securely dated even though the account names a 19 September 1968 source issue |
| Academy Avas entries | Several modern writers and contrasting spacing/slant | Poster-sized reproductions are insufficient for many exact-pair readings; publication year and competition year differ |
| Dhivehi Digest 48, p.23 | Prior bounded inspection of a historical register reproduction | Original document date and exact pair readings are unresolved; 2016 is the magazine date |
| Hameed conference paper and instructional sheets | Relevant primary discussion and teaching leads | A document title is not an authenticated pair table; uncertain Dhivehi prose must not be paraphrased as a rule |
| Modern fonts, live previews and reconstructed worksheets | Contemporary design or software behavior | Not independent evidence of old handwriting |

The publisher independently confirms the Christopher/Wilson journal issue and also displays a separate 2011 online date. [1] Field explicitly distinguishes composition and printing, and defines the relevant continuous-script usage as text without spaces. [2]

## Rechecked image examples

The following are **existing repository crops**, inspected again in this audit. No enhancement, generated reconstruction or new tracing was used. Their exact SHA-256 hashes and dimensions are stored in the register.

### A. The reference passage: spacing evidence

The [pixel-enlarged reference detail](../../0.6/work/research_v06/report/figures/reference-passage.png) corresponds to original box `[893,42,1092,91]`, enlarged seven times. The crop matches the dimensions recorded in the earlier provenance file. A different earlier crop, `research/figures/reference-passage-photo.png`, is 1421×329; the two files must not share crop coordinates merely because they depict the same passage.

The prior mapping reads **ދިވެހިރާއްޖެގެ އެންމެ**. Its eight measured within-word adjacencies remained separate at the recorded thresholds; the interword gap was also distinct. This supports compact fitting in that passage. It does not prove that the writer never joined elsewhere, and it does not identify the untranscribed neighbours in four additional Meemu samples. [A1–A3]

### B. The school-hand contact: a candidate without a pair name

The [Hameed contact crop](../../0.6/work/research_v06/report/figures/hameed-contact-candidate.png) contains a broad lower bowl apparently meeting a neighbour's descending tail, with two upper marks remaining separate. This is a stronger candidate than an unexplained long line. The earlier audit also recorded an isolated same-line comparison and threshold tests on the original JPEG. Those original inputs are not present here, so this pass visually rechecks the published crop rather than claiming to rerun the original-pixel test.

The exact left base and complete word remain unconfirmed. The tentative right-base and mark names in the earlier notes are **not a Unicode input sequence**. The contact could still reflect strokes made at different times. It does not authenticate the current Meemu upper-shoulder bridges. [A4–A5]

### C. Stencil and competition details: exclusion examples

The [stencil-hand detail](../../0.6/work/research_v06/report/figures/stencil-hand-detail.png) contains compact Thaana alongside a visibly different connected script stretch. Mixed-script regions must be segmented before contact counting. The [Ukashath competition detail](../../0.6/work/research_v06/report/figures/avas-ukashath-detail.png) is only a 324×27 original-pixel strip enlarged four times. Enlargement makes pixels easier to inspect; it does not supply missing letter detail. Neither crop receives a new exact-pair label in this audit. [A5–A6]

### D. A newly confirmed duplicate illustration

The five-step lettering chart at the upper left of the [Roanu designer's Figure 1](https://kreatifbeats.com/2024/01/18/crafting-roanu-a-maldivian-script-typeface/) is also the right-hand chart in Hameed's conference PDF, page 11 / printed page 66 / Figure 7. Both rendered images were compared in this pass. This is one reused illustration, not two independent writer specimens. Its appearance in both sources does not identify the original artist or establish a historical rule. The register records the compared files' hashes without bundling the downloaded images.

The concurrent source inspection also reports that the locally downloaded Christopher/Wilson PDF begins at printed page 44 and omits printed pages 42–43. The publisher's full article range, 42–76, must not be treated as the downloaded scan's inspected coverage.

## A practical method for admitting evidence

The following is a proposed project procedure, not an external palaeographic standard.

1. **Identify the object.** Record collection, shelfmark or stable item ID, page/folio/side, writer if established, material and reproduction method. Store original writing date, catalogued date, copy date, printed-edition date and digital-upload date separately. Retain approximate dates as approximate.
2. **Identify the script and hand.** Mark Thaana, Arabic and Dhives Akuru regions separately. Record a hand identifier, even if anonymous. An image reused by two articles remains one source hand. A later Thaana transcription of an older Dhives Akuru original is evidence for the later copying hand.
3. **Read the complete context.** Record a line crop and the full word, not just two touching shapes. Keep diplomatic transcription separate from normalized modern spelling. A reviewer must identify every relevant base and fili, including repetitions, sukun, uncertain signs and word boundaries. Preserve unresolved signs explicitly rather than guessing.
4. **Classify what is visible.** Use separate labels for detached bodies, near-touch, overlapping bodies, apparent bridge, tail crossing, base-to-fili contact, ruling/damage, and unresolved contact. Record the letter components on both sides. A lower bowl and an upper hook may belong to the same multi-stroke letter.
5. **Measure conservatively.** Inspect original pixels, a documented enlargement and context together. Record image resolution, threshold sensitivity and compression/ink-spread risk. Normalize clearances and stroke widths to local body height when comparing scans. Pixel connectivity is a property of an image at a threshold, not a reconstruction of pen timing.
6. **Seek repetition and counterexamples.** Collect repeated instances from the same hand, preferably in more than one word and fili context. Record detached examples of the same pair as well as contacts. Compare other hands of an explicitly chosen style and period before making a broader claim. Do not pool all centuries or writers into one mandatory alphabet.
7. **Separate three decisions.** A specimen may establish visible contact; a group of specimens may support a writer-specific convention; a font designer may choose a usable interpretation. Each is recorded separately. Pen direction and lifts need explicit instructional evidence or a suitable writing demonstration.
8. **Test any eventual implementation.** Preserve letter identity and fili ownership, respect word boundaries, compare whole words and paragraphs, and check application activation. Engineering tests establish font behavior; they do not elevate an uncertain historical reading.

## Evidence states

| State | Meaning | Permitted claim |
|---|---|---|
| Lead | Catalogue or citation found; usable image not inspected | A source worth obtaining |
| Visual observation | Inspectable crop with provenance; reading may be uncertain | A described shape, gap or contact in this image |
| Identified occurrence | Complete word/base/fili reading is reviewed and exact location fixed | This named pair has this appearance in this occurrence |
| Repeated hand pattern | Multiple identified occurrences and counterexamples assessed | A bounded convention or preference of this hand |
| Corroborated style pattern | Independent hands of a defined style/period support it | A conditional style rule, with exceptions and sample coverage |
| Designed font interpretation | Explicit artistic choice with mechanical and reading tests | An original stylistic feature; historical attribution only to the extent independently supported |

Current reference observations remain at the visual-observation level with a prior project transcription. The Hameed candidate remains an unnamed visual observation. The existing four font joins belong to the designed-interpretation state. None should silently be promoted by adding more citations that reuse the same image.

## Priority gaps

The most valuable additions are well-provenanced, sufficiently detailed **complete Thaana pages with readable context**, and dependable readings of repeated contacts and detached controls. Better evidence about the strongest existing candidate is more valuable than dozens of uninspected catalogue hits. For all added material, the register should state exactly which pages were examined and whether the transcript and date were independently verified.

No newly authenticated pair rule is claimed by this audit. That is a statement about the reviewed evidence, not proof that traditional joining rules do not exist.

## Primary references checked in this pass

1. Cambridge University Press, [Christopher and Wilson, Vocabulary of the Maldivian Language](https://www.cambridge.org/core/journals/journal-of-the-royal-asiatic-society/article/abs/art-iiivocabulary-of-the-maldivian-language/AE588028148640246427FCAD6CFB85CC), DOI 10.1017/S0035869X00142613. Bibliographic record checked 29 December 2026.
2. Garrett Field, [Poetry for linguistic description: The Maldives inside and outside the Arabic cosmopolis in 1890](https://www.cambridge.org/core/journals/modern-asian-studies/article/poetry-for-linguistic-description-the-maldives-inside-and-outside-the-arabic-cosmopolis-in-1890/B794204AAD26BF17E191DE3646F28569), *Modern Asian Studies* 56(6), 2022, pp. 1951–1982. Introduction and Figure 3 discussion checked 29 December 2026.

## Project evidence rechecked

- A1: [Reference mapping](../../reference-source-mapping.json).
- A2: [Reference contact observations](../../reference-contact-observations.json).
- A3: [Original evidence index](../../source-evidence-index.json).
- A4: [Independent school-hand contact review](../../0.6/work/research_v06/ductus/ductus-independent-contact-review.md) and its [JSON measurements](../../0.6/work/research_v06/ductus/ductus-independent-contact-review.json).
- A5: [Figure provenance](../../0.6/work/research_v06/report/figure-provenance.json).
- A6: [Historical findings](../../0.6/work/research_v06/history/history-findings.md), [ductus evidence](../../0.6/work/research_v06/ductus/ductus-evidence-v06.json) and [historical spot check](../../historical-spot-check.json).
