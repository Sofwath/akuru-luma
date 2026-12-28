# Akuru Luma
## Handwriting, connections and the original reference

**Research and implementation report - version 0.5**  
Prepared for Chopey, 28 December 2026

The design target is the lettering in your original photograph: its pronounced slant, compact rhythm, tapered tails and particular fili positions. That image remains the visual authority for Akuru Luma. Official documents and other designers' work were examined to understand writing behavior and font engineering.

![The supplied photograph: an enlarged crop of the identified passage.](figures/reference-passage-photo.png)

![The same passage typed with Fili Manuscript 0.5, with the main reference style active.](figures/reference-passage-typed.png)

### Decisions made in this revision

- Keep the main handwriting style compact and unjoined, matching the inspected passage.
- Retain four optional connected pair designs as experiments, recording their evidence status.
- Improve spacing around eligible connected forms and guard audited control boundaries.
- Preserve the underlying Unicode text and the existing standalone smart-fili features.

This revision changes connection behavior and documentation. Ordinary letter outlines retain the existing source-based drawings. The present evidence does not justify calling the experimental bridges authenticated traditional forms.

<!-- PAGE -->

# 1. What the photograph shows

The source is a 1254 x 1254 photograph supplied by the user. Its lettering author, date and reproduction method have not been independently established. Inspection used the project's previously identified passage, ten mapped base-letter clusters and their fili. It did not attempt a fresh transcription of the whole page. [P01]

### Close spacing with small gaps

All eight adjacent base pairs inside the two mapped words remain separate at grayscale thresholds 90, 110, 132 and 150, using eight-connected pixel components. No dilation, smoothing or redraw was applied to these measurements. Some letters' horizontal bounding boxes overlap while their diagonal ink remains distinct. [P01]

| Pair in logical reading order | Separate at all thresholds | Nearest ink pixels at threshold 132 |
| --- | --- | --- |
| Dhaalu - Vaavu | Yes | 5.39 px |
| Vaavu - Haa | Yes | 4.12 px |
| Haa - Raa | Yes | 3.61 px |
| Raa - Alifu | Yes | 2.83 px |
| Alifu - Javiyani | Yes | 3.61 px |
| Javiyani - Gaafu | Yes | 6.40 px |
| Alifu - Noonu | Yes | 5.00 px |
| Noonu - Meemu | Yes | 4.24 px |

These are pixel-centre distances in a small photograph, not precise vector clearances. The useful result is stable separation. The Noonu-to-Meemu occurrence is the reverse of the experimental Meemu-to-Noonu pair; it cannot authenticate that experiment. [P01]

### Fili follow the slant

Eight upper marks sit 2-7 source pixels to the right of their base centres, with a median of 3.75 pixels. Two lower marks sit 4-5.5 pixels to the left, with a median of 4.75 pixels leftward. These support optical anchors for individual letters; they are too few to define a universal placement formula. [P01]

Four sampled Meemu forms also remain separate from the nearest base-like ink on their left. Each has a short upper end and a longer lower tail. A still photograph cannot show pen order or identify a natural exit terminal. The design should preserve this source's visible rhythm while keeping questions of pen movement explicit.

<!-- PAGE -->

# 2. What the wider research establishes

### Connected Thaana handwriting is a real practice

The Dhivehibahuge Academy distinguishes Reethi Thaana, Avas Thaana and Farumaa Thaana. Its 2024 Avas rubric explicitly evaluates letter connections together with consistent letter spacing. The 2025 rubric retains that criterion and scores word spacing separately. These establish connection quality as part of a recognized handwriting practice, without enumerating allowed pairs. [S01-S03]

The Academy's nine-page training scan contains individual forms, baseline relationships, variants and fili examples. Some handwritten prose is too soft for reliable full transcription. Inspected Avas competition submissions show different writers' slants, tails and density, but their resolution does not establish exact inputs for the four experimental joins. [S04-S05]

### Formation guidance informs the work

Hassan Hameed's first-person account of MV Vaadhoo distinguishes reduced spacing from touching and discusses optical proportions. It links a one-page handwriting sheet supplied by Mustafa Mohamed. The sheet illustrates isolated forms, a horizontal guide and fili. No safely extractable joining inventory was found; nuanced Dhivehi prose has not been fully translated here. [S06-S07]

### Ligatures have several meanings

Hussain Waheed's Roanu account describes designing a limited cursive inventory across the base-letter and fili zones. Its specimen lists thirteen forms under ligatures but gives no complete Unicode input and activation table. Those forms cannot all be counted as two-base connections. [S08-S09]

A public-playground test of Dhi Naaz supplied one exact observation: Noonu followed by Sukun renders a curved connection between the base and mark. Noonu with Abafili or Aabaafili keeps the mark separate in the comparison. This is designer-specific base-to-fili fusion; the corresponding cluster in the user's photograph is detached. No Dhi Naaz binary or outline was imported. [S10, P02]

### Handwriting does not depend on base-pair substitutions

Layout-table audits of first-party OFL releases of Hawwa, Haluvidhaa and Fiyuzu found Thaana mark positioning but no Thaana glyph references in GSUB. This describes those exact versions. It does not rule out geometric touching or ligatures elsewhere. Their outlines were not used in this revision. [S11-S13, P03]

The evidence distinguishes handwriting style, compact spacing, base-to-fili fusion and base-to-base joining. A larger ligature count is not evidence of closer fidelity to this photograph.

<!-- PAGE -->

# 3. Pen movement and historical evidence

### A connector needs a plausible pen path

ULapps reveals open centreline paths sequentially, providing illustrated stroke order rather than contour winding from filled font outlines. These observations apply to that particular teaching implementation. [S14]

| Letter | Strokes | Observed movement |
| --- | --- | --- |
| Haa | One | Upper right toward the lower-left tail |
| Noonu | One | Upper right toward the lower-left tail |
| Meemu | One | Upper-left shoulder, initially right/up, then lower-left tail |
| Gaafu | One | Upper right toward the lower-left tail |
| Alifu | Two | Both begin upper right; first ends lower right, second lower left |

Current Meemu bridges use an upper terminal chosen from this font's geometry. The tutorial raises a question about that choice: the nearest endpoint is not necessarily the pen's exit. It does not demonstrate connected pairs, and one tutorial cannot settle every convention. The bridges remain stylistic experiments with unverified ductus. [S14, P04]

### Historical terminology needs interpretation

Garrett Field's study of Naibu Thuhthu's 1890 writing manual reproduces original pages and explains continuous script in terms of absent word spaces. That phrase cannot establish continuous ink between consonants. Its grammatical and fili discussions do not supply a base-pair joining table. [S15]

An additional check examined the register on printed page 23 of Dhivehi Digest 48. The embedded image is 1050 x 719 pixels. Ruled lines intersect strokes, and some visibly joined passages appear Arabic; these were excluded. No exact Thaana base-and-fili sequence met the threshold for an authenticated new join. The requested Majlis archive PDF returned HTTP 403 and was not inspected. [S16, P05]

### Keep the scripts distinct

Unicode describes ordinary Thaana as right-to-left, with combining vowels and a non-cursive encoded model. This does not erase optional Avas handwriting. Dives Akuru is a separate left-to-right script with its own virama and conjunct behavior; those mechanisms do not supply Thaana joining rules. [S17-S18]

**Research limit:** no universal traditional pair-permission table was verified in the inspected sources. This is a bounded finding, not a claim that no calligrapher or teaching tradition holds further knowledge.

<!-- PAGE -->

# 4. Rules adopted for Akuru Luma

### The main style follows the photograph

The reference style keeps the slanted source-based forms, contextual alternates, mark-aware spacing and per-letter fili anchors. The connection switch starts off. Close spacing is judged from ink clearance rather than rectangular boxes. Upper and lower marks retain their optical relationship to the slant. [P01, P04]

| Pair | Logical codepoints | Status | Default |
| --- | --- | --- | --- |
| Meemu - Noonu | U+0789, U+0782 | Experimental | Off |
| Meemu - Alifu | U+0789, U+0787 | Experimental | Off |
| Meemu - Gaafu | U+0789, U+078E | Experimental | Off |
| Meemu - Haa | U+0789, U+0780 | Experimental | Off |

Traditional permission remains unverified for all four. There are sixteen visual designs covering the pairs and their normal/handwriting variants. Fourteen include an added tapered bridge; two alternate Noonu forms already touch and retain that junction. Version 0.5 adds internal eligibility copies for safe spacing, without introducing a new visible pair design. [P04]

### Evidence needed for an authenticated addition

A candidate record should identify exact letters and fili in logical Unicode order, word context, source and original-resolution crop. It should show deliberate continuous ink rather than a scan artefact, intersecting rule, flourish or accidental overlap. A pen demonstration should establish entry and exit where possible, and a native handwriting reviewer should confirm natural reading.

These are project acceptance criteria, not a published Maldivian standard. The resulting drawing still needs to fit the user's reference. A specimen from another designer establishes behavior without becoming an outline master for Akuru Luma.

### Boundaries remain meaningful

Spaces and punctuation separate words and phrases. Explicit controls are handled conservatively in the audited contexts, including zero-width space and soft hyphen. Line-break semantics and ink-joining permission are separate questions: preventing a line break does not authorize a bridge. The new guard policy is a bounded font-design decision. [S19, P04]

### Further work on handwriting fidelity

The next visual refinements should concentrate on taper, counters, baseline relationships, fili positions and the frequency of contextual alternates. Repeated letters should read as one writer's hand. More joins should follow exact examples and pen demonstrations, rather than a guessed global connection system.

<!-- PAGE -->

# 5. How the standalone font works

Text is stored as ordinary logical Unicode. A supporting renderer reads OpenType rules, selects glyphs and positions marks. These operations change appearance while retaining the source text. Microsoft leaves appropriate ligatures to the font designer; it does not prescribe a traditional Thaana pair table. [S20]

| Feature | Purpose in this font | Initial state |
| --- | --- | --- |
| calt | Contextual handwriting alternates | Normal shaping |
| kern | Mark-aware optical spacing, including eligible outer edges | Normal shaping |
| mark / mkmk | Attach and arrange fili | Normal shaping |
| ss01 | Careful supported missing-fili/context suggestions | Off |
| ss02 | Broader Explore suggestions | Off |
| ss03 | Hints for certain orphan/repeated fili cases | Off |
| ss04 | Four experimental connected pair designs | Off |

GSUB substitutes selected pairs. GPOS anchors attach marks to the resulting ligature's two components. In right-to-left text, the first logical component is the right-hand letter. Each retains its own fili anchors. GDEF includes an internal caret position for supporting applications; selection and cursor behavior remain application-dependent. [S21-S23]

OpenType cursive attachment can align designated entry and exit anchors, but it neither draws a bridge nor decides which pairs should join. This prototype uses bounded substitutions and component anchors, rather than a generic joining chain. [S21]

### What needs no separate correction app

Supported fili suggestions, contextual forms, spacing and optional connections are encoded inside the font. With the required feature enabled in a compatible application, these work without a companion app or network call. Applications expose stylistic-set controls differently. [S24, P04]

A font is not a general language spellchecker. The optional playground provides whole-word review and can explicitly apply a chosen correction to stored Unicode. Font-only suggestions change the drawing; they do not silently rewrite copied, searched or saved characters. Rule counts describe coverage, not measured linguistic accuracy. [P04]

### Using the build

Install **FiliManuscript-Regular.ttf** and select **Fili Manuscript** with a Unicode Thaana keyboard. The self-contained playground starts with the reference style. Enable **ss04** to inspect the experimental connections. Choose either Careful or Explore when testing supported fili suggestions, then inspect the source text before applying a linguistic correction. The matching WOFF2 is included for web use.

<!-- PAGE -->

# 6. What version 0.5 implements

### Guard audited break and format controls

The v0.4 audit found optional joins crossing U+200B ZERO WIDTH SPACE and U+00AD SOFT HYPHEN. New guards cover audited controls between components and immediately after a pair across fili. A control before a new valid pair does not disable that new pair. Existing mappings and an unsupported-glyph guard are used without changing the character map. This covers tested shaping behavior, not every invisible character in every application. [P04]

### Restore measured spacing at a pair's outer edge

Turning two letters into a ligature could previously remove a neighboring optical adjustment. The new helper permits selected ordinary-letter-to-ligature and ligature-to-ordinary spacing only when both pair components and the ordinary neighbor each have exactly one recognized fili. [P04]

GSUB first selects an internal fully-marked form with the same outline, advance and anchors as the original connected design. GPOS recognizes that eligibility and applies measured outer spacing. Sixteen internal copies mean thirty-two connected glyph records represent sixteen visible designs. Internal pair spacing stays part of the drawn geometry.

| Case | Version 0.5 treatment |
| --- | --- |
| Ordinary letter beside a fully marked selected pair | Included measured outer-spacing context applies |
| Missing or extra fili | No new outer-spacing adjustment |
| Ambiguous mark stream or guarded control | No new outer-spacing adjustment |
| Connected pair beside another connected pair | Existing spacing retained |
| Connection feature off | Ordinary/reference shaping retained |

There are **3,143 eligible outer-spacing contexts**: 632 before a pair and 2,511 after it. These count rules, not visual designs or historical permissions. The diagnostic specimen compares identical test strings at equal size in v0.4 and v0.5. [P04]

### Preserve fili and existing behavior

Copied ligatures receive the original two-component anchors and internal caret. Lookup insertion adjusts existing references. Positioning runs before mark attachment so each mark follows its component. Focused checks verify amounts, relative mark coordinates, negative contexts and added-stroke clearance. [P04]

The ordinary outlines are preserved. New behavior is restricted to the optional connected style and its audited contexts. This makes the change reviewable without changing the photographed style's core letter shapes.

<!-- PAGE -->

# 7. Validation and practical limits

These results belong to the final version 0.5 build, identified by its hash. They are engineering checks, not a native-reader handwriting score. [P04]

| Validation gate | Passed | Failed |
| --- | --- | --- |
| Smart-fili regression | 103,979 | 0 |
| Connection shaping and anchors | 19,934 | 0 |
| Appearance and preservation | 6,289 | 0 |
| Audited control boundaries | 34,226 | 0 |
| Bounded outer spacing | 429,546 | 0 |

**Final TTF SHA-256**  
`822231c0e70800c7b20ed38b7521cc15fe626d2d2d186d23ba78134acfc7ed8e`

The outer-spacing clearance gate checks conservative bounds for added bridges against neighboring bases and fili. It catches new connector-related collisions, without certifying every existing outline at every raster size. Proofs use the actual font through Raqm/HarfBuzz. Webfont parity is checked against the TTF.

### Provisional areas

- The small source photograph limits certainty about stroke edges and tiny counters.
- The four bridges have not received native calligraphic validation as traditional forms.
- Five rare or unclear letters retain earlier adapted Noto structures: Gnaviyani, Daviyani, Taviyani, Chaviyani and Naa. No new borrowed outlines are added.
- Current vector ink is smoother and more regular than the photographed ink, affecting the handwritten feel even when broad shapes match.
- Native macOS, iOS, Windows and design-application interoperability has not been certified here. Shaping and feature access still depend on the application.

All fifty Thaana characters are present. Nineteen base letters and eleven fili use source-derived drawings; fifteen additional dotted letters are derived; five are provisional structures named above. Twenty-four contextual alternates provide variation. These provenance counts should accompany public claims about fidelity. [P04]

### Package and credits

The release includes editable outlines, compiler, evidence metadata, shaping helpers, validation scripts/reports and proof renderers. Rebuilding uses the vector master and included data. The full photograph, third-party specimen screenshots and research font archives are excluded.

Retain the Noto OFL notice and separate corpus attributions. The mixed font/code/data/reference bundle is not covered by one blanket Noto license. The lettering author remains unidentified. The news-page specimen is an original summary based on Mihaaru, labeled accordingly. GitHub publication remains pending the existing integration's write access. [P04]

<!-- PAGE -->

# Sources and evidence register

Reviewed for this investigation on 28 December 2026. These sources inform the indicated findings; they are not substitute outline masters. Measurements and direct software observations are recorded separately as project evidence.

| ID | Primary source and inspected scope |
| --- | --- |
| S01 | [Academy: 2024 competition rules](https://www.dba.gov.mv/wp-content/uploads/2024/04/athuliyumugemubaaraathugeqavaidhu.pdf), printed p.2, Avas rubric. |
| S02 | [Academy: 2025 competition rules](https://www.dba.gov.mv/wp-content/uploads/2025/04/athuliyun-mubaraai-2025-12.4.2025.pdf), printed p.3, Avas rubric. |
| S03 | [Academy: 2026 rules](https://dba.gov.mv/wp-content/uploads/2026/09/Athuliyun-2026-gavaaidhu.pdf), category definitions and rubrics. |
| S04 | [Academy handwriting handbook](https://dba.gov.mv/wp-content/uploads/2026/09/Reethikoh-liyan-dhaskohdhey-kulaahuge-aimathee-foi-Thaana-aai-Naskhuliyun-1.pdf), nine PDF pages; some prose too soft to transcribe fully. |
| S05 | [Academy: Avas top-ten gallery](https://dba.gov.mv/22249), Abdulsamad Shareef, Hussain Shameem and Ali Shameem submissions. |
| S06 | [Hassan Hameed: MV Vaadhoo](https://hassanhameed.com/thaana-fonts/mv-vaadhoo-new-thaana-font/), first-person account of spacing and proportions. |
| S07 | [Guidance supplied by Mustafa Mohamed](https://hassanhameed.com/wp-content/uploads/2024/07/Thaana-liyumuge-baeh-hamathah.pdf), one-page six-item sheet linked by S06. |
| S08 | [Hussain Waheed: Crafting Roanu](https://kreatifbeats.com/2024/01/18/crafting-roanu-a-maldivian-script-typeface/), author's design account. |
| S09 | [Roanu specimen book](https://online.fliphtml5.com/igbye/bdrp/#p=10), printed p.8; exact substitution inputs unavailable. |
| S10 | [Akuru Type: Dhi Naaz](https://www.akurutype.com/fonts/dhinaaz), public interactive preview of known input; no binary inspection. |
| S11 | [Thaana Type Foundry: Hawwa](https://thaana.com/hawwa/), publisher description and OFL release. |
| S12 | [Thaana Type Foundry: Haluvidhaa](https://thaana.com/haluvidhaa/), publisher description and OFL release. |
| S13 | [Thaana Type Foundry: Fiyuzu](https://thaana.com/fiyuzu/), publisher description and OFL release. |
| S14 | [ULapps: Thaana Letters Writing Practice](https://www.ulapps.com/thaana-letters-writing/), five animations, open paths and sequence logic. |

<!-- PAGE -->

# Sources and evidence register, continued

| ID | Primary source and inspected scope |
| --- | --- |
| S15 | [Garrett Field, Modern Asian Studies](https://doi.org/10.1017/S0026749X21000603), 2022 study of the 1890 manual and spacing terminology. |
| S16 | [Dhivehi Digest 48, Novelty](https://books.novelty.com.mv/v2/downloads/dhivehidigest48.pdf), printed p.23 / PDF index 22. |
| S17 | [Unicode 17, chapter 13.1](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-13/), ordinary Thaana encoding. |
| S18 | [Unicode 17, chapter 15](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-15/), distinct Dives Akuru model. |
| S19 | [UAX #14, revision 55](https://www.unicode.org/reports/tr14/tr14-55.html), stable Unicode 17 line-breaking specification. |
| S20 | [Microsoft: OpenType Fonts for Thaana](https://learn.microsoft.com/en-us/typography/script-development/thaana), shaping and fili attachment. |
| S21 | [OpenType GPOS](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos), component order and cursive attachment. |
| S22 | [OpenType GSUB](https://learn.microsoft.com/en-us/typography/opentype/spec/gsub), substitutions and lookups. |
| S23 | [OpenType GDEF](https://learn.microsoft.com/en-us/typography/opentype/spec/gdef), glyph classes and caret data. |
| S24 | [OpenType stylistic sets](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt), optional ss01-ss20 behavior. |

### Project evidence included in the release

| ID | Evidence file or group |
| --- | --- |
| P01 | `research/reference-contact-observations.json`, mapping and contact audit script. |
| P02 | `research/additional-source-check.json`, playground inputs and observation limits. |
| P03 | `research/thaana-layout-summary.json`, audited release hashes and layout inventory. |
| P04 | `source/data/connected-pairs.json`, outer-spacing helper, provenance and final `validation/` reports. |
| P05 | `research/historical-spot-check.json`, register limitations and blocked Majlis status. |

### Interpretation limits

Blocked material, ruled-line intersections, Arabic passages, uncertain raster contacts and unverified glyph names did not become Thaana pair permissions. Official rubrics, specimens, first-person design accounts, software observations and project decisions remain distinct evidence classes. The inspected material does not exhaust Maldivian handwriting tradition.
