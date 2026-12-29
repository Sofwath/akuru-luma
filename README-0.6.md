# Akuru Luma · 0.6 research prototype

A handwritten Unicode Thaana font for Dhivehi, developed from Chopey's reference image. The latest build is **Fili Manuscript Research 06**, version **0.600**. It can be installed beside the earlier **Fili Manuscript** 0.5 font.

The font contains OpenType rules for contextual letter forms, fili positioning and selected spacing adjustments. Optional fili suggestions and proofing hints also live inside the font. They work through a compatible application's text renderer and affect appearance; they do not change the saved Unicode text or provide general spelling and grammar correction.

**This is a research prototype.** The four connected pair designs remain optional experiments. This revision does not establish new traditional joining rules, certify every application or claim native-reader accuracy.

## Download the latest font

- [Installable TTF — Fili Manuscript Research 06](FiliManuscriptResearch06-Regular.ttf)
- [Matching WOFF2 webfont](FiliManuscriptResearch06-Regular.woff2)
- [Smart-feature tester](examples/smart-font/Akuru-Luma-06-Smart-Font-Tester.html) — download the HTML and open it locally in Safari or Chrome; the current font is embedded.
- [Updated one-page news specimen](research/0.6/output/akuru-luma-v06/Akuru-Luma-06-Mihaaru-Page.png)
- [Interactive 0.5 / 0.6 comparison](research/0.6/output/akuru-luma-v06/Akuru-Luma-06-Comparison.html) — download the HTML and open it locally; both fonts are embedded.
- [Nine-page handwriting study](research/0.6/output/akuru-luma-v06/Akuru-Luma-06-Handwriting-Study.pdf)
- [Exact supported contexts and validation notes](research/0.6/work/prototype_v06/README.md)

The TTF's SHA-256 is `e239306a8db5054df1d015720f96d3658ff47b293da0be8232dffa01953606c9`.

For a visible smart-feature check, open the downloaded tester, select **Missing final fili**, and switch **Careful** on and off. The two panes retain identical input text; only OpenType rendering changes. Supported examples and limitations are described in the [tester guide](examples/smart-font/README.md).

## Latest news-page preview

This page uses the same five-paragraph original Dhivehi summary based on [Mihaaru report 164188](https://mihaaru.com/news/164188). It is not the full article or a verbatim reproduction. Contextual forms and spacing are enabled, along with the optional experimental joining feature. The image is 2480 × 3508 pixels at 300 DPI.

![Akuru Luma 0.6 news summary with experimental joining enabled](research/0.6/output/akuru-luma-v06/Akuru-Luma-06-Mihaaru-Page.png)

## What changed in 0.6

The revision improves the fit of existing forms in a narrow, documented set of letter-and-fili contexts:

- Raa before Alifu in the supported photographed-passage sequence.
- Meemu before Alifu in the supported word-initial sequence.
- Noonu after Meemu in the supported word-ending and continuation sequences.
- Small spacing adjustments in the qualified Meemu–Noonu and Meemu–Alifu cases.

No glyph outlines were added or redrawn. Other valid combinations retain the earlier behavior. The four existing Meemu-leading pair designs are unchanged and remain off by default. Their authenticity as traditional joins has not been established.

[Before / after font image](research/0.6/output/akuru-luma-v06/Akuru-Luma-06-Font-Comparison.png) · [Joining off / on image](research/0.6/output/akuru-luma-v06/Akuru-Luma-06-Optional-Joins.png) · [Handwriting contact evidence](research/0.6/output/akuru-luma-v06/Akuru-Luma-Handwriting-Evidence.png)

## Smart features

| Feature | Behavior | Setting |
| --- | --- | --- |
| `calt` | Contextual handwriting forms and the bounded 0.6 form-selection rules | Normally enabled |
| `kern` | Selected contextual spacing adjustments | Normally enabled |
| `mark`, `mkmk` | Fili attachment and mark positioning | Applied by supporting renderers |
| `ss01` | Careful visual missing-fili and selected-context suggestions | Optional, initially off |
| `ss02` | Broader visual suggestions, including supported bare words | Optional, initially off |
| `ss03` | Hints for certain orphan or consecutive fili | Optional, initially off |
| `ss04` | Four experimental Meemu-leading connected pair styles | Optional, initially off |

Choose either `ss01` or `ss02`. A writing or design application must expose and support the optional features to use them. No companion app or network request is needed for the font features. Copying and searching still use the original text. The earlier optional editor handles reviewed changes to actual stored spelling; it is separate from these rendering rules.

## Validation and remaining work

The reports identify the exact TTF hash above:

- Focused shaping, boundaries, geometry and preservation: **38,645 passed, 0 failed**.
- Preserved smart-rule regression: **103,979 passed, 0 failed**.

These are engineering checks within the documented scope. They do not establish language accuracy, handwriting authenticity or interoperability across all applications. Broader authentic joining, native-reader review, five provisional rare-letter forms and everyday app testing remain open work.

## Rebuild the research font

The `research/0.6/` directory preserves the standalone bundle layout, including its pinned 0.5 input font and required validation data. From the repository root:

```sh
python prepare_sources.py
cd research/0.6
python -m pip install -r work/research_v06/requirements-research.txt
python work/prototype_v06/build_prototype.py --source-font handwriting_v05/FiliManuscript-Regular.ttf --output-dir work/prototype_v06
python work/prototype_v06/validate_prototype.py
python work/prototype_v06/check_smart_regression.py
```

The generated rule dataset is stored as deterministic gzip to keep individual uploads manageable. `prepare_sources.py` restores the exact pinned JSON bytes for both source layouts, verifies their size and SHA-256, and refuses to overwrite differing existing data. Font installation does not need this step.

Build-tool versions and timestamps may affect exact output bytes. The published validation records apply to the distributed binary; rerun checks for a rebuilt font. See the [research bundle guide](research/0.6/README.md) for renderer dependencies and excluded source artwork.

## Earlier version and provenance

The repository-root `FiliManuscript-Regular.ttf`, its editable vector sources, playground, earlier report and validation records are **version 0.5**. They are retained as the documented baseline. See [README-0.5.md](README-0.5.md) and [RELEASE-0.5.md](RELEASE-0.5.md). The root `SHA256SUMS.txt` covers this publication tree. The current research bundle also has its own manifest and font checksums.

Keep [NOTICE.md](NOTICE.md), [LICENSE-Noto.txt](LICENSE-Noto.txt), the [research notices](research/0.6/NOTICE.md) and the supplied data attributions. Noto-derived outlines use SIL OFL 1.1; aggregate corpus data carries additional CC BY / CC BY-SA notices. The reference's original lettering author has not been independently identified. The mixed font, code, data and reference bundle is not assigned a new blanket license here.

Full source photographs, external manuscripts and raw news articles are excluded. Small attributed details are included in the research materials for visual analysis.
