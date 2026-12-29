# Akuru Luma · handwritten Thaana

**New research foundation, 29 December 2026:** [Handwritten Thaana: Evidence and Rules for Akuru Luma](research/0.8/Handwritten-Thaana-Joining-Paper.md) documents the inspected manuscripts/facsimiles, actual contact measurements and the criteria for future joins. [Research files and illustrations](research/0.8/). This is a research update; the released font remains 0.710. The four existing pairs remain experimental, and no new historical joining rule is claimed.

**Akuru joining is the focus of this update.** Version 0.710 refines four selected pair designs and adds a **Joined** family that requests its connections by default. Install the font, select it in your writing application, and type. The rules live inside the TTF; no helper app, extension or network service is required.

An application must apply OpenType shaping. **Apple Pages GUI remains unverified.** Browser and Core Text checks are separate from testing Pages itself. This is a research build with four experimental designs, not a universal Thaana joining system.

## Download and use

- **[AkuruLuma071Joined-Regular.ttf](fonts/0.7.1/AkuruLuma071Joined-Regular.ttf)** — select **Akuru Luma 071 Joined**. Connections are requested by default.
- [AkuruLuma071-Regular.ttf](fonts/0.7.1/AkuruLuma071-Regular.ttf) — select **Akuru Luma 071** for separate forms; optional `ss04` enables the refined joins.
- [Akuru-Luma-071-Pages-Test.rtf](examples/smart-font/Akuru-Luma-071-Pages-Test.rtf) — install both fonts, then open this editable comparison in Pages. It is a test fixture, not evidence of a passing Pages test.
- [Akuru-Luma-071-Joining.png](examples/smart-font/Akuru-Luma-071-Joining.png) — actual-font comparison of separate forms, previous joins and refined joins.
- [Akuru-Luma-071-Joining-Tester.html](examples/smart-font/Akuru-Luma-071-Joining-Tester.html) — optional offline comparison with the exact webfonts embedded. Download and open in a browser. This page is not required to use the font.

On a Mac, install the TTF through Font Book, reopen your writing application if necessary, select the new family and try:

```text
މަންޒަރު މިއަދު މަގު މީހުން
```

At 48 pt, switch the same text between **Akuru Luma 071** and **Akuru Luma 071 Joined**. If the application reports a missing font, resolve that first: a fallback font cannot demonstrate these features. [Apple's font-selection guide](https://support.apple.com/guide/pages/tane4dc5cd05/mac) explains changing and replacing the selected family.

## What changed

The old connections used nearly uniform short bridges. The new designs use curved, tapered junctions and pair-specific component spacing. The original standalone letter drawings remain intact. Component-specific fili anchors and caret positions follow the new internal spacing.

| Selected pair | Example | Design focus |
| --- | --- | --- |
| Meemu–Noonu | މަންޒަރު | Keep both heads readable and reduce a heavy junction. |
| Meemu–Alifu | މިއަދު | Preserve open space and avoid a second bulky contact. |
| Meemu–Gaafu | މަގު | Fit a curved, tapered transition to the pair. |
| Meemu–Haa | މީހުން | Retain Haa's angled body and fili attachment. |

Other pairs retain separate forms. The existing word-boundary guards remain. These are original typeface experiments; research has not established the pairs as mandatory traditional joins. The [joining study](research/0.7/HANDWRITTEN-JOINING.md) separates observed evidence from design choices.

![Actual-font joining comparison](examples/smart-font/Akuru-Luma-071-Joining.png)

## Automatic and optional behavior

| Behavior | Activation |
| --- | --- |
| Handwriting forms and normal spacing | Default contextual alternates and kerning in supporting apps. |
| Fili positioning | Marks you type attach to their logical letter or ligature component. |
| Selected akuru joining | Default in Joined; optional `ss04` in Regular. |
| Careful missing-fili suggestions | Optional `ss01`; existing supported contexts only. The separate 0.700 Careful family requests these by default. |
| Broader Explore suggestions | Optional `ss02`; select either Careful or Explore. |
| Structural fili warnings | Optional `ss03`, for certain orphan or consecutive marks. |
| Coloured fili | Optional `ss05`; colors all fili, including typed marks. |
| Shared numeral widths | Optional `tnum`; European and Arabic-Indic digits share a 560-unit cell. European digits were already equal-width in the older font. |

The font changes appearance, not saved Unicode. A suggested fili is not permanently inserted into the document. Copy, search and accessibility text still use the original input. This is not a general spelling or grammar checker, and it does not infer every vowel in bare words such as `ވދނ ސލމ`.

A TTF can contain OpenType substitution, positioning and color tables. The app decides which optional controls it exposes. Choosing Joined avoids a hidden stylistic-set menu for the main joining feature.

## Research, source and validation

- [Release notes](RELEASE-0.7.1.md)
- [Handwritten joining study](research/0.7/HANDWRITTEN-JOINING.md)
- [Recent smart-font research](research/0.7/SMART-FONTS-RESEARCH.md)
- [0.710 build and validation source](source/smart_v071/)
- [0.710 validation](fonts/0.7.1/validation.json): **19,057 checks passed, zero failed**, bound to the four final font hashes.
- [Component collision audit](fonts/0.7.1/collision-component-validation.json): 1,936 cases with no newly introduced collisions; earlier source-font overlaps can remain. [Neighbour review](fonts/0.7.1/collision-neighbour-review.json).
- [0.700 validation](fonts/0.7/validation.json): 28,358 focused checks passed; [byte-identical rebuild](fonts/0.7/reproducibility.json).
- [Native Mac workflow](.github/workflows/font-native-macos.yml) and [Core Text diagnostic](validation/native_coretext_v07.swift).

Mechanical checks are not a linguistic accuracy score, traditional-authenticity finding or Pages certification. Read the exact-font report and current workflow result for their scope.

## Other profiles and earlier versions

The separate 0.700 feature build is preserved: [Regular](fonts/0.7/AkuruLuma07-Regular.ttf), [Careful](fonts/0.7/AkuruLuma07Careful-Regular.ttf), [feature image](examples/smart-font/Akuru-Luma-07-Features.png) and [offline comparison](examples/smart-font/Akuru-Luma-07-Tester.html). Use 0.710 for the refined joining contours.

The root **Fili Manuscript Research 06** files remain the earlier build. See [the 0.6 guide](README-0.6.md), [news-summary specimen](research/0.6/output/akuru-luma-v06/Akuru-Luma-06-Mihaaru-Page.png), and [research bundle](research/0.6/README.md). The root **Fili Manuscript** files remain the 0.5 baseline, documented in [README-0.5.md](README-0.5.md).

## Provenance

Keep [NOTICE.md](NOTICE.md), [LICENSE-Noto.txt](LICENSE-Noto.txt), [research notices](research/0.6/NOTICE.md) and data attributions. Noto-derived outlines use SIL OFL 1.1; aggregate corpus data has additional CC BY / CC BY-SA notices. The reference lettering's original author has not been independently identified. This mixed bundle is not assigned a new blanket license.

No external typeface contours were imported for the new joins. Full source photographs, external manuscripts and raw news articles remain excluded. Earlier research contains small attributed details for analysis. `SHA256SUMS.txt` identifies the publication tree's file bytes.
