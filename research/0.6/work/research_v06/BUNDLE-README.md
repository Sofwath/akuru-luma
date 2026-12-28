# Akuru Luma 0.600 research prototype

Install **Fili Manuscript Research 06** from `work/prototype_v06/FiliManuscriptResearch06-Regular.ttf` beside the existing 0.5 font. Open `output/akuru-luma-v06/Akuru-Luma-06-Comparison.html` for a self-contained comparison. The same folder contains PNGs and the nine-page study.

This is a bounded research build. Read `work/prototype_v06/README.md` for the supported fili and neighborhoods. The four existing connected pairs remain experimental and initially off. No newly authenticated traditional pair or pen movement is claimed.

## Rebuild and check

From this bundle's root, with Python and the dependencies in `work/research_v06/requirements-research.txt`:

```sh
python prepare_sources.py
python work/prototype_v06/build_prototype.py --source-font handwriting_v05/FiliManuscript-Regular.ttf --output-dir work/prototype_v06
python work/prototype_v06/validate_prototype.py
python work/prototype_v06/check_smart_regression.py
python work/research_v06/render_comparison.py
```

The generated rule data is packaged as `handwriting_v05/source/data/smart-rules.json.gz`. Run `prepare_sources.py` from this bundle root before source builds or validation. It uses only the standard library, verifies the restored size and SHA-256, and refuses to replace existing data with different bytes. The installed font needs no preparation.

The baseline font is included and pinned by SHA-256. The patch rebuilds layout and identity tables from it. The complete editable 0.5 vector-source distribution is retained at the repository root, outside this research directory; this bundle includes the input binary needed by the patch.

The PNG renderer needs Pillow with Raqm and Open Sans in `/usr/share/fonts/truetype/open-sans/`; adjust its UI-font path for another system. The PDF builder uses the same UI fonts and the included figures and final-facts JSON. Font-tool versions and timestamps may affect exact output bytes; compare relevant tables and shaped output when rebuilding.

## Evidence and scope

The study records original-pixel coordinates, attribution, access limits and unresolved readings. Full external manuscripts, competition posters and the original user photo are excluded. Small attributed details are supplied for visual analysis. `render_evidence.py` requires the credited source image at its documented local path; it is not required to build or use the font.

Font features change appearance while retaining stored Unicode. This font is not a general spelling or grammar checker. Its validation report is an engineering result, not a native handwriting benchmark or certification of every application.

Retain the Noto license and attribution notices supplied with the baseline. This revision imports no external outlines. The canonical 0.5 font remains unchanged.

## News specimen and authored research

The updated news PNG is `output/akuru-luma-v06/Akuru-Luma-06-Mihaaru-Page.png`. Its source and renderer are in `examples/news/`. It uses the earlier original selective summary of Mihaaru report 164188, not the full article. Recreate it from this directory with:

```sh
python examples/news/render_news_page.py --font work/prototype_v06/FiliManuscriptResearch06-Regular.ttf --text examples/news/news-summary.json --output-dir output/akuru-luma-v06 --name Akuru-Luma-06-Mihaaru-Page --connected
```

Authored historical findings, ductus findings and independent contact review notes accompany the evidence JSON in `work/research_v06/history/` and `work/research_v06/ductus/`. The engineering audit and measurements are in `work/research_v06/engineering/`; the report source and figure provenance are in `work/research_v06/report/`. `prepare_figures.py` records source crop geometry but requires the intentionally excluded original images; it is not required to build the font.

Distribution metadata uses repository-relative provenance paths. Internal retrieval IDs were omitted; public source URLs and observations are retained. Recorded validation totals refer to the exact published font hashes.
