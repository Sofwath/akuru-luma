# 0.970 joining study

The [reference passage](../../research/0.6/work/research_v06/report/figures/reference-passage.png) keeps the eight mapped base pairs in ދިވެހިރާއްޖެގެ އެންމެ apart. The [separate Hameed crop](../../research/0.6/work/research_v06/report/figures/hameed-contact-candidate.png) shows a tail meeting a lower bowl and two distinct upper marks. The letter identities there are unresolved. These drawings apply that low contact principle as a design hypothesis. No new historical joining rules are claimed.

## Drawing choices

The right letter's terminal becomes the connecting curve. Each landing uses the left letter's existing contour. The inventory lists all consecutive fully marked bases still free after the 0.960 substitutions. We retained the reference gaps and repeated letters, then screened for an open exit, a reachable lower stroke and an intact upper contour. For example, the two enclosed counters of Baa make a poor starting point. The selected exits use shared tail controls and 24 individual landings. The 27 marked contexts are explicit, so unrelated vowel combinations stay separate. In މަސައްކަތް the earlier އްކަ consumes the Kaafu before ކަތް can form. The footer shows the latter in isolation.

| Pair | Enabled contexts |
| --- | --- |
| އވ | އެވެ · އްވެ |
| ގޅ | ގުޅޭ · ގުޅު |
| ފލ | ފިލި |
| މކ | މަކީ |
| އމ | އަމާ · އްމީ |
| އދ | އަދި |
| މށ | މަށް |
| އގ | އިގެ |
| ރކ | ރަކު |
| ށއ | ށެއް |
| ކވ | ކެވެ |
| އލ | އަލި |
| ދގ | ދިގު |
| ތވ | ތެވެ |
| މތ | މަތީ |
| މލ | މާލު |
| ރމ | ރުމަ |
| އކ | އްކަ |
| ކތ | ކަތް |
| ވއ | ވެއެ |
| ކހ | ކިހާ |
| ނގ | ންގެ |
| ހކ | ހަކީ |
| ރތ | ރިތަ |

## Rebuild

Copy fonts/0.9.6/AkuruLuma096-Regular.ttf here. Use Python 3.12, fontTools 4.61.1, NumPy, SciPy, Pillow with RAQM, DejaVu Sans, Linux libharfbuzz.so.0 and FreeType. Run in order.

    python build.py
    python draw.py
    python space.py
    python test.py
    python verify.py
    python contacts.py
    python sweep.py
    python pages.py
    python grid.py

Only the output of space.py is the finished font. Run inventory.py with both versions present to review the selection pool.

The first mixed audit found 2,051 collisions in 32,292 sequences. To reproduce the spacing data in a separate working copy, temporarily copy unspaced.ttf over AkuruLuma097-Regular.ttf, run diagnose.py and then run space.py again. The 258 rules use both ligatures and their two facing marks to adjust advance only in the affected contexts. Each clearance is rounded up to ten units plus twelve units of breathing room.

Tests cover all 58 pairs with 121 patterns each. 625 patterns join. At 1000 ppem the raster audit checks active pairs, the article, all 729 ordered combinations of new contexts, and both orders with all 598 earlier contexts. The final mixed run found no collisions. The A4 highlights compare HarfBuzz glyphs at matching cluster indices. Counts include the headline and exclude the enlarged examples. See results.txt for Linux results. Apple Pages remains unverified.
