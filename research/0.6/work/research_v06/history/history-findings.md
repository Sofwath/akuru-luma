# Akuru Luma v0.6: additional historical handwriting evidence

Research date: 28 December 2026. Scope: new primary specimen pages and firsthand analyses beyond the v0.5 evidence index. No font files changed.

## Finding for implementation

**No new letter-pair joining rule is authenticated by this review.** Three distinct specimen pages are available, but their evidentiary strength differs: one author-attributed handwritten school page, one late-eighteenth-century manuscript facsimile, and one historical printed letter facsimile published in 1841. The last is a reproduction of handwriting, not a photograph of original ink. None provides stroke-by-stroke evidence of pen movement.

The school page has a promising apparent contact between adjacent Thaana bodies. Its exact letter sequence is uncertain, so it must remain a native-reader review candidate. Existing experimental joins should not be promoted because this candidate exists.

## H01 — Hassan Hameed's school handwriting

- Attribution: [Hassan Hameed, Thaana fonts](https://hassanhameed.com/thaana-fonts/), paragraph linking his school-time page.
- Image: [hh_handwriting.jpg](https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg).
- Local original: `hh_handwriting.jpg`, **1304 × 1600 pixels**. The earlier 815 × 1000 dimension belonged to a web display and must not be used for coordinates.
- Date: school-time according to the writer; no precise manuscript year established. The URL's 2024 upload directory is not the writing date.

This is a ruled-paper page in blue ink, with slanted Thaana and interspersed Arabic. Thaana body shapes and tails vary; detached upper and lower marks remain visibly distinct. The long connected Arabic words are excluded from Thaana joining evidence.

**Contact candidate:** original pixel box `[742, 635, 806, 657]` (left, top, right, bottom) contains an apparent continuous curved stroke between neighboring Thaana bodies. A circle-shaped upper mark and a C-shaped upper mark remain separately visible. The contextual inspection crop is `[600, 600, 930, 675]`, enlarged fourfold in `hh-detail-600-600.png`. Confidence: high that this is a useful contact candidate; insufficient for a named pair or a pen-order claim. No Unicode sequence is assigned.

## H02 — Hameed's 2000 conference paper

- Author's contextual attribution: same [Thaana fonts page](https://hassanhameed.com/thaana-fonts/).
- [Original linked PDF](https://hassanhameed.com/wp-content/uploads/2015/08/14-11-15...pdf), local `hameed2000.pdf`.
- Author identifies the paper as *Gabulhi Thaana: A challenge for information technology*, presented at the NCLHR Writers' Conference, Dharubaaruge, Malé, **19–20 July 2000**.
- 35 scanned PDF pages, printed pages 56–90. The 2015 PDF creation/upload date is not the conference date.

All 35 pages were visually screened. PDF pages 3, 8, and 23–29 were additionally inspected at 1800-pixel height. PDF page 8 / printed 63 / Figure 4 contains three style illustrations; the middle example is thin, slanted Thaana with long detached tails. Its hand and source date were not securely established, so it is not counted as another independent hand.

PDF pages 25–29 / printed 80–84 contain boxed letter, mark, and text comparisons. **No explicit joining instruction can be positively authenticated from this review of the scanned Dhivehi prose.** This is a reading limitation, not a claim that the paper has no relevant discussion. In particular, do not turn comparison boxes into modern spelling transformations or universal joining rules without native interpretation. The author's contextual note places its technical recommendations in the Apple GX/AAT era.

## H03 — Raadhavalhi C, page 2

- Original institutional essay: *Scripts of Maldives*, NCLHR, revised 2004; PDF page 5, Figure 5. [Institutional URL](https://www.qaumiyyath.gov.mv/docs/whitepapers/history/Scripts%20of%20Maldives.pdf) was unavailable during inspection; the [facsimile mirror](https://twothousandisles.com/wp-content/uploads/2017/09/scripts-of-maldives.pdf) was inspected through the web PDF viewer.
- Caption attributes the manuscript to the **late eighteenth century**, NCLHR Collection.
- Jost Gippert's [2024 primary scholarly analysis](https://www.degruyterbrill.com/document/doi/10.1515/9783111380544-002/pdf), PDF page 25 / printed 37 / Figure 15, identifies this as **Raadhavalhi C, page 2**. His Figure 15 is the same specimen, not a second hand. The bibliography attributes the 2004 essay to Naseema Mohamed in brackets.

In the 1191 × 1684 screenshot, the specimen occupies approximately `[288,111,907,1079]`. The hand is substantially more upright than the user's target photograph. Long black tails frequently extend under neighboring bodies while marks remain separate. Red Arabic names and numerals are mixed into the page; Gippert explicitly explains this mixture. Neither red Arabic connections nor Thaana underpassing tails authenticate a general Thaana bridge. No exact pair transcription was accepted.

## H04 — Christopher/Wilson, letter plate published in 1841

- [Publisher's bibliographic record](https://www.cambridge.org/core/journals/journal-of-the-royal-asiatic-society/article/abs/art-iiivocabulary-of-the-maldivian-language/AE588028148640246427FCAD6CFB85CC): W. Christopher and John Wilson, *Vocabulary of the Maldivian Language*, JRAS 6(11), January 1841, pp. 42–76; DOI `10.1017/S0035869X00142613`.
- [Accessible historical scan](https://www.hassanhameed.com/wp-content/uploads/2025/11/Wilson-VocabularyMaldivianLanguage-1841.pdf), local `christopher-wilson-1841.pdf`.
- **PDF page 2**, unnumbered plate between printed pages 44 and 45, caption *Maldivian Letter*.

The plate shows a third distinct historical specimen: slanted Thaana bodies, prominent downward-left tails, detached marks, and interspersed Arabic words. In the 732 × 1216 web screenshot, the writing occupies approximately `[62,177,670,1105]`. Many successive bodies remain visibly separated. The plate is useful for silhouette and rhythm, but it is a printed reproduction; its exact original writer, writing date, and reproduction fidelity are not established here. Publication in 1841 is the reliable date. No pair/mark transcription or new joining permission is accepted.

## Access and interpretation restrictions

- **MAHS / Kyoto manuscript viewer:** its published terms disallow its data as inputs to generative AI. No manuscript images from that collection were downloaded or used for this work.
- **National Archives of Maldives:** the catalogue returned HTTP 503; image-level joining evidence could not be inspected. Catalogue dates may describe an older original while the displayed document is a later Thaana transcription of Dhives Akuru. Keep those dates distinct.
- **Royal Asiatic Society:** the Alexander Johnston collection catalogue lists Maldivian primers, vocabularies, and letters, but no usable public image was obtained. This is a scan-access lead only.
- **Script identity:** Dhives Akuru, Arabic, and Thaana are distinct. A historical Maldives document is not automatically a Thaana specimen; mixed-script pages require separate treatment of each writing system.
- **Ductus:** a continuous-looking patch of ink may result from two strokes touching. Static photographs and printed facsimiles cannot establish whether a writer kept the pen down.
- **Distribution:** downloaded PDFs and inspection crops are research scratch material. No third-party outlines were extracted, modified, added to fonts, or prepared for public redistribution.

## Practical consequence

The additional evidence supports studying slant, tail reach, variable spacing, detached-mark placement, and script-specific contextual fit. It does not supply a new verified inventory of connectable Thaana pairs. The next decisive evidence would be a native identification of the H01 contact candidate together with a pen demonstration of the same letter-plus-fili sequence.

