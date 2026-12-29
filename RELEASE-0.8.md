# Akuru Luma 0.800

29 December 2026 · experimental handwritten Thaana build

## Install

Download [AkuruLuma080-Regular.ttf](https://github.com/Sofwath/akuru-luma/raw/refs/heads/main/fonts/0.8/AkuruLuma080-Regular.ttf), install it, and select **Akuru Luma 080**. The four selected joins are requested by default through `calt` and `liga` in applications that apply OpenType shaping. No companion app is required.

[AkuruLuma080Separate-Regular.ttf](https://github.com/Sofwath/akuru-luma/raw/refs/heads/main/fonts/0.8/AkuruLuma080Separate-Regular.ttf) is the comparison profile: joins are off by default and available through optional `ss04`.

## Drawing changes

- Redraw the existing Meemu–Noonu, Meemu–Alifu, Meemu–Gaafu and Meemu–Haa pairs across sixteen input-form combinations.
- Move contacts from upper shoulders to lower terminals, preserving the recognizable upper heads.
- Coordinate both component terminals using 32 contextual component glyphs; retain standalone base-letter and fili outlines.
- Keep the prior pair advances, component placements, fili anchors and eligibility/boundary guards.
- Keep optional completion, proofing and colour features separate from default joining. Saved Unicode is unchanged.

The joins remain design hypotheses. No new historical joining rule or recovered pen movement is claimed. See [DESIGN.md](source/smart_v080/DESIGN.md), the [research paper](research/0.8/Handwritten-Thaana-Joining-Paper.md), and the [implementation review](research/0.8/implementation-review.md).

## Verification

The [exact-font validation report](fonts/0.8/validation.json) records **68,264 assertions passed and zero failed** using HarfBuzz 15.0.0. It includes 484 fully marked pair cases, default/optional/disabled routes, boundary checks, typed fili and component ownership, webfont parity, real-size continuity checks and byte-identical rebuilds of all four binaries.

Across 55,704 scoped ink comparisons, no new intersection was introduced. Existing source-font overlaps remain. Five existing intersections grow by one pixel at 1000 ppem; the report lists them. The neighbour sweep is bounded and is not an exhaustive proof for every possible word.

**Native macOS status:** the [candidate CI run](https://github.com/Sofwath/akuru-luma/actions/runs/52538451785) ended in failure after its job was cancelled before an assigned runner executed any steps. It produced no native report. Core Text remains unconfirmed for this build, and **Pages GUI is untested**. The diagnostic and workflow are included for a future run.

These checks establish mechanical properties of these binaries within their tested scope. They do not establish historical authenticity, linguistic accuracy or readability in every application.

## Specimens

- [Full A4 article](examples/news/v080/Akuru-Luma-080-A4-Article.png)
- [Full A4 article with joins marked](examples/news/v080/Akuru-Luma-080-A4-Joins-Marked.png)
- [Before / after](examples/smart-font/Akuru-Luma-080-Before-After.png)

The A4 page uses a 339-word original sample article with 34 marked joined body glyphs. It is not a reproduction of the Mihaaru article. Resolution: 2480 × 3508 pixels, 300 dpi.

## Binary identities

| File | SHA-256 |
| --- | --- |
| AkuruLuma080-Regular.ttf | `794b079b3e298b4e48e7be33d9c4c1bc61c5242628b9efbbb8732900e51d191e` |
| AkuruLuma080-Regular.woff2 | `770e682a4671ff2546a19a99dd58f9dd689b3bed52e8fbbbd5cbc5936407fe10` |
| AkuruLuma080Separate-Regular.ttf | `aa9e8efb43b88eb1f37ed4b17dcdac088c02fd359c87d2298a8f8d08d43bbefd` |
| AkuruLuma080Separate-Regular.woff2 | `12b9dc411df14069fd9590b72f4f1b4de327f7da52ef17bdf444b277dd78d0e4` |

Source input: `fonts/0.7.1/AkuruLuma071-Regular.ttf`, SHA-256 `8076d96c9afdae0a4aa9ac8a1c9f89aa8cf101177cf4ec0a484804e7a0cc0eb7`.

Keep the [license](LICENSE-Noto.txt) and [notices](NOTICE.md) with redistributed files.
