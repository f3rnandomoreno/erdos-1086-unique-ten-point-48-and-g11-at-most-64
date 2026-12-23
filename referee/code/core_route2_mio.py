# Route 2: enumerate the same 7-vertex pattern classes by deleting a vertex of MAXIMUM degree,
# compare isomorphism classes with route 1 (degree-6 vertex), then realise every class from
# every start edge and check consistency.
import sys, time, pickle
from itertools import combinations, permutations, product
sys.path.insert(0, '.')
from patterns_mio import five_ok
from realise_mio import Pattern, search
from geo_mio import canon, unit_triples

def inv(E, n):
    deg = [0]*n
    cod = {}
    for t in E:
        for v in t: deg[v] += 1
        for p in combinations(t, 2): cod[p] = cod.get(p, 0) + 1
    out = []
    for v in range(n):
        cs = sorted(cod.get(tuple(sorted((v, u))), 0) for u in range(n) if u != v)
        nb = sorted(deg[u] for t in E if v in t for u in t if u != v)
        out.append((deg[v], tuple(cs), tuple(nb)))
    return out

def canon_graph(E, n):
    iv = inv(E, n)
    order = sorted(range(n), key=lambda v: iv[v])
    cells = []
    for v in order:
        if cells and iv[cells[-1][0]] == iv[v]: cells[-1].append(v)
        else: cells.append([v])
    best = None
    for perms in product(*[permutations(c) for c in cells]):
        seq = [v for c in perms for v in c]      # new label i -> old vertex seq[i]
        new = {old: i for i, old in enumerate(seq)}
        img = tuple(sorted(tuple(sorted(new[v] for v in t)) for t in E))
        if best is None or img < best: best = img
    return (tuple(sorted(iv)), best)

def all_ok(E, n):
    Es = set(E)
    for five in combinations(range(n), 5):
        ins = [t for t in Es if set(t) <= set(five)]
        if not five_ok(ins, five): return False
    return True

t0 = time.time()
r1 = pickle.load(open('patterns.pkl', 'rb'))['pats']
C1 = {}
for E in r1:
    C1.setdefault(canon_graph(E, 7), E)
print('route 1: labelled', len(r1), 'iso classes', len(C1), '%.1fs' % (time.time()-t0), flush=True)

TR6 = list(combinations(range(6), 3))
pairs = list(combinations(range(6), 2))
C2 = {}
for e6 in (6, 7, 8):
    dw = 15 - e6
    lab = [E for E in combinations(TR6, e6) if all_ok(E, 6)]
    seen = set(); reps = []
    for E in lab:
        if E in seen: continue
        orb = set(tuple(sorted(tuple(sorted(pm[v] for v in t)) for t in E)) for pm in permutations(range(6)))
        seen |= orb; reps.append(E)
    cnt = 0
    for E in reps:
        deg = [sum(1 for t in E if v in t) for v in range(6)]
        for ch in combinations(pairs, dw):
            dz = list(deg)
            for p, q in ch: dz[p] += 1; dz[q] += 1
            if min(dz) < 6 or max(dz) > dw: continue
            E7 = tuple(sorted(list(E) + [(p, q, 6) for p, q in ch]))
            if not all_ok(E7, 7): continue
            cnt += 1
            C2.setdefault(canon_graph(E7, 7), E7)
    print('route 2: deleted vertex degree', dw, ': 6-vertex', e6, '-edge labelled', len(lab), 'classes', len(reps), 'patterns', cnt, '%.1fs' % (time.time()-t0), flush=True)
print('route 2 iso classes', len(C2), '; same set as route 1:', set(C1) == set(C2), flush=True)

# realise every iso class from every start edge
nflex = 0; incons = 0; found = {}
for key, E in C1.items():
    P = Pattern(7, E)
    sets = []
    for st in sorted(E):
        reals, flex = search(P, st)
        if not flex:
            sets.append(frozenset(canon(tuple(r[i] for i in range(7))) for r in reals))
    if not sets:
        nflex += 1; continue
    if any(s != sets[0] for s in sets): incons += 1
    for c in sets[0]: found[c] = True
print('iso classes flexible from every start edge:', nflex, '; classes with inconsistent results across start edges:', incons)
print('realised 7-point classes:', len(found), '%.1fs' % (time.time()-t0))
