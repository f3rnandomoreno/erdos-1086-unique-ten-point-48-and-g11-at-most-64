"""Step 3: the core lemma.  All 7-point sets S with exactly 15 unit triangles, every point of S in
at least 6 of them, and at most 9 unit triangles inside every 6-subset.

Such an S has a point of degree exactly 6 (7*7 > 45); deleting it leaves a 6-point set with
exactly 9 unit triangles whose 5-subsets satisfy common.five_ok.  So the pattern of S is, up to
relabelling, a class S6 of such 6-vertex 3-graphs on {0..5} plus a vertex 6 joined to exactly six
pairs of {0..5}, subject to the stated conditions.  For every such labelled pattern we compute all
realisations exactly (realise.realise from successive start edges until a search has no flexible
node), and the patterns that stay flexible from every start edge go to the algebraic step."""
import itertools
import common
import geo
from realise import realise
from algebra import algebraic_check

T6 = list(itertools.combinations(range(6), 3))


def s6_graphs():
    for S in itertools.combinations(range(20), 9):
        E = frozenset(T6[i] for i in S)
        if all(common.five_ok(E, X) for X in itertools.combinations(range(6), 5)):
            yield E


def s7_patterns(cl6):
    pairs = list(itertools.combinations(range(6), 2))
    for ci, (rep, _) in enumerate(cl6):
        Es = set(rep)
        for L in itertools.combinations(pairs, 6):
            E = Es | {(a, b, 6) for a, b in L}
            deg = [sum(1 for t in E if v in t) for v in range(7)]
            if min(deg) < 6 or any(15 - deg[v] > 9 for v in range(7)):
                continue
            if not all(common.five_ok(E, X) for X in itertools.combinations(range(7), 5) if 6 in X):
                continue
            yield ci, L, E


if __name__ == "__main__":
    lab = list(s6_graphs())
    cl6 = common.classes_up_to_iso(6, lab)
    print("6-vertex 3-graphs with 9 edges satisfying the 5-point condition:", len(lab),
          "labelled,", len(cl6), "classes; orbit sizes add up:", sum(k for _, k in cl6) == len(lab))
    common.note("S6 classes done")
    found, flex, npat, rigid_starts = {}, [], 0, 0
    for ci, L, E in s7_patterns(cl6):
        npat += 1
        for st in sorted(E):
            done, fl = realise(7, E, st)
            for P in done:
                S = [P[v] for v in range(7)]
                assert geo.e(S) == 15
                found.setdefault(geo.canon(S), (ci, L))
            if not fl:
                rigid_starts += 1
                break
        else:
            flex.append((ci, L, E))
    print("labelled 7-vertex patterns:", npat)
    print("   settled by a complete exact search:", rigid_starts)
    print("   flexible from every start edge:", len(flex))
    common.note("exact searches done")
    nontriv = 0
    for ci, L, E in flex:
        done, nf, nt = algebraic_check(7, E, min(E))
        for P in done:
            S = [P[v] for v in range(7)]
            found.setdefault(geo.canon(S), (ci, L))
        nontriv += len(nt)
        print(f"   flexible pattern S6 class {ci} + link {L}: from start {min(E)}: {len(done)} exact "
              f"realisations, {nf} flexible nodes, non-trivial Groebner bases {len(nt)}")
    print("non-trivial Groebner bases in total:", nontriv)
    print("realised 7-point classes:", len(found))
    for c in sorted(found):
        S = list(c)
        six = max(geo.e([S[i] for i in X]) for X in itertools.combinations(range(7), 6))
        print("   ", geo.fmt(c), "e =", geo.e(S), "degrees", sorted(geo.degrees(S)),
              "max over 6-subsets", six, "line multiplicity", geo.max_multiplicity(S))
    common.save("core.pkl", {"cl6": cl6, "found": found, "flex": [(ci, L) for ci, L, _ in flex]})
    common.note("core done")
