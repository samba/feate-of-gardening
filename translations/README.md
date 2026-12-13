# Translation targets

`languages.tsv` records the language targets derived from the project’s North America and Europe language list. Codes use ISO 639-1 where available and ISO 639-3 for more specific targets. Family or umbrella entries use ISO 639-5 or a family code and are marked `translation_target=false`; they require selection of a specific language before an artifact can be produced.

The source for each translation is the modern interpretive layer in `working/interlinear-source.tsv`, not the close translation or the diplomatic original. Each completed target should produce a language-specific EPUB and PDF, preserve line references, retain attribution to the source edition, and record the translation method and confidence in a companion manifest.

The target list includes languages and language families because the original request used both kinds of category. It does not imply that a single translation can be made into a family such as “Mayan languages” or “Sámi languages.”
