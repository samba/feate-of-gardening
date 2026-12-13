# Interlinear working source

This directory contains the editorial working layer for the three-part edition.

- `interlinear-source.tsv` has one row for each of the 196 committed transcription lines.
- `glossary.tsv` contains the 489 source terms requiring lookup or confirmation.

The `original_digitized_text` field is copied from the committed transcription. The `expanded_text` field records editorial expansion of abbreviations. The `literal_gloss` field gives a close modern-English gloss, while `interpretive_translation` gives the readable sense. The generated Markdown, HTML, PDF, and EPUB are rebuilt from this TSV.

Confidence labels describe evidence status: `high` marks a stable reading and sense; `medium` marks a contextual or grammatical judgment; `low` preserves an unresolved reading or plant identification for review. No low-confidence reading should be silently promoted to final copy.
