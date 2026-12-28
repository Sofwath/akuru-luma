# Smart fili data and font notices

This build reuses the user's saved **Fili Lab 0.3** aggregate corpus, recovered
from `Fili-Lab-0.3.zip`. It does not fetch articles, models or personal data.

Keep the original Noto license and notices supplied with the handwritten base.
Noto font outlines are licensed under the **SIL Open Font License 1.1**. The new
font has its own family name. The lettering in the reference photograph was
supplied by the user; its original designer was not independently identified.

News word frequencies and pairs were filtered and aggregated in the earlier
project from [d3b4g, Dhivehi Corpus](https://huggingface.co/datasets/d3b4g/dhivehi-corpus/tree/e31edff83cfddb683469cd02302832ae74ef6869),
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original articles
remain with their respective rights holders. Raw articles are excluded.

Wikipedia-derived vocabulary and counts come from **Dhivehi Wikipedia
contributors**, via [Wikimedia 20231101.dv](https://huggingface.co/datasets/wikimedia/wikipedia/tree/fddf92f9d85c8753cc8f0bb97f95ad0aa34894d4/20231101.dv).
See [Dhivehi Wikipedia](https://dv.wikipedia.org/) and article histories for
authorship. Adapted Wikipedia-derived aggregate tables retain
[CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

The prior vocabulary also incorporated the user's Fili Lab 0.2 and
[Thaana for ChatGPT v0.8.0](https://github.com/Sofwath/thaana-for-chatgpt/tree/v0.8.0)
work. The earlier experiment was inspired by Tashkeel Kitab by ieasybooks; no
Arabic model was imported. The recovered original notice is `../../handwriting_v05/source/editor/NOTICE.md`.

Changes here include stronger ranking thresholds, frequency cutoffs, a bounded
rule budget, two-missing-mark rules, ambiguity exclusions, exact word boundaries,
contradictory-context blockers, independent handwriting and proofing controls.
The corpus is not a linguistically reviewed dictionary. Relative candidate
scores are not calibrated probabilities. Compiler verification is not a new
held-out language-quality evaluation.

Every font feature affects glyph display only. Stored Unicode and copied plain
text remain unchanged. Review and apply actual spelling changes in the editor.
