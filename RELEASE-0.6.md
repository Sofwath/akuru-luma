# Akuru Luma 0.600 research prototype

This publication contains the tested 0.6 font, the updated Mihaaru-summary PNG, comparison images, offline comparison HTML, the illustrated study, research notes, evidence records and build/validation code. The complete earlier 0.5 source tree is retained as a baseline.

The font family is **Fili Manuscript Research 06**. The TTF and WOFF2 are in `research/0.6/work/prototype_v06/`. The exact TTF SHA-256 is `e239306a8db5054df1d015720f96d3658ff47b293da0be8232dffa01953606c9`; the WOFF2 SHA-256 is `b19a028486850c06009554f045633d62c03f3bbff6cd730b5fa21d1e0ba0bbd8`.

The recorded focused gate passed 38,645 checks and the preserved smart-rule gate passed 103,979, with no failures. These records identify that TTF. They are scoped engineering checks, not native-reading, language-accuracy or cross-application certification.

Version 0.6 selects existing letter forms and changes positioned spacing only in the exact marked contexts documented in the prototype README. It draws no new glyph outlines. The four existing connected pair designs remain experimental and off by default. Font suggestions do not change stored Unicode; general spelling and grammar correction is outside the font's implemented behavior.

Publication preparation removes temporary absolute workspace paths and internal retrieval identifiers from diagnostic metadata while retaining public citations and observations. Font binaries and layout-feature sources are unchanged. The manifests reflect the published files. Full source photos, external manuscript copies and raw news articles are excluded; small attributed research details remain.

See the root README for download links, preview, reproduction commands and licenses.

## Source-data packaging

The large generated rule dataset is included as deterministic gzip, with a standard-library `prepare_sources.py` helper at the repository and research-bundle roots. The helper restores the original 21,433,697 JSON bytes, verifies SHA-256, and refuses to overwrite differing existing data. This changes source distribution only; font binaries and OpenType rules are unchanged.
