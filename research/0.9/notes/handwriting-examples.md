# Smart handwriting precedents for Akuru Luma

Research date: 30 December 2026. This note records creator documentation and source repositories. It proposes work; it does not change the released font.

## Scope and access

The search targeted recent handwriting-font work and X/Twitter mentions, then checked mechanisms against the creators' documentation. Searches for the selected families did not yield an independently readable original X post with a reliable post date. Therefore the dates below identify the underlying work or documentation, not a verified Twitter trend. Social mirrors and secondary articles were discovery leads only. This is not an exhaustive survey of X.

The existing [Thaana working paper](../../0.8/Handwritten-Thaana-Joining-Paper.md) remains the script-specific evidence. Latin and Arabic examples below demonstrate engineering approaches; their linguistic joining rules do not transfer to Thaana.

## Seven useful examples

### 1. Rando Sans — recent contextual variation, 24 February 2026

Creator Beau Maher's [project account](https://engineering.ferocia.com.au/rando-sans-handwritten-fonts-and-why-random-doesnt-feel-random-446426ac91c1) is dated 24 February 2026. It describes cycling drawn variants with contextual substitutions instead of a runtime random choice. The implementation groups glyphs so alternates can advance together; the author reports 45 classes under seven broader groups. He also reports that experiments with `rand` produced repeated forms and disruptive rerendering in his test environment.

**Applicable lesson:** select among several intentionally drawn Thaana forms with stable contextual rules. Test repeated letters and repeated words. Treat this as deterministic variation, not a claim that the font generates fresh handwriting or remembers past typing. The behavior of the author's `rand` experiment is not a universal guarantee about every shaper.

**Reuse boundary:** mechanism reference only; no glyphs or code were copied.

### 2. Ivar Hand — a small alternate inventory, 2025

[Letters from Sweden's own page](https://lettersfromsweden.se/font/ivar-hand/) lists the font's year as 2025, with handwriting drawn in 2022 and font development in 2024. It says most letters have three alternatives, cycled through OpenType Contextual Alternates, with manual control when that feature is disabled.

**Applicable lesson:** a bounded set of convincing alternates can be useful without an enormous inventory. Akuru Luma could begin with three reviewed forms of frequently repeated letters, preserving each form's fili anchors and identity. This source does not establish compatibility with Pages or coverage of Thaana.

### 3. LiebeHeide Brush — alternates plus connections, 9 September 2025

[Ulrike Rausch's creator page](https://liebefonts.com/fonts/liebeheide-brush) describes a coordinated system of alternatives and ligatures. The [creator-linked distributor record](https://fonts.ilovetypography.com/fonts/liebefonts/liebeheide-brush) dates initial/current release to 9 September 2025 and lists contextual alternates, standard ligatures, several weights, a variable style, and TTF/OTF/webfont formats.

**Applicable lesson:** connections and shape alternatives should form one visual system. A longer exit stroke may require a different receiving form, rather than an added bridge between unchanged glyphs. Use it as an example of deliberate contextual design, not evidence for a particular Thaana pair or an automatically solved pen trajectory.

**Reuse boundary:** commercial designs; no outline extraction or font modification performed.

### 4. Playwrite — research-based connection models; released 2024, guide November 2025

The [creator repository](https://github.com/TypeTogether/Playwrite) documents eight lower-case variation groups and three upper-case groups combined with contextual alternates. Its master design space includes weight, slant, extension and stroke-speed axes. Pre-cursive, semi-connected and fully cursive styles have distinct constructions. The [November 2025 usage guide](https://www.typetogether.com/typehub/collections/primarium/installing-and-using-playwrite) identifies the initial release as 2024 and documents application-specific settings.

The guide distinguishes the broader engine from distributed country-model families. Do not imply that every Google Fonts download exposes all the master engine's axes and stylistic choices.

**Applicable lesson:** separate a researched handwriting model from the machinery that builds its fonts. Akuru Luma should have a clearly defined target hand, reviewed connection classes, contextual forms and reproducible build recipes. Its Thaana evidence must supply those classes. The source also demonstrates that an installable font can still encounter application-specific feature settings.

### 5. Shantell Sans — adjustable informality with documented limitations, 2023

The [artist's announcement](https://shantellmartin.art/news/shantell-sans-a-marker-style-font/) is dated March 2023. The [project site](https://shantellsans.com/) describes weight, italic, informality, bounce and spacing axes, plus static releases. The [source README](https://github.com/arrowtype/shantell-sans/blob/main/README.md) explains that irregular/bouncy styles cycle alternates using `rlig`. It also records specific Illustrator and Word activation limitations.

**Applicable lesson:** an adjustable handwriting style is technically separate from automatic letter joining. Future Akuru Luma axes could control a carefully drawn range of looseness or stroke weight. Keep a good static default so the useful design is accessible by family selection. Neither an arbitrary custom axis nor routing through `rlig` guarantees that every application exposes or applies it. This is older foundational work, not a new 2026 release.

### 6. Awami Preview B — current OpenType collision work, 13 October 2026

[Awami Preview B v0.900](https://github.com/silnrsi/font-awami/releases/tag/v0.900) is explicitly an OpenType preview for Nastaliq collision correction and kerning. GitHub's [release metadata](https://api.github.com/repos/silnrsi/font-awami/releases/tags/v0.900) reports publication on 13 October 2026 and `prerelease: true`. The notes acknowledge remaining collisions and limited success in Microsoft Word.

Stable [Awami Nastaliq v3.500](https://github.com/silnrsi/font-awami/releases/tag/v3.500), published 5 November 2026, remains the Graphite version; its notes point to the OpenType preview. The [stable feature page](https://software.sil.org/awami/features/) therefore must not be used to claim that the preview's OpenType behavior is Graphite-only, or that Graphite behavior works in Pages.

**Applicable lesson:** study how a large script project compiles collision and spacing knowledge into ordinary shaping. Use this as an engineering reference, not an Arabic joining template. Its authors' remaining-collision and app caveats argue for a bounded Thaana matrix of actual marked words, rather than a universal collision-free claim.

### 7. Playpen Sans — contextual variety without visual noise, December 2023

[TypeTogether's development article](https://archive.type-together.com/playpen-sans), dated December 2023, describes selecting up to seven versions of alphanumeric glyphs and using contextual rules to avoid consecutive identical shapes. It also describes occasional word-space variation. The team reduced an early design's excessive variation in angle, position and height because paragraph texture became distracting. The [current creator collection](https://www.typetogether.com/fonts/collections/playpen-sans) lists subsequent script families, but no Thaana family is claimed here.

**Applicable lesson:** compare whole paragraphs as well as enlarged letters. Controlled inconsistency can look handwritten; indiscriminate jitter can reduce readability. A first Akuru Luma experiment should vary selected outlines while retaining advances and carefully paired fili positions. Word-space variation is a later experiment, with layout and export stability checked independently. This is a relevant older foundation, not a recent invention.

## Proposed priorities for Akuru Luma

The following are design recommendations inferred from the precedents and the existing project, not implemented features.

| Priority | Proposed work | Why it helps | Admission condition |
| --- | --- | --- | --- |
| 1 | Coordinated contextual body forms | Makes adjacent akuru flow as a word, including attractive detached relationships | Whole marked words, recognizable heads, and reader review; no unverified pair expansion |
| 1 | Fili-aware spacing and variants | Keeps compact handwritten bodies while avoiding preventable mark crowding | Measure actual outlines and anchors across the selected contexts; record all residual overlaps |
| 2 | Three-form alternation for frequent letters | Reduces obvious repeated stamps in a paragraph | Deterministic shaping; no consecutive identical eligible variants; all forms retain correct mark ownership |
| 2 | Variation for joined pairs as a unit | Prevents one half of a ligature changing without the other | Matched contact geometry and component-specific mark anchors across every variant |
| 3 | Text and display tuning | Gives small paragraph text more usable fili clearance and preserves character at large sizes | Deliberately drawn masters or separate static profiles; evaluate at real reading sizes |
| 3 | Controlled weight/informality axes | Offers more expression without requiring a separate app | Useful static default; interpolate outlines and anchors together; validate intermediate values |
| Later | Subtle word-space variation or discretionary flourishes | Adds personality when useful | Paragraph review, line-break stability, boundary guards and easy off-state |

### How to define a successful next experiment

Use the same short marked word list and full A4 article in every comparison. Show separate proofs for body-form changes, default joins and alternate cycling so a subtle result is diagnosable. Keep the input text, sizes, raster settings and feature selections recorded. Add repeated letters, repeated words, punctuation, digits and mixed-script boundaries. Check all chosen fili combinations around the changed context.

For contextual variation, define repeatability as the same shaped run producing the same glyphs under the same inputs. Editing or changing a run boundary can legitimately change surrounding contextual choices; tests should measure this instead of claiming permanent per-character randomness. Avoid moving a base glyph without moving or reanchoring its marks. Do not sacrifice predictable cursor movement, copying, search or export to make a demo appear more lively.

Do not make decorative variation a reason to delay the user's main requirement: convincing akuru relationships. The current manuscript paper found that several attractive reference relationships remain detached. Better fitting and tailored terminals can improve handwriting character without forcing every adjacent pair into continuous ink.

### Optical size: a separate future design task

None of the examples above is cited as proof that its handwriting system automatically solves optical size. For Akuru Luma, an `opsz` axis would require intentional text/display design changes and tests of the host's optical-size behavior. It cannot be added merely as metadata and advertised as improved legibility. Static Text and Display families remain a practical comparison route if custom-axis or automatic optical sizing support is inconsistent.

## Evidence limits

No commercial font was downloaded or reverse-engineered. No referenced font was tested in Pages during this research. No source code was executed to establish the authors' claims. The existing released Akuru Luma font was not changed. The general mechanisms can guide implementation; none certifies Thaana authenticity or cross-application behavior.
