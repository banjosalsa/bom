import json, re, sys, math, random, collections, importlib.util

spec = importlib.util.spec_from_file_location('g', 'scripts/geo_data.py')
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
P = json.load(open('data/parsed.json'))

# ---------- verse lookup ----------
def split_ref(ref):
    m = re.match(r'^(.*) (\d+):(\d+)$', ref)
    return m.group(1), int(m.group(2)), int(m.group(3))

VT = {}
for k, vs in P.items():
    b, c = k.rsplit('|', 1)
    for v, t, _ in vs:
        VT[f"{b} {c}:{v}"] = t

def vtext(ref):
    return VT.get(ref)

missing = []
for a, rel, b, n, vs, note, st in g.RELS:
    for r in vs:
        if r not in VT: missing.append(r)
for d, pl, vs, sense in g.UPDOWN:
    for r in vs:
        if r not in VT: missing.append(r)
print("missing refs:", missing)

nodes = {n[0]: dict(id=n[0], label=n[1], region=n[2], kind=n[3]) for n in g.NODES}
for a, rel, b, n, vs, note, st in g.RELS:
    assert a in nodes and b in nodes, (a, b)

# ---------- direction graph / cycle test ----------
def axis_edges(strength_filter=None):
    ns, ew = [], []   # edges (hi, lo, verses, note, a, rel, b); hi is north/east of lo
    for a, rel, b, n, vs, note, st in g.RELS:
        if strength_filter and st not in strength_filter: continue
        if rel == 'N': ns.append((a, b, vs, a, rel, b))
        elif rel == 'S': ns.append((b, a, vs, a, rel, b))
        elif rel == 'E': ew.append((a, b, vs, a, rel, b))
        elif rel == 'W': ew.append((b, a, vs, a, rel, b))
    return ns, ew

def find_cycles(edges):
    adj = collections.defaultdict(list)
    for hi, lo, *_ in edges: adj[hi].append(lo)
    color = {}; stack = []; cycles = []
    def dfs(u):
        color[u] = 1; stack.append(u)
        for w in adj[u]:
            if color.get(w, 0) == 0: dfs(w)
            elif color[w] == 1:
                cycles.append(stack[stack.index(w):] + [w])
        stack.pop(); color[u] = 2
    for u in list(adj):
        if color.get(u, 0) == 0: dfs(u)
    return cycles

def longest_chain(edges):
    adj = collections.defaultdict(list)
    for hi, lo, vs, *_ in edges: adj[hi].append((lo, vs))
    memo = {}
    def lp(u):
        if u in memo: return memo[u]
        best = ([u], [])
        for w, vs in adj[u]:
            sub, sv = lp(w)
            if len(sub) + 1 > len(best[0]): best = ([u] + sub, [vs] + sv)
        memo[u] = best; return best
    out = ([], [])
    for u in list(adj):
        r = lp(u)
        if len(r[0]) > len(out[0]): out = r
    return out

ns_all, ew_all = axis_edges()
ns_x, ew_x = axis_edges({'explicit'})
cyc = dict(ns_all=find_cycles(ns_all), ew_all=find_cycles(ew_all), ns_x=find_cycles(ns_x), ew_x=find_cycles(ew_x))
print("cycles:", {k: len(v) for k, v in cyc.items()})
ns_chain = longest_chain(ns_all); ew_chain = longest_chain(ew_all)
print("NS chain:", ns_chain[0]); print("EW chain:", ew_chain[0])

# ---------- layout (constraint-respecting) ----------
random.seed(7)
ids = [i for i in nodes if nodes[i]['region'] != 'ow']
# initial y by longest-path layering on NS, x by EW
def layers(edges, ids):
    adj = collections.defaultdict(list)
    for hi, lo, *_ in edges: adj[hi].append(lo)
    depth = {}
    def d(u):   # distance from the top
        if u in depth: return depth[u]
        depth[u] = 0
        return depth[u]
    # longest path from sources
    indeg = collections.Counter()
    for hi, lo, *_ in edges: indeg[lo] += 1
    order = []; q = [u for u in ids if indeg[u] == 0]; dd = {u: 0 for u in ids}
    indeg2 = dict(indeg)
    while q:
        u = q.pop(0); order.append(u)
        for w in adj[u]:
            dd[w] = max(dd[w], dd[u] + 1); indeg2[w] -= 1
            if indeg2[w] == 0: q.append(w)
    return dd
dy = layers([e for e in ns_all if e[0] in ids and e[1] in ids], ids)
dx = layers([(lo, hi, *r) for hi, lo, *r in ew_all if hi in ids and lo in ids], ids)  # west -> east
pos = {}
# y grows to the north
reg_anchor = {'nephi': (-0.6, -2.4), 'zar': (-0.2, -0.7), 'east': (1.8, -0.8), 'west': (-2.0, -1.4), 'north': (0.2, 1.0), 'mormon': (0.9, 2.6), 'jared': (-0.9, 2.8), 'unloc': (2.6, 0.4)}
for u in ids:
    ax, ay = reg_anchor[nodes[u]['region']]
    pos[u] = [ax + random.uniform(-.6, .6) + 0.25 * dx[u], ay - 0.35 * dy[u] + random.uniform(-.4, .4)]
# y up = north. constraint lists
NSc = [(hi, lo) for hi, lo, *_ in ns_all if hi in ids and lo in ids]
EWc = [(hi, lo) for hi, lo, *_ in ew_all if hi in ids and lo in ids]
springs = []
for a, rel, b, n, vs, note, st in g.RELS:
    if a in ids and b in ids and rel in ('adj', 'in', 'route', 'group', 'days'):
        springs.append((a, b, 0.75 if rel in ('adj', 'in') else 1.15))
for it in range(1500):
    f = {u: [0.0, 0.0] for u in ids}
    for a, b, L in springs:
        dxv = pos[b][0] - pos[a][0]; dyv = pos[b][1] - pos[a][1]
        dist = math.hypot(dxv, dyv) or 1e-3
        k = 0.02 * (dist - L)
        f[a][0] += k * dxv / dist; f[a][1] += k * dyv / dist
        f[b][0] -= k * dxv / dist; f[b][1] -= k * dyv / dist
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            dxv = pos[b][0] - pos[a][0]; dyv = pos[b][1] - pos[a][1]
            dist = math.hypot(dxv, dyv) or 1e-3
            if dist < 0.7:
                k = 0.03 * (0.7 - dist)
                f[a][0] -= k * dxv / dist; f[a][1] -= k * dyv / dist
                f[b][0] += k * dxv / dist; f[b][1] += k * dyv / dist
    for u in ids:
        ax, ay = reg_anchor[nodes[u]['region']]
        f[u][0] += 0.012 * (ax - pos[u][0]); f[u][1] += 0.012 * (ay - pos[u][1])
        pos[u][0] += f[u][0]; pos[u][1] += f[u][1]
    for _ in range(3):
        for hi, lo in NSc:
            gap = pos[hi][1] - pos[lo][1]
            if gap < 0.35:
                s = (0.35 - gap) / 2; pos[hi][1] += s; pos[lo][1] -= s
        for hi, lo in EWc:
            gap = pos[hi][0] - pos[lo][0]
            if gap < 0.35:
                s = (0.35 - gap) / 2; pos[hi][0] += s; pos[lo][0] -= s
viol_ns = [(hi, lo) for hi, lo in NSc if pos[hi][1] <= pos[lo][1]]
viol_ew = [(hi, lo) for hi, lo in EWc if pos[hi][0] <= pos[lo][0]]
print("layout: NS constraints", len(NSc), "violated", len(viol_ns), "| EW constraints", len(EWc), "violated", len(viol_ew))
# normalise to 0..1000 x 0..760 (y flipped for screen)
xs = [p[0] for p in pos.values()]; ys = [p[1] for p in pos.values()]
mnx, mxx, mny, mxy = min(xs), max(xs), min(ys), max(ys)
for u in ids:
    nodes[u]['mx'] = round(60 + 880 * (pos[u][0] - mnx) / (mxx - mnx), 1)
    nodes[u]['my'] = round(40 + 680 * (mxy - pos[u][1]) / (mxy - mny), 1)
# Old World inset: chain left-to-right
ow_order = ['jeru_ow', 'lemuel_ow', 'redsea', 'shazer', 'nahom', 'bounty_ow', 'irreantum', 'promised']
for i, u in enumerate(ow_order):
    nodes[u]['mx'] = 60 + 125 * i; nodes[u]['my'] = 380 + (60 if i % 2 else -60)

# ---------- distance tests ----------
pair_days = collections.defaultdict(list)
for a, rel, b, n, vs, note, st in g.RELS:
    if rel == 'days': pair_days[tuple(sorted((a, b)))].append((n, vs, note))
pair_conf = {k: v for k, v in pair_days.items() if len({x[0] for x in v if x[0] is not None}) > 1}
print("pairs with conflicting day counts:", {k: [x[0] for x in v] for k, v in pair_conf.items()})

# ---------- verse index (hand-read) ----------
# data/geo_audit.json comes from a full-chapter reading of every chapter that names a Book of Mormon place (and, for
# the Old World, Lehi's journey in 1 Nephi 1-18), checked a second time by an independent reader. It lists every verse
# that names or refers to each place ("mentions") and the verses that say where a place is or that someone travels to
# or from it ("cues").
AUD = json.load(open('data/geo_audit.json'))
CUE_TAG = {'direction': 'dir', 'border': 'rel', 'distance': 'dist', 'movement': 'move'}
def book_ch(key):
    b, rest = key.rsplit(' ', 1); c, v = rest.split(':'); return b, int(c), int(v)
index = collections.defaultdict(list)
for nid, lst in AUD['cues'].items():
    for key, cs in lst:
        index[nid].append((key, [CUE_TAG[c] for c in ('direction', 'border', 'distance', 'movement') if c in cs]))
bad_ids = [nid for nid in list(AUD['cues']) + list(AUD['mentions']) if nid not in {n[0] for n in g.NODES}]
assert not bad_ids, f"unknown place ids in geo_audit.json: {bad_ids}"
print("index sizes:", {k: len(v) for k, v in sorted(index.items(), key=lambda x: -len(x[1]))[:12]})

# ---------- assemble ----------
ev = set()
edges = []
for i, (a, rel, b, n, vs, note, st) in enumerate(g.RELS):
    note = re.sub(r'^“([a-z])', lambda m: '“[' + m.group(1).upper() + ']', note) if note else note
    note = note[:1].upper() + note[1:] if note else note
    edges.append(dict(id=i, a=a, b=b, rel=rel, n=n, v=vs, note=note, st=st))
    ev.update(vs)
for d, pl, vs, sense in g.UPDOWN: ev.update(vs)
book_order = ['1 NEPHI','2 NEPHI','JACOB','ENOS','JAROM','OMNI','WORDS OF MORMON','MOSIAH','ALMA','HELAMAN','3 NEPHI','4 NEPHI','MORMON','ETHER','MORONI']
def sortkey(k):
    b, c, v = book_ch(k); return (book_order.index(b) if b in book_order else 99, c, v)
idx_out = {}
for nid, lst in index.items():
    lst = sorted(lst, key=lambda x: sortkey(x[0]))
    idx_out[nid] = [[k, ''.join(t[0] for t in tg)] for k, tg in lst]
    ev.update(k for k, _ in lst)


DIR_REL = {'N', 'S', 'E', 'W'}
# ---------- schematic map ----------
specm = importlib.util.spec_from_file_location('m', 'scripts/map_data.py')
MD = importlib.util.module_from_spec(specm); specm.loader.exec_module(MD)
missing_pos = [n for n in nodes if n not in MD.POS and n not in MD.UNPLACED]
marked = {i for v in MD.MARK.values() for i in v}
print("map: nodes without position", missing_pos, "| unmarked", [n for n in nodes if n not in marked], "| unknown marks", [i for i in marked if i not in nodes])
def inside(pt, poly):
    x, y = pt; c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
outside = [n for n, p in MD.POS.items() if p[0] >= 0 and not inside(p, MD.COAST) and n not in ('east_sea', 'west_sea', 'sea_north', 'sea_south')]
print("map: land places outside coastline", outside)
mviol = []
for a, rel, b, n, vs, note, st in g.RELS:
    if rel not in DIR_REL: continue
    if a not in MD.POS or b not in MD.POS: continue
    (ax, ay), (bx, by) = MD.POS[a], MD.POS[b]
    ok = {'N': ay < by, 'S': ay > by, 'E': ax > bx, 'W': ax < bx}[rel]
    if not ok: mviol.append((a, rel, b))
print("map: direction violations", mviol)
regions_out = []
for r in MD.REGIONS:
    pts = []
    for m in r['members']:
        if isinstance(m, tuple): pts.append(list(m))
        else:
            assert m in MD.POS, m; pts.append(list(MD.POS[m]))
    assert r['link'] in nodes, r['link']
    alt = {e: [list(MD.POS[m]) if isinstance(m, str) else list(m) for m in ms] for e, ms in r.get('era_members', {}).items()}
    regions_out.append(dict(id=r['id'], label=r['label'], link=r['link'], pts=pts, ids=[m for m in r['members'] if isinstance(m, str)], pad=r['pad'], wild=r.get('wild', False), lxy=r.get('lxy'), alt=alt or None,
                            color=MD.WILD_COLOR if r.get('wild') else MD.LAND_COLOR[r['id']][0], tone=0 if r.get('wild') else MD.LAND_COLOR[r['id']][1]))
def hull(p):
    p = sorted(set(map(tuple, p)))
    if len(p) < 3: return p
    def half(q):
        o = []
        for c in q:
            while len(o) > 1 and (o[-1][0]-o[-2][0])*(c[1]-o[-2][1]) - (o[-1][1]-o[-2][1])*(c[0]-o[-2][0]) <= 0: o.pop()
            o.append(c)
        return o[:-1]
    return half(p) + half(p[::-1])
def gap(a, b):
    # distance between two drawn lands: 0 when they overlap
    A, B = hull(a['pts']), hull(b['pts'])
    if (len(B) > 2 and any(inside(p, B) for p in A)) or (len(A) > 2 and any(inside(p, A) for p in B)): return 0
    def d(p, q, r):
        L = (r[0]-q[0])**2 + (r[1]-q[1])**2; t = 0 if not L else max(0, min(1, ((p[0]-q[0])*(r[0]-q[0]) + (p[1]-q[1])*(r[1]-q[1]))/L))
        return ((p[0]-q[0]-t*(r[0]-q[0]))**2 + (p[1]-q[1]-t*(r[1]-q[1]))**2)**.5
    m = min([d(p, B[i-1], B[i]) for p in A for i in range(len(B))] + [d(p, A[i-1], A[i]) for p in B for i in range(len(A))])
    return max(0, m - a['pad'] - b['pad'])
def lab(h):
    c = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]; c = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]
    X, Y, Z = (.4124*c[0]+.3576*c[1]+.1805*c[2])/.9505, .2126*c[0]+.7152*c[1]+.0722*c[2], (.0193*c[0]+.1192*c[1]+.9505*c[2])/1.089
    f = [t**(1/3) if t > .008856 else 7.787*t+16/116 for t in (X, Y, Z)]
    return 116*f[1]-16, 500*(f[0]-f[1]), 200*(f[1]-f[2])
same_color, touching = [], 0
for i, a in enumerate(regions_out):
    for b in regions_out[i+1:]:
        if a['wild'] or b['wild'] or gap(a, b) > 14: continue
        touching += 1
        de = sum((x-y)**2 for x, y in zip(lab(a['color']), lab(b['color'])))**.5
        if de < 25 or a['tone'] == b['tone']: same_color.append((a['id'], b['id'], round(de), a['tone'], b['tone']))
print("map: touching lands", touching, "| too alike", same_color)
eras_out = []; no_story = []
era_refs = {r for c in MD.CLUES.values() for r in c[2]}
no_clue = [n for n in MD.UNPLACED + MD.APPROX if n not in MD.CLUES]
for e in MD.ERAS:
    for i in e['show']: assert i in nodes, i
    rids = {r['id'] for r in MD.REGIONS} | {'M_north', 'M_south'}
    for k in e['control']: assert k in rids, k
    for t, refs in e['notes']: era_refs.update(refs)
    for pth in e['paths']:
        for i in pth['nodes']: assert isinstance(i, tuple) or i in nodes, i
        era_refs.update(pth['refs'])
    no_story += [pth['label'] for pth in e['paths'] if not pth.get('t') or not pth['refs']]
    eras_out.append(dict(id=e['id'], label=e['label'], when=e['when'], show=e['show'], control=e['control'],
                         notes=[dict(t=t, v=r) for t, r in e['notes']], paths=e['paths'], lost=e.get('lost', [])))
for line in MD.LINES: era_refs.update(line['refs'])
print("map: era refs missing", [r for r in era_refs if r not in VT])
mark_of = {i: k for k, v in MD.MARK.items() for i in v}
for n in nodes:
    if n in MD.POS: nodes[n]['px'], nodes[n]['py'] = MD.POS[n]
    nodes[n]['mark'] = mark_of.get(n, 'place')
    if n in MD.APPROX: nodes[n]['approx'] = True
    if n in g.FORMS: nodes[n]['forms'] = g.FORMS[n]
    if n in g.SAME_NAME: nodes[n]['same'] = dict(t=g.SAME_NAME[n][0], v=g.SAME_NAME[n][1])
    if n in MD.CLUES: nodes[n]['clue'] = dict(zip(('s', 't', 'v'), MD.CLUES[n]))
# Every verse listed for a kind of place must refer to that place and use that word.
FORM_WORD = {'city': r'\bcit(y|ies)\b', 'land': r'\blands?\b'}
said = {k: {r for r, _ in v} for k, v in AUD['mentions'].items()}
bad_forms = [(n, k, r) for n, fs in g.FORMS.items() for k, vs in fs for r in vs
             if n not in nodes or r not in VT or r not in said.get(n, ()) or not re.search(FORM_WORD.get(k, r'\b' + k + r'\b'), VT[r])]
# A same-name note must link to a real place whose own note links back.
same_to = {n: re.findall(r'\[(\w+)\|', t) for n, (t, _) in g.SAME_NAME.items()}
bad_same = [n for n, to in same_to.items() if n not in nodes or not to or any(n not in same_to.get(o, []) for o in to) or any(r not in VT for r in g.SAME_NAME[n][1])]
for _, vs in g.SAME_NAME.values(): ev.update(vs)
for fs in g.FORMS.values():
    for k, vs in fs: ev.update(vs)
# ---------- very rough scale ----------
def trip_units(path):
    p = [MD.POS[i] if isinstance(i, str) else i for i in path]
    return sum(math.dist(a, b) for a, b in zip(p, p[1:]))
trips = []
for q in MD.TRIPS:
    trips.append(dict(t=q['t'], d=q['d'], v=q['v'], units=round(trip_units(q['path'])), miles=[round(q['days'] * m / MD.WIND) for m in MD.PACE[q['who']]]))
    ev.update(q['v'])
per = [sum(x['miles'][k] for x in trips) / sum(x['units'] for x in trips) for k in range(3)]  # miles for each map unit: low, middle, high
xs_, ys_ = [p[0] for p in MD.COAST], [p[1] for p in MD.COAST]
SCALE = dict(per=[round(x, 4) for x in per], trips=trips, pace=MD.PACE, wind=MD.WIND, size=[max(xs_) - min(xs_), max(ys_) - min(ys_)],
             nephi_neck=round(MD.POS['nephi'][1] - MD.NECK_Y))
print("map: rough scale, miles for each 100 units", [round(100 * x) for x in per], [(x['t'], x['miles'], x['units']) for x in trips])
bad_scale = [r for q in MD.TRIPS for r in q['v'] if r not in VT]
MAP = dict(scale=SCALE, violations=len(mviol), checked=sum(1 for a, rel, b, *_ in g.RELS if rel in DIR_REL and a in MD.POS and b in MD.POS), coast=MD.COAST, neck_y=MD.NECK_Y, sidon=MD.SIDON, strip=MD.STRIP, lines=MD.LINES, regions=regions_out, eras=eras_out, sides=MD.SIDES, families=MD.FAMILIES)
TESTS_PATH = 'scripts/geo_tests.py'
spec2 = importlib.util.spec_from_file_location('t', TESTS_PATH); t = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(t)
tests = t.build_tests(dict(ns_chain=ns_chain, ew_chain=ew_chain, cyc=cyc, nns=len(ns_all), new=len(ew_all), viol=(len(viol_ns), len(viol_ew)), n_ns_c=len(NSc), n_ew_c=len(EWc),
                           pair_conf={'|'.join(k): [(x[0], x[1], x[2]) for x in v] for k, v in pair_conf.items()}, nodes=nodes, VT=VT, UPDOWN=g.UPDOWN))
sys.path.insert(0, 'scripts')
from cited import add_cited
for tt in tests:
    unknown = add_cited(tt, VT)
    if unknown: sys.exit(f"unknown reference in test {tt['id']}: {unknown}")
    for r in tt.get('verses', []): ev.add(r)
    for row in tt.get('rows', []):
        for r in row.get('v', []): ev.add(r)
ev.update(r for r in era_refs if r in VT)
bad = [r for r in ev if r not in VT]
print("bad refs:", bad)
verses = {k: VT[k] for k in sorted(ev, key=sortkey) if k in VT}
types = collections.Counter(e['rel'] for e in edges)
stats = dict(nodes=len(nodes), edges=len(edges), types=dict(types), verses_embedded=len(verses), indexed_places=len(idx_out),
             ns_constraints=len(ns_all), ew_constraints=len(ew_all), cycles={k: len(v) for k, v in cyc.items()},
             map_violations=dict(ns=len(viol_ns), ew=len(viol_ew)), explicit=sum(1 for e in edges if e['st'] == 'explicit'))
out = dict(regions={k: dict(name=v[0], color=v[1]) for k, v in g.REGIONS.items()}, nodes=list(nodes.values()), edges=edges, verses=verses,
           index=idx_out, mentions={k: [[r, h[0]] for r, h in v] for k, v in AUD['mentions'].items()}, tests=tests, stats=stats, map=MAP, updown=[dict(dir=d, place=p, v=vs, sense=s) for d, p, vs, s in g.UPDOWN])
json.dump(out, open('data/geo_out.json', 'w')); json.dump(out, open('docs/data/geo_out.json', 'w'))
print(stats)
print("tests:", [(x['id'], x['verdict']) for x in tests])
# Stop with an error when a check fails, so that a broken build is never published by accident.
problems = dict(missing_refs=missing, bad_refs=bad, era_refs=[r for r in era_refs if r not in VT], loops=[k for k, v in cyc.items() if v],
                map_directions=mviol, places_off_land=outside, places_without_position=missing_pos, neighbors_too_alike=same_color, places_without_clue_note=no_clue, bad_forms=bad_forms, bad_same=bad_same, bad_scale=bad_scale, journeys_without_text=no_story)
problems = {k: v for k, v in problems.items() if v}
if problems:
    print('BUILD CHECKS FAILED:', problems); sys.exit(1)
