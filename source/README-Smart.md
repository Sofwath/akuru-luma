# Fili Manuscript smart OpenType compiler

| Feature | Behavior | Default |
| --- | --- | --- |
| `calt` | Handwriting alternates from the input font | On |
| `kern` | Measured pair spacing that checks the actual fili on both letters | On |
| `ss01` | Careful fili: strong single-missing-mark choices and word contexts | Off |
| `ss02` | Explore bare words: Careful superset plus two-missing-mark and bare-word choices | Off |
| `ss03` | Small hollow diamond on orphan or consecutive fili | Off |
| `ss04` | Four selected experimental connected pairs with component-aware fili | Off |

Select **one** of ss01 or ss02. Proofing can be enabled independently. Font
proofing does not classify unknown words as misspellings or flag legitimate
unmarked noonu. Whole-word spelling review and applying actual Unicode belong
to the companion offline editor. All font changes are visual only.

Version 0.3 added restrained optical spacing. Version 0.4 retains it and adds
actual optional connected forms under `ss04` for Meemu–Noonu, Meemu–Alifu,
Meemu–Gaafu and Meemu–Haa. These are original prototype stylistic choices,
not a universal Thaana joining rule set. There are 16 normal/hand combinations;
two already-touching Noonu variants retain their existing ink junction.

The build applies `apply_optical_kerning.py` and then `apply_connections.py`
to the vector master before smart compilation. The `kern` data remains in
`data/optical-kerning.json`; connected forms use `data/connected-pairs.json`.
Component-specific mark anchors and GDEF carets are included. See
`CONNECTED-HANDWRITING.md` for design rules, sequencing and limitations.

## Build

Python 3.12, fontTools and Brotli are required. Input and output must differ.

```bash
python ../prepare_sources.py
python compile_smart_font.py INPUT_HANDWRITING.ttf OUTPUT_SMART.ttf
```

Run the preparation command from this `source/` directory to restore the packaged `data/smart-rules.json.gz` to its exact pinned JSON content. It refuses to overwrite differing existing source data.

The compiler writes TTF, WOFF2, `.smart.json` statistics and a feature skeleton.
The large substitution tables are generated from `data/smart-rules.json`; the
`.smart.fea` skeleton alone is not a complete build source. Existing GPOS/GDEF
and the input `calt`/`ss04` dependency closures are preserved, with `calt`
before `ss04` after smart-fili restoration. Temporary glyphs enforce
exact complete-word boundaries and block selected contradictory contexts.

To regenerate selected rules, retain `prior/corpus.js` and `prior/engine.js`,
then run `node select_rules.cjs`. No network is needed. Full testing uses
`python ../validation/test_smart_font.py OUTPUT_SMART.ttf --output smart-validation.json`.

## Selected coverage

- Corpus: **94,916 spellings**, **1,153,023 ordered pair records**.
- Careful: **144,739 rules**, including **10,002** context rules.
- Explore: **215,693 rules**, including **26,002** context rules.
- Single missing fili: **134,737 rules**.
- Two missing fili: **30,250 rules**.
- Bare words: **24,704 rules**.
- Conflicting-neighbor guards: **17,261 Careful**, **27,894 Explore**.

Explore is a superset; do not add the two headline counts. The first 32,000
candidate ranks account for 93.36% of occurrences in the retained aggregate
corpus. This is **not recovery accuracy** or arbitrary-writing coverage.
Thresholds and actual source frequencies are recorded in data files.

Rules only add missing marks; they never replace supplied consonants or vowels.
Known fully spelled forms remain unchanged. The selected conflict guards are
finite, not general grammar understanding. Context across spaces requires the
application to keep both words in one shaping run. Single-word rules continue
to work when the application splits at spaces.

The test suite verifies every compiled rule with calt on, 10,000 per mode with
calt off, all retained typed spellings, all conflict guards, sampled word
boundaries and structural proofing. It verifies compiler behavior, not the
linguistic correctness of corpus suggestions.

Package this README, `../NOTICE.md`, the compiler, selector, selected rules,
stats and tests with the font sources and existing Noto/font notices. The source
corpus is needed for reselection and full vocabulary tests, but is not needed
by the installed font.
