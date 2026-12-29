# Making Akuru Luma a smarter handwritten Thaana font

## Research paper and next-build specification

**Research date:** 30 December 2026, Maldives time.  
**Current released font:** Akuru Luma 0.800.  
**Status:** Research, source inspection and measurement. The features proposed here have not been released.

## 1. The decision

The strongest next version of Akuru Luma should make the handwriting itself more convincing: choose better joins for the surrounding letters and fili, fit those marks more comfortably, and vary repeated forms in a controlled way. These improvements can be compiled into an ordinary OpenType/TrueType font and used without a companion app in applications that apply its layout features.

Recent smart-font experiments demonstrate more than decorative ligatures. Developers have compiled dictionaries, contextual classifications, finite-state procedures and decisions learned offline into font tables. Some fonts add reading aids or visual proofreading; others use these mechanisms for deliberately unusual image and text demonstrations. The useful lesson is that substantial decisions can be prepared during the build and executed by the normal text shaper. It does not follow that every font is an unrestricted language model or that it can edit a document's stored text. [1–10]

For Akuru Luma, the priorities are:

1. **Better akuru joins**, selected using neighbouring forms and actual typed fili.
2. **Measured mark and spacing adjustments**, including two joined pairs beside each other.
3. **Stable handwriting variation**, using reviewed drawings rather than arbitrary distortion.
4. **A more compact rule compiler**, with unchanged text and proven equivalent results.
5. **Optional reading and proofreading aids**, developed separately from the everyday handwriting behavior.

Optical-size drawings and variable axes are worthwhile later. Image generation, games and code highlighting demonstrate technical possibilities, but they do not address the user's main requirement: a Thaana page that looks close to real handwriting.

## 2. Research scope and evidence

This study reviewed publicly indexed X/Twitter-linked experiments, original project repositories, creator articles, foundry documentation and OpenType specifications. The newest verified launch cluster is from 21–28 December 2026. Older handwriting projects are included where their design methods are more directly relevant.

Direct access to X posts was inconsistent. Original post URLs were resolved where possible; several post texts were accessible through public indexes or mirrors. Technical claims were checked against the authors' own documentation or code. This is not an exhaustive review of a signed-in Twitter feed. The smart-font directory at `taylor.fyi/smartfonts` could not be inspected, so its full collection is not represented.

The review distinguishes four forms of evidence:

- **Author-reported behavior or accuracy**, which was read but not independently reproduced.
- **Inspected source mechanisms**, which explain how a feature is implemented.
- **Measurements of the actual Akuru Luma binary**, recorded with its hash and reproducible code.
- **Proposed Akuru Luma features**, which remain design and engineering work.

No third-party font outlines or implementation code were imported. Existing handwritten Thaana research remains the starting point for decisions about which letters may join. An impressive Arabic or Latin font does not establish a Thaana handwriting rule.

### Original X posts located

| Project | Launch or indexed post date | Original post |
| --- | --- | --- |
| Geist Mono Highlight | 21 December 2026 | https://x.com/shuding/status/2135014212271550877 |
| ChromaType | 23 December 2026 | https://x.com/paul_irish/status/2135487413573328974 |
| Geist Proof | 23 December 2026 UTC | https://x.com/samschooler/status/2135760960820498847 |
| Tashkeel Kitab | 24 December 2026 | https://x.com/alihfadel/status/2136133071757820114 |
| Poetry Kitab | 25 December 2026 | https://x.com/alihfadel/status/2136360511797186691 |
| Neuron.ttf | 28 December 2026 | https://x.com/maxbridgland/status/2137583641975029794 |

The first two posts were discovery leads. Their individual demos were not executed. Dates identify the public examples, not a claim that OpenType acquired new layout features on those dates. Further provenance and access notes are in `notes/x-experiments.md`.

## 3. Recent experiments and their useful lessons

### Tashkeel Kitab: the closest precedent for smart fili

Ali Fadel's Tashkeel Kitab performs Arabic diacritization through rules compiled into the font. The inspected v2.2 documentation describes 302,656 compiled rules, a 10.50 MB TTF and protection for manually supplied marks. Its author reports 78.40% exact full-word accuracy on held-out Modern Standard Arabic. The separate 100% Quran result uses exact passage rules and is not a general prediction result. These results were not reproduced here. [1]

For Akuru Luma, the important pattern is to protect typed fili, handle partially marked text, and leave uncertain cases alone. The Arabic data and rules cannot be transferred directly. Dhivehi suggestions need their own reviewed corpus, held-out documents, proper-name tests and accuracy measurements. A visible inferred fili remains a glyph-level display choice; copying the word does not automatically include that extra character.

### Geist Proof and Geist Auto: visual proofreading

Sam Schooler's projects use dictionaries, word tags and contextual decisions to display spelling or grammar annotations and visual replacements. The repositories describe a compiler that turns these decisions into substitutions. Their capabilities depend on a bounded rule set and the text available within a shaping run. The underlying characters remain unchanged. [2]

A Thaana proofing profile could mark narrowly defined structural issues. It should be optional: the main font's job is to preserve the user's writing and render it well. Broad grammar judgment requires a language-quality project, not merely more lookup entries.

### Recall.ttf: personal rules, with a crucial demo distinction

Recall packages a bounded set of personal writing preferences into a font. The standalone font can underline matching phrases. Its README explicitly separates that behavior from the demo writer's Auto-correct function, which uses JavaScript to change the actual text. New preferences require rebuilding the font. [3]

This is a useful precedent for small custom proofing sets, but it does not show that a font can learn new preferences while being used in Pages. It also does not establish font-only document correction. The built-in phrase data is readable by people who receive the file.

### Furifont: reading aids with an ambiguity policy

Anthony Fu's October 2026 project compiles Japanese dictionary readings into word ligatures with furigana or romaji annotations. The documentation discusses longest matches, alternate readings, ambiguity and line metrics. [4]

The transferable idea is a deliberately bounded reading aid: define what is known, distinguish alternative readings, and keep ambiguous words unchanged. For Thaana, annotations must be designed around fili and line height rather than copied from Japanese layouts.

### Tokenizer Mono: context classes and color

George Mandis's 4 November 2026 article describes approximate token-boundary visualization using contextual substitutions and color-font tables. It is a visualization of a selected tokenization model, not an exact representation of every model's tokenizer. [5]

This is useful evidence that a font can classify local patterns and display diagnostics without rewriting the source text. Akuru Luma already has color-mark support, so the next question is whether a diagnostic is useful and accurate, not whether colored glyphs can be added at all.

### Stet: editorial marks as a font behavior

Every's 23 December 2026 Stet experiment displays style-guide proofreading marks and suggested replacements through a font. The public article was reviewed; gated implementation material was not accessed. [6]

The lesson is to make the scope legible. A visual review mark can be helpful while still leaving the writer in control. A handwriting font should not silently imply that a displayed replacement is now the stored spelling.

### Poetry Kitab: structural recognition

Poetry Kitab recognizes the sixteen classical Arabic poetic meters using compiled finite-state logic. Its documentation separates structural recognition from general language understanding. [7]

For Akuru Luma, the general technique could support finite structural checks. It gives no evidence that Arabic meter rules or joining conventions apply to Thaana. The exact internal state count changed between retrieved snapshots, so this report does not use it as a benchmark.

### Neuron.ttf: learned decisions compiled offline

Max Bridgland's late-December experiment compiles finite decisions learned offline into OpenType substitutions and state glyphs. Colored glyph output supports text and image demonstrations. The source describes constrained vocabularies, supplied noise/input conventions and significant renderer requirements. It does not load PyTorch inside Pages. [8]

The useful principle is build-time learning: a model can help classify handwriting contexts, then a reviewed, finite result can be compiled into the font. Runtime model inference, arbitrary conversation and dependable drawing in every application are different claims. This experiment is a boundary demonstration, not the next useful feature for a Thaana body-text font.

### ChromaType and SmartFonts: reusable compilers

ChromaType and SmartFonts demonstrate modular compilation of syntax highlighting and other contextual display behaviors. Color glyphs and substitutions supply much of the visible result. [9, 10]

Their relevant engineering lesson is to separate rule data, compiler passes, rendering tests and preserved base-font behavior. Akuru Luma would benefit from a clearer compiler pipeline and reproducible comparisons more than from collecting unrelated visual tricks.

### A different category: llama.ttf

The older `llama.ttf` experiment requires a HarfBuzz build with its WebAssembly shaper enabled and selected. That is a special host dependency, unlike ordinary GSUB/GPOS processing. [11, 12]

It should not be used as evidence that an ordinary installed font can run an arbitrary model in Pages. Akuru Luma's core features should remain in the standard layout path.

## 4. Handwriting projects are the better design references

The newest technical stunt is not always the best reference for handwriting quality. Several creator-led projects show why convincing text needs both drawings and contextual selection.

- **Rando Sans, February 2026:** Beau Maher describes the difference between apparent handwriting variety and application-dependent random selection. Controlled variation and useful alternate drawings matter more than simply enabling randomness. [13]
- **Ivar Hand, 2025:** Letters from Sweden describes a handwriting family with multiple forms for most letters, selected contextually. The lesson is a coherent set of drawings, not unrestricted jitter. [14]
- **LiebeHeide Brush, 2025:** Coordinated alternates, ligatures and weights create a consistent hand. The whole word must remain believable as forms change. [15]
- **Playwrite, 2024 with later guidance:** TypeTogether connects regional handwriting research to contextual forms and a structured font-production system. This is a good methodological precedent for documenting Thaana evidence before expanding joins. [16]
- **Shantell Sans and Playpen Sans, 2023:** These older projects demonstrate variation and expressive controls while also documenting practical limits. Shantell provides named variation axes; Playpen's development discussion shows that too much disturbance can reduce usefulness. [17, 18]

Akuru Luma should use independently reviewed Thaana drawings, preserve the shared pen angle and rhythm of the reference, and judge complete paragraphs at normal reading sizes. Repeating one outline with small geometric distortions is not equivalent to collecting several natural handwritten forms.

### Awami's 2026 OpenType preview: a practical layout reference

SIL's **Awami Preview B 0.900**, dated 13 October 2026, is particularly relevant. It explores collision handling and kerning in OpenType. The tagged source uses precomputed outline slices, temporary glyph markers, finite substitutions for calculations, and final positioning adjustments. The stable 3.500 release remains the Graphite version. [19–21]

This shows a path to more sophisticated font-native fitting, but the preview documents remaining collisions and limited success in Microsoft Word. Its Arabic/Nastaliq design rules should not be transferred to Thaana. A sensible adaptation is much narrower: measure Thaana letter and fili shapes during the build, classify known conflicts, then compile a bounded choice of offsets or alternate forms.

## 5. What Akuru Luma already contains

The actual 0.800 TTF was inspected rather than inferred from its name. The font hash is:

`794b079b3e298b4e48e7be33d9c4c1bc61c5242628b9efbbb8732900e51d191e`

| Observation | Measured state | Meaning |
| --- | --- | --- |
| File size | 9,666,008 bytes | A substantial static font; file size alone does not establish slow rendering. |
| Glyphs | 875 | Existing marks, alternates and joined forms are already present. |
| Substitution table, GSUB | 9,430,016 bytes; 97.5585% of file | Rule-data organization is the main size opportunity. |
| Positioning table, GPOS | 151,588 bytes | Mark and spacing logic already exists. |
| Outline table | 63,050 bytes | Contour data is a small fraction of the file. |
| Substitution features | `calt`, `liga`, `ss01`–`ss05`, `tnum` | Joins, handwriting variation and optional aids are already implemented. |
| Positioning features | `kern`, `mark`, `mkmk` | Basic mark attachment is not a missing feature. |
| Hand alternates | 24 `.hand` glyphs | Some derive from photographed alternatives; others from optical transforms. |
| Color | COLR v0, 22 color glyphs, two palettes | The font already has an optional fili-color path. |
| Variable axes | None | An optical-size or handwriting axis requires new design work. |

These findings come from `notes/font080-inventory.json` and the inspected sources. The existing alternate trigger uses a simple class based on every third core-letter entry; it does not model how a pen naturally enters and leaves each letter. Existing contextual kerning already considers typed fili. Its extension around selected ligatures covers ordinary letters next to eligible ligatures, with exactly one regular fili per logical component and ordinary neighbour, but excludes ligature-to-ligature spacing. That is a coverage gap, not evidence that all such neighbours collide.

The four current join families remain **experimental Meemu–Noonu, Meemu–Alifu, Meemu–Gaafu and Meemu–Haa**. The 0.800 redraw did not authenticate a new historical pair rule. The present research should improve the engineering and guide further evidence gathering without changing that provenance claim.

### Shaping measurement

The audit measured the existing font using an original 89-word selective news summary and a fourfold repetition: 356 words in twenty paragraph shaping calls. This is separate from the 339-word A4 specimen.

| Sample | Mode | Warm median | Warm 95th percentile |
| --- | --- | --- | --- |
| 89 words | Default | 8.33 ms | 10.40 ms |
| 356 words | Default | 36.04 ms | 62.14 ms |
| 356 words | Optional structural warnings | 27.65 ms | 36.98 ms |

Environment: Linux x86-64, Python 3.12.16, uharfbuzz 0.57.0 and HarfBuzz 15.0.0; five warmups and fifty warm measurements per mode. Shared-host load and fixed test ordering limit the comparison. **The lower warning-mode number does not establish that warnings make the font faster.**

The timing covers buffer creation and shaping. It excludes bidirectional segmentation, line wrapping, painting, typing interaction, cold file loading and the Pages UI. It provides a local comparison baseline, not an application performance rating. Source and detailed results are included so a revised compiler can be measured on the same material.

## 6. Ranked build specification

### Priority 1: context-sensitive joins

Improve the four existing pair families before adding a large speculative joining inventory. For each eligible pair, evaluate its left and right neighbours, typed fili, terminal clearance and the shape of the proposed contact. Choose a reviewed joined form or a separate form when a join becomes cramped or misleading.

The font should carry these decisions under default contextual alternates and ligatures in its main family. The user should normally select the font and type. Optional styles may remain available, but the main benefit should not depend on finding a stylistic-set menu. OpenType recommends default contextual alternatives; application behavior still requires testing. [22, 23]

**Acceptance:** readable letter identities; mark ownership preserved for both logical components; spaces and controls respected; editing carets remain useful; marked and unmarked inputs checked; side-by-side complete pages show the intended difference. New pairs require documented source evidence and a fluent-reader review.

### Priority 2: fili-aware fitting

Keep existing attachment anchors, then extend measured fitting around joins. Start with the known gap: eligible ligature-to-ligature neighbours. Use bounded contextual offsets or alternate forms, with explicit limits on how far a mark may move from its owner. Treat line height and the surrounding word as part of the design.

This is **fitting the fili the user typed**, which is distinct from guessing a missing fili. GPOS supplies attachment and contextual positioning mechanisms; a font designer must still provide appropriate data and rules. [24]

**Acceptance:** no newly introduced scoped collisions, no detached or wrongly owned marks, sensible word spacing, and no clipping in tested export paths. Compare multiple sizes, because a mathematically nonintersecting outline can still look cramped after rasterization.

### Priority 3: stable natural variation

Create several independently reviewed forms for selected frequent letters; three forms is a practical initial design target, not a shipped count. Choose variants using adjacent shape classes and repeated-letter patterns. Keep a joined pair internally coordinated so its two halves do not look as though they were written with different pens.

Use deterministic context selection. Preserve advances initially, then introduce small spacing changes only if whole-page review supports them. Avoid promising identical choices across arbitrary formatting or line-break changes, since the available shaping context can change.

**Acceptance:** repeated words look less mechanical while remaining clearly the same letters; reopening unchanged text preserves its appearance in tested apps; paragraphs retain an even reading rhythm; the reference hand remains recognizable.

### Priority 4: a compact, measurable compiler

The current GSUB share justifies investigating shared classes, reusable contexts and compact state representations. It does not justify claiming a performance problem without measurements. Profile the large suggestion selectors separately from default handwriting rules.

Keep a corpus of expected glyph sequences and positions before changing compilation. Compare old and new outputs exactly where behavior is meant to remain identical. Record size, build time, shaping time and worst-case inputs. A smaller file with missed matches, changed mark ownership or slower editing is not a successful optimization.

**Acceptance:** equivalence on the preservation corpus; any intended differences documented; fewer redundant rules if attainable; no measured regression on repeated and independent samples. Quantitative gains must be reported only after they exist.

### Priority 5: optional proofing and reading aids

Begin with narrowly reviewed structural patterns, then study missing-fili suggestions using Dhivehi-specific data. Protect explicit marks. Prefer abstention on unknown words, names, competing readings and insufficient context. Hold out complete documents during evaluation so repeated material cannot inflate accuracy.

Report precision, recall, coverage and abstention separately. Evaluate fully unmarked and partially marked inputs independently. The current `ss05` colors typed marks as well, so distinguishing inferred from typed fili would require new glyph/provenance handling; it is not already supplied by that switch.

**Acceptance:** no overwrite of typed fili; transparent visual-only semantics; an evaluation corpus reviewed by fluent readers; optional activation; a usable monochrome presentation. Applying corrections to the stored text requires application-level editing, even when the font supplies useful spelling warnings.

### Later: text/display forms and variable axes

An optical-size design could keep small joins sturdy and marks open at body size while allowing finer forms in headings. It needs compatible masters and tested anchors. Adding an `opsz` label without those drawings does not create optical design. [25]

Useful static Text and Display instances would keep the benefit accessible when an app does not expose custom axes. A handwriting or joining-intensity axis is exploratory: only introduce it after the intermediate forms have been designed and tested, not as an arbitrary connector-length control.

## 7. What “standalone” should promise

| Capability | Font alone in a supporting app? | Boundary |
| --- | --- | --- |
| Choose a contextual letter shape | Yes | The app must apply the relevant shaping features. |
| Join selected letters | Yes | Only designed and supported contexts can be promised. |
| Position typed fili | Yes | Rules and anchors determine the available quality. |
| Show a bounded warning or suggestion | Yes | Matching context and feature activation can vary. |
| Permanently insert or correct characters | No | Glyph display does not edit the stored text. |
| Learn new preferences while typing | Not through ordinary static OpenType tables | A rebuilt font or external process would be required. |
| Guarantee identical results in every app | No | Hosts differ in shaping, feature controls and color support. |

TTF is a font container, not the opposite of a smart font. Akuru Luma already uses OpenType behavior inside a TTF. The useful goal is a normal installation with automatic core behavior in named, verified applications.

Pages must be tested directly. Apple documents ligature controls, so it is not correct to dismiss the app as incapable of smart typography. But documentation does not prove that this particular font's optional settings or complex rules behave correctly there. [26]

The 0.800 main-branch native workflow was checked: its macOS job was cancelled without executed test steps. An older workflow succeeded, but it tests earlier font versions and cannot certify 0.800. Native Core Text support therefore remains unconfirmed, and Pages GUI behavior remains untested. A Linux HarfBuzz result is not a substitute for either check.

## 8. Deliverables and release boundary

This research provides a ranked implementation direction, source-linked examples, an audit of the actual font, benchmark data and reproducible audit code. It does not add new joins, improve language accuracy, produce a new installable font or certify Pages support.

The next build should concentrate on Priority 1 and Priority 2, then introduce reviewed handwriting variation while preserving the existing separate-form comparison. A useful release proof is a full A4 article at reading size, the same article with activated joins marked, and a close comparison where a reader can point to a specific improvement. Font-only examples should be rendered from the actual binary.

The historical handwriting paper and this engineering study answer different questions. The former supplies evidence about handwritten forms; the latter explains how to compile selected behavior into a font and how to verify it. Both are needed before calling an expanded joining system faithful to handwritten Thaana.

## Primary sources

All sources were reviewed for this study on 30 December 2026. Repositories can change; tagged sources are used where available. Author accuracy claims are not independent evaluations.

1. **Tashkeel Kitab**, current README v2.2: https://github.com/ieasybooks/tashkeel-kitab
2. **Geist Proof / Geist Auto**: https://github.com/samschooler/geist-proof and https://github.com/samschooler/geist-auto
3. **Recall.ttf**, standalone font and writer distinction: https://github.com/ethanplusai/recall.ttf
4. **Furifont**: https://github.com/antfu/furifont
5. **Tokenizer Mono**, creator article: https://george.mand.is/2026/11/the-tokenizer-font/
6. **Stet**, public experiment article: https://frontier.every.to/experiments/stet-katepass-in-a-font
7. **Poetry Kitab**: https://github.com/ieasybooks/poetry-kitab
8. **Neuron.ttf**: https://github.com/M4cs/Neuron.ttf
9. **ChromaType**: https://github.com/paulirish/chromatype
10. **SmartFonts**: https://github.com/blakecyze/smart-fonts
11. **llama.ttf**: https://github.com/fuglede/llama.ttf
12. **HarfBuzz Wasm shaper**: https://github.com/harfbuzz/harfbuzz/blob/main/docs/wasm-shaper.md
13. **Rando Sans**, creator engineering article: https://engineering.ferocia.com.au/rando-sans-handwritten-fonts-and-why-random-doesnt-feel-random-446426ac91c1
14. **Ivar Hand**, foundry page: https://lettersfromsweden.se/font/ivar-hand/
15. **LiebeHeide Brush**, creator page: https://liebefonts.com/fonts/liebeheide-brush
16. **Playwrite**, project and source: https://github.com/TypeTogether/Playwrite
17. **Shantell Sans**, creator repository: https://github.com/arrowtype/shantell-sans
18. **Playpen Sans**, foundry account: https://archive.type-together.com/playpen-sans
19. **Awami Preview B 0.900**: https://github.com/silnrsi/font-awami/releases/tag/v0.900
20. **Awami 3.500**, stable release: https://github.com/silnrsi/font-awami/releases/tag/v3.500
21. **Awami tagged OpenType source**: https://github.com/silnrsi/font-awami/tree/v0.900/source/opentype
22. **OpenType contextual alternates**: https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae#tag-calt
23. **HarfBuzz default OpenType features**: https://harfbuzz.github.io/shaping-opentype-features.html
24. **OpenType GPOS specification**: https://learn.microsoft.com/en-us/typography/opentype/spec/gpos
25. **OpenType optical-size axis**: https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxistag_opsz
26. **Apple Pages ligature controls**: https://support.apple.com/en-mide/guide/pages/tanc87eaca89/mac

## Project evidence and reproducibility

- Audited repository state: https://github.com/Sofwath/akuru-luma/commit/5467190b6b3737369581dd18b753418c45749aff
- Font inventory: `notes/font080-inventory.json`.
- Shaping measurements: `notes/font080-shaping-benchmark.json`.
- Reproducible audit: `scripts/audit_font.py`.
- Detailed engineering analysis: `notes/engineering-audit.md`.
- Recent X-linked projects and provenance: `notes/x-experiments.md`.
- Handwriting design examples: `notes/handwriting-examples.md`.
- Historical Thaana study: `../0.8/Handwritten-Thaana-Joining-Paper.md`.
- Current-build native workflow: https://github.com/Sofwath/akuru-luma/actions/runs/52585162469
- Older-version workflow, not 0.800 certification: https://github.com/Sofwath/akuru-luma/actions/runs/52585162611

Reproduce the inventory and benchmark from the repository root with fontTools and uharfbuzz installed:

`python research/0.9/scripts/audit_font.py --benchmark --runs 50`

The research run used fontTools 4.61.1 and uharfbuzz 0.57.0. Benchmark dependency installation remained in the ignored build directory. All released font bytes were preserved.
