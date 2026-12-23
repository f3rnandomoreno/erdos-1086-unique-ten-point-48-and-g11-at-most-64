"""Controls for the new steps.
 1. Recovery: every classified configuration (68 of them) is recovered by realise.realise from its
    own pattern.  Planted defect: keeping only one line of each pair loses configurations.
 2. Algebraic step: a realisable pattern that stays flexible from every start edge (three points
    at unit spacing on a line, two at unit spacing on a parallel line, one more on it) must give a
    non-trivial Groebner basis; the design pattern of step 2 must give none.
 3. Rigidity refusal: in case B3 a need of 4 at the eighth point is refused by geo.candidates.
 4. Orbit count: the 6-vertex classes of step 3 pass the orbit-stabiliser identity with
    automorphism groups counted by brute force; dropping one class breaks it.
 5. Independent cross-check of step 3: realise_cert (separate code, combinatorial certificates)
    agrees with realise.realise on every core pattern it can settle."""
import itertools
from fractions import Fraction as F
import common
import geo
import realise as R
from algebra import algebraic_check
from realise_cert import order, realise_cert, Unresolved
from run_core import s7_patterns, s6_graphs

C = common.load("classes.pkl")
core = common.load("core.pkl")


def pattern(S):
    return {t for t in itertools.combinations(range(len(S)), 3) if abs(geo.det(*(S[i] for i in t))) == 1}


def recovered(realise_fn):
    ok = tot = 0
    for key in ("C43", "C56", "C610", "C716", "C824", "C935", "C1048a"):
        for c in C[key]:
            S = list(c); n = len(S); E = pattern(S)
            tot += 1
            got = set()
            for st in sorted(E):
                done, fl = realise_fn(n, E, st)
                got |= {geo.canon([P[v] for v in range(n)]) for P in done}
                if not fl:
                    break
            ok += geo.canon(S) in got
    return ok, tot


ok, tot = recovered(R.realise)
print(f"1. recovery: {ok} of {tot} classified configurations recovered from their own patterns")
orig = R.line_pair
R.line_pair = lambda P, Q: {min(orig(P, Q))}
bad, _ = recovered(R.realise)
R.line_pair = orig
print(f"   planted defect (one line per pair): {bad} of {tot} recovered")

S = [(F(0), F(0)), (F(1), F(0)), (F(2), F(0)), (F(0), F(1)), (F(1), F(1)), (F(7, 3), F(1))]
E = pattern(S)
flex_all = all(R.realise(6, E, st)[1] for st in sorted(E))
done, nf, nt = algebraic_check(6, E, min(E))
print(f"2. two-lines pattern ({len(E)} edges): flexible from every start {flex_all}; "
      f"non-trivial Groebner bases {len(nt)} (must be > 0)")
D = {(0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5), (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5)}
done, nf, nt = algebraic_check(6, D, min(D))
print(f"   design pattern: exact realisations {len(done)}, non-trivial Groebner bases {len(nt)} (must be 0)")

start = {c: v for c, v in C["C610"].items() if v == 10}
cur, _ = geo.extend(start, 0, 4)
try:
    geo.extend(cur, 0, 4)
    print("3. rigidity refusal: NOT refused")
except geo.NonRigid as ex:
    print("3. rigidity refusal: refused,", ex)

lab = sum(1 for _ in s6_graphs())
cl6 = core["cl6"]
orb = [720 // common.automorphisms(rep, 6) for rep, _ in cl6]
print(f"4. orbit count: {lab} labelled graphs, sum of 6!/|Aut| over {len(cl6)} classes = {sum(orb)}; "
      f"without the last class = {sum(orb[:-1])}")

agree = dis = applicable = unresolved = 0
total = 0
classes_cert = set()
for ci, L, E in s7_patterns(cl6):
    total += 1
    o = order(7, E, allow_ii=True)
    if o is None:
        continue
    try:
        a = {geo.canon([P[v] for v in range(7)]) for P in realise_cert(7, E, *o)}
    except Unresolved:
        unresolved += 1
        continue
    applicable += 1
    classes_cert |= a
    b = set()
    for st in sorted(E):
        done, fl = R.realise(7, E, st)
        b |= {geo.canon([P[v] for v in range(7)]) for P in done}
        if not fl:
            break
    else:
        b = None
    if a == b:
        agree += 1
    else:
        dis += 1
print(f"5. cross-check on the core patterns: {applicable} of {total} settled by realise_cert "
      f"({unresolved} hit a non-rigid step, {total - applicable - unresolved} have no certificate ordering); "
      f"agreement {agree}, disagreement {dis}")
print(f"   7-point classes found by realise_cert: {len(classes_cert)}; same as step 3: "
      f"{classes_cert == set(core['found'])}")
common.note("controls done")
