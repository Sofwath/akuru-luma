# Akuru Luma 0.800 implementation review

29 December 2026

## Decision and evidence boundary

The [handwritten Thaana working paper](Handwritten-Thaana-Joining-Paper.md) supports a measured, limited design experiment rather than a universal joining rule. Version 0.800 implements a lower-contact redesign of the **four existing experimental Meemu pairs**. It adds no historically authenticated Unicode-pair rule. Unresolved manuscript word readings and pen-motion inferences remain unresolved.

The published font is **Akuru Luma 080**. It requests the selected joins by default through guarded `calt` and `liga` routes. **Akuru Luma 080 Separate** keeps the same drawings available through optional `ss04`. The behavior lives in the font and does not require a companion app, although the host must support OpenType shaping.

## Implemented changes

Meemu–Noonu, Meemu–Alifu, Meemu–Gaafu and Meemu–Haa retain sixteen input-form combinations. The previous upper-shoulder bridges are replaced with contacts between lower terminal regions. Both components receive local contour edits; the upper heads remain recognizable and retain their source geometry outside the edited regions.

The 32 new contextual components are used only inside the selected ligatures. Standalone letter and fili outlines are unchanged. Pair advances, component placements and component-specific mark anchors keep the 0.710 fitting. The lower terminal of the contextual Meemu hand form is adjusted locally; the whole letter and its fili are not lifted.

An initial whole-component lift was rejected after enlarging existing mark overlaps. The final design uses the local terminal edit. The Gaafu contact was thickened after two pilot forms lost continuity under the 32 px half-coverage test. These are documented type-design decisions, not historical measurements. See the [drawing record](../../source/smart_v080/DESIGN.md), [parameters](../../source/smart_v080/design.py) and [compiled metadata](../../fonts/0.8/build-metadata.json).

## Mechanical verification

The final [validation report](../../fonts/0.8/validation.json) records **68,264 passing assertions and zero failures** with HarfBuzz 15.0.0. Its primary TTF hash is `794b079b3e298b4e48e7be33d9c4c1bc61c5242628b9efbbb8732900e51d191e`.

| Area | Recorded result |
| --- | --- |
| Marked pairs | 484 fully marked pair cases checked across default, optional and disabled routes. |
| Scope and controls | Four pairs and sixteen forms retained; boundary/control guards and unsupported-pair behavior checked. |
| Fili | Typed marks and logical component ownership retained. |
| Geometry | All sixteen pair bodies connected in the compiled-outline test; no artificial closed counter. |
| Small sizes | Half-coverage continuity assertions passed at 24 and 32 px under the recorded raster conditions. |
| Collision audit | 55,704 scoped comparisons; no new intersections. |
| Binary reproducibility | All four final TTF/WOFF2 files rebuilt byte-identically. |

Existing source-font overlaps remain. Five existing intersections increased by one raster pixel at 1000 ppem. The report explicitly lists these cases. The neighbour sweep uses fixed internal mark patterns with neighbouring letters/fili; it is not the full Cartesian product of every possible three-mark combination or every word. Mechanical success is not a reading-quality score.

The [geometry image](../../fonts/0.8/proofs/low-contact-geometry.png) visualizes actual compiled contours. The [A4 specimen](../../examples/news/v080/Akuru-Luma-080-A4-Article.png) and its [marked counterpart](../../examples/news/v080/Akuru-Luma-080-A4-Joins-Marked.png) use a 339-word original sample article with 34 joined body glyphs. The text is not the full Mihaaru article, and the specimen is not evidence of testing in Pages.

## Native macOS status

The [0.800 candidate CI run](https://github.com/Sofwath/akuru-luma/actions/runs/52538451785) for commit `7509f3165b1cbbc3e5e02f2e461177ddc8168d66` finished with workflow conclusion `failure`. Its [sole job](https://github.com/Sofwath/akuru-luma/actions/runs/52538451785/job/162549701883) was cancelled without an assigned runner (`runner_id: 0`) and with an empty step list. No artifact or native test report was produced. The API did not establish why a runner was unavailable.

Therefore **native Core Text verification is unconfirmed**, not failed on a font assertion. **Apple Pages GUI is untested.** The [native diagnostic](../../validation/native_coretext_v080.swift) and [workflow](../../.github/workflows/font-native-v080.yml) are included so this verification can be run when a macOS runner is available.

## Remaining work

Native application testing must check the selected family, default joins, cursor movement, selection, copying and export. Linguistic review must assess recognizable letter anatomy and acceptability to experienced Thaana readers. Broader joining rules require authenticated letter readings and repeated manuscript evidence before expanding the current pair inventory.

Optional missing-fili suggestions remain limited visual substitutions. The font does not infer arbitrary missing vowels, provide a general spelling checker or change the document's stored Unicode.
