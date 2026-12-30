# 0.910 handwriting study

Copy the 0.900 TTF from fonts/0.9 here and run python draw.py. The script checks the input hash and replaces seven outlines with original quadratic paths. The wider right-hand entry and tapered left-hand release simulate changing pressure. These are design choices, not measurements from a new handwriting sample.

Use the same dependencies as source/smart_v090. Copy old.ttf from its build, plus article.txt and news.json. Run test.py and geometry.py for validation, then proof.py and pages.py for the PNG specimens. The 0.900 comparison and the 0.910 page share the same sample text. The tests measure shaping and stroke contact, not perceived naturalness.
