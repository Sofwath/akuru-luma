# Fili Manuscript offline editor

This companion editor uses the original text in the font preview. The font provides its own visual OpenType behavior. The editor uses a larger local language table and writes changes only after a user selects a reading and presses **Apply reviewed changes**.

## What the editor does

- Uses 94,916 retained corpus spellings, 63,318 consonant skeleton groups and 1,153,023 directed word pairs from the user's prior Fili Lab 0.3 project.
- Ranks compatible missing-fili readings using the previous and following word. Existing typed fili must match each restoration candidate.
- Leaves a bare ambiguous word without a preferred reading when evidence is insufficient. Opposing strong context cues also withhold a recommendation.
- Separately flags a fully marked word absent from the list as **unlisted**, not as a proven typo. Names, dialect spellings and valid new words can be absent.
- Offers up to ten nearby spelling candidates, restricted to at most two Unicode-character edits and one consonant-skeleton edit. Ranking uses distance, nearby-word counts and corpus frequency. These are choices, never automatic replacements.
- Separately identifies orphan fili, multiple fili on a base and unmarked bases. Bare ނ before ގ, ދ or ޑ is permitted, matching the prior corpus convention.
- Allows a flag to be ignored once or the spelling to be allowed for the current page session. Nothing is written into the source corpus or font.
- Copies actual text, supports undo of the most recent Apply while the text remains unchanged, and rejects stale edit offsets.

An incorrect word that is itself in the word list can go unflagged. Context statistics do not provide general grammar checking. Corpus frequency and relative rank are not calibrated correctness probabilities. Font and editor suggestions can differ because the font uses a bounded subset of compiled rules.

## Font controls

`calt` controls natural handwriting. `ss01` enables careful fili suggestions; `ss02` enables the exploratory superset. The page enables only one of `ss01` and `ss02` at a time. `ss03` controls font-level orphan/consecutive-fili hints. Unsupported features are disabled based on the actual font tables.

All three assistance features start off in the font preview. Spelling review in the companion editor starts on, and does not change the text.

## Build

The generator reads the current TTF at build time. Pass its matching WOFF2 to avoid conversion, or omit it to generate one with fontTools and Brotli.

```bash
python make_smart_playground.py \
  --font /absolute/path/FiliManuscript-Regular.ttf \
  --woff2 /absolute/path/FiliManuscript-Regular.woff2 \
  --base-font /absolute/path/NotoSansThaana-Regular.ttf \
  --font-license /absolute/path/LICENSE-Noto.txt \
  --output /absolute/path/FiliManuscript-Playground.html
node check_editor.cjs
```

The HTML embeds the WOFF2, gzipped TTF download, reference input font, compressed language data, editor code and notices. It has no network dependency. A browser with `DecompressionStream` is needed to unpack the local language data and TTF download. If the data cannot load, the font preview still works.

## Source files to retain

Retain `make_smart_playground.py`, `engine-v2.js`, `ui-v2.js`, `style-v2.css`, `template-v2.html`, `model.json.gz`, `NOTICE.md`, and `check_editor.cjs`. The historical engine result is identified in `../../validation/baseline-metadata.json`. The uncompressed original corpus, old engine, previous evaluation files and scratch HTML are not needed to rebuild.

## Validation

The engine test report records 100,524 passing checks: all 94,916 known spellings, 2,020 sampled partial forms, context boundaries and ambiguity, typed marks, mark structure, session exceptions, selected-only replacement, stale offsets and Unicode offsets. A synthetic sample of 100 one-consonant corruptions retained the original in the ten candidates for all 100. This is a candidate-generation smoke test, not a human spelling-accuracy benchmark.

On the tested execution host, initialization took about 756 ms and review of 200 repeated words took about 10 ms. Device performance will vary. Browser interaction and native app interoperability were not tested in this environment; its Chromium executable was unavailable.

## Data and licences

Keep `NOTICE.md` with the compressed language tables. News aggregate data is credited under CC BY 4.0; adapted Wikipedia aggregate data is shared under CC BY-SA 3.0. The font's Noto-derived outlines use SIL OFL 1.1. Do not describe the whole mixed data/code/font bundle as having only the font licence.


## Version 0.4 connected handwriting control

The unchecked **Connected handwriting (experimental)** checkbox toggles only
`font-feature-settings: "ss04" 1` on the preview. The browser's font shaper
performs the four selected pair ligatures. The handler does not edit input
text, run a word-replacement routine, or apply spelling suggestions. This
option is independent of Careful, Explore and mark-proof modes.

## Version 0.5 reference setting

Reference style resets contextual handwriting on, experimental connections off, and fili assistance off. Its reading text is not a quotation from the photograph. The connection checkbox changes only CSS font-feature settings. No official font style is imported.
