# Included 0.5 baseline files

This directory contains the exact pinned input font and data required by the 0.6 patch and validation scripts. The complete editable 0.5 sources, prior playground, notices and documentation are retained at the repository root; see [README-0.5.md](../../../README-0.5.md).

The baseline TTF SHA-256 is `822231c0e70800c7b20ed38b7521cc15fe626d2d2d186d23ba78134acfc7ed8e`. No baseline font bytes have been changed.

Generated rules are stored in `source/data/smart-rules.json.gz`. Before source validation, run `python ../prepare_sources.py` from this directory to restore and verify the exact JSON data.
