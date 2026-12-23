# Referee's own enumeration of the core-lemma patterns.
import sys, time, pickle
from itertools import combinations, permutations
sys.path.insert(0, '.')

TR6 = list(combinations(range(6), 3))           # 20 triples
IDX6 = {t: i for i, t in enumerate(TR6)}

def five_ok(edges_in_5, five):
    """five-point conditions as stated in the paper, applied to the edge set
    (list of triples) inside the 5-set `five`."""
    e = len(edges_in_5)
    if e >= 8:
        return False
    if e == 7:
        allt = set(combinations(sorted(five), 3))
        miss = allt - set(edges_in_5)
        common = set.intersection(*[set(combinations(m, 2)) for m in miss])
        return bool(common)
    if e == 6:
        E = set(edges_in_5)
        for q in combinations(sorted(five), 4):
            if all(t in E for t in combinations(q, 3)):
                return True
        return False
    return True

def graph_ok6(E):
    for five in combinations(range(6), 5):
        ins = [t for t in E if set(t) <= set(five)]
        if not five_ok(ins, five):
            return False
    return True

def canon6(E):
    best = None
    for pm in permutations(range(6)):
        img = tuple(sorted(tuple(sorted(pm[v] for v in t)) for t in E))
        if best is None or img < best:
            best = img
    return best

def main():
    t0 = time.time()
    good = []
    for E in combinations(TR6, 9):
        if graph_ok6(E):
            good.append(E)
    print('labelled 6-vertex 9-edge graphs with five-point conditions:', len(good), '(%.1fs)' % (time.time()-t0), flush=True)
    goodset = set(good)
    seen = set()
    reps = []
    for E in good:
        if E in seen:
            continue
        orb = set()
        for pm in permutations(range(6)):
            img = tuple(sorted(tuple(sorted(pm[v] for v in t)) for t in E))
            orb.add(img)
        assert orb <= goodset
        seen |= orb
        reps.append((E, len(orb)))
    print('classes:', len(reps), 'orbit sum', sum(o for _, o in reps), '(%.1fs)' % (time.time()-t0), flush=True)
    # 7-vertex patterns
    pairs = list(combinations(range(6), 2))
    pats = []
    for E, _ in reps:
        deg = [sum(1 for t in E if v in t) for v in range(6)]
        for ch in combinations(pairs, 6):
            dz = list(deg)
            for p, q in ch:
                dz[p] += 1; dz[q] += 1
            if min(dz) < 6:
                continue
            E7 = list(E) + [tuple(sorted((p, q, 6))) for p, q in ch]
            ok = True
            for four in combinations(range(6), 4):
                five = four + (6,)
                ins = [t for t in E7 if set(t) <= set(five)]
                if not five_ok(ins, five):
                    ok = False
                    break
            if ok:
                pats.append(tuple(sorted(E7)))
    print('7-vertex labelled patterns:', len(pats), '(%.1fs)' % (time.time()-t0), flush=True)
    pickle.dump(dict(reps=reps, pats=pats), open('patterns.pkl', 'wb'))

if __name__ == '__main__':
    main()
