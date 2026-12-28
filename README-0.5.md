# Akuru Luma · 0.5

Font family: **Fili Manuscript**.

A standalone Unicode Thaana font based on Chopey's handwritten reference image. Its optional missing-fili rules are built into the font; a separate correction app is not needed to display supported completions. This revision prioritizes the original reference handwriting and improves the safety and outside spacing of the optional connection experiment. Prepared 28 December 2026.

## Download and preview

- [Installable TrueType font](FiliManuscript-Regular.ttf)
- [Webfont](FiliManuscript-Regular.woff2)
- [Offline playground](FiliManuscript-Playground.html) — download the HTML and open it locally.
- [Research report](research/Akuru-Luma-Handwriting-Research.pdf)
- [Version 0.5 notes](RELEASE-0.5.md)

### Optional connected style

The red circles mark **19 joined pairs** in the actual v0.5 font rendering: 18 added bridges and one existing touching junction. This specimen enables experimental `ss04`; the default reference style keeps it off.

![Akuru Luma v0.5 news specimen with 19 joined pairs circled](examples/news/Akuru-Luma-Joins-Marked.png)

[Unmarked connected page](examples/news/Akuru-Luma-Joining-On.png) · [Default reference-style page](examples/news/Akuru-Luma-Mihaaru-Page.png) · [Examples and content notes](examples/README.md)

## New in 0.5: reference-first handwriting

The supplied photograph is the visual authority. The reviewed adjacent-letter samples retain separate ink, so this revision does **not** add more physical joins or import an official typeface style. The four existing connections remain experiments. Nearest endpoints are not evidence of pen ductus: the reviewed ULapps tutorial starts Meemu near its upper-left shoulder and ends through its lower-left tail, which does not authenticate our upper-left bridge.

The default/reference setting uses the existing contextual outlines and measured optical spacing, with connections off. The playground's first example is **Reference style** and resets it to that setting. Its text is a reading specimen, not a quotation from the photograph.

The optional connected style gains three bounded improvements:

- Guarded controls now include existing soft-hyphen and zero-width-space glyphs, with a tested fallback for unsupported glyphs. This is not a claim about every invisible Unicode character or every shaper.
- **3,143 outside-spacing contexts** recover measured ordinary-base/ligature spacing: 632 ordinary-to-ligature and 2,511 ligature-to-ordinary. Exactly one regular fili is required on both components and the ordinary neighbor. Missing, repeated, ambiguous or guarded contexts retain prior spacing; ligature-to-ligature edges are excluded.
- Per-pair evidence records distinguish design hypotheses, source observations and technical validation. No new traditional joining rule is claimed.

The 16 visual designs have 16 identical-outline internal eligibility copies: 32 ligature glyphs, **not 32 new designs**. Internal pair spacing stays fixed; new kerning acts only at outside edges.

## Optional connected handwriting

Enable **Connected handwriting (experimental)**, OpenType **`ss04`**, to connect these four selected pairs within words:

| Logical pair | Letters | Unicode sequence |
| --- | --- | --- |
| މނ | Meemu–Noonu | U+0789 U+0782 |
| މއ | Meemu–Alifu | U+0789 U+0787 |
| މގ | Meemu–Gaafu | U+0789 U+078E |
| މހ | Meemu–Haa | U+0789 U+0780 |

These are original **prototype stylistic rules**, chosen from this font's component geometry. They are not a universal traditional joining standard. Native calligraphic review remains part of refining the design.

There are **16 visual connected forms** covering the pairs' normal and contextual variants. Fourteen forms receive a short tapered stroke in the base-letter zone. The two forms with alternate Noonu already have touching ink, so they retain that junction without an extra stroke. Separate component anchors keep each letter's fili in place; internal caret positions are provided for supporting applications. Spaces and punctuation interrupt substitution. The explicit control policy includes soft hyphen, zero-width space, ZWNJ, ZWJ, LRM and RLM; reports identify the separately tested unmapped-control cases.

**`ss04` is off by default.** With it off, existing glyph outlines and metrics are unchanged and checked ordinary/smart shaping matches version 0.4. Turning it on can change local spacing because the selected pair becomes one ligature. Qualified outside edges recover measured spacing; internal pair spacing is fixed. Text stays in logical Unicode; copying and searching use the original characters. The playground's connected-style checkbox changes only a font-feature setting, without JavaScript text replacement.

The retained version 0.3 `kern` feature contains **9,089 fili-specific contexts across 102 consonant pairs**, with adjustments of **8–32 units per 1000-unit em**. Contextual handwriting alternates and smart-fili features work with the new selected connections.

The optional offline companion remains available for whole-word spelling review and explicitly applying changes to stored Unicode. Careful (`ss01`) and Explore (`ss02`) are still off until enabled in a compatible app; font suggestions change appearance, not saved characters.

## Start here

- **FiliManuscript-Handwriting-Sample.png** is the retained 0.2 outline/reference comparison. It is historical; the new connection proof is `validation/connected-ink-variants.png`.
- **FiliManuscript-Regular.ttf** is the installable font; family **Fili Manuscript**.
- **FiliManuscript-Regular.woff2** is the matching webfont.
- **FiliManuscript-Playground.html** embeds the font, spelling review and language data, with an unchecked **Connected handwriting (experimental)** option.
- **validation/connected-ink-variants.png** shows all 16 connected forms and highlights added ink in green.
- **validation/outer-spacing-proof.png** compares the reference setting with optional joins and their bounded outside spacing using the same font and Unicode.

On macOS, install the TTF with Font Book. Use a Unicode Thaana keyboard. The font is not a keyboard or a legacy-encoding converter. In an application that exposes OpenType stylistic sets, enable `ss04` or its named connected-handwriting option. Web text can use `font-feature-settings: "calt" 1, "ss04" 1`.

Open the HTML in a recent browser. Choose a reading and press **Apply reviewed changes** to insert real Unicode. Font suggestions only affect the drawing until applied. Copy uses actual text; Undo restores the last Apply while the text remains unchanged. The page works offline; compressed data needs browser DecompressionStream support.

## Visual revision

Local baseline correction, tighter spacing and source-derived fili placement bring this closer to the photograph. The enlarged word uses the corresponding source letterforms. Alternates preserve natural proportions; Baa and Thaa alternate counters were corrected. The remaining difference is smoother, more regular vector ink.

All 50 Thaana characters are present. Nineteen base letters and the fili use source-derived drawings; fifteen additional letters are derived with distinguishing dots. Five uncertain or absent source letters use adapted Noto structures: Gnaviyani, Daviyani, Taviyani, Chaviyani and Naa. There are 24 contextual alternate glyphs, mostly second source drawings, with optical variants where needed. See source/glyph-provenance.json.

This is a working design prototype. Native calligraphic review and a cleaner reference would help refine terminals and rare letters.

## Smart features

| Location | Feature | Behavior |
| --- | --- | --- |
| Font | calt | Contextual handwriting alternates |
| Font | kern | Default mark-aware optical spacing in selected pairs |
| Font | ss01 | Careful missing-fili and selected context suggestions |
| Font | ss02 | Broader Explore mode, including bare words |
| Font | ss03 | Hints for orphan or consecutive fili |
| Font | ss04 | Four selected experimental connected pair styles |
| Editor | Spelling review | Unlisted words and nearby alternatives for explicit selection |
| Editor | Fili review | Compatible readings using both neighbors, preserving typed fili |

Choose either ss01 or ss02. The optional modes ss01, ss02, ss03 and ss04 start off; ordinary kern and calt typography remain on in supporting renderers. Whole-word spelling review lives in the editor; font proofing checks mark structure. Unlisted words can be valid names or dialect forms, while errors that match a corpus word can go unflagged. No general grammar checking or linguistic accuracy claim is made.

The corpus has 94,916 retained spellings and 1,153,023 word pairs from Fili Lab 0.3. Font tables contain 144,739 Careful rules and 215,693 Explore rules; Explore includes Careful. Counts are input patterns, not accuracy scores. Opposing supported contexts abstain. Font context depends on a shared shaping run and application support.

## Detailed documentation

- source/README-Smart.md: font modes, coverage, compiler and context behavior.
- source/CONNECTED-HANDWRITING.md: selected pair design, component anchors and eligibility rules.
- source/editor/README.md: spelling review, candidate limits, build and editor validation.
- validation/VALIDATION-Smart.md: final smart-font release gate.
- validation/HISTORY.md and baseline-metadata.json: clearly labeled earlier evidence and the unchanged editor components.

Hash-identified v0.5 reports record smart regression, connection shaping, expanded boundaries, bounded outside spacing, appearance/default preservation and webfont parity. Outside-spacing checks include exact adjustments, transformed fili anchors, invalid-context abstention and connector/neighbor clearance. Earlier editor logic passed 100,524 checks; its spelling engine is unchanged. These are implementation checks, not a native-reader accuracy benchmark. Interactive browser and native-app interoperability were not tested in this environment.

## Rebuild

```sh
python prepare_sources.py
python -m pip install fonttools brotli
python source/rebuild.py --output-dir rebuilt
```

The repository packages the generated rules as `source/data/smart-rules.json.gz`. The preparation command restores their exact checked JSON bytes without changing the font.

The build imports the editable source/FiliManuscript-Outlines.ttx, applies source/apply_optical_kerning.py with the selected spacing data, adds the optional forms with source/apply_connections.py, then compiles smart-fili rules and generates TTF, WOFF2 and HTML. Use --font-only to skip the editor. The normal vector-master rebuild needs no photo or network access. Selected pair geometry is in source/data/connected-pairs.json. The compiler preserves calt and ss04 lookup dependencies after smart-fili restoration, then source/apply_connection_outer_kerning.py adds the fully marked eligibility copies and outside-edge positioning. It refuses unsupported FeatureVariations. The separate trace_reference.py records the original raster reconstruction and requires NumPy, SciPy and OpenCV. Its output is a 0.2 visual base still needing the spacing and smart compilation stages.

To reselect the geometric spacing contexts from the included raw outline base and corpus aggregate, run `python source/select_optical_kerning.py`. This optional selection step also needs Pillow and NumPy. A normal rebuild uses the already selected data and does not require these packages. The historical version 0.3 spacing gate is identified in validation/baseline-metadata.json; its original full report remains in the preserved development history. Current reports are validation/connections-shaping-validation.json, validation/connections-appearance-validation.json, validation/connection-boundary-validation.json and validation/connection-outer-kerning-validation.json.

Use lang="dv", logical Unicode order, RTL direction and appropriate isolation for mixed scripts. Start web text at line-height 1.3; tighter 1.1–1.15 resembles ordinary source text, but tall and repeated marks need checking.

## Credits

Retain LICENSE-Noto.txt and NOTICE.md. Noto-derived outlines use SIL OFL 1.1. Corpus tables carry additional CC BY / CC BY-SA notices. The reference's original lettering author has not been independently identified. Do not label the whole mixed font/code/data/reference bundle with only the Noto licence.


## Research and current visual proofs

The complete source-linked report is `research/Akuru-Luma-Handwriting-Research.pdf`; the editable Markdown and compact evidence records are beside it. The source index maps all S01-S24 and P01-P05 references.

The current photograph/font comparison and optional-connection spacing proof are in `examples/handwriting/`. The new A4 reference-style summary page is in `examples/news/`. See `examples/README.md` for content and reproduction limits. The small report crop is user-supplied material; the full photograph and external research artwork are excluded.
