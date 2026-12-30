# 0.980 joining study

The [reference passage](../../research/0.6/work/research_v06/report/figures/reference-passage.png) keeps the eight mapped base pairs in ދިވެހިރާއްޖެގެ އެންމެ apart. The [separate Hameed crop](../../research/0.6/work/research_v06/report/figures/hameed-contact-candidate.png) shows a tail meeting a lower bowl and two distinct upper marks. The letter identities there are unresolved. These drawings apply that low contact principle as a design hypothesis. No new historical joining rules are claimed.

## Drawing choices

The right letter's terminal becomes the connecting curve. Each landing uses the left letter's existing contour.

## Review of all 58 previous pairs

The previous font was shaped in one marked context per pair. The comparison considered the depth and width of the lower turn, the thickness of the returning stroke, the separation of the heads and the space for fili. The photographed contact is a visual guide. It does not identify a named pair. The eight recorded gaps remain separate.

The widest V shapes in Faafu and Laamu had a deep corner. The new curves start turning earlier, with a thinner stroke returning to the left letter. Three Gaafu exits now have a lighter shoulder. Short connections and forms with distinct counters were retained where the existing curve already met the lower stroke cleanly. The four Meemu families were kept with their existing contextual drawings. The outline test checks the set of changed ink pairs against curves.py.

| Existing pair | Example | Decision |
| --- | --- | --- |
| ހނ | ހިން | Retain |
| ހކ | ހަކީ | Retain |
| ހއ | ހައި | Retain |
| ށއ | ށެއް | Retain |
| ށވ | ށެވެ | Retain |
| ނއ | ނައި | Retain |
| ނވ | ނެވަ | Retain |
| ނގ | ންގެ | Round the lower turn |
| ރކ | ރަކު | Retain |
| ރމ | ރުމަ | Round the lower turn |
| ރތ | ރިތަ | Retain |
| ކހ | ކިހާ | Retain |
| ކށ | ކަށެ | Retain |
| ކނ | ކަން | Retain |
| ކރ | ކުރަ | Retain |
| ކވ | ކެވެ | Retain |
| ކދ | ކުދި | Retain |
| ކތ | ކަތް | Retain |
| ކޔ | ކިޔު | Retain |
| އކ | އްކަ | Retain |
| އވ | އެވެ | Retain |
| އމ | އަމާ | Retain |
| އދ | އަދި | Retain |
| އލ | އަލި | Retain |
| އގ | އިގެ | Retain |
| ވނ | ވަނަ | Retain |
| ވއ | ވެއެ | Retain |
| މހ | މަހަ | Retain |
| މށ | މަށް | Retain |
| މނ | މަނަ | Retain |
| މކ | މަކީ | Retain |
| މއ | މައަ | Retain |
| މތ | މަތީ | Retain |
| މލ | މާލު | Retain |
| މގ | މަގަ | Retain |
| ފހ | ފަހަ | Round the lower turn |
| ފނ | ފަން | Round the lower turn |
| ފއ | ފައި | Round the lower turn |
| ފތ | ފާތެ | Round the lower turn |
| ފލ | ފިލި | Round the lower turn |
| ދއ | ދައި | Round the lower turn |
| ދގ | ދިގު | Round the lower turn |
| ތށ | ތަށް | Retain |
| ތނ | ތަނަ | Retain |
| ތރ | ތަރު | Retain |
| ތކ | ތަކަ | Retain |
| ތއ | ތައް | Retain |
| ތވ | ތެވެ | Retain |
| ތފ | ތަފާ | Retain |
| ލނ | ލަން | Round the lower turn |
| ލކ | ލަކަ | Round the lower turn |
| ލއ | ލައި | Round the lower turn |
| ލވ | ލެވެ | Round the lower turn |
| ލޔ | ލިޔެ | Round the lower turn |
| ގނ | ގަން | Lighten shoulder |
| ގޅ | ގުޅު | Lighten shoulder |
| ގއ | ގައި | Retain |
| ގތ | ގޮތަ | Lighten shoulder |

## New contacts

The inventory considers marked bases still free in 0.970. We excluded repeats, preserved the eight mapped boundaries and left closed starts alone. The trial for ޝނ had a 43-unit overlap at a 399-unit offset and was left out. Dhaalu needs extra space after Baa in ބަދަލުތައް. Its new forms have 36 extra units of advance. Each new pair is enabled only for the displayed context.

| Pair | Context |
| --- | --- |
| ދނ | ދޭން |
| ދލ | ދަލު |
| އރ | އިރު |
| ރބ | ރިބާ |
| ކބ | ކޮބާ |
| ސފ | ސިފަ |
| ސމ | ސަމާ |
| ސހ | ސޭހަ |
| ތޖ | ތަޖު |

## Build and verification

Place fonts/0.9.7/AkuruLuma097-Regular.ttf here. Use Python 3.12, fontTools, NumPy, SciPy, Pillow with RAQM, DejaVu Sans, Linux libharfbuzz.so.0 and FreeType. Run in order.

    python build.py
    python draw.py
    python space.py
    python review.py
    bash final.sh
    python allpairs.py

Only the output of space.py is the final TTF. The spacing data is included. To recompute it, run bash candidate.sh in a scratch copy after build.py, then rerun space.py and the final checks. The diagnostic script measures touching marks and records the clearance for the two facing marks and both joined forms. The final run checks the article and 73,750 mixed cases in both orders, including the 17 revised families. Some ordered sequences occur twice. Raster checks use 1000 ppem at 50% coverage. The 195 highlights come from actual shaped glyphs, including the heading and excluding the footer. Native Apple Pages remains unverified.
