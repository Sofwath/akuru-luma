# Akuru Luma · handwritten Thaana

**[Download the latest approved font](https://github.com/Sofwath/akuru-luma/raw/refs/heads/main/fonts/latest/AkuruLuma-Regular.ttf)** · [Release history](https://github.com/Sofwath/akuru-luma/releases) · [Version and checksum](fonts/latest/)

Install **Akuru Luma 098** for version 0.980. The font supports 67 joining pairs. The 9 additions follow the low curves of the reference handwriting and activate in selected fili contexts. The A4 article marks 124 unchanged joins in teal, 60 redrawn joins in lilac and 11 new joins in gold. All 39 letter and 11 fili alternates remain available. Apple Pages remains unverified.

[A4 showcase](examples/news/v098/Akuru-Luma-098-Showcase-A4.png) · [Highlighted A4 article](examples/news/v098/Akuru-Luma-098-A4-Highlighted.png) · [Clean page](examples/news/v098/Akuru-Luma-098-A4.png) · [Full comparison](examples/news/v098/Akuru-Luma-097-vs-098.png) · [All 26 changes](examples/news/v098/Akuru-Luma-098-Joins.png) · [Design, build and tests](source/smart_v098/) · [Review of all 58 previous pairs](examples/news/v098/Akuru-Luma-098-Review.png)

For maintainers, build and test candidates separately. For an approved version, archive the versioned TTF, copy the same bytes to `fonts/latest/AkuruLuma-Regular.ttf`, update VERSION and RELEASE.md there, and run `sha256sum AkuruLuma-Regular.ttf VERSION RELEASE.md > SHA256SUMS` from that directory. Commit together on main. The release workflow checks the hashes and publishes the TTF with a constant asset name. Use a fresh version number for each release.

## Archived 0.800 documentation

**Version 0.800** redraws the four experimental Meemu joins with lower contacts and coordinated letter terminals. Select **Akuru Luma 080** to request those joins through the font's default OpenType features. The rules are inside the TTF; no helper app, extension or network service is required.

## Download and use

- **[AkuruLuma080-Regular.ttf](https://github.com/Sofwath/akuru-luma/raw/refs/heads/main/fonts/0.8/AkuruLuma080-Regular.ttf)** — install this font and select **Akuru Luma 080**. Selected joins are enabled by default in supporting applications.
- [AkuruLuma080Separate-Regular.ttf](https://github.com/Sofwath/akuru-luma/raw/refs/heads/main/fonts/0.8/AkuruLuma080Separate-Regular.ttf) — select **Akuru Luma 080 Separate** for a comparison without default joins. Optional `ss04` enables the same joined forms.
- [AkuruLuma080-Regular.woff2](https://github.com/Sofwath/akuru-luma/raw/refs/heads/main/fonts/0.8/AkuruLuma080-Regular.woff2) — webfont with the same default joining behavior.

On a Mac, install the TTF through Font Book, reopen Pages if necessary, and select **Akuru Luma 080**. Try this text at 48 pt:

```text
މަންޒަރު މިއަދު މަގު މީހުން
```

Install the Separate profile too and switch the same text between the two families to compare. Check the selected font name if they look identical. The application must apply OpenType shaping; default feature support can vary. **Pages GUI has not been verified.**

## See the actual font

- [A4 article PNG](examples/news/v080/Akuru-Luma-080-A4-Article.png)
- [A4 article with joins marked](examples/news/v080/Akuru-Luma-080-A4-Joins-Marked.png)
- [0.710 / 0.800 comparison](examples/smart-font/Akuru-Luma-080-Before-After.png)

The A4 specimen is a 339-word original Dhivehi sample article about the project, with 34 joined body glyphs identified in the marked version. It is not the full Mihaaru article. Both A4 PNGs are 2480 × 3508 pixels at 300 dpi.

![Akuru Luma 0.800 A4 article](examples/news/v080/Akuru-Luma-080-A4-Article.png)

## What changed

The earlier pair designs connected upper shoulders. The new drawings connect lower terminals while retaining separate upper heads. Both letter components receive local contour edits. The original standalone letters, typed fili, pair advances, component placements and mark anchors retain their 0.710 fitting. See the [drawing record](source/smart_v080/DESIGN.md) and [build metadata](fonts/0.8/build-metadata.json).

| Selected pair | Example | Scope |
| --- | --- | --- |
| Meemu–Noonu | މަންޒަރު | Existing experimental pair, redrawn contact. |
| Meemu–Alifu | މިއަދު | Existing experimental pair, redrawn contact. |
| Meemu–Gaafu | މަގު | Existing experimental pair, redrawn contact. |
| Meemu–Haa | މީހުން | Existing experimental pair, redrawn contact. |

The four pairs have sixteen input-form combinations. Other pairs retain separate forms, and existing boundary/control guards remain. These are original design experiments. The research did not authenticate any new historical Unicode-pair joining rule.

## Smart-font behavior

| Behavior | Activation |
| --- | --- |
| Selected akuru joins | Default `calt` / `liga` in **Akuru Luma 080**; optional `ss04` in **Akuru Luma 080 Separate**. |
| Fili positioning | Marks you type attach to their logical letter or ligature component. |
| Careful missing-fili suggestions | Existing limited contexts through optional `ss01`. |
| Broader Explore suggestions | Optional `ss02`; use either Careful or Explore. |
| Structural fili warnings | Optional `ss03` for certain orphan or consecutive marks. |
| Coloured fili | Optional `ss05`; includes typed marks. |
| Shared numeral widths | Optional `tnum`. |

The font changes appearance, not stored Unicode. A suggested fili is not permanently inserted into the document. This is not a general spelling or grammar checker and does not infer every vowel in bare words such as `ވދނ ސލމ`. Optional-feature controls depend on the application. The main joining feature does not require a stylistic-set menu when the default family is selected.

## Research and validation

- [Smart-font research, 30 December 2026](research/0.9/): recent X-linked experiments, handwriting design precedents, a measured audit of 0.800, and priorities for the next build. Research only; no 0.900 font release is claimed.
- [0.800 release notes](RELEASE-0.8.md)
- [Handwritten Thaana research paper](research/0.8/Handwritten-Thaana-Joining-Paper.md)
- [Implementation review](research/0.8/implementation-review.md)
- [Build and validation source](source/smart_v080/)
- [Hash-bound validation report](fonts/0.8/validation.json): **68,264 mechanical assertions passed, zero failed**, including 484 fully marked pair cases and byte-identical rebuilds of all four TTF/WOFF2 files.
- [Compiled-outline geometry proof](fonts/0.8/proofs/low-contact-geometry.png)
- [Native Core Text diagnostic](validation/native_coretext_v080.swift) and [macOS workflow](.github/workflows/font-native-v080.yml).

The scoped collision audit found no newly introduced intersections across 55,704 comparisons. Earlier source overlaps remain; five existing intersections grow by one raster pixel at 1000 ppem. This is not a guarantee for all strings, raster sizes or applications.

**0.800 native Core Text verification remains unconfirmed.** The [candidate workflow](https://github.com/Sofwath/akuru-luma/actions/runs/52538451785) failed after its macOS job was cancelled without an assigned runner or any executed steps. No native test report was produced. This is neither a passing Core Text result nor evidence of a failed font assertion. Pages GUI remains untested.

Mechanical checks are not a linguistic accuracy score, traditional-authenticity finding or readability certification.

## Earlier versions

The previous [0.710 release](RELEASE-0.7.1.md), [0.700 feature build](fonts/0.7/), [0.6 guide](README-0.6.md) and [0.5 guide](README-0.5.md) remain available. The root Fili Manuscript files are older builds; use the 0.800 download above for the 0.800 lower-contact joins.

## Provenance

Keep [NOTICE.md](NOTICE.md), [LICENSE-Noto.txt](LICENSE-Noto.txt), [research notices](research/0.6/NOTICE.md) and data attributions. Noto-derived outlines use SIL OFL 1.1; aggregate corpus data has additional CC BY / CC BY-SA notices. The reference lettering's original author has not been independently identified. This mixed bundle is not assigned a new blanket license.

No external typeface contours were imported for the new joins. Full source photographs, external manuscripts and raw news articles remain excluded. Earlier research contains small attributed details for analysis. `SHA256SUMS.txt` records publication file hashes.
