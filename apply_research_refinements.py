import csv
from pathlib import Path

path = Path(__file__).resolve().parent / 'working/interlinear-source.tsv'

updates = {
    30: ('like the blade and edge of a knife', 'The printed reading is “bake”; context and Amherst’s later quotation support “blade.”'),
    69: ('these are hardy herbs', 'Amherst explicitly glosses “herbys vn-meke” as “hardy.”'),
    133: ('use it in cooking and for sauces as well', 'Amherst’s note glosses “sewese” as “sauces.”'),
    160: ('clary, thyme, hyssop, and orache', 'Amherst identifies orage as garden orache (Atriplex hortensis); ope remains interpreted as hyssop.'),
    161: ('mint, savory, garden cress, and spinach', 'Amherst identifies tuncarse as garden cress.'),
    163: ('fennel, southernwood, wormwood, and ribwort', 'Amherst’s plant list confirms the southernwood and wormwood identifications.'),
    165: ('hart’s-tongue, polypody, yarrow, and comfrey', 'Amherst explicitly notes that parrow is a mistake for yarrow.'),
    167: ('iris, valerian, scabious, and spearwort', 'Amherst identifies Gladyn as iris; Britten–Holland gives Gladwyn/Gladyn as stinking iris (Iris foetidissima).'),
    170: ('great centaury, horse-heal, adder’s-tongue, and bigold', 'Amherst’s Byguit and Britten–Holland’s Bigold identify the final plant as Chrysanthemum segetum.'),
    172: ('waybread (plantain), groundsel, alexanders, and bruise-wort', 'Amherst’s Weȝbrede is Plantago major, modern waybread/plantain.'),
    173: ('celery, lavender, radish, sanicle, and white mustard', 'Amherst identifies Merege as celery and Seueny as white mustard.'),
    175: ('carsindyllys [possibly cress or lily], strawberries, and motherwort', 'Amherst records Carsyndylls as “cress, and lily ?”; the identification remains uncertain.'),
    176: ('ox-tongue (langbefe), tutsan, tansy, and fieldwort', 'Amherst identifies Langbefe as ox-tongue/bugloss and Totesayne as Hypericum.'),
    178: ('daffodil, unidentified redenay, primrose, and oculus Christi', 'Amherst’s plant list leaves Redenay without an identification.'),
}

confidence = {
    30: 'high', 69: 'high', 133: 'high', 161: 'high', 163: 'high', 165: 'high',
    167: 'high', 170: 'high', 172: 'high', 173: 'high', 176: 'high',
}

rows = []
with path.open(newline='') as handle:
    reader = csv.DictReader(handle, delimiter='\t')
    fields = reader.fieldnames
    for row in reader:
        number = int(row['line'])
        if number in updates:
            row['interpretive_translation'], row['notes'] = updates[number]
        if number in confidence:
            row['confidence'] = confidence[number]
        rows.append(row)

with path.open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
