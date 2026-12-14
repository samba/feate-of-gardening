# Translation targets

`languages.tsv` records the language targets derived from the project’s North America and Europe language list. Codes use ISO 639-1 where available and ISO 639-3 for more specific targets, following the [ISO 639 standard](https://committee.iso.org/iso-639-language-code) and the [ISO 639-3 registration authority](https://iso639-3.sil.org/code_tables/639/data). Family or umbrella entries use ISO 639-5 or a family code and are marked `translation_target=false`; they require selection of a specific language before an artifact can be produced.

The source for each translation is the modern interpretive layer in `working/interlinear-source.tsv`, not the close translation or the diplomatic original. Each completed target should produce a language-specific EPUB and PDF, preserve line references, retain attribution to the source edition, and record the translation method and confidence in a companion manifest.

The target list includes languages and language families because the original request used both kinds of category. It does not imply that a single translation can be made into a family such as “Mayan languages” or “Sámi languages.”

## Rights and provenance

Machine-assisted drafts must identify their provider, generation date, target
language code, and review status. Unreviewed provider output is not presented
as a scholarly translation and is not covered by a blanket project license.
Reviewed project-authored translation and editorial material is CC BY 4.0;
see [`../LICENSE-TEXT`](../LICENSE-TEXT), [`../NOTICE`](../NOTICE), and
[`../RIGHTS.md`](../RIGHTS.md).

## PR rendering

The `Render translation publications` GitHub Actions workflow runs for pull
requests that change translation Markdown or the renderer. It validates the
196-line structure, skips drafts marked unavailable, and uploads one PDF and
one EPUB per completed language as the `translation-publications` workflow
artifact. Reader-facing tables contain only a line reference, the original,
and the translated derivative.
