# Smart font tester — 0.600

Download `Akuru-Luma-06-Smart-Font-Tester.html` and open the file in Safari or Chrome. It works offline and embeds the exact `Fili Manuscript Research 06` WOFF2, so font installation is not required for this test.

1. Start with **Missing final fili**, which types `ދިވެހ`.
2. Switch **Careful** on. The smart rendering should visually match `ދިވެހި`.
3. Switch **Off** to compare. Try the other examples or type your own text.
4. Use **Explore bare words** for the broader optional set. It can leave ambiguous or unsupported input unchanged.

The **My Pages example** preset preserves the user's exact input, `ވދނ  ސލމ` (including the non-breaking space). The final 0.600 font has no matching Careful/Explore input rule for these words. HarfBuzz checks found the input unchanged in all three modes; this preset is therefore an explicit negative example, not a promise of automatic completion.

Both panes receive identical Unicode text. JavaScript changes only the text supplied to the renderer, example selection and CSS feature flags; it does not add, remove or substitute fili in either output. The separate expected-display label is explicitly a reference, not the smart output. Copying either preview retains the input text.

The ordinary pane disables all `ss01`–`ss04` sets. The smart pane selects either `ss01` (Careful) or `ss02` (Explore), with independent `ss03` (proofing hints) and `ss04` (experimental joins). Both retain `kern`, `calt`, `mark` and `mkmk`. These are display features, not saved-text correction or a complete spelling checker.

The font remains the unmodified, validated research binary:

- Family: **Fili Manuscript Research 06**
- Version: **0.600**
- WOFF2 SHA-256: `b19a028486850c06009554f045633d62c03f3bbff6cd730b5fa21d1e0ba0bbd8`
- Source: `../../research/0.6/work/prototype_v06/FiliManuscriptResearch06-Regular.woff2`

Existing font and data notices at the repository root and in `research/0.6/` continue to apply. This page is a browser test, not a claim of native Apple Pages compatibility.
