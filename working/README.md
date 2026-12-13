# Interlinear working source

This directory contains the editorial working layer for the three-part edition.

- `interlinear-source.tsv` has one row for each of the 196 committed transcription lines.
- `glossary.tsv` contains the 489 source terms requiring lookup or confirmation.

The `original_digitized_text` field is copied from the committed transcription. The `literal_gloss` field is a provisional line-level working gloss. The `interpretive_translation` field is inherited from the existing readable translation at couplet granularity where available. It is intentionally marked for line-level editorial review before final EPUB/PDF rendering.

Every provisional row carries a review note and `low` confidence. No provisional field should be silently promoted to final copy.
