# 0.960 joining study

The [reference passage](../../research/0.6/work/research_v06/report/figures/reference-passage.png) keeps the eight mapped base pairs in ދިވެހިރާއްޖެގެ އެންމެ apart. The [separate Hameed crop](../../research/0.6/work/research_v06/report/figures/hameed-contact-candidate.png) shows a tail meeting a lower bowl and two distinct upper marks. The letter identities there are unresolved. These drawings apply that low contact principle as a design hypothesis. No new historical joining rules are claimed.

## Drawing choices

The right letter's terminal becomes the connecting curve. Each landing uses the left letter's existing contour. The longer sweep of ވެނީ approaches Noonu below its head. The short turn of ކުދި avoids the upper stroke of Dhaalu. Both fili retain separate anchors. The previous joins have priority, so ތަފާތު joins the first two letters while ފާތު can join in isolation. The same competition occurs in ތަފާތެ. The article uses ten of the twelve additions. The footer shows the two other pairs alongside ގޮތް.

| Pair | Example |
| --- | --- |
| ގތ | ގޮތް |
| ހއ | ހައް |
| ހނ | ހެން |
| ވނ | ވެނީ |
| ށވ | ށްވެ |
| ކދ | ކުދި |
| ތފ | ތަފާ |
| ފތ | ފާތު |
| ދއ | ދައް |
| ލވ | ލުވާ |
| ތށ | ތަށް |
| ލނ | ލުން |

## Rebuild

Copy fonts/0.9.5/AkuruLuma095-Regular.ttf here. Use Python 3.12, fontTools 4.61.1, NumPy, SciPy, Pillow with RAQM, DejaVu Sans, Linux libharfbuzz.so.0 and FreeType. Run in order.

    python build.py
    python draw.py
    python test.py
    python verify.py
    python contacts.py
    python sweep.py
    python pages.py
    python grid.py

The intermediate skeleton.ttf is incomplete. The output of draw.py is the finished font. Tests cover all 34 pairs with 121 mark patterns each. 598 patterns joined including 38 new ones. At 1000 ppem the raster audit checks active pairs, individual article words and all 1,444 ordered combinations of new clusters. In 20 cases an earlier rule joins the middle letters. The other 1,424 produce both joins. Highlight positions come from HarfBuzz output compared with 0.950 at matching cluster indices. Counts include the title and exclude the footer. See results.txt for Linux test results.
