import csv
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
rows = list(csv.DictReader((ROOT / 'working/interlinear-source.tsv').open(), delimiter='\t'))
SECTIONS = [
    ('The Feat of Gardening', 1, 12),
    ('Setting and Rearing of Trees', 13, 20),
    ('Grafting of Trees', 21, 48),
    ('Cutting and Setting of Vines', 49, 66),
    ('Setting and Sowing of Seeds', 67, 98),
    ('Sowing and Setting of Worts', 99, 124),
    ('The Kind of Parsley', 125, 148),
    ('Other Manner of Herbs', 149, 184),
    ('The Kind of Saffron', 185, 196),
]


def esc(value):
    return html.escape(value).replace('\n', '<br>')


def section_rows(start, end):
    return [row for row in rows if start <= int(row['line']) <= end]


md = [
    '# The Feat of Gardening', '', '## Three-layer interlinear edition', '',
    'The Markdown source retains the complete editorial record. The publication renderings use two derivative sections per poem section: original plus interpretive modern English, followed by original plus close transliteration.', '',
    '| Line | Original digitized text | Expanded text | Literal modern-English gloss | Interpretive modern-English rendering | Notes | Confidence |',
    '| ---: | --- | --- | --- | --- | --- | --- |',
]
for row in rows:
    values = [row[key].replace('|', '\\|') for key in ('line', 'original_digitized_text', 'expanded_text', 'literal_gloss', 'interpretive_translation', 'notes', 'confidence')]
    md.append('| ' + ' | '.join(values) + ' |')
(ROOT / 'feate-of-gardening-interlinear.md').write_text('\n'.join(md) + '\n')


css = '''
@page { size: A4 portrait; margin: 14mm 13mm; }
body { font-family: Georgia, serif; font-size: 10pt; line-height: 1.3; }
h1 { font-size: 20pt; margin-bottom: 4pt; }
h2 { font-size: 14pt; margin-top: 18pt; page-break-after: avoid; }
h3 { font-size: 11pt; margin-top: 12pt; page-break-after: avoid; }
p.intro { margin-bottom: 12pt; }
table { border-collapse: collapse; width: 100%; table-layout: fixed; margin: 5pt 0 13pt; }
th, td { border: 0.45pt solid #888; padding: 5pt; vertical-align: top; overflow-wrap: anywhere; }
th { background: #eee; text-align: left; }
th.line, td.line { width: 9%; text-align: center; }
th.original, td.original { width: 40%; font-family: 'Junicode', 'DejaVu Serif', serif; }
th.derivative, td.derivative { width: 51%; }
th.note-line, td.note-line { width: 9%; text-align: center; }
th.note, td.note { width: 91%; }
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
.apparatus { page-break-before: always; }
'''

parts = [
    '<!doctype html><html><head><meta charset="utf-8"><title>The Feat of Gardening</title><style>', css,
    '</style></head><body><h1>The Feat of Gardening</h1>',
    '<p class="intro">Publication layout: every table has at most three columns—line reference, unchanged original text, and one derivative layer. Each poem section appears twice: first with an interpretive modern-English rendering for easy reading, then with a close transliteration. Editorial expansions, notes, and confidence are collected in the apparatus.</p>',
]
for title, start, end in SECTIONS:
    section = section_rows(start, end)
    parts.append(f'<h2>{esc(title)} <span class="line-ref">({start}–{end})</span></h2>')
    parts.append('<h3>Original and modern interpretation</h3><table><thead><tr><th class="line">Line</th><th class="original">Original</th><th class="derivative">Modern interpretation</th></tr></thead><tbody>')
    for row in section:
        parts.append(f'<tr><td class="line">{esc(row["line"])}</td><td class="original">{esc(row["original_digitized_text"])}</td><td class="derivative">{esc(row["interpretive_translation"])}</td></tr>')
    parts.append('</tbody></table>')
    parts.append('<h3>Original and close transliteration</h3><table><thead><tr><th class="line">Line</th><th class="original">Original</th><th class="derivative">Close transliteration</th></tr></thead><tbody>')
    for row in section:
        parts.append(f'<tr><td class="line">{esc(row["line"])}</td><td class="original">{esc(row["original_digitized_text"])}</td><td class="derivative">{esc(row["literal_gloss"])}</td></tr>')
    parts.append('</tbody></table>')
parts.append('<div class="apparatus"><h2>Editorial apparatus</h2><p>Expansions, lexical notes, botanical decisions, and confidence labels are keyed to the line reference.</p><table><thead><tr><th class="note-line">Line</th><th class="note">Expansion / note / confidence</th></tr></thead><tbody>')
for row in rows:
    apparatus = f"<b>Expanded:</b> {esc(row['expanded_text'])}<br><b>Note:</b> {esc(row['notes'])}<br><b>Confidence:</b> {esc(row['confidence'])}"
    parts.append(f'<tr><td class="note-line">{esc(row["line"])}</td><td class="note">{apparatus}</td></tr>')
parts.append('</tbody></table></div></body></html>')
(ROOT / 'feate-of-gardening-interlinear.html').write_text(''.join(parts))
