# Evidence needed before extending handwritten joins

29 December 2026. The 0.8 engineering pilot is paused for manuscript research.
No 0.8 font or new Unicode-pair joining rule has been built.

## Current mismatch

The strongest archived static-contact specimen, Hassan Hameed's school-time
handwriting, shows a low tail-to-bowl meeting below two separately marked heads.
The existing four experimental font pairs instead connect Meemu's upper-left
shoulder to the next letter's upper area. These are different geometries.
Increasing the count of upper-shoulder bridges would not reproduce the observed
contact simply because it increased coverage.

The source page, date and letter identity are separate questions. Hameed
attributes the page to his school years; the 2024 directory is an upload date.
The right base is only tentatively Noonu and the left base is unconfirmed.
Neither the letters nor a permitted joining context can be inferred from the
fact that dark pixels touch. A static image cannot recover pen lifts.

The previous engineering audit also tested moving the Meemu endpoint alone to
its lower terminal. That creates steep rises and three rightward reversals
against the unchanged receiver geometry. A sound contextual design would have
to consider both letters and their marks, not move a single anchor blindly.

## Admission record for a future observed pair

Record the source page and institution or writer, provenance, reliable date
range, source dimensions and byte hash. Mark the complete word, its exact
Unicode text and fili, the two bases' bounding regions, and neighboring content.
Retain an uncropped page context as a research reference. Name the transcriber
or record that the transcription remains uncertain.

For each candidate, distinguish a visible contact, a tail passing under a
neighbor without touching, a small gap, and ambiguous pixels. Compare other
occurrences of the same bodies in the same hand. Record whether both letters
remain identifiable at native resolution. Exclude Arabic, Dhives Akuru,
numerals, page ruling and accidental ink before calling a group a Thaana pair.

Repeat occurrences can establish a writer-specific tendency. One occurrence
does not establish an alphabet-wide or cross-writer rule. If the historical
pair remains unconfirmed, retain its geometry as a design hypothesis; do not
silently assign it to a modern Unicode pair.

## Native-pixel inspector

`contact_inspector.py` accepts an original raster and a source-specific JSON
manifest. It validates the source hash and dimensions, chooses fixed dark seed
pixels within the annotated bodies, and compares 4- and 8-connected components
over a grayscale threshold sweep. It also reports the first connected threshold
and one shortest pixel path at that threshold. No resampling, smoothing,
dilation or closing is performed. Enlarged publication crops are not accepted
as substitutes for the native raster.

The first connected threshold is a sensitivity result, not evidence of pen
motion or a confidence probability. Path geometry and ROI-edge flags must be
reviewed with the full word. The sample manifest reproduces the previously
documented Hameed ROI/seeds and keeps the transcription null.

## Font translation after identification

Choose whether the observed effect belongs in contextual substitution, local
spacing, an actual two-letter ligature, or no font change. Preserve each base's
logical fili component. If outlines move or change, transform their attachment
anchors coherently; do not copy old anchors without checking the result.

A joined group should preserve recognizable heads, genuine counters and
separate fili. Context eligibility must explicitly include the observed marks,
neighboring letters and word position. Broaden eligibility only after examining
additional cases. Keep spaces, punctuation and the established control guards.

Review the same complete words and an unannotated paragraph at ordinary reading
size. Coverage counts describe implementation reach; they do not establish
typographic quality. Then validate actual default shaping, component anchors,
boundary controls, duplicate/missing marks, known ambiguous contexts and nearby
ink. Native Core Text and a Pages import/export are separate checks.

## Source records

- `research/0.6/work/research_v06/ductus/ductus-independent-contact-review.md`
- `research/0.6/work/research_v06/ductus/ductus-independent-contact-review.json`
- `research/0.6/work/research_v06/engineering/engineering-audit.md`
- `research/0.7/HANDWRITTEN-JOINING.md`
- https://hassanhameed.com/thaana-fonts/
- https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg

The existing-outline atlas under `research/0.8/engineering/` is a design inspection
artifact. It is neither a new release nor manuscript evidence, and its normal
versus `.hand` labels refer only to existing font glyphs.
