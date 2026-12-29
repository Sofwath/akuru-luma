# Handwritten Thaana research foundation

29 December 2026 · Paper version 1.0. The `0.8` directory identifies the next research cycle, **not a released 0.8 font**.

## Read the paper

**[Handwritten Thaana: Evidence and Rules for Akuru Luma](Handwritten-Thaana-Joining-Paper.md)** is the illustrated working paper for the next joining cycle. It brings the manuscript observations, source criticism, current-font comparison, drawing requirements and release tests into one document.

The study does not authenticate a new named historical pair. Its strongest measured contact is a lower-tail/body contact in the Hameed school specimen, whose full word and left base are still unresolved. The eight mapped internal adjacencies in the user's reference remain detached in the existing measurements. Both are useful evidence for selective joining and careful word fitting. The four current Meemu-led joins retain their experimental status.

## Evidence and specification

- [Maldivian author/collection findings](MALDIVIAN-HANDWRITING-CORPUS.md) and [source register](maldivian-author-source-register.json).
- [Independent evidence audit](validation/HISTORICAL-EVIDENCE-AUDIT.md) and [evidence register](validation/evidence-register.json).
- [Majlis archival supplement](validation/MAJLIS-SPECIMEN-SUPPLEMENT.md) and [page/crop observations](validation/majlis-observations.json).
- [Joining design policy](joining-design-policy.json): a research specification, not a new executable font feature.
- [Pair observation template](validation/pair-observation-template.json).
- [Native-pixel results](engineering/hameed-contact-native-analysis.json) and [existing connector geometry](engineering/current-connector-band-analysis.json).
- [Admission gate and engineering implications](../../source/flow_v08/RESEARCH-GATE.md).

The paper's source units are not a count of independent hands. Republished artwork, modern design controls and catalogue-only leads are explicitly distinguished. The stricter evidence requirements apply to future claims that a join reproduces historical handwriting; they supersede the earlier design brief's allowance to expand on an original geometric rationale alone.

## Figures

![Observed handwriting contact and current font geometry](figures/Observed-Contact-and-Font-Geometry.png)

- [Reference passage](figures/Reference-Passage-Evidence.png).
- [Historical forms](figures/Historical-Forms-Comparison.png).
- [Script and ruling controls](figures/Archival-Script-and-Ruling-Controls.png).
- [Comparison provenance](figures/Observed-Contact-and-Font-Geometry.json) and [paper-figure provenance](figures/paper-figures-provenance.json).

## Reproduce the analytical outputs

Use Python with Pillow, fontTools, uharfbuzz, CairoSVG and ReportLab as needed by each script. Original source rasters must be acquired separately from the recorded URLs where permitted. The input hashes and dimensions are checked by the source-specific analyzers. A different screenshot or rescan cannot silently reuse the old coordinates.

```sh
python source/flow_v08/contact_inspector.py \
  --image research/0.8/work/hh_handwriting.jpg \
  --manifest source/flow_v08/hameed-contact-manifest.json \
  --output research/0.8/engineering/hameed-contact-native-analysis.json

python source/flow_v08/render_contact_comparison.py
python source/flow_v08/build_paper_figures.py
python source/flow_v08/render_research_paper.py \
  --output build/Handwritten-Thaana-Joining-Paper.pdf
```

The PDF renderer uses the bundled project 0.710 Regular font for any typeset Thaana, plus the named system Open Sans and Liberation fonts. These typeset examples are labels, not manuscript evidence. The four finished analytical PNGs are retained, so the PDF can be rendered from the Markdown without downloading manuscript originals. The full source PDFs and scratch page screenshots remain outside the publication bundle.

## Current outcome

No font outlines, GSUB/GPOS rules or released binaries changed in this research cycle. The output is a documented foundation for drawing and admitting future joins, with uncertain readings visible to reviewers. See [source-image notice](NOTICE.md) for attribution and reuse boundaries.
