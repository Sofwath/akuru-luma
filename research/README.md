# Akuru Luma 0.5 — research evidence

Reviewed 28 December 2026. This directory contains compact observations, source links and audit helpers supporting the accompanying research report. The report supplies the interpretation; these records preserve the evidence and its limits.

## Report references

| Report ID | Files here | Scope |
| --- | --- | --- |
| P01 | `reference-contact-observations.json`, `reference-source-mapping.json`, `audit_reference_contacts.py` | Measurements in the previously mapped passage and four Meemu contexts from the user's photograph |
| P02 | `additional-source-check.json` | Dhi Naaz public-preview inputs, Vaadhoo account and the six-item handwriting sheet |
| P03 | `thaana-layout-summary.json`, `audit_open_fonts.py` | Exact first-party Hawwa, Haluvidhaa and Fiyuzu release hashes and layout inventory |
| P04 | See `source/data/connected-pairs.json`, `source/` and `validation/` in the complete release | Implementation, provenance and final build checks live outside this research directory |
| P05 | `historical-spot-check.json` | Dhivehi Digest page 23 inspection and the unavailable Majlis document |

`source-evidence-index.json` aligns the report's S01–S24 and P01–P05 references. `ulapps-ductus-metadata.json` preserves limited stroke-order observations for S14 without including the teaching artwork.

## Repeating the audits

The scripts read local inputs only. They do not retrieve missing sources. Source URLs and hashes identify the inspected versions; future downloads may differ or become unavailable.

For the contact audit, separately supply the unchanged original 1254 × 1254 photograph. The script checks its hash against the mapping and requires Python packages `numpy`, `opencv-python` and `scipy`.

```sh
python audit_reference_contacts.py --reference /path/to/reference.jpeg --output contact-check.json
```

For the font audit, separately obtain the exact archives identified in `thaana-layout-summary.json` and place them in one directory as `Hawwa.zip`, `Haluvidhaa.zip` and `Fiyuzu.zip`. The script requires `fontTools` and checks each archive and font hash.

```sh
python audit_open_fonts.py --archives /path/to/archives --output layout-check.json
```

These are bounded reproduction helpers, not general handwriting validators. They emit JSON metadata without exporting images or outlines. The contact audit reuses the included mapping; it does not independently transcribe the photograph. Output paths are explicit so the stored research records need not be overwritten.

## Limits and excluded material

No universal traditional joining table was verified. The four optional Meemu pairs remain experimental; no historical permission is asserted by these records. Pixel separation does not reveal pen order. One teaching animation does not settle every contextual form. A public font preview does not reveal its full shaping implementation.

The full reference photograph, third-party fonts and archives, PDFs, source scans, specimen screenshots, website copies and complete teaching paths are excluded. Long internal research notes are also excluded to avoid duplicating the synthesized report. Source documents retain their own rights and conditions; this metadata directory does not grant rights to their artwork. Nothing here changes which source controls the design: the user's original photograph remains the visual reference.
