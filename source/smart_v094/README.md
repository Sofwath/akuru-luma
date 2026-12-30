# 0.940 handwriting and mark variation

Use the Python environment described in source/smart_v092 (Python 3.12, fontTools 4.61.1, NumPy, SciPy, Pillow with RAQM, DejaVu Sans and Linux libharfbuzz.so.0). Copy fonts/0.9.2/AkuruLuma092-Regular.ttf here. Run in a clean directory.

    python join.py
    mv AkuruLuma093-Regular.ttf first.ttf
    python refine.py
    python forms.py
    python finish.py
    python clearance.py
    mv corrected.ttf AkuruLuma094-Regular.ttf
    python test.py
    python contacts.py
    python sweep.py
    python validate.py
    python proof.py
    python repeats.py
    python pages.py

The first three commands recreate the 0.930 study for comparison. The final TTF is the output of clearance.py. The study itself was never a stable release. The hash of both binaries and recorded test results are in results.txt.

## Scope

The four Meemu joins have lighter centers. Six further pairs use a continuous return drawn into the first letter. See join.py for the applicable vowel combinations. The design keeps the eight separated pairs in the mapped reference passage apart. It does not establish historical joining rules.

Seven fili have new drawn alternates and four use contour adjustments. The existing 39 alternate bases are retained. Contextual substitution chooses the alternate after a hand form, for the second mark on a joined pair, or when an identical vowel recurs on neighboring bases. The default feature uses deterministic choices. Optional color mode may use the original mark drawings.

The fitting pass measures marked Meemu variants and applies equal and opposite placement adjustments to avoid mark clashes. Individual checks use a 1000 ppem raster at alpha 128. The tests cover 429 repeated triples, 858 letter/mark cases, 511 activated joins in isolation, and the sample article words. These checks overlap and do not guarantee every string, app, or size. The article and heading together have 72 joins, 132 alternate letters and 218 alternate marks. The 0.930 and 0.940 samples have identical line breaks and sizes.
