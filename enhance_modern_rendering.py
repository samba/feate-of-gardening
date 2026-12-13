import csv
from pathlib import Path

path = Path(__file__).resolve().parent / 'working/interlinear-source.tsv'

updates = {
    13: ('in the month of January', 'MED: calender; Ianuar. Modernized from “January calendar.”'),
    15: ('to graft apples and pears onto them', 'MED: graffen; appul; pere. “Them” refers to the trees.'),
    16: ('and which trees are suitable to bear fruit together', 'MED: kynd; beren. Modernized “compatible.”'),
    17: ('pair apples with apple trees', 'The couplet states that like stock is the best pairing.'),
    19: ('as for pears, I recall', 'ȝorne remains contextually interpreted; the line is incomplete in sense until line 20.'),
    25: ('clean the cut surface of the tree’s rootstock', '“Stock” is rendered as “rootstock” for modern horticultural readers.'),
    29: ('so that the graft can take root and grow', 'Modernized idiom; the source says “be made to life.”'),
    35: ('the graft’s bark must meet the rootstock’s bark', '“Stock” is rendered as “rootstock” in the interpretive layer.'),
    36: ('the two bark surfaces must meet as closely as possible', 'Modernized “accord.”'),
    43: ('use a strip of hazel bark to bind it', 'A withy is rendered by its practical function; the close gloss retains “withy.”'),
    45: ('if you do not do this, understand what will happen', 'The source wording is positive but the following line gives the negative consequence; interpretation follows context.'),
    47: ('if it is grafted at “raysowne” [uncertain reading]', 'The source word remains unresolved; no modern seasonal meaning is silently supplied.'),
    49: ('remember how to plant vines', 'Modernized “setting of vines.”'),
    56: ('the cutting should have three joints', '“Knots” is interpreted horticulturally as stem joints/nodes.'),
    58: ('leave one joint above the soil', 'Modernized “above ground.”'),
    60: ('prepare the soil with manure', 'Modernized “aske to be dyȝte.”'),
    64: ('support them with wooden supports', 'Modernized “forks of tree”; the physical support remains explicit.'),
    67: ('sow these seeds on Saint Valentine’s Day', 'Modernized date formula; line 68 supplies the same sowing instruction.'),
    68: ('sow these seeds then', 'Modernized “in time” as the date-specific instruction in line 67.'),
    76: ('I will tell you how, for what it is worth', 'Modernized “for my reward” without preserving the awkward recompense idiom.'),
    78: ('plant or sow them in the ground', 'Modernized the compressed alternative “to set other to sowe.”'),
    81: ('put supports beneath them', 'Modernized “under them than put.”'),
    83: ('if you want them to grow tall', 'Modernized “hy the.”'),
    85: ('to keep them safe and thriving', 'Modernized “save and keep their good.”'),
    88: ('you can tell by their seed heads', '“Balls” is rendered as the familiar modern horticultural “seed heads.”'),
    90: ('then gather them', 'Modernized “take them up.”'),
    92: ('at the Feast of Saint Peter the Apostle', 'Modernized feast-day phrasing.'),
    95: ('place them in the sun, as is proper', 'Modernized the elliptical “against the sun.”'),
    98: ('now I will begin a new subject', 'Modernized “new lay” for a modern reader.'),
    99: ('we need vegetables', 'Modernized “we must have.”'),
    100: ('for both master and servant', 'The household social distinction is retained.'),
    104: ('plant and sow each month as required', 'Modernized “without any blame.”'),
    107: ('November is third, for winter crops', 'Modernized the compressed seasonal schedule.'),
    108: ('March is for Lent', 'Modernized “so mote it be.”'),
    110: ('dig and work the soil thoroughly', 'The devotional “par Dieu” is not needed in the practical interpretation.'),
    111: ('after you sow the seed in rows', 'Completed the modern syntax while retaining the source sequence.'),
    121: ('let plants intended to bear seed, large or small,', 'The instruction continues into line 122.'),
    122: ('grow so that you build up a supply', 'Completed the modern syntax from the preceding line.'),
    127: ('here is parsley’s proper nature', 'Modernized “kind.”'),
    131: ('you may cut it as needed', 'Modernized “by reason.”'),
    133: ('use it in cooking and for sauce as well', '“Sewese” is rendered for culinary readers; the close gloss retains “juice.”'),
    141: ('leave it uncut from midwinter until Christmas', 'The horticultural action is carried through from line 140.'),
    143: ('this is the main thing to know about parsley', 'Modernized “list” as instruction/lesson.'),
    151: ('I will tell you when to plant and sow them', 'Modernized the compressed harvest-month question.'),
    153: ('in April', 'Modernized “in the month of April.”'),
    156: ('have them here and there', 'Modernized “a rewe” without implying an exact garden pattern.'),
    157: ('among the herbs of Ireland', 'Modernized “of Ireland.”'),
    158: ('here are many of them', 'Modernized the list introduction.'),
    159: ('pellitory, dittander, rue, and sage', 'Plant list rendered as a readable catalogue.'),
    160: ('clary, thyme, hyssop, and borage', 'ope is interpreted as hyssop; orage as borage.'),
    161: ('mint, savory, town-cress, and spinach', 'Plant list rendered as a readable catalogue.'),
    162: ('lettuce, calamint, avens, and borage', 'auans is interpreted as avens.'),
    163: ('fennel, southernwood, wormwood, and ribwort', 'Plant list rendered as a readable catalogue.'),
    164: ('the list continues with St John’s wort, herb Robert, herb Walter, and wallwort', 'Plant list rendered as a readable catalogue.'),
    165: ('hart’s-tongue, polypody, yarrow, and comfrey', 'parrow is interpreted as yarrow; comfery as comfrey.'),
    166: ('gromwell, woodruff, hindheal, and betony', 'Plant list rendered as a readable catalogue.'),
    167: ('gladiolus, valerian, scabious, and spearwort', 'Gladyn is interpreted as gladiolus.'),
    168: ('vervain, wood-sorrel, water lily, and liverwort', 'Plant list rendered as a readable catalogue.'),
    169: ('mouse-ear, agrimony, honeysuckle, and bugle', 'Plant list rendered as a readable catalogue.'),
    170: ('great centaury, horse-heal, adder’s-tongue, and probably bigold', 'The final plant remains uncertain.'),
    171: ('henbane, chamomile, wild teasel, and stitchwort', 'Plant list rendered as a readable catalogue.'),
    172: ('waybread (plantain), groundsel, alexanders, and bruise-wort', 'Weyȝrde remains uncertain; waybread/plantain is the supported identification.'),
    173: ('merege, lavender, radish, sanicle, and uncertain seniue', 'The final plant-name remains unresolved.'),
    174: ('periwinkle, violet, cowslip, and lily', 'Plant list rendered as a readable catalogue.'),
    175: ('unidentified carsindyllys, strawberries, and motherwort', 'Carsyndyllys remains unidentified.'),
    176: ('uncertain lang-lebe, tutsan, tansy, and fieldwort', 'Lang-lebe remains uncertain.'),
    177: ('orpine, catnip, horehound, and field-flower', 'Plant list rendered as a readable catalogue.'),
    178: ('daffodil, uncertain redenay, primrose, and oculus Christi', 'Redenay remains unresolved; the Latin name is retained.'),
    179: ('red rose, white rose, foxglove, and pimpernel', 'Plant list rendered as a readable catalogue.'),
    180: ('hollyhock, coriander, peony, and an unidentified final plant', 'The final phrase remains unresolved.'),
    181: ('by Saint Michael’s Day, all these herbs', 'The sentence continues into line 182.'),
    184: ('here I will end my discussion of herbs', 'Modernized the abbreviated closing phrase.'),
    187: ('saffron requires [an uncertain treatment]', 'lesyng remains unresolved; the bracketed wording is deliberately noncommittal.'),
    193: ('plant them with a planting stick', 'The source tool is a dibble; the modern rendering uses the familiar description. See the RHS glossary.'),
    194: ('use a planting stick with a broad, blunt tip', 'A dibble is a pointed planting tool; here the poem specifies a broad, blunt end. See the RHS glossary.'),
}

rows = []
with path.open(newline='') as handle:
    reader = csv.DictReader(handle, delimiter='\t')
    fields = reader.fieldnames
    for row in reader:
        number = int(row['line'])
        if number in updates:
            translation, note = updates[number]
            row['interpretive_translation'] = translation
            row['notes'] = note
        rows.append(row)

with path.open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
