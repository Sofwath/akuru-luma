# Akuru Luma 0.710 — joining study

29 December 2026. Research release focused on natural akuru joining and an install/select/type experience.

## Main change

**Akuru Luma 071 Joined** requests four selected connections through default OpenType features. **Akuru Luma 071** keeps separate forms by default and provides the same joins through optional `ss04`. The families have distinct identities from earlier installations.

The Meemu–Noonu, Meemu–Alifu, Meemu–Gaafu and Meemu–Haa combinations receive refined curved connector contours and internal fitting. Component-specific fili anchors and carets follow the spacing changes. Original standalone letters are preserved. No new pair coverage or universal traditional joining rule is claimed.

## Other smart-font work

Version 0.700 separately supplies friendly feature names, a Careful profile that requests its bounded suggestions by default, colored fili with monochrome fallback, and shared numeral widths. Its files are preserved. Version 0.710 inherits the applicable optional features; missing-fili completion stays optional in Joined.

## Test scope

The final 0.710 gate passed **19,057 checks with zero failures**, including automatic joining, guarded boundaries, component anchors, feature interactions and webfont parity. Read `fonts/0.7.1/validation.json` for the exact four tested binary hashes. The separate 1,936-case component collision audit found no newly introduced mark/mark, mark/body or mark/bridge overlaps; existing source-font overlaps remain. Version 0.700 separately passed 28,358 checks with zero failures and a byte-identical rebuild. These are scoped engineering checks rather than linguistic or aesthetic accuracy scores.

Native Core Text runs are recorded in GitHub Actions. An engine result does not verify the Pages interface, save/reopen behavior or export. **Apple Pages GUI is unverified.** The editable RTF makes that remaining test straightforward after installing both fonts.

The PNG uses actual font shaping. Both HTML panes receive identical original Unicode; JavaScript supplies controls and preview text, never a simulated inserted fili. Neither the HTML nor any companion application is needed to use the font.

## Simple user test

1. Install `AkuruLuma071Joined-Regular.ttf` through Font Book.
2. Select **Akuru Luma 071 Joined** in your writing application.
3. Type or paste `މަންޒަރު މިއަދު މަގު މީހުން`.
4. For comparison, install the Regular TTF and switch the same text to **Akuru Luma 071**, at around 48 pt.

If the appearance does not change, confirm the exact selected family. The application must render the supplied font and apply its normal OpenType features. The RTF and PNG are comparison material, not proof of an unobserved Pages session.

## Next design work

Review joined words with native readers and fully identified handwriting samples. Expand the pair inventory using individually fitted receiving forms, with clear mark and spacing behavior. The goal is coherent handwriting, not one generic connector applied to every adjacent pair.
