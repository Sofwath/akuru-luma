# Akuru Luma 0.920

Copy fonts/0.9.1/AkuruLuma091-Regular.ttf into this folder. Tested with Python 3.12, fontTools 4.61.1, NumPy, SciPy, Pillow with RAQM, system libharfbuzz.so.0 and DejaVu Sans on Linux.

Run in order

    python build.py
    python fit.py
    python audit.py
    python test.py
    python pages.py
    python proof.py

build.py makes draft.ttf. Only fit.py makes the finished TTF. The drafts are local intermediates. New quadratic paths complete the base alphabet. Dotted forms reuse their parent contours. The five previous pen studies have a slight bend. The 24 existing alternates have modified curves and selected terminals. The 15 new alternates use optical variations of the base drawings. These are design experiments, not independent handwriting samples.

The calt lookup skips combining marks. It uses repeats and classes of preceding strokes and incoming shapes to choose alternates. The earlier Meemu ligature drawings remain. fit.py measures facing edges by scanline and adds contextual advance adjustments to the left glyph in RTL text. extra.json supplies four pair adjustments for neighboring marks.

audit.py uses FreeType at 1000 ppem with an alpha threshold of 128. The audit covers the 16 join contacts, 78 forms with 11 marks each, and inter-glyph overlaps within the individual words of article.txt. It does not establish universal collision freedom. test.py checks default HarfBuzz shaping, including 39 × 39 × 11 pairs with the same mark on each letter. Test suites overlap. Timings include Python extraction. See results.txt.

The A4 comparison uses identical lines at 113 pixels for body text on both pages. The 0.910 reference has been rendered again to match the new layout. Pages and native Core Text have not been tested with 0.920.
