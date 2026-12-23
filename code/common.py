"""Shared helpers: paths, cached results, 3-graph utilities."""
import itertools
import os
import pickle
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.environ.get("WORK", os.path.join(ROOT, "work"))
_T0 = time.time()


def note(msg):
    """Timing and progress go to stderr, so that stdout is deterministic."""
    print(f"[{time.time() - _T0:7.1f}s] {msg}", file=sys.stderr, flush=True)


def save(name, obj):
    os.makedirs(WORK, exist_ok=True)
    with open(os.path.join(WORK, name), "wb") as f:
        pickle.dump(obj, f)


def load(name):
    path = os.path.join(WORK, name)
    if not os.path.exists(path):
        raise SystemExit(f"missing {path}: run the earlier steps first (see run_checks.sh)")
    with open(path, "rb") as f:
        return pickle.load(f)


def tri(*v):
    return tuple(sorted(v))


def five_ok(E, X):
    """Necessary condition on the unit triangles inside a 5-point set X (from the classification
    C(5,6), step 'chain'): at most 7; with 7 the three missing triples share a pair; with exactly
    6 some 4 of the points span all 4 of their triples."""
    T = list(itertools.combinations(sorted(X), 3))
    k = sum(1 for t in T if t in E)
    if k > 7:
        return False
    if k == 7:
        miss = [t for t in T if t not in E]
        return len(set(miss[0]) & set(miss[1]) & set(miss[2])) >= 2
    if k == 6:
        return any(all(q in E for q in itertools.combinations(Q, 3))
                   for Q in itertools.combinations(sorted(X), 4))
    return True


def relabel(E, p):
    return frozenset(tri(*(p[v] for v in t)) for t in E)


def classes_up_to_iso(n, graphs):
    """Isomorphism classes of the given labelled 3-graphs on {0..n-1}.  Each new graph not in a
    known orbit becomes a class representative (its least relabelling) and its whole orbit is
    recorded, so no class is missed and none is repeated.  Returns [(rep, orbit size)]."""
    perms = list(itertools.permutations(range(n)))
    seen, reps = set(), []
    for E in graphs:
        E = frozenset(E)
        if E in seen:
            continue
        orbit = {relabel(E, p) for p in perms}
        seen |= orbit
        rep = min(tuple(sorted(G)) for G in orbit)
        reps.append((rep, len(orbit)))
    reps.sort()
    return reps


def automorphisms(E, n):
    E = frozenset(E)
    return sum(1 for p in itertools.permutations(range(n)) if relabel(E, p) == E)
