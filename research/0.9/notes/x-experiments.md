# Recent X-linked smart-font experiments

Research date: 30 December 2026. Scope: publicly indexed X posts, primary project repositories and author documentation. No complete live X feed or signed-in X search was available. Direct X pages generally failed to load. Original post URLs below were resolved from indexed links; where post text was read through a public index/mirror, that is identified. No third-party font code or executable demo was run, and no launch-film audio was fetched.

## Findings that matter for Akuru Luma

The recent wave is real: a cluster of launches on 21–28 December 2026 uses existing OpenType substitution, positioning and color tables in unusual ways. They demonstrate that a font can contain substantial finite rules and learned decisions compiled ahead of time. They do not show that an ordinary font can edit a document, learn continuously, obtain new data or guarantee support in every application.

For Akuru Luma, the useful transfer is to compile carefully bounded context into the TTF: natural join selection, mark placement, repeated-letter alternates, and optional visual diagnostics. These remain font-native at use time. A compiler or training process used while making a font does not imply a helper app is required when typing with it.

## 1. Tashkeel Kitab — strongest analogue for fili

**Date evidence:** Ali Fadel's launch post is dated 24 December 2026 at 16:13 UTC. The GitHub repository was created the same day. The currently inspected README describes v2.2, later than the smaller v1 advertised in the launch.

- Original X post: <https://x.com/alihfadel/status/2136133071757820114>
- Indexed post text actually read: <https://www.xitter.gq/alihfadel/status/2136133071757820114>
- Primary source: <https://github.com/ieasybooks/tashkeel-kitab>
- Primary README: <https://raw.githubusercontent.com/ieasybooks/tashkeel-kitab/main/README.md>

The project compiles Arabic word/context statistics and explicit grammar into GSUB before the base font's native joining and mark attachment. It protects manually typed marks and draws inferred vowels without inserting Unicode into the document. Current v2.2 reports 302,656 rules and a 10.50 MB TTF. Author-reported held-out Modern Standard Arabic results include 78.40% exact full-word accuracy; the 100% Quran result uses exact passage rules and is a different benchmark. None of those accuracy numbers was independently reproduced here.

**Transfer:** preserve typed fili as authoritative; gate suggestions by context; test unknown words and partial marking separately. Thaana requires its own data and linguistic review. An Arabic rule cannot be transplanted as a Dhivehi rule. A valid font file alone is not proof of Pages behavior.

## 2. Geist Auto / Geist Proof — visual correction versus proofing

**Date evidence:** both repositories were created on 23 December 2026. The indexed Geist Proof launch is dated 23 December UTC (24 December in the Japanese article that linked it).

- Original Proof post: <https://x.com/samschooler/status/2135760960820498847>
- Primary Auto source: <https://github.com/samschooler/geist-auto>
- Primary Proof source: <https://github.com/samschooler/geist-proof>
- READMEs: <https://raw.githubusercontent.com/samschooler/geist-auto/main/README.md> and <https://raw.githubusercontent.com/samschooler/geist-proof/main/README.md>

Auto changes displayed spelling with contextual substitutions while leaving underlying characters unchanged. Proof retains the letters and adds colored underlines; its Notes family draws proposed fixes beneath words. Proof compiles a dictionary, word tags, a decision tree and grammar passes into font lookups. The primary documentation explicitly describes line/run limits and the need to rebuild to add words.

Author-reported evaluation is narrower than the marketing phrase “Grammarly in a font”: on its development set, Proof finds 92% of spelling edits but 6.0% of grammar/wording edits, with 81% of marks overlapping an annotated edit. Thresholds were tuned on that development set. These are reported results, not our validation.

**Transfer:** an optional Akuru Luma Proof family could mark malformed fili or reviewed common errors. Keep ordinary handwritten text clean. Do not silently present a visual substitution as an actual spelling correction that survives copying.

## 3. Recall Type — a small personalized ruleset

**Date evidence:** repository created 24 December 2026. An author Reddit announcement on that date explicitly credits experiments seen on X; a specific original Recall X post was not independently resolved.

- Primary source: <https://github.com/ethanplusai/recall.ttf>
- Primary README: <https://raw.githubusercontent.com/ethanplusai/recall.ttf/main/README.md>

The builder extracts consistent wording preferences from sample text, then writes a small GSUB ruleset and COLR/CPAL underlines into a TTF. The example is 137 KB and supports up to 24 personal phrases. Learning takes place in the builder; a changed preference requires a new font. Matches are case-sensitive and can break at wrapping or formatting boundaries.

**Important distinction:** the font itself draws blue marks. The website's Auto-correct option uses its local writer to change actual text. The README explicitly says other applications keep the typed text unchanged. The readable custom table also makes selected preference pairs recoverable by anyone with the font.

**Transfer:** small, reviewed rulesets can be efficient and useful. Do not market font-only automatic editing or runtime learning.

## 4. Tokenizer Mono — finite state and color inside a font

**Date evidence:** primary author article dated 4 November 2026; repository created 1 November. This predates the December cluster.

- Primary article: <https://george.mand.is/2026/11/the-tokenizer-font/>
- Primary source: <https://github.com/georgemandis/tokenizer-mono>
- Primary README: <https://raw.githubusercontent.com/georgemandis/tokenizer-mono/main/README.md>

George Mandis compiles vocabulary matches and a small coloring state machine into contextual substitutions. COLR v0/CPAL draw colored boxes, with original letter outlines retained for monochrome fallback. Whole-word exceptions improve an approximate tokenizer; it is not an exact implementation of every tokenizer algorithm. The article and README explain that wrapped lines change the shaping context and can change boundaries.

**Transfer:** deterministic contextual alternate selection and color-coded diagnostics are practical mechanisms. Ship a legible monochrome fallback, and test after wrapping and export. Tokenizer highlighting itself does not help Thaana handwriting enough to prioritize it.

## 5. Furifont — reading aids through dictionary ligatures

**Date evidence:** repository created 12 October 2026. An indexed author post from @antfu7 is dated 15 October; its exact original post ID was not resolved.

- Primary source: <https://github.com/antfu/furifont>
- Primary README: <https://raw.githubusercontent.com/antfu/furifont/main/README.md>
- Author site: <https://furifont.antfu.me/>

Anthony Fu's builder draws Japanese readings into word glyphs and substitutes the longest matching dictionary entries. Unclear readings can remain unannotated. The underlying text stays plain. Variable editions coordinate annotation weight with the main text. The documentation warns that the font sees a shaped run rather than sentence meaning, and requires sufficient line spacing for the annotations.

**Transfer:** support useful local context and abstain when ambiguous. This is evidence for controlled reading aids, not evidence that bare Thaana words can always receive correct fili. Annotation metrics and line spacing matter as much as the substitution rules.

## 6. Stet — a house style as visual editorial marks

**Date evidence:** Every's public experiment page is dated 23 December 2026, owned by Jannik Jung.

- Primary public page: <https://frontier.every.to/experiments/stet-katepass-in-a-font>

Stet draws editorial markup and alternatives over unchanged plain text. The public page reports overlap with 40 of 52 edits on a rough test draft and explicitly distinguishes mechanical edits from meaning-dependent editing. Its public description is accessible; the full implementation, downloads and remaining write-up require sign-in and were not accessed.

**Transfer:** visual suggestions can be useful without pretending to change the document. A dedicated proofreading profile can expose reviewed local patterns. The small reported draft is not a general accuracy benchmark.

## 7. Poetry Kitab — a specialized finite-state checker

**Date evidence:** Ali Fadel's launch post is dated 25 December 2026. The repository was created on 24 December. The current README differs from the launch's earlier size/state counts.

- Original X post: <https://x.com/alihfadel/status/2136360511797186691>
- Indexed launch text read: <https://www.xitter.gq/alihfadel/status/2136360511797186691>
- Primary source: <https://github.com/ieasybooks/poetry-kitab>
- Primary README: <https://raw.githubusercontent.com/ieasybooks/poetry-kitab/main/README.md>

The font converts marked Arabic verse into hidden symbolic states, applies a finite-state meter recognizer, and draws a badge or warning. Current documentation describes a 385-state recognizer, 16 meters, and separate glyph/mark filtering passes. It expects specific writing conventions and vocalized input. It does not mutate text.

**Transfer:** a small structural recognizer is more realistic than a general language assistant inside a font. In Thaana, reviewed illegal-mark combinations or join eligibility could use a similar bounded approach. Arabic poetry rules themselves are not transferable to Thaana joins.

## 8. Neuron.ttf — recent computational boundary experiment

**Date evidence:** original post dated 28 December 2026 at 16:17 UTC; repository created 27 December.

- Original X thread: <https://x.com/maxbridgland/status/2137583641975029794>
- Indexed full thread read: <https://teapaw.org/maxbridgland/status/2137583641975029794>
- Primary source: <https://github.com/M4cs/Neuron.ttf>
- Author demos: <https://glyphs.maxbridgland.com/>

Max Bridgland compiles finite learned decisions and image-sampling state into OpenType tables; colored glyphs provide output pixels. Training happens offline. The font does not run PyTorch. The primary README documents a finite vocabulary, supplied noise characters, deterministic output, hand-authored composition rules and requirements for long unbroken shaping runs. JavaScript prepares input and playback in the convenient editor; separate script-free proofs distinguish this from font computation.

**Transfer:** offline training can produce executable lookup decisions. For Akuru Luma, compact local shaping rules are a better target than an image model. This project is a boundary demonstration, not evidence of normal Pages support. The repository grants no new public license, so study the ideas without copying its implementation into Akuru Luma.

## Earlier work that must not be described as a new ordinary-TTF capability

[llama.ttf](https://github.com/fuglede/llama.ttf) is the 2024 font-embedded language-model experiment. Its primary README requires a HarfBuzz build with Wasm support. It is not a feature available merely by installing a font in standard Pages. The GitHub repository was archived in January 2026 and points to Codeberg. It belongs in historical context, not the default Akuru Luma architecture.

## X discovery trail and limits

The Neuron author credits [Taylor McKnight's smart-font directory](https://taylor.fyi/smartfonts). Indexed December posts describe a directory of 58 examples, but the directory itself returned an access error here, so this review does not claim to have inspected all 58.

Other original X links resolved while researching the cluster:

- Shu Ding, Geist Mono Highlight: <https://x.com/shuding/status/2135014212271550877> — 21 December 2026 in indexed coverage.
- Paul Irish, ChromaType: <https://x.com/paul_irish/status/2135487413573328974> — 23 December in indexed coverage.

These direct X pages were inaccessible. Primary project documentation is the basis for technical conclusions. Third-party summaries and mirrors were used for discovery and post provenance, not as substitutes for the source code's capability limits.

## Recommended decision for Akuru Luma

Keep the main font focused on default natural joining, adaptive local forms and accurate typed-fili positioning. Add optional visual proofing in a clearly named profile. Treat inferred fili as a bounded, confidence-tested reading aid with typed-mark preservation and an abstention path. Compile decisions during development; do not require a runtime helper. Require actual Pages, Core Text and browser checks, plus wrapping/copy/export checks, before claiming portability. No recent source inspected establishes a universal “works in every app” guarantee.
