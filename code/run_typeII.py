"""Step 2: Type II sets of C(6,10) do not exist.
If every 5-subset of a 6-point set spans at most 5 unit triangles, then (each triangle lies in 3 of
the 6 five-subsets) e <= 10, so e = 10 and every 5-subset has exactly 5: the pattern is a 5-regular
3-graph with 10 edges.  We list these up to isomorphism and show that none is realisable."""
import itertools
import common
import geo
from realise import realise
from algebra import algebraic_check

T = list(itertools.combinations(range(6), 3))
lab = [frozenset(T[i] for i in S) for S in itertools.combinations(range(20), 10)]
lab = [E for E in lab if all(sum(1 for t in E if v in t) == 5 for v in range(6))]
reps = common.classes_up_to_iso(6, lab)
print("5-regular 3-graphs with 10 edges on 6 vertices:", len(lab), "labelled,", len(reps),
      "classes; orbit sizes add up:", sum(k for _, k in reps) == len(lab))
total = 0
for rep, k in reps:
    E = set(rep)
    real, rigid_start = set(), None
    for st in sorted(E):
        done, fl = realise(6, E, st)
        real |= {geo.canon([P[v] for v in range(6)]) for P in done}
        if not fl:
            rigid_start = st
            break
    if rigid_start is not None:
        print(f"  {rep}: complete exact search from start edge {rigid_start}: {len(real)} realisations")
        total += len(real)
    else:
        done, nf, nt = algebraic_check(6, E, min(E))
        print(f"  {rep}: flexible from every start edge; from {min(E)}: {len(done)} exact realisations, "
              f"{nf} flexible nodes, non-trivial Groebner bases: {len(nt)}")
        total += len(done) + len(nt)
print("Type II realisations:", total)
common.note("type II done")
