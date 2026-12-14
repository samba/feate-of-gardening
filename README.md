# The Feat of Gardening

This repository presents a digitized and translated edition of *The Feat of
Gardening*, a late-medieval English gardening poem preserved in Alicia M.
Tyssen Amherst’s 1894 printed edition.

## What the poem is for

The poem is a practical teaching text for a gardener. Its speaker explains
what a gardener should know throughout the year: how to dig, plant, sow, graft
trees, set vines, support vegetables, dry seed, prepare herbs, and cultivate
saffron. The closing line attributes the instruction to “mayster Ion Gardener.”

The poem’s purpose is therefore procedural rather than literary ornament alone:
it organizes seasonal horticultural knowledge into memorable verse. Some plant
names, abbreviations, damaged readings, and practical details remain uncertain;
the edition preserves those uncertainties instead of silently replacing the
source text.

### A working historical hypothesis

The poem may preserve a body of older, inherited horticultural knowledge that
John Gardener versified for transmission to later generations. Its combination
of manure, ash, clay, moss, wood, seed saving, seasonal timing, grafting,
vegetables, herbs, and saffron can be read as an integrated approach to
maintaining fertility and useful production.

This remains a hypothesis, not an established fact. The surviving text does
not prove that John composed an earlier lost work, or that he was consciously
responding to a decline in practical knowledge. Nor does the poem describe a
complete self-sustaining farm: it focuses on garden practice rather than
livestock, field rotation, labor, storage, or land tenure. “Holistic” is used
here as a modern interpretive description, not as a medieval category.

### A contemporary civic reflection

Communities that produce a meaningful share of their own food can strengthen
local resilience: knowledge, resources, and responsibility remain distributed
among households and neighbors. In turn, resilient communities may support
healthier democratic life through social cohesion, practical mutual reliance,
and greater local autonomy.

This is a contemporary civic interpretation of the poem’s integrated garden
practice, not a claim about what John Gardener consciously intended or a
conclusion established by the surviving text alone.

## Start with the modern edition

For the easiest reading experience, begin with the modern interpretive edition:

- [Modern English HTML](translations/feate-of-gardening-modern.html)
- [Modern English PDF](translations/feate-of-gardening-modern.pdf)
- [Modern English EPUB](translations/feate-of-gardening-modern.epub)

The close edition stays nearer to the source syntax:

- [Close-translation HTML](translations/feate-of-gardening-close.html)
- [Close-translation PDF](translations/feate-of-gardening-close.pdf)
- [Close-translation EPUB](translations/feate-of-gardening-close.epub)

For line-by-line study, use the [interlinear Markdown edition](feate-of-gardening-interlinear.md).
It keeps the original digitized form, abbreviation expansions, close gloss,
modern interpretation, editorial notes, and confidence level together.

## Original text and research record

- [Image transcription](feate-of-gardening-image-transcription.md) — the
  committed transcription of the supplied scan, preserving historical letters,
  spelling, word division, superscripts, and line order.
- [Original scan](Feate%20of%20Gardening.pdf) — the image authority for the
  transcription.
- [Translative reference](TRANSLATION_REFERENCE.md) — editorial authority order
  and rules for keeping original, close, and interpretive layers distinct.
- [Interpretation alternatives](working/interpretation-alternatives.tsv) —
  unresolved or competing readings retained for review.
- [Attribution manifest](references/ATTRIBUTIONS.md) — source provenance,
  retained references, and rights boundaries.

## Other-language translations

The target languages and their internationally recognized codes are listed in
[`translations/languages.tsv`](translations/languages.tsv). The completed
machine-assisted Markdown translations are in
[`translations/markdown/`](translations/markdown/). Each file preserves the
196 line references and presents the original text beside its translation.

The current committed set contains 50 completed language drafts. Additional
targets remain recorded as unavailable or incomplete; they are not presented
as finished translations. All drafts are machine-assisted and unreviewed, so
they require human linguistic and literary review before scholarly use.

For pull requests that change a completed translation Markdown file, GitHub
Actions runs [`translations/render_markdown.py`](translations/render_markdown.py)
and uploads one PDF and one EPUB per completed language as the
`translation-publications` workflow artifact. The reader-facing rendered
tables contain only a line reference, the original, and the derivative
translation.

## Rebuilding multilingual publications

Install Pandoc and WeasyPrint, then run:

```sh
python3 translations/render_markdown.py
```

Outputs are written to `translations/build/`, which is intentionally ignored
because the workflow regenerates them from versioned Markdown.

## Sources and licensing

The historical source, dictionaries, and contextual references are documented
in [`references/README.md`](references/README.md) and
[`references/ATTRIBUTIONS.md`](references/ATTRIBUTIONS.md). Project-authored
code and editorial material use separate licenses; see
[`LICENSE`](LICENSE), [`LICENSE-CODE`](LICENSE-CODE), [`LICENSE-TEXT`](LICENSE-TEXT),
[`NOTICE`](NOTICE), and [`RIGHTS.md`](RIGHTS.md).
