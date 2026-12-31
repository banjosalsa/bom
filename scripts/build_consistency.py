"""Build docs/data/consistency.json for the Golden Plates Atlas site (the non-geography tests, timeline, and lineages).

Checks every cited verse exists, every keyword appears in the cited text, every arithmetic line,
and recomputes the order of judge-year markers in Alma through 3 Nephi 2.
Run from the repo root: python3 -I scripts/build_consistency.py
"""
import json, re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from cons_tests import T
from cons_timeline import E, ERAS, JAR
from cons_lineages import F as LIN, SIB
import cons_storyline as SL
import cons_leaders as LD
import cons_people as CP
import cons_writers as CW
import cons_speakers as CS
import cons_plates as CL
from cited import add_cited

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(ROOT, 'data/parsed.json')))
H = json.load(open(os.path.join(ROOT, 'data/headings.json')))
V = {}
order = []
for k, vs in d.items():
    b, c = k.split('|')
    for n, t, _ in vs:
        r = f'{b} {c}:{n}'; V[r] = t; order.append((b, int(c), n, t, r))

errs = []
used = set()
def chk(refs, kws, where):
    txt = ''
    for r in refs:
        if r not in V: errs.append(f'{where}: missing verse {r}'); continue
        used.add(r); txt += ' ' + V[r]
    for k in kws or []:
        if k.lower() not in txt.lower(): errs.append(f'{where}: keyword “{k}” not in {refs}')

for t in T:
    for i, row in enumerate(t['rows']):
        chk(row['v'], row.get('kw'), f"{t['id']} row {i+1}")
for e in E: chk(e['v'], [], f"timeline {e['label']}")
for name, refs, _ in JAR: chk(refs, [], f'jaredite {name}')
for a, b, refs, kws in SIB: chk(refs, kws, f'sibling {a}/{b}')
for p_ in SL.PEOPLES + SL.CHARS + SL.BOOKS: chk(p_['v'], [], f"storyline {p_['name']}")
chk(SL.JAREDITES['v'], [], 'storyline Jaredites')
for p_ in LD.L + LD.LANES: chk(p_['v'], [], f"leaders {p_['name']}")
for f_ in LD.FLOWS: chk(f_[4], [], f'flow {f_[3]}')
for fm in LIN:
    for a, b, rel, refs, kws in fm['links']:
        if rel not in ('son', 'son-inferred', 'son-uncertain', 'daughter', 'sons', 'daughters', 'children', 'descendant'): errs.append(f'lineage bad relation {rel}')
        chk(refs, kws, f"lineage {fm['name']}: {a} -> {b}")
    for who, note, refs, kws in fm['side']: chk(refs, kws, f"lineage note {fm['name']}: {who}")

# arithmetic lines of the form "a + b = c" or "a - b = c" (with optional "about")
for t in T:
    for line in t['calc']:
        for m in re.finditer(r'(-?[\d,]+) ([+-]) \(?(-?[\d,]+)\)? = (?:about )?(?:year )?(-?[\d,]+)', line):
            a, op, b, c = int(m.group(1).replace(',', '')), m.group(2), int(m.group(3).replace(',', '')), int(m.group(4).replace(',', ''))
            got = a + b if op == '+' else a - b
            if got != c: errs.append(f"{t['id']} calc: {m.group(0)} (got {got})")

# ---- judge-year order scan
ORD = {'first':1,'second':2,'third':3,'fourth':4,'fifth':5,'sixth':6,'seventh':7,'eighth':8,'ninth':9,'tenth':10,'eleventh':11,'twelfth':12,
       'thirteenth':13,'fourteenth':14,'fifteenth':15,'sixteenth':16,'seventeenth':17,'eighteenth':18,'nineteenth':19,'twentieth':20,
       'thirtieth':30,'fortieth':40,'fiftieth':50,'sixtieth':60,'seventieth':70,'eightieth':80,'ninetieth':90}
TENS = {'twenty':20,'thirty':30,'forty':40,'fifty':50,'sixty':60,'seventy':70,'eighty':80,'ninety':90}
pat = re.compile(r'\b(?:(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety) and )?(' + '|'.join(ORD) + r')\s+year\b', re.I)
BOOKS = ['ALMA', 'HELAMAN', '3 NEPHI']
marks = []
for b, c, n, t, r in order:
    if b not in BOOKS: continue
    if b == '3 NEPHI' and (c > 2 or (c == 2 and n > 4)): continue
    for m in pat.finditer(t):
        tail = t[m.end():m.end()+25]
        if re.match(r'\s*(of (his|my|their|her) (age|life)|of my reign)', tail): continue
        val = (TENS[m.group(1).lower()] if m.group(1) else 0) + ORD[m.group(2).lower()]
        marks.append(dict(ref=r, y=val))
FLASH = {'ALMA 17:6': 'Sons of Mosiah, set up as a flashback', 'ALMA 28:10': '“From the first year to the fifteenth”',
         'ALMA 56:7': 'Helaman\'s letter', 'ALMA 56:9': 'Helaman\'s letter', 'ALMA 56:20': 'Helaman\'s letter', 'ALMA 57:5': 'Helaman\'s letter',
         'ALMA 57:6': 'Helaman\'s letter', 'ALMA 58:38': 'Helaman\'s letter'}
hi = 0; reversals = []
for mk in marks:
    if mk['ref'] in FLASH: mk['flash'] = FLASH[mk['ref']]; continue
    if mk['y'] < hi: reversals.append(mk)
    hi = max(hi, mk['y'])
if reversals: errs.append(f'unexplained judge-year reversals: {reversals}')
years_seen = sorted({m['y'] for m in marks if 'flash' not in m})
missing = [y for y in range(1, 100) if y not in years_seen]

if errs:
    print('\n'.join(errs)); sys.exit(1)

for t in T:
    unknown = add_cited(t, V)
    if unknown: print('unknown reference in', t['id'], unknown); sys.exit(1)
    used.update(r for row in t['rows'] if row['label'] == 'Other Verses Cited Above' for r in row['v'])

# headings with the 1830 note
heads = []
for h in H:
    heads.append(dict(book=h['book'].upper(), chapter=h['chapter'], title=h.get('title'), subtitle=h.get('subtitle'), text=h['heading']))
# the title page is not a chapter heading; read it from the same plain-text copy
page = open(os.path.join(ROOT, 'data/bom.txt'), encoding='utf-8-sig').read().splitlines()[:20]
start = next(i for i, l in enumerate(page) if l.startswith('An Account Written'))
body = [l.strip() for l in page[start:start + 5] if l.strip()]
title_page = dict(book='TITLE PAGE', chapter=None, title='Title Page', subtitle=body[0], text=' '.join(body[1:]))
for t in T:
    found = []
    for b, c in t.pop('headings', []):
        hh = [h for h in heads + [title_page] if h['book'] == b and h['chapter'] == c]
        if not hh: print('no heading for', t['id'], b, c); sys.exit(1)
        found.append(hh[0])
    if found: t['heading_texts'] = found

WR = CW.build(d, {p['name'] for p in CP.P})
SP = CS.build(d, {p['name'] for p in CP.P})
PT = CL.build(d)
used |= {r for x in PT for r in x['v']}
used |= {r for x in WR for r in x['v']} | {r for x in SP for r in x['start'] + x['end']}
used |= {m['ref'] for m in marks}  # the judge-year chart shows each dated verse when tapped
out = dict(tests=T, verses={r: V[r] for r in sorted(used)}, timeline=E, eras=ERAS, jaredites=[dict(name=a, v=b, note=c) for a, b, c in JAR],
           storyline=dict(peoples=SL.PEOPLES, chars=SL.CHARS, books=SL.BOOKS, jaredites=SL.JAREDITES, lanes=LD.LANES, flows=LD.FLOWS),
           leaders=dict(groups=LD.GROUPS, rows=LD.L),
           siblings=[dict(a=a, b=b, v=v) for a, b, v, _ in SIB],
           lineages=[dict(name=f['name'], note=f['note'], links=[dict(p=a, c=b, rel=r, v=v) for a, b, r, v, _ in f['links']], side=[dict(who=w, note=n, v=v) for w, n, v, _ in f['side']]) for f in LIN],
           judgeScan=dict(count=len(marks), marks=marks, flashbacks=[m for m in marks if 'flash' in m], missing=missing, reversals=len(reversals)),
           writers=WR, speakers=SP, plates=PT, chapters={b: [vs[-1][0] for k, vs in d.items() if k.split('|')[0] == b] for b in dict.fromkeys(k.split('|')[0] for k in d)}, headings=heads, stats=dict(verses=len(V), chapters=len(d), individuals=len(CP.P)))
os.makedirs(os.path.join(ROOT, 'docs/data'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, 'docs/data/consistency.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print('tests', len(T), Counter(t['verdict'] for t in T), Counter(t['origin'] for t in T))
print('plate entries', len(PT))
print('speeches', len(SP), 'verses', sum(x['n'] for x in SP), 'speakers', len({x['who'] for x in SP}))
print('writer passages', len(WR), 'writers', len({n for x in WR for n in x['who']}))
print('lineage families', len(LIN), 'links', sum(len(f['links']) for f in LIN))
print('verses cited', len(used), 'timeline events', len(E), 'judge-year markers', len(marks), 'flashback markers', len(out['judgeScan']['flashbacks']), 'unmentioned judge years', missing)
