"""Which plates each passage was written on, and which older plates it was taken from, as far as the text says.

pl(plate, kind, ranges, note, verses, sure=None)
  kind    on: the plates that hold the passage in the finished record; from: the older plates the writer copied or shortened
  ranges  'BOOK c:v - BOOK c:v', separated by semicolons
  sure    None when the text settles it, 'inferred' when it takes a step of reasoning
Every verse has exactly one 'on' entry (the build stops otherwise). A 'from' entry appears only where the text points to one.
"""
import re

P = []


def pl(plate, kind, ranges, note, v, sure=None):
    P.append(dict(plate=plate, kind=kind, ranges=ranges, note=note, v=v.split('; '), sure=sure))


SMALL, MORM = 'Small Plates of Nephi', "Mormon's Plates"
LARGE, BRASS, ZEN, ETH = 'Larger Plates of Nephi', 'Plates of Brass', "Plates of Zeniff's People", '24 Plates of Ether'

pl(SMALL, 'on', '1 NEPHI 1:1 - OMNI 1:30', "Nephi makes these plates because the Lord tells him to, about thirty years after leaving Jerusalem. Nephi already has a fuller set for the history of his people, and he calls both sets “the plates of Nephi,” so the name alone does not tell them apart. Jacob calls this set “the small plates” and the other set “the larger plates.” The small plates pass from writer to writer until Amaleki says that they are full. Mormon finds them centuries later and puts them with his own record.", '1 NEPHI 9:2; 1 NEPHI 9:4; 2 NEPHI 5:30; 2 NEPHI 5:31; JACOB 1:1; JACOB 3:13; OMNI 1:30; WORDS OF MORMON 1:6')
pl(MORM, 'on', 'WORDS OF MORMON 1:1 - WORDS OF MORMON 1:18', "The text does not say which plates hold this short book. Amaleki has just said that the small plates are full, and Mormon says that he will put them with the rest of his record, which makes Mormon's own plates the likely place. Mormon also says that he chose “these things, to finish my record upon them,” and a reader could take that to mean the small plates.", 'OMNI 1:30; WORDS OF MORMON 1:5; WORDS OF MORMON 1:6; 3 NEPHI 5:11', sure='inferred')
pl(MORM, 'on', 'MOSIAH 1:1 - MORMON 7:10', "Mormon says that he writes on plates he made with his own hands. In Mormon 2:18 he sets “these plates” apart from the plates of Nephi, where he also wrote. Mormon gives “these few plates” to his son Moroni before the last battle.", '3 NEPHI 5:11; MORMON 2:18; MORMON 6:6')
pl(MORM, 'on', 'MORMON 8:1 - MORMON 9:37', "Moroni finishes his father's record on the same plates. Moroni says that he has no more room on them, and no ore to make others.", 'MORMON 8:1; MORMON 8:5')
pl(MORM, 'on', 'ETHER 1:1 - MORONI 10:34', "Moroni keeps writing even though Mormon 8:5 says that the plates have no room. The text never explains how Moroni found the space. Moroni speaks of “these plates” in Ether 4:4 and never mentions making a new set, so his father's plates are the likely place.", 'MORMON 8:5; ETHER 4:4; MORONI 1:4; MORONI 10:2', sure='inferred')

pl(BRASS, 'from', '1 NEPHI 20:1 - 1 NEPHI 21:26', "Nephi says plainly that he read these chapters of Isaiah to his brothers from the plates of brass, which the brothers had brought from Jerusalem.", '1 NEPHI 19:22; 1 NEPHI 19:23; 1 NEPHI 22:1')
pl(BRASS, 'from', '2 NEPHI 7:1 - 2 NEPHI 8:25', "Jacob reads these chapters of Isaiah to the people. Jacob does not name the plates he reads from. Nephi had brought the plates of brass with him when his people separated, and he had read Isaiah from them before.", '2 NEPHI 5:12; 2 NEPHI 6:4; 1 NEPHI 22:1', sure='inferred')
pl(BRASS, 'from', '2 NEPHI 12:1 - 2 NEPHI 24:32', "Nephi says that he writes on these plates “many of the scriptures which are engraven upon the plates of brass.” The thirteen chapters of Isaiah are the longest example.", '2 NEPHI 4:15; 2 NEPHI 11:8; 1 NEPHI 19:23')
pl(BRASS, 'from', 'JACOB 5:2 - JACOB 5:77', "Jacob asks his people whether they remember reading these words of Zenos, but he does not say where they read them. Nephi names Zenos among the prophets of old whose words are on the plates of brass, which makes those plates the likely source.", '1 NEPHI 19:10; 1 NEPHI 19:21; JACOB 5:1', sure='inferred')

pl(LARGE, 'from', 'WORDS OF MORMON 1:10 - WORDS OF MORMON 1:18; MOSIAH 1:1 - MOSIAH 8:21', "Mormon says that he takes the rest of his record from the plates of Nephi. These are the larger plates, which the kings kept, and not the small plates that Mormon had just found. Mormon had also shortened the years before King Benjamin from the larger plates, but the book does not include that part.", 'WORDS OF MORMON 1:3; WORDS OF MORMON 1:9; WORDS OF MORMON 1:10; OMNI 1:11; JACOB 3:13')
pl(ZEN, 'from', 'MOSIAH 9:1 - MOSIAH 10:22', "King Limhi has the plates that hold the record of his people brought to Ammon, and King Mosiah later reads the records of Zeniff aloud. Chapters 9 and 10 give Zeniff's own words. The text does not say whether Mormon copied them from Zeniff's plates or from a copy on the plates of Nephi.", 'MOSIAH 8:5; MOSIAH 9:1; MOSIAH 25:5')
pl(ZEN, 'from', 'MOSIAH 11:1 - MOSIAH 22:16', "The records of Zeniff's people run until they return to Zarahemla, which covers these chapters. Zeniff no longer writes, and a later narrator tells the story. That narrator most likely shortened the record of Zeniff's people, but no verse says so directly.", 'MOSIAH 8:5; MOSIAH 11:1; MOSIAH 22:14; MOSIAH 25:5', sure='inferred')
pl(LARGE, 'from', 'MOSIAH 23:1 - MOSIAH 24:25', "King Mosiah reads aloud “the account of Alma and his brethren,” which fits these two chapters. The text does not say what that account was written on. Mormon says that he takes the rest of his record from the plates of Nephi, so the story had most likely been added to them.", 'MOSIAH 25:6; WORDS OF MORMON 1:9', sure='inferred')
pl(LARGE, 'from', 'MOSIAH 25:1 - MOSIAH 29:47', "Mormon goes on with the record that the kings kept on the plates of Nephi. King Mosiah passes the records to Alma the Younger when the reign of the kings ends.", 'WORDS OF MORMON 1:9; MOSIAH 28:11; MOSIAH 28:20')
pl(LARGE, 'from', 'ALMA 1:1 - ALMA 44:24', "The last verse of this section says that the record of Alma “was written upon the plates of Nephi.” Alma the Younger tells his son Helaman the same thing in Alma 37:2.", 'ALMA 37:2; ALMA 44:24')
pl(LARGE, 'from', 'ALMA 45:1 - ALMA 63:17', "Helaman keeps the record after his father, who had told him to keep it on the plates of Nephi. The letters in these chapters come through that same record. The text does not say how the letters were first written.", 'ALMA 37:2; WORDS OF MORMON 1:9; HELAMAN 2:14')
pl(LARGE, 'from', 'HELAMAN 1:1 - HELAMAN 11:38; HELAMAN 13:1 - HELAMAN 16:25', "The narrator says that the whole account comes from “the book of Nephi,” which he separates from the book of Helaman. Mormon says the same of his whole record in Words of Mormon 1:9, where he calls the source the plates of Nephi.", 'HELAMAN 2:14; HELAMAN 16:25; WORDS OF MORMON 1:9')
pl(LARGE, 'from', '3 NEPHI 1:1 - 3 NEPHI 5:7; 3 NEPHI 6:1 - 3 NEPHI 10:13; 3 NEPHI 11:1 - 3 NEPHI 26:5; 3 NEPHI 26:14 - 3 NEPHI 28:23', "Mormon says that he follows the record of Nephi, which was on the plates of Nephi. Mormon later adds that those plates hold more of what Jesus taught than his own book does. The gaps in this row are the places where Mormon stops to speak for himself.", '3 NEPHI 5:10; 3 NEPHI 26:7; 3 NEPHI 26:11')
pl(LARGE, 'from', '4 NEPHI 1:1 - 4 NEPHI 1:49', "The text says that Nephi, his son Amos, and the second Amos all kept their record on the plates of Nephi. Ammaron keeps the record next and then hides it.", '4 NEPHI 1:19; 4 NEPHI 1:21; 4 NEPHI 1:47; 4 NEPHI 1:48')
pl(LARGE, 'from', 'MORMON 1:1 - MORMON 6:6', "Mormon writes about his own life twice: a full account on the plates of Nephi, and “a small abridgment” in this book. This account is therefore most likely a shorter form of his own longer one. The row stops at Mormon 6:6, where Mormon hides the plates of Nephi in the hill Cumorah before the last battle.", 'MORMON 1:4; MORMON 2:18; MORMON 5:9; MORMON 6:6', sure='inferred')
pl(ETH, 'from', 'ETHER 1:7 - ETHER 3:28; ETHER 6:2 - ETHER 8:18; ETHER 9:1 - ETHER 12:5; ETHER 13:1 - ETHER 15:34', "Moroni takes the story of the Jaredites from the 24 gold plates that King Limhi's people found. The gaps in this row are the places where Moroni stops to speak for himself. The text does not say whether Moroni read the plates directly or used King Mosiah's translation.", 'MOSIAH 8:9; MOSIAH 28:17; ETHER 1:2; ETHER 15:33')


def build(parsed):
    order = [(k.split('|')[0], f"{k.split('|')[1]}:{v[0]}") for k, vs in parsed.items() for v in vs]
    pos = {f'{b} {r}': i for i, (b, r) in enumerate(order)}
    last = {k.replace('|', ' '): vs[-1][0] for k, vs in parsed.items()}
    typo = lambda s: re.sub(r"(?<=\w)'|'(?=\w)", '’', s)
    seen, out = {'on': {}, 'from': {}}, []
    for x in P:
        for r in x['v']:
            if r not in pos: raise SystemExit(f'plates: no verse {r}')
        parts = []
        for rg in x['ranges'].split('; '):
            a, b = rg.split(' - ')
            for i in range(pos[a], pos[b] + 1):
                if i in seen[x['kind']]: raise SystemExit(f"plates: {order[i]} is on two entries")
                seen[x['kind']][i] = 1
                if parts and i > pos[a] and parts[-1]['book'] == order[i][0]: parts[-1]['b'] = order[i][1]; parts[-1]['n'] += 1
                else: parts.append(dict(book=order[i][0], a=order[i][1], b=order[i][1], n=1))
        for q in parts: q['full'] = q['a'].endswith(':1') and int(q['b'].split(':')[1]) == last[f"{q['book']} {q['b'].split(':')[0]}"]
        out.append(dict(plate=typo(x['plate']), kind=x['kind'], note=typo(x['note']), v=x['v'], sure=x['sure'], parts=parts))
    if len(seen['on']) != len(order): raise SystemExit('plates: some verses have no plates')
    return out
