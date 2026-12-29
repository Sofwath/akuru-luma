# Smart-font research · 30 December 2026

This directory contains research and measurements for the next Akuru Luma development cycle. **It is not a 0.900 font release. Akuru Luma 0.800 remains the current installable build.**

## Read the study

- [Research paper and ranked build specification](SMART-FONTS-2026.md)
- [PDF edition](Akuru-Luma-Smart-Fonts-Research-2026-12-30.pdf)
- [Recent X-linked experiments and source provenance](notes/x-experiments.md)
- [Handwriting design examples](notes/handwriting-examples.md)
- [Detailed engineering audit](notes/engineering-audit.md)

The study reviews publicly indexed X/Twitter-linked experiments and verifies technical claims against primary documentation. Direct X access was incomplete. No claim is made to have reviewed the full live feed or executed every demo.

## Next-build priorities

| Order | Work | Present status |
| --- | --- | --- |
| 1 | Refine the four experimental join families using neighbours and typed fili | Proposed; existing pairs remain experimental |
| 2 | Extend measured mark and spacing fitting, especially ligature-to-ligature contexts | Proposed; current rules already cover some letter/ligature neighbours |
| 3 | Replace the simple alternate trigger with reviewed contextual handwriting choices | Proposed; 24 `.hand` glyphs already exist |
| 4 | Profile and compact large suggestion selectors while preserving outputs | Baseline measured; no optimization claimed |
| 5 | Develop optional Dhivehi proofing and missing-fili aids with held-out evaluation | Research direction; no new language-accuracy result |
| Later | Draw optical-size masters and useful static text/display profiles | Design work not started |

Core behavior should use standard OpenType in the main family. Pages and native Core Text require actual validation on the exact build before compatibility is claimed. A font can change displayed glyphs; it does not permanently correct the underlying document text.

## Audit and benchmark

- [Binary inventory](notes/font080-inventory.json)
- [Shaping measurements](notes/font080-shaping-benchmark.json)
- [Audit code](scripts/audit_font.py)
- [PDF build code](scripts/build_research_pdf.py)

Audited baseline commit: `5467190b6b3737369581dd18b753418c45749aff`.

Audited font: `fonts/0.8/AkuruLuma080-Regular.ttf`.

SHA-256: `794b079b3e298b4e48e7be33d9c4c1bc61c5242628b9efbbb8732900e51d191e`.

Reproduce the audit from the repository root with Python, fontTools and uharfbuzz installed:

```sh
python research/0.9/scripts/audit_font.py --benchmark --runs 50 --output-dir build/research-v09-recheck
```

The study used fontTools 4.61.1, uharfbuzz 0.57.0 and HarfBuzz 15.0.0 on Linux x86-64. The benchmark times shaping and buffer creation only. It is not a Pages, browser, typing or export measurement. Shared-host timings are variable; the optional-warning result must not be interpreted as a speed improvement.

The benchmark's 356-word sample repeats an existing 89-word original selective summary four times. It is not the 339-word A4 specimen and not a reproduction of the complete Mihaaru article.

## Provenance and release boundary

The study references external creators' documentation and code to explain mechanisms. It imports no third-party font outlines or implementation code. The existing [handwritten Thaana paper](../0.8/Handwritten-Thaana-Joining-Paper.md) remains the script-specific research base. Arabic and Latin examples are engineering references, not evidence for new Thaana joining rules.

All current release-font bytes remain unchanged. The PDF is an edition of the research paper, not a preview of a new font.
