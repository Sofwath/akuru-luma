# Independent review: Hameed school hand and additional Academy hands

## Finding

**The Hameed school-hand image contains a strong static candidate for two Thaana base bodies contacting below their heads.** A nearby isolated occurrence of the same left-hand bowl-and-hook body materially strengthens this interpretation. It is more useful than merely observing a long stroke between unidentified shapes. The exact base pair remains unconfirmed, so this is not a new encoded joining rule.

## Source and coordinates

Primary author page: https://hassanhameed.com/thaana-fonts/  
Original image: https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg

The downloaded original is **1304 × 1600 px**, not the smaller browser thumbnail. The history agent's `hh-detail-600-600.png` is the original rectangle **[600,600,930,675]** enlarged exactly 4×. Coordinates below are `[left, top, right, bottom]` in the original image.

| Region | Original rectangle | Purpose |
|---|---|---|
| Candidate bodies | [742,635,806,657] | Apparent tail-to-bowl contact |
| Candidate with its marks | [734,613,812,662] | Two heads and two independent upper marks |
| Same-line isolated control | [664,613,701,662] | Similar left bowl-and-hook body ending separately |

The side-by-side diagnostic is `hh-isolated-versus-contact.png`. It uses nearest-neighbor enlargement so no interpolated curves are added. The candidate alone is `hh-candidate-native-pixels.png`.

## What is visible

The body on the right has a descending-left tail. Its lower arc meets the broad lower bowl of the body immediately on the left. In the isolated control, that left body has the same upper hook and lower bowl, but the bowl finishes with a small upward terminal of its own. In the candidate, the corresponding bowl flows into the right neighbor's descending stroke. The left body's upper hook is a separate stroke; that does not make its lower bowl another letter.

This is distinguishable from four common false positives:

- **Page ruling:** the contact is dark and curved; the faint ruled line is almost horizontal and has a different appearance.
- **Arabic:** the local group has Thaana-like slanted bodies with independent fili aligned above their respective heads. The page also contains obvious Arabic words, but this group is visually different.
- **Two strokes of one base:** there are two separately marked heads, and the same left body occurs on its own nearby.
- **Base-to-fili fusion:** the contact is in the lower body band. The circle and C-shaped mark above are separate from their bodies.

An original-pixel connectivity check was consistent with the visual reading: seed neighborhoods in the left bowl and right stem belong to the same eight-connected dark component at grayscale thresholds 110, 130, and 150. They fragment at stricter thresholds 70 and 90, as thin ink can. This check measures continuity in a JPEG image; it does not reveal whether the writer lifted the pen, touched an existing stroke, or drew the arc in one motion.

## Transcription and confidence

- **Two-base contact:** strong visual support.
- **Right base:** tentatively Noonu, medium confidence only.
- **Right upper mark:** tentatively sukun, medium-high confidence from its closed-circle form.
- **Left upper mark:** tentatively ebefili, medium-high confidence from its single C-shaped form.
- **Left base:** unconfirmed. No exact Unicode sequence is assigned.
- **Pen order, pen lifts, and permissible contexts:** not established by this static photograph.

The tentative names are research notes, not a production rule. A confident native reading of the complete word and corroborating occurrences should precede any pair-specific implementation. This specimen does not validate the existing Meemu upper-shoulder bridges: the visible contact is low in the body band and the right body is not confidently identified as Meemu.

## Seven additional Academy hands

I inspected the seven source overviews, the contact sheet, the supplied top details for Maryam Aboobakuru, Ukashath, and Zuhudha, and additional enlarged top regions of Ansar, Abdulla Jameel, Shiufa, and Siyama. **I did not identify a stronger exact-pair candidate in those inspected regions.**

The originals are approximately 940 px square, with only roughly 400–470 px devoted to the width of the handwritten page. Many individual heads therefore occupy only several pixels. Ruling coincides with several potential links; other long strokes are clear extensions of individual bodies. The various hands are useful evidence of spacing, relative slant, and stylistic diversity, but enlargement cannot recover exact strokes or a dependable pair inventory.

This is not a claim that these writers never join letters. It is a limit on what can be established from these supplied poster images without confident transcription or higher-resolution originals.

## Design consequence

Keep the Hameed control/candidate comparison as a static contact specimen and validation target. Do not promote it to a default pair permission, infer continuous pen movement, or add outlines based on an uncertain letter reading. No font or build files were changed in this review.
