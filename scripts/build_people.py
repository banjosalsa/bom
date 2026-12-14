"""Build docs/data/people.json (every individual with the verses that name or imply them)
and docs/data/text.json (the full text, loaded only by the Individuals view)."""
import json, re, sys, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(__file__))
import cons_people as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(ROOT, 'data/parsed.json')))
ORDER, TEXT, POS = [], {}, {}
for k, vs in d.items():
    b, c = k.split('|')
    for v in vs:
        ref = f"{b} {c}:{v[0]}"
        POS[ref] = len(ORDER); ORDER.append(ref); TEXT[ref] = v[1]

def pos(ref):
    if ref not in POS: raise SystemExit(f'bad ref {ref}')
    return POS[ref]

PLACE = re.compile(r"(?:\b(?:land|lands|city|cities|plains?|valley|hill|waters|river|wilderness|borders|sea|forest|place|fountain|mount|tower|land southward|land northward)\s+(?:of\s+)?(?:the\s+)?)$|(?:\b(?:land|city|valley|hill|plains|river|waters|place)\s+(?:which\s+was\s+)?called\s+)$", re.I)
STRIP = re.compile(r"\b(?:brother|daughter) of Jared\b")

def occurrences(token, text):
    """Start positions where the token appears as a person (not a place or a group name)."""
    t = text if ' ' in token else STRIP.sub(lambda m: '#' * len(m.group(0)), text)
    out = []
    for m in re.finditer(r"\b" + re.escape(token) + r"(?:'s)?\b", t):
        after = t[m.end():m.end() + 3]
        if after.startswith('-') and token != 'Maher-shalal': continue
        if m.start() > 0 and t[m.start() - 1] == '-' and '-' not in token: continue
        if re.search(r"\b(people|plates|large plates|small plates)\s+of\s+(the\s+)?$", t[max(0, m.start() - 30):m.start()]): continue
        if PLACE.search(t[max(0, m.start() - 40):m.start()]): continue
        out.append((m.start(), m.end()))
    return out

people = C.P
for p in people:
    p['rng'] = [(pos(a), pos(b)) for a, b in p['scope']] if p['scope'] is not None else None
    p['when_re'] = re.compile(p['when']) if p['when'] else None
    p['named'] = set(); p['imp'] = []

by_token = defaultdict(list)
for p in people:
    for t in p['match']: by_token[t].append(p)

unassigned = defaultdict(list)
for i, ref in enumerate(ORDER):
    text = TEXT[ref]
    for tok, cands in by_token.items():
        occ = occurrences(tok, text)
        if not occ: continue
        spans = {id(p): [m.span() for m in p['when_re'].finditer(text)] for p in cands if p['when_re']}
        for a, b in occ:
            hit = [p for p in cands if any(s <= a and b <= e for s, e in spans.get(id(p), []))]
            if not hit: hit = [p for p in cands if p['rng'] and any(x <= i <= y for x, y in p['rng'])]
            if not hit: hit = [p for p in cands if p['rng'] is None and (len(cands) == 1 or p['default'])]
            if not hit: hit = [p for p in cands if p['default']]
            if not hit: unassigned[tok].append(ref)
            for p in hit: p['named'].add(ref)

for p in people:
    for r in p['skip']: p['named'].discard(r)
    for r in p['also']: pos(r); p['named'].add(r)
    for a, b, label, pat in p['implied']:
        rx = re.compile(pat)
        nm = [(pos(x), pos(y)) for x, y in p.get('not_mine', [])]
        refs = [ORDER[i] for i in range(pos(a), pos(b) + 1) if ORDER[i] not in p['named'] and rx.search(TEXT[ORDER[i]]) and not any(x <= i <= y for x, y in nm)]
        if refs: p['imp'].append(dict(label=label, refs=refs))

def era_of(p):
    if p['old']: return 'old'
    if p['era']: return p['era']
    refs = sorted(p['named'] | {r for g in p['imp'] for r in g['refs']}, key=pos)
    if not refs: return 'lehi'
    b, cv = refs[0].rsplit(' ', 1); c = int(cv.split(':')[0])
    if b == 'ETHER': return 'jar'
    if b in ('WORDS OF MORMON', 'MORMON', 'MORONI'): return 'mormon'
    if b in ('3 NEPHI', '4 NEPHI'): return 'christ'
    if b == 'MOSIAH': return 'lehi' if c < 7 else 'zeniff' if c <= 24 else 'judges'
    if b in ('ALMA', 'HELAMAN'): return 'judges'
    return 'lehi'

out, empty = [], []
for p in people:
    named = sorted(p['named'], key=pos)
    if not named and not p['imp']: empty.append(p['name'])
    out.append(dict(name=p['name'], note=p['note'], era=era_of(p), named=named, implied=p['imp']))
out.sort(key=lambda x: x['name'].lower().replace('the ', '', 1) if x['name'].startswith('The ') else x['name'].lower())

json.dump(dict(people=out), open(os.path.join(ROOT, 'docs/data/people.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(TEXT, open(os.path.join(ROOT, 'docs/data/text.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('people', len(out), 'named refs', sum(len(x['named']) for x in out), 'implied refs', sum(len(g['refs']) for x in out for g in x['implied']))
if empty: print('NO VERSES:', empty)
for t, rs in sorted(unassigned.items()): print('unassigned', t, len(rs), rs[:6])
