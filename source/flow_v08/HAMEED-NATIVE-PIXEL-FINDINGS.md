# Hameed contact: reinspection of original pixels

29 December 2026. This is a new sensitivity analysis of a previously recorded
contact candidate, not the discovery of another handwriting sample or letter
pair. No font outlines or joining rules changed.

## Source and scope

Hassan Hameed's creator page identifies the page as handwriting from his school
years. The exact writing year is not established. The original JPEG was obtained
from the creator URL below and validated as 1304 × 1600 px with SHA-256
`4d33e0b2b1cace4b4a87117c7c70618c1359f82afd05e6b763824d5e17d093a5`.

The complete page was visually inspected, including its ruled paper, mixed
Thaana and Arabic, and separate upper/lower marks. The measured region is the
previously identified body contact at native rectangle `[740,633,810,660]`.
It is only 70 × 27 original pixels; enlargement cannot supply missing detail.

The previous body seeds were `[750,654]` and `[786,643]`. The deterministic
selection method chooses the darkest native pixel in each 3 × 3 neighborhood,
breaking ties by distance to the original seed. The fixed measurement pixels
are `[750,654]` (grayscale 2) and `[785,644]` (grayscale 49).

## Results

| Strict grayscale threshold | Four-connected pixels | Eight-connected pixels |
| --- | --- | --- |
| Below 50,70,90,100 | Separate | Separate |
| Below 110 | Separate | Connected |
| Below 120,130,150 | Connected | Connected |

Here four-connected means that side-sharing pixels count as neighbors;
eight-connected also accepts diagonal neighbors. The connection therefore does
not depend solely on corner-touching pixels at thresholds 120–150.

The first eight-connected threshold is **104**: a path exists through pixels
of grayscale at most 103. Its weakest path pixels are `[767,654]` and
`[773,652]`. The first four-connected threshold is **117**: its weakest pixel
is `[771,653]`, grayscale 116. Both first paths run through native y=644–655.
The threshold-controlling pixels sit at y=652–654, low in the previously
annotated body rectangle `[742,635,806,657]`.

At threshold 150 the relevant connected component contains 216 pixels and
occupies native rectangle `[744,637,798,657]`. It does not touch the inspection
ROI boundary. At thresholds 170 and above it reaches the top ROI edge, so
lighter-threshold connectivity can include additional content and is less
specific. No high-threshold cleanup was used to manufacture a connection.

This is consistent with the visible lower tail/bowl contact and the previous
eight-connected threshold observation. It is stronger evidence for a local
static contact than a single enlarged, smoothed preview. It does **not** settle
the letters, the full word, whether a pen was lifted, or whether a writer would
join the same pair with other fili.

## Implementation consequence

This crop remains a geometry specimen with unconfirmed transcription. The
right body was previously tentatively identified as Noonu; the left body is
unconfirmed. No modern Unicode pair is assigned by this analysis.

The visibly lower contact differs from the upper-shoulder bridges in the
existing experimental Meemu pairs. It suggests studying contextual lower-tail
and bowl shapes together, while keeping heads and fili separate. It does not
justify assigning that construction to any particular letter pair yet.

A separate measurement of the existing 0.710 font confirms that every added
connector lies in the upper 41% of the combined component body height; the
highest begins about 4% below that body's top. This uses connector and body
bounding boxes, with 0 at the top and 1 at the bottom, and is recorded in
`research/0.8/engineering/current-connector-band-analysis.json`. The manuscript's
threshold-controlling pixels lie about 77–86% down its manually annotated body
box. These are different bounding-box measurements in different hands, so they
must not be converted into an exact font placement formula. They support the
qualitative observation that the contact locations differ substantially.

## Reproduce

Run from the repository root, supplying the separately obtained original
JPEG. The manifest enforces its exact hash and dimensions.

```sh
python source/flow_v08/contact_inspector.py \
  --image research/0.8/work/hh_handwriting.jpg \
  --manifest source/flow_v08/hameed-contact-manifest.json \
  --output research/0.8/engineering/hameed-contact-native-analysis.json
```

The full measurements and native path coordinates are recorded in that JSON.
The original image is a research input, not a font outline source. This work
does not authorize redistribution of the complete third-party page.

## Sources

- Creator attribution: https://hassanhameed.com/thaana-fonts/
- Original raster: https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg
- Archived source coordinates and interpretation: `research/0.6/work/research_v06/ductus/ductus-independent-contact-review.json`
- Prior independent review: `research/0.6/work/research_v06/ductus/ductus-independent-contact-review.md`
