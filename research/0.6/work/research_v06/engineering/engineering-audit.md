# v0.6 engineering: handwritten fit and connection audit

## Result and scope

The strongest measured improvements use the project’s existing source-derived forms and narrowly qualified spacing. No new physical connection has been authenticated or added. The canonical 0.5 font remains unchanged. The isolated **Fili Manuscript Research 06**, version **0.600**, is a research prototype with a separate family name.

The first broad experiment was rejected after its checks found neighboring ink contacts and internal-control bypass. The revised implementation uses an exact supported fili/neighborhood list. This distinction matters: success on the reference phrase does not establish that the same substitution is safe with every mark and neighbor.

## What the current bridges establish

The current `ss04` inventory has four Meemu-leading pairs, sixteen visual variants and sixteen identical-outline eligibility copies. Fourteen variants contain an added stroke; two retain an existing Noonu contact. Mechanical continuity, mark-to-ligature anchors and carets are already supplied by 0.5. Those technical properties do not establish the writer’s pen sequence.

Every bridge leaves the short upper-left Meemu shoulder. One reviewed teaching implementation, ULapps, starts Meemu there and exits through the long lower-left tail. That is evidence against describing the current shoulder bridge as a verified exit, though it does not define every writer’s practice. The original photograph is static and cannot determine ductus by itself. See `work/research_v05/history/ulapps-ductus-evidence.json` and the primary page linked there: https://www.ulapps.com/thaana-letters-writing/.

The recipe uses 42-unit ends, a 36-unit neck and a six-unit bend for every pair. Nine of the fourteen added bridges have a chord slope below fifteen degrees. Those are design parameters, not measured pen-pressure or handwriting rules. Moving only the Meemu endpoint to a lower own-ink terminal does not solve that problem: the measured counterfactual links become steep upward routes, and three head back toward the right. An appropriate receiving form and actual motion evidence would still be needed. No such path has been implemented.

## Why contextual fitting is the useful first step

The existing contextual selector chooses an alternate after a fixed eight-letter trigger class. It does not inspect the next base’s ink fit. The Noonu alternate extends to x=550 with advance 408, compared with x=473 for the normal Noonu at the same advance. Its right overhang therefore grows from 65 to 142 units. Normal Meemu followed by that alternate overlaps even with `ss04` off.

In the eight confidently mapped source pairs, all base ink is separated. The photographed Raa–Alifu gap is 0.226–0.288 of mean base height across the tested thresholds. In the corresponding current typed passage, Raa.hand–Alifu has only 9.434 units, or 0.035939 of mean base height. Reusing normal Raa raises that gap to 43.932 without changing advance. The preceding Haa–Raa gap becomes 59.034 units and remains separate. This is the most direct source-matched correction in the study.

The source raster is small. A nearest pixel-centre distance is not exact outline clearance. Subtracting the diagonal diameter of a unit pixel cell before normalization gives a deliberately conservative lower envelope of 0.113103 across the reviewed samples. Rounding down to 0.11 suggested a modest 24–32-unit minimum in the candidate geometry, rather than copying the photograph’s average spacing. This is a design hypothesis derived from a small sample, not a universal measurement for Thaana.

## Candidate measurements

All figures below use the unchanged 0.5 outlines at 1000 px per1000-unit em. Distances are between sampled ink-pixel centres, with roughly 1–2 units of raster uncertainty. `00`, `01`, `10`, `11` denote normal/hand forms of the first and second component. These are raw component combinations; not every one is reachable in a given calt context. An extra advance here is a geometric candidate, not a final rule for that combination.

| Pair | Variants | Current base gap | Extra advance to conservative floor |
| --- | --- | ---: | ---: |
| މނ | 00 | 11.180 | 20 |
| މނ | 01 | 0.000 | 98 |
| މނ | 10 | 25.060 | 6 |
| މނ | 11 | 0.000 | 60 |
| މއ | 00 | 0.000 | 32 |
| މއ | 01 | 0.000 | 34 |
| މއ | 10 | 28.302 | 0 |
| މއ | 11 | 28.284 | 0 |
| މގ | 00 | 66.000 | 0 |
| މގ | 01 | 58.189 | 0 |
| މގ | 10 | 81.908 | 0 |
| މގ | 11 | 82.377 | 0 |
| މހ | 00 | 43.829 | 0 |
| މހ | 01 | 68.242 | 0 |
| މހ | 10 | 59.000 | 0 |
| މހ | 11 | 75.007 | 0 |

Four raw combinations overlap: Meemu–Noonu01/11 and Meemu–Alifu00/01. Sixteen unchanged component advances therefore cannot be equated with sixteen separated outlines. The data also show why keeping the wide Noonu variant and merely adding space is undesirable as a first solution: normal Meemu would need 98 units to reach the proposed floor, whereas choosing normal Noonu needs 20.

## Exact prototype contexts

The final specification is in `work/prototype_v06/build-summary.json` and the exact feature fragments beside it. The main settings are calt and kern on, optional ss04 off.

1. `ހިރާއް`: when the old calt chose Raa.hand, use the existing normal Raa. This includes the known photographed passage.
2. Word-initial `މައި`: use existing Meemu.hand, which opens the overlap at unchanged advance. If the normal Meemu is retained, narrowly matched spacing adds 32 units with normal Alifu or 34 with Alifu.hand.
3. `މިނި` at word end or continuing as `މިނިސް`: use normal Noonu. Qualified normal-Noonu spacing adds 20 units after normal Meemu or 6 after Meemu.hand.
4. `މަން` with Meemu.hand and normal Noonu: add 6 units. This supports the existing project’s environment-ministry specimen without changing either selected outline.

No glyph is added or redrawn. `glyf`, `hmtx`, `cmap`, `GDEF`, `hhea` and `OS/2` are checked byte-for-byte against 0.5. Existing anchor records remain intact; the selected form’s own anchors position its fili. The positive adjustments change positioned advance, not the stored glyph metrics.

The same four `ss04` pairs remain optional experiments, off by default. Contextual choices can select a different pre-existing connected variant, but the bridge drawings are unchanged. Ordinary fitting adjustments do not run inside a ligature. Removing the optional feature is not necessary to preserve the default reference style; it must continue to be labelled experimental rather than a traditional joining standard.

## Why eligibility was narrowed

The archived first prototype tried the three source-form choices across all regular fili. Its focused gate reported 396 internal-control failures and 104 newly detected surrounding ink contacts. Examples included a lowered long-u fili on Raa touching a preceding upper fili, an altered Meemu shape contacting Baa, and shifted Noonu fili contacting a following mark. These are concrete reasons to reject an all-fili generalization.

`rejected-first-prototype/` preserves the original builder, metadata and failed report. The final builder adds explicit blocker guards at every internal position, reusing the 0.5 principle instead of assuming that an unmentioned control breaks a lookup. A separate reviewer confirmed the current clean Meemu–Alifu case and all four inserted soft-hyphen cases. The final focused report, not that small review or the archived failed run, determines the current test outcome.

## Required gates and limits

The prototype gate verifies actual HarfBuzz selection and positioned advances, all 121 fili pairs as changed-or-unchanged cases, exact mark attachment, supported and unsupported context boundaries, controls inside base–fili clusters, unchanged vocabulary samples, and selected surrounding ink. The smart regression gate checks the preserved context rules, conflict guards and representative typed-word behavior after lookup insertion. WOFF2 layout parity and the unchanged outline/metric tables are checked separately within the focused gate.

These are implementation checks for a bounded research build. They do not certify every application, every possible string or native handwriting quality. A broader release should expand only through additional exact marked-neighborhood evidence and its corresponding glyph/mark safety checks. No full original photograph or outside lettering artwork was copied into the prototype.

## Files

- `measure_connection_candidates.py`: reproducible read-only geometric study.
- `candidate-geometric-measurements.json`: source normalization, current pairs, existing-form alternatives and lower-terminal counterfactuals.
- `engineering-audit.json`: structured findings, evidence paths and prototype context list.
- `work/prototype_v06/`: reproducible builder, TTF/WOFF2, layout fragments, metadata and validation.

## Completed validation

The final TTF SHA256 is `e239306a8db5054df1d015720f96d3658ff47b293da0be8232dffa01953606c9`. Both current reports identify that hash.

- Focused shaping, boundaries, geometry and preservation: **38,645 passed, 0 failed**.
- Preserved smart-rule regression: **103,979 passed, 0 failed**.
- **15,588** cross-cluster comparisons found **zero new ink contacts** in the checked cases. The minimum changed base gap was **28.284 units**. Existing unqualified contacts remain; this is not a claim that every string is separate.
- **5,808** attachment checks, **3,000** unchanged-word comparisons, explicit internal-control tests and eight WOFF2 table-parity checks passed.

The all-fili matrix tests both the supported changes and unchanged unsupported contexts. It does not broaden the exact context list. The smart gate requires the complete preserved v0.5 source data in the shared project layout.
