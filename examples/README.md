# Version 0.5 examples

`handwriting/Akuru-Luma-Handwriting-Reference.png` compares a crop of the supplied photograph with the same Unicode passage typed in the current font. Its lower text is newly typeset from the existing original news summary. The main reference style has optional bridges off.

`handwriting/Akuru-Luma-Connection-Spacing.png` compares identical diagnostic strings at equal font size in v0.4 and v0.5, with optional connections on. It shows changed outer spacing; the bridge shapes are unchanged.

`news/Akuru-Luma-Mihaaru-Page.png` is an A4, 300 dpi, two-column page in the reference style. The text is an original selective summary based on the linked Mihaaru report, not the full protected article. Read the right column first.

Renderers use Pillow with Raqm, fontTools and uharfbuzz. The handwriting comparison also requires the separately supplied original photograph. No image-generation model is used for typography.

## Connected-style page and marked joins

`news/Akuru-Luma-Joining-On.png` renders the same original selective news summary using the canonical version 0.5 font with experimental `ss04` enabled. It contains 19 selected connected pairs: 7 Meemu–Alifu, 4 Meemu–Haa, 5 Meemu–Gaafu and 3 Meemu–Noonu. Three appear in the headline, one in the small source label and fifteen in the body.

`news/Akuru-Luma-Joins-Marked.png` overlays hollow red rings at the 19 connection points. Eighteen use added bridge ink; one Meemu–alternate-Noonu pair retains an existing touching junction. The ring positions were mapped from the font's actual HarfBuzz shaping and checked against the rendered ink. The underlying text is unchanged. This is a diagnostic font specimen, not a claim that these four experimental pairs are universal traditional joining rules.

The adjacent JSON files record render metadata, the `ss04` on/off shaping audit and annotation coordinates. Original development paths in those records are provenance; they are not build dependencies. All three news PNGs are 2480 × 3508 pixels at 300 dpi. The text remains an original selective summary of the linked Mihaaru report, not the complete article.
