import csv
from pathlib import Path

path = Path(__file__).resolve().parent / 'working/interlinear-source.tsv'

updates = {
    47: ('if it is grafted at the proper time', 'Raysowne matches Middle English raysoun/resoun, “reason” or “reasonably.” The preceding grafting instructions give a September–April window and the next line promises fruit the following season; this context supports “at the proper time,” but the exact phrase remains editorial.'),
    61: ('every year, without fail', 'The source has the anomalous form oust-drede. Read as out + drede, it recalls the attested Middle English idiom out of drede/withouten drede, “without doubt, surely”; in this vine-manuring context, “without fail” gives the clearest modern sense.'),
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
    175: ('carsindyllys (a name combining cress and lily), strawberries, and motherwort', 'This is one item in a continuous herb list, so a plant name is required. Amherst records Carsyndylls as “cress, and lily ?”; a later specialist plant-name study analyzes it as a hybrid of “cress” and “dyllys” (lily/daffodil), but the referent remains uncertain.'),
    180: ('hollyhock, coriander, peony, and weld (dyer’s rocket)', 'This is one item in the herb list. Middle English wold/wolde is a documented spelling variant of weld, the dyer’s rocket (Reseda luteola); that lexical evidence and the list context support this reading.'),
    187: ('saffron must have beds well made with manure—truly', 'The syntax makes saffron the subject of “will have,” with beds as its required condition; the next line says the beds are made with dung and the following line says this is necessary if they are to bear. Lesyng means “lying” or “falsehood,” so without lesyng is idiomatically “truly” or “without fail.”'),
    176: ('ox-tongue (langbefe), tutsan, tansy, and fieldwort', 'Amherst identifies Langbefe as ox-tongue/bugloss and Totesayne as Hypericum.'),
    178: ('daffodil, unidentified redenay, primrose, and oculus Christi', 'Amherst’s plant list leaves Redenay without an identification.'),
}

confidence = {
    30: 'high', 47: 'medium', 61: 'medium', 69: 'high', 133: 'high', 161: 'high', 163: 'high', 165: 'high',
    167: 'high', 170: 'high', 172: 'high', 173: 'high', 175: 'medium', 176: 'high',
    180: 'medium', 187: 'high',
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
