# 0.950 joining study

The [reference passage](../../research/0.6/work/research_v06/report/figures/reference-passage.png) keeps the eight mapped base pairs in ދިވެހިރާއްޖެގެ އެންމެ apart. The [separate Hameed crop](../../research/0.6/work/research_v06/report/figures/hameed-contact-candidate.png) shows a tail meeting a lower bowl and two distinct upper marks. The letter identities there are unresolved. These drawings apply that low contact principle as a design hypothesis. No new historical joining rules are claimed.

## Drawing choices

The right letter's terminal becomes the connecting curve. Each landing uses the left letter's existing contour. The short return into Alifu's hook differs from the shallower curves into Noonu and the rising diagonal into Kaafu. Combinations that are not explicitly enabled in plan.py keep their normal forms. Existing joining lookups run first. The new contextual substitution runs before the 0.940 fili alternate selection. The output keeps two mark anchors associated with their respective components.

| First letter | Second letters | Samples |
| --- | --- | --- |
| ކ | ށ ނ ޔ | ކަށް ކަން ކިޔާ |
| ތ | ކ އ ރ | ތަކު ތައް ތަރު |
| ފ | އ ހ | ފައި ފަހަ |
| ލ | އ ކ | ލައި ލުކަ |
| ގ | ނ | ގެން |
| ނ | ވ | ނެވެ |

## Rebuild

Copy fonts/0.9.4/AkuruLuma094-Regular.ttf here. Use Python 3.12, fontTools 4.61.1, NumPy, SciPy, Pillow with RAQM, DejaVu Sans, Linux libharfbuzz.so.0 and FreeType. Run in order.

    python build.py
    python draw.py
    python test.py
    python verify.py
    python contacts.py
    python sweep.py
    python pages.py
    python grid.py

The intermediate skeleton.ttf is incomplete. The output of draw.py is the finished font. Tests cover the 22 pairs with 121 mark patterns per pair. 560 patterns joined including 49 new ones. The overlap audit uses 1000 ppem and alpha above 127. It checks active pairs, all 2,401 ordered combinations of two new joined clusters, and the individual article words. The 52 highlights are positioned from actual shaped glyphs compared with 0.940 at the same cluster indices. They include the heading and exclude the three demonstration samples in the footer. The checks are scoped to the stated inputs and rendering environment.
