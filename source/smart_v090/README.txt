Akuru Luma 0.900 | experimental build | 30 December 2026
Install AkuruLuma090-Regular.ttf in Font Book. In Pages choose Akuru Luma 090.
Open Pages-Test.rtf or paste article.txt. Check the selected family, then type
މަންޒަރު މިއަދު މަގު މީހުން ފަންނީ
at 48 pt and at normal reading size. Check wrapping, selection, save and
reopen, then compare PDF export with the on-screen text. Pages is unverified.

Four existing Meemu connections have longer, curved, tapered bridges.
Meemu and its mark anchors move together by 28 to 38 units per 1000.
An extra 44 units separate adjacent ligatures. Sixteen additional repeated
consonants use the existing hand alternates. No new letter drawings or
prediction dictionary. Missing marks are not filled automatically by default.
The new specimen uses fresh sample text for both versions. Gold highlights
joined clusters. Green highlights other changed forms. This is a mechanical
proof, not a linguistic review or a guarantee against collisions.

Build from the pinned 0.800 WOFF2 in this archive, verified against
https://github.com/Sofwath/akuru-luma/tree/91b62e4f47b2c97275cd9ec5790dcc1659c0e4c3/fonts/0.8
The reference TTF is reconstructed from WOFF2, not the original TTF bytes.
Python 3.12, fonttools 4.61.1, Brotli, Pillow with RAQM, NumPy, DejaVu Sans,
Linux libharfbuzz.so.0. Run python build.py then python test.py,
python geometry.py, python proof.py and python pages.py.
The tests check positions, substitutions, contact and selected boundaries.
Adjacent pairs share the same mark pattern in the sweep. Timing covers
12 runs each, including Python extraction, with the repo news sample x4.
See notices and results.txt. No public release or native Mac validation.

For this archived build, copy fonts/0.8/AkuruLuma080-Regular.woff2 to old.woff2 before running build.py.
