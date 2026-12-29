# Smart fonts research and Akuru Luma 0.7 development brief

**Date: 29 December 2026**

**Scope:** standalone TrueType/OpenType features for handwritten Thaana.

**Status:** the 0.700 implementation is built and passed its focused HarfBuzz tests. The user subsequently made **akuru joining** the highest priority; the 0.710 work refines the existing four pair designs and adds a default-on Joined family. See the release notes and exact-font validation reports for the final tested scope. Apple Pages GUI remains a separate, unverified target.

## 1. What we are trying to improve

Akuru Luma should retain the informal handwritten character of the reference material. Its intelligence should help people read, inspect and set Thaana without replacing that character with a formal typeface. The user’s main priority is natural akuru joining, available simply by selecting the font in an ordinary application. The extra reading aids are secondary. The Joined family should activate its selected ligatures through default OpenType features without a companion app or hidden stylistic-set menu.

The recent experiments demonstrate several useful possibilities: visual annotations, contextual substitutions, color-coded text roles, and compiled language patterns. They also demonstrate why a font's displayed result can differ from the document's actual text. For this project, that distinction needs to be visible in the tester and clear in the documentation.

This report uses original project documentation as evidence of what their authors built. Their compatibility, performance and accuracy reports are not independent measurements of Akuru Luma. We should borrow ideas and engineering methods, while measuring our own font and respecting the licenses of any material actually reused.

## 2. What the recent projects demonstrate

### Geist Mono Highlight: classification inside shaping

Shu Ding's [Geist Mono Highlight](https://geist-mono-highlight.vercel.app/) assigns colors and different weights to code syntax. Its author describes a compressed model compiled into OpenType behavior, executed on the CPU while text is shaped. The page distinguishes ordinary line-level rendering from a cross-line preview whose layout uses JavaScript. It also acknowledges approximate predictions and context changes around line breaks.

The relevant idea for Thaana is to distinguish visual roles inside the font. Fili can have an optional learning treatment, and warnings can have a distinct appearance. This does not mean a font gains unrestricted language understanding. The font is distributed under [OFL](https://geist-mono-highlight.vercel.app/OFL.txt), and the model has a separate [MIT license](https://geist-mono-highlight.vercel.app/LICENSE-gpu-lexer.txt).

### Geist Proof and Geist Auto: annotation versus visual replacement

Sam Schooler's [Geist Proof](https://github.com/samschooler/geist-proof) draws warning lines and, in a companion font, small correction notes. Its documented pipeline combines word classifications, contextual rules and a learned decision tree. The author states that its grammar context does not cross shaping lines, unusual words can be flagged, and adding dictionary entries requires a rebuild. Its reported evaluation is specific to English and its chosen datasets.

[Geist Auto](https://github.com/samschooler/geist-auto) instead substitutes the displayed spelling through contextual alternates and word-level patterns. The source characters remain unchanged, and its optional highlight feature distinguishes the displayed fixes. These are two different product choices. For Akuru Luma, warnings and bounded suggestions are useful; a claim of comprehensive spelling correction would exceed the evidence. The projects document separate licenses for their base font and language data, which must be retained if reused.

### Geist GPT: precompiled completion

[Geist GPT](https://github.com/easonwong-de/Geist-GPT) displays likely continuations through GSUB rules compiled from phrases. The README distinguishes its font behavior from changing the text and provides a `calt` activation route. Its name should not be read as evidence that a frontier language model runs inside the font.

This supports a bounded approach to missing-fili suggestions: encode reviewed cases, identify unsupported cases, and allow the system to leave an ambiguous form alone. Its licensing is also instructive: MIT for code, OFL for font files, and separate attribution or share-alike terms for some source data. A project-level license does not automatically settle the provenance of every input.

### Smart Fonts: small features that can be combined

Blake Cyze's [Smart Fonts](https://github.com/blakecyze/smart-fonts) includes visual helpers for numeric charts, hex color samples, keyboard labels and selected text patterns. A mixer combines these behaviors. The author documents precedence between features, restrictions when text wraps, and dependence on the application supporting the relevant substitutions and color fonts. The repository uses OFL-1.1.

The lesson is modularity with explicit interaction rules. Joining, completion, proofing, color and number styles cannot be tested only in isolation. The project includes fonts called Geist Proof and Geist Markdown; these are separate from the similarly named Schooler and Daniel Fu projects, so research links must identify the author.

### Slop Sans: annotations without losing typography

[Slop Sans's design notes](https://github.com/context-dot-dev/slopsans/blob/main/DESIGN.md) describe contextual substitutions that underline selected English phrases, color layers with a monochrome fallback, and preservation of the underlying face's kerning and mark anchors. Its editor-level scoring uses additional measurements and, in some modes, separate classifiers. That scoring is not identical to the font's visible annotations.

For Thaana, preserving mark attachment when introducing annotated glyphs is essential. The other lesson is honest separation: if our tester changes CSS or measures a result, say so; if it inserts Unicode, do not present that as a standalone font feature. We do not need an authorship detector or an English-style scoring system in this release.

### ChromaType: a useful engineering model

[ChromaType](https://github.com/paulirish/chromatype) compiles syntax highlighting into existing TrueType fonts using GSUB, COLR and CPAL. Its author describes preserving original contours and positioning data, corpus checks, browser verification and performance measurements. Its reported results apply to its own fonts and test setup. Compiler code is Apache-2.0; bundled typefaces retain their own licenses.

The approach is relevant even though code highlighting is not our goal: preserve what already draws correctly, add a small layer of behavior, and verify real rendering. Counting substitutions or reporting thousands of passing synthetic checks cannot establish handwriting authenticity or linguistic accuracy by itself.

## 3. Standalone OpenType and other technologies

Ordinary OpenType fonts can substitute glyphs with GSUB, position them with GPOS, and use color tables to paint selected glyphs. The surrounding application still controls text storage, feature activation and layout. An installable `.ttf` can contain these capabilities; “TTF” does not imply a font is limited to static character pictures.

Some recent demonstrations are much more elaborate. [Moonotype](https://github.com/Cherry/moonotype) describes a Lua subset implemented through GSUB, explicitly without JavaScript or WebAssembly. [Shellvetica](https://eieio.games/shellvetica/) supplies its behavior as a font and its author presents a demonstration in Apple Pages. These establish possibilities, not a reason to embed a programming language in Akuru Luma or a guarantee that our existing feature path works in Pages.

The [HarfBuzz WebAssembly shaper](https://github.com/harfbuzz/harfbuzz/blob/main/docs/wasm-shaper.md) is different: a font supplies a program in a `Wasm` table, and an enabled, selected backend executes it. Its documentation leaves line breaking and drawing to the surrounding software. We should not rely on that backend for the normal Akuru installation.

[Graphite](https://graphite.sil.org/graphite_apps) also requires support from the host. SIL lists applications including Firefox and LibreOffice. That list does not establish Pages compatibility. Neither Graphite nor a custom Wasm backend is required for the improvements assigned here.

## 4. Limits that affect the product

### A displayed fili is not necessarily stored text

If the input is `ދިވެހ` and a rule makes it look like `ދިވެހި`, the final vowel mark has not thereby become a Unicode character in the document. Copying into a different font can reveal the original input. Search, accessibility output and exported text need separate inspection. A font-only suggestion cannot be advertised as permanently repairing a document.

The tester must preserve the exact input in both comparison panes. Expected examples can be shown separately and labelled, but must never replace the text used for the live comparison. The user should be able to inspect and copy the original text.

### Context is bounded by the application

Applications divide text into shaping runs. Font, language, direction, formatting and layout decisions can affect those boundaries. Several original projects explicitly report changes around wrapping or line breaks. Therefore a phrase that matches in one unbroken test string may fail when editing a paragraph. Test isolated words, normal spaces, nonbreaking spaces, punctuation and mixed Latin/Thaana text rather than assuming all boundaries behave alike.

### Appearance and semantics must remain separate

[Geist Markdown](https://github.com/Itsnotaka/geist-markdown) illustrates this clearly: its documentation lists drawn but non-clickable links, script coverage limits, and differences involving copied or accessible text. We should not import such complexity into ordinary Thaana reading. Similarly, a generated suggestion can be wrong even if its glyphs are perfectly positioned. A valid shaping result is not a linguistic endorsement.

### Handwritten character needs evidence

Contextual alternates can reduce obvious repetition, but mechanically shifting or stretching an outline does not establish an authentic historical form. New alternates should be compared with the handwriting reference and reviewed for legibility. Existing joining experiments must retain their experimental status unless evidence supports the specific pair and context. There is no basis here for claiming universal Thaana joining rules.

## 5. Assigned 0.7 scope

The first four items below were implemented in 0.700. The exact-font validation report records 28,358 checks passed and zero failed; this is mechanical validation, not a linguistic accuracy score or a Pages test. A clean rebuild was byte-identical. New handwriting variants were deferred. The subsequent joining work is documented in [HANDWRITTEN-JOINING.md](HANDWRITTEN-JOINING.md).

| Priority | Assigned improvement | Intended behavior | Main acceptance condition |
| --- | --- | --- | --- |
| P0 | Feature-label repair | Preserve useful labels for optional stylistic sets in the compiled font. | Inspect the compiled feature parameters and referenced names; do not equate a label fix with native compatibility. |
| P0 | Distinct Normal and Careful families | Normal keeps completion optional. A clearly named Careful companion activates the bounded Careful behavior through `calt`. | Verify each family's identity, default behavior, supported examples, unaffected controls and documented off path. |
| P1 | Fili focus, `ss05` | Color the fili as a reading aid while keeping the handwritten consonants. | Check all covered marks, attachment, monochrome behavior and interaction with completion. |
| P1 | Tabular figures | Offer equal-width digit forms for aligned numeric columns. | Measure all digits, mixed numerals and unaffected punctuation; confirm source characters remain unchanged. |
| Conditional | Handwriting variation | Introduce reviewed contextual alternatives only if they improve the actual specimen. | Native-reader and visual review plus mark/spacing regressions; otherwise defer. |

Fili focus colors **both typed and inferred fili**. It is not a marker of which vowels were generated. A future provenance display would need separate glyph handling and its own tests.

The [OpenType feature registry](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae#tag-calt) recommends contextual alternates as a normally active feature. Using it in the distinctly named Careful family reduces dependence on discovering a stylistic-set menu. It does not guarantee that every application enables it. The Normal family remains the everyday choice for users who want their input displayed without inferred vowels.

Tabular figures are a typographic option described by the [OpenType registry](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt#tag-tnum). We are not assigning automatic digit grouping, date interpretation or number rewriting. Those would introduce a separate set of ambiguities around identifiers and dates.

## 6. Pages and Core Text are separate verification targets

The earlier Pages instructions were not a native test. The reported failure remains evidence that the user experience needs improvement, not proof that Pages cannot support complex fonts. Apple's [Font Feature Registry](https://developer.apple.com/fonts/TrueType-Reference-Manual/RM09/AppendixF.html) maps Stylistic Alternatives to OpenType stylistic sets, but a documented mapping cannot establish what happened in one installed font and document.

There are three distinct questions: did the correct font load, did the engine apply the requested setting, and did Pages expose and retain that setting? A native Core Text comparison should load the exact build, record the font actually used in each run, and compare glyphs and positions with the feature off and on. [HarfBuzz documents a Core Text testing backend](https://harfbuzz.github.io/integration-coretext.html) that delegates shaping to Apple's engine on macOS. An ordinary Linux HarfBuzz run does not do this.

A passing Core Text result is still not a passing Pages interaction. Pages needs its own fresh-document test, font selection, typing, save/reopen and export check. Until those observations exist, release notes should say that Pages remains unverified. Distinct family names help avoid installed-version confusion but do not remove the need for that test.

## 7. Acceptance gates before release claims

1. **Build identity and integrity.** Record version, family, PostScript name and file hashes. Check that TTF and WOFF2 contain the intended features, feature names and glyph coverage. Keep the previous release available for comparison.

2. **Positive and negative language controls.** Recheck the known `ދިވެހ` example, fully typed `ދިވެހި`, supported middle-mark cases and unsupported words. Verify boundaries and confirm that completion does not duplicate marks or change correctly marked controls. Coverage counts must not be presented as accuracy scores.

3. **Feature interaction.** Check Normal versus Careful defaults, explicit features off, Careful plus Fili focus, proofing plus focus, experimental joins plus focus, and tabular figures in mixed text. Ensure processing order does not strand temporary glyphs or disable mark attachment.

4. **Visual integrity.** Compare the same specimen at body and display sizes, on light and dark backgrounds and in monochrome. Inspect clipping, line height, spacing, mark attachment and the original handwritten character. Any new outline needs specific visual review.

5. **Real editing and exports.** Confirm font loading in the actual browser, then type, delete and insert within words and across wraps. Compare DOM/input text with copied output. Check a real PDF or image export with the selected features; do not substitute prefilled expected text for a shaped result.

6. **Compatibility and performance.** Record exact browser and operating-system versions. Native Pages and Core Text observations must be labelled separately from browser and HarfBuzz results. Measure short input and a representative full paragraph, including cold load and repeated edits. A large rule set is acceptable only if the measured experience remains usable.

7. **Release wording and provenance.** Describe suggestions as visual and bounded. Include current limitations, activation instructions, tested environments and untested environments. Record the sources and licenses of any imported code, outlines or data. Do not announce a feature as shipped merely because its implementation was assigned.

## 8. What should follow

The next priority is the user’s requested joining design: refine visible junctions, preserve readable letter shapes and component-specific fili, and verify default activation in ordinary applications. After joining review, expand reviewed missing-fili coverage and improve contextual mark fit before attempting broad grammar inference. A larger Dhivehi dictionary is valuable only with reliable provenance, ambiguous-case handling and tests on text that was not used to select the rules. Additional handwriting forms need specimen evidence and reader feedback.

The proposed direction is a handwritten Thaana font with built-in learning aids, controlled suggestions and useful typography. The standard of success is that a person can install it, understand the selected mode, see a real improvement and know what the font has left unchanged in their document.
