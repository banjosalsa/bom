"""Make the place links inside verse text follow the hand reading.

build_people.py writes docs/data/links.json from a name tagger: it finds place and person names in each verse.
The tagger cannot tell the Exodus Red Sea from Lehi's, a king's title from a land, or a hill from the city of the
same name. data/geo_audit.json records which places each verse names or points to, from a full reading of every
chapter. This step keeps a place link only where the hand reading agrees, points it at the right place where the
same words name a different place, and adds a link where the reading found a place name the tagger missed.

Run after build_people.py (build_people.py calls it at the end).
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cons_places as CPL
import geo_data as G

# Verses where the same name stands for a land and a person in one sentence; their links are set by hand.
# Helaman 6:10: "the land south was called Lehi, and the land north was called Mulek ... the Lord did bring Mulek
# into the land north, and Lehi into the land south." The first Lehi and Mulek are lands; the second are the men.
FIXED = {
    'HELAMAN 6:10': [('Lehi', 0, 'l', 'land_south'), ('Mulek', 0, 'l', 'land_north'), ('Zedekiah', 0, 'p', 'Zedekiah'),
                     ('Mulek', 1, 'p', 'Mulek'), ('land north', 1, 'l', 'land_north'), ('Lehi', 1, 'p', 'Lehi'), ('land south', 1, 'l', 'land_south')],
}
PERSON_TO_PLACE = {}
# Verses where a father and son (or two others) share a name in one sentence: (name, which mention, person).
PERSON_FIX = {
    'MOSIAH 27:8': [('Alma', 0, 'Alma the Elder'), ('Alma', 1, 'Alma the Younger')],
    'MOSIAH 28:20': [('Alma', 0, 'Alma the Younger'), ('Alma', 1, 'Alma the Elder')],
    'ALMA 63:11': [('Helaman', 0, 'Helaman'), ('Helaman', 1, 'Helaman (son of Helaman)')],
    '3 NEPHI 1:10': [('Nephi', 0, 'Nephi (the disciple)'), ('Nephi', 1, 'Nephi (son of Helaman)')],
    'ETHER 10:3': [('Shez', 0, 'Shez (son of Shez)'), ('Shez', 1, 'Shez (son of Shez)')],
    'HELAMAN 2:2': [('Helaman', 0, 'Helaman (son of Helaman)'), ('Helaman', 1, 'Helaman')],
    'HELAMAN 2:3': [('Pahoran', 0, 'Pahoran (son of Pahoran)')],
    '3 NEPHI 2:9': [('Nephi', 0, 'Nephi (son of Helaman)'), ('Nephi', 1, 'Nephi (the disciple)')],
    '3 NEPHI 6:19': [('Lachoneus', 0, 'Lachoneus (son of Lachoneus)'), ('Lachoneus', 1, 'Lachoneus'), ('Lachoneus', 2, 'Lachoneus (son of Lachoneus)')],
}
# Phrases that name a place but are not in the tagger's word list.
EXTRA_WORDS = {
    'inheritance': ['land of his inheritance', 'land of our inheritance', 'land of their inheritance', "land of our father's inheritance", "land of our fathers' inheritance"],
    'west_sea': ['west sea', 'sea west'],
    'east_sea': ['east sea', 'sea east'],
    'land_north': ['land northward', 'land north'],
    'land_south': ['land southward', 'land south'],
    'tower': ['great tower', 'tower'],
}

def words_for(pid, label):
    w = list(CPL.TOKENS.get(pid, [])) + EXTRA_WORDS.get(pid, [])
    core = re.sub(r'^(Land / City of |Land / Valley of |Land of the |Land of |City of |Hill |Valley of |River |Waters of |Plains of |Mount )', '', label)
    core = re.sub(r'\s*\(.*\)$', '', core)
    if len(core) > 3: w.append(core)
    return sorted(set(w), key=len, reverse=True)

def run():
    T = json.load(open(os.path.join(ROOT, 'docs/data/text.json')))
    L = json.load(open(os.path.join(ROOT, 'docs/data/links.json')))
    A = json.load(open(os.path.join(ROOT, 'data/geo_audit.json')))
    labels = {n[0]: n[1] for n in G.NODES}
    named = {}  # ref -> set(place) the reading says the verse names
    for pid, lst in A['mentions'].items():
        for ref, how in lst:
            if how == 'named': named.setdefault(ref, set()).add(pid)
    WORDS = {pid: words_for(pid, labels[pid]) for pid in labels}
    kept = dropped = moved = added = 0
    out = {}
    for ref, text in T.items():
        if ref in FIXED:
            fixed = []
            for w, nth, kind, tgt in FIXED[ref]:
                m = list(re.finditer(r'\b' + re.escape(w) + r'\b', text))[nth]
                fixed.append([m.start(), m.end(), kind, tgt])
            out[ref] = sorted(fixed); continue
        spans = L.get(ref, [])
        want = named.get(ref, set())
        new = []
        for a, b, kind, tgt in spans:
            w = text[a:b]
            if kind == 'p':
                if (ref, w) in PERSON_TO_PLACE:
                    new.append([a, b, 'l', PERSON_TO_PLACE[(ref, w)]]); moved += 1
                else:
                    new.append([a, b, kind, tgt])
                continue
            if tgt in want:
                new.append([a, b, kind, tgt]); kept += 1; continue
            # same words, different place in the reading?
            alt = [p for p in want if any(x.lower() in text[max(0, a - 12):b + 12].lower() and w.lower() in x.lower() for x in WORDS[p])]
            if len(alt) == 1:
                new.append([a, b, 'l', alt[0]]); moved += 1
            else:
                dropped += 1
        # places the reading says are named but that have no link yet
        have = {s[3] for s in new if s[2] == 'l'}
        taken = [(s[0], s[1]) for s in new]
        for pid in want - have:
            for w in WORDS[pid]:
                m = re.search(r'\b' + re.escape(w) + r'\b', text, re.I)
                if m and not any(m.start() < e and s < m.end() for s, e in taken):
                    new.append([m.start(), m.end(), 'l', pid]); taken.append((m.start(), m.end())); added += 1
                    break
        for w, nth, who in PERSON_FIX.get(ref, []):
            m = list(re.finditer(r'\b' + re.escape(w) + r'\b', text))[nth]
            new = [s for s in new if not (s[0] < m.end() and m.start() < s[1])] + [[m.start(), m.end(), 'p', who]]
        new.sort(key=lambda s: s[0])
        if new: out[ref] = new
    json.dump(out, open(os.path.join(ROOT, 'docs/data/links.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f'verse links: {kept} place links kept, {moved} pointed at the right place, {dropped} removed, {added} added')

if __name__ == '__main__':
    run()
