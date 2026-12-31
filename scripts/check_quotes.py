"""Check that every quotation on the site matches the text.

Each phrase inside curly double quotes in a test, link note, timeline entry, leader, people, or family note must
appear word for word in the book or its original headings. Quoted row labels and link notes must appear in the
verses they cite. Phrases listed in NOT_SCRIPTURE are quoted for another reason (titles, example wording).
Run last, from the repo root: python3 -I scripts/check_quotes.py
"""
import json, re, sys

NOT_SCRIPTURE = {
    'A is north of B', 'Sea to Sea', 'A to B plus B to C should roughly equal A to C.', 'Shiblon or Shiblom?', 'Who Wrote 4 Nephi?',
    'By the Hand of Mormon',
    # the 1830 wording of the 4 Nephi heading, from the Joseph Smith Papers transcript
    'The Book of Nephi, which is the son of Nephi, one of the disciples of Jesus Christ.',
    'the son of Nephi, one of the disciples of Jesus Christ',
}
norm = lambda s: re.sub(r'\s+', ' ', s.replace('’', "'").replace('‘', "'").replace('–', '-')).lower().strip()
T = {k: norm(v) for k, v in json.load(open('docs/data/text.json')).items()}
g = json.load(open('docs/data/geo_out.json')); c = json.load(open('docs/data/consistency.json'))
people = json.load(open('docs/data/people.json'))['people']
HEAD = norm(' '.join(' '.join(filter(None, (h.get('title'), h.get('subtitle'), h['text']))) for h in c['headings']) + ' ' + open('data/bom.txt', encoding='utf-8').read()[:3000])

items = []  # (where, text, verses the phrase must be in, or None for anywhere)
for pre, tests in (('G', g['tests']), ('', c['tests'])):
    for t in tests:
        for s in [t['title'], t['summary']] + t.get('detail', []) + t.get('calc', []): items.append(('test ' + pre + t['id'], s, None))
        for r in t['rows']: items.append(('row in ' + pre + t['id'], r['label'], r['v']))
for e in g['edges']: items.append((f"link {e['a']} {e['rel']} {e['b']}", e['note'], e['v']))
for n_ in g['nodes']:
    if n_.get('clue'): items.append(('clue ' + n_['id'], n_['clue']['t'], n_['clue']['v']))
    if n_.get('same'): items.append(('same-name note ' + n_['id'], re.sub(r'\[\w+\|([^\]]+)\]', r'\1', n_['same']['t']), n_['same']['v']))
for t_ in g['map']['scale']['trips']: items.append(('scale trip ' + t_['t'], t_['d'], t_['v']))
for e in g['map']['eras']:
    for n in e['notes']: items.append(('map era ' + e['id'], n['t'], None))
    for j in e['paths']: items.append(('journey ' + j['label'], j['t'], j['refs']))
for e in c['timeline']: items += [('event ' + e['label'], e['label'], None), ('event ' + e['label'], e['note'], None)]
SL = c['storyline']
for e in c['leaders']['rows'] + SL['lanes'] + SL['peoples'] + SL['chars'] + SL['books'] + c['jaredites']: items.append((e['name'], e['note'], None))
for f in c['lineages']:
    items.append(('family ' + f['name'], f['note'], None)); items += [('family ' + f['name'], s['note'], None) for s in f['side']]
items += [('plates ' + x['plate'] + ' ' + x['parts'][0]['book'], x['note'], x['v']) for x in c['plates']]
items += [('speaker in ' + x['book'] + ' ' + x['a'], x['note'], None) for x in c['speakers']]
items += [('writer of ' + x['book'] + ' ' + x['a'], x['note'], x['v']) for x in c['writers']]
items += [('person ' + p['name'], p['note'], None) for p in people]

bad = []; n = 0
for where, text, refs in items:
    for q in re.findall(r'“([^”]+)”', text or ''):
        if q in NOT_SCRIPTURE: continue
        for part in re.split(r'\s*(?:\.\.\.|…)\s*', re.sub(r'\[(\w)\](?=\w)', r'\1', q)):
            p = norm(part).strip(' .,;:?!')
            if not p: continue
            n += 1; pat = re.compile(r'(?<!\w)' + re.escape(p) + r'(?!\w)')
            if any(pat.search(T[r]) for r in (refs or T)): continue
            if pat.search(HEAD): continue
            bad.append(f'{where}: “{q}”' + (f' is not in {refs}' if refs else ' is not in the text'))
print(n, 'quotations checked,', len(bad), 'wrong')
if bad: print('\n'.join(bad)); sys.exit(1)
