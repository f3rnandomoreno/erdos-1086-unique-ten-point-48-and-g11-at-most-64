"""Step 1: the classification chain C(4,3), C(5,6), C(6,10) (Type I), C(7,16), C(8,24) (sets with
a point of degree <= 8), C(9,35), C(10,48) part A (a point of degree <= 13) and C(10,49).
Each step extends every class by every point lying in at least `need` unit triangles with pairs
of the base, need = max(a, t - e(base)); geo.candidates refuses (NonRigid) unless every line
serves fewer than `need` pairs of the base, so each step is a finite exact computation."""
from collections import Counter
import common
import geo


def show(name, C, st):
    dist = dict(sorted(Counter(C.values()).items()))
    print(f"{name}: {len(C)} classes; e-distribution {dist}; bases {st['bases']}, "
          f"largest line multiplicity in the bases {st['maxmult']}, candidate points {st['points']}")


C3 = {geo.canon(geo.STD): 1}
C43, st = geo.extend(C3, 3); show("C(4,3)", C43, st)
C56, st = geo.extend(C43, 6); show("C(5,6)", C56, st)
C610, st = geo.extend(C56, 10); show("C(6,10) Type I", C610, st)
C716, st = geo.extend(C610, 16); show("C(7,16)", C716, st)
C824, st = geo.extend(C716, 24); show("C(8,24) with a point of degree <= 8", C824, st)
print("   of these, 9-regular:", sum(1 for c in C824 if set(geo.degrees(c)) == {9}))
C935, st = geo.extend(C824, 35); show("C(9,35)", C935, st)
print("   of these with >= 37:", sum(1 for v in C935.values() if v >= 37))
C1048, st = geo.extend(C935, 48); show("C(10,48) part A (a point of degree <= 13)", C1048, st)
C1049, st = geo.extend(C935, 49); show("C(10,49)", C1049, st)
for c, v in sorted(C1048.items()):
    print("   ", v, geo.fmt(c), "degrees", sorted(geo.degrees(c)))
print("line multiplicities of the classes:")
for name, C in (("C(4,3)", C43), ("C(5,6)", C56), ("C(6,10)", C610), ("C(7,16)", C716),
                ("C(8,24)", C824), ("C(9,35)", C935), ("C(10,48)", C1048)):
    print(f"   {name}: {dict(sorted(Counter(geo.max_multiplicity(c) for c in C).items()))}")
print("5-point patterns of C(5,6) (missing triples):")
import itertools
for c, v in sorted(C56.items()):
    miss = [t for t in itertools.combinations(range(5), 3) if abs(geo.det(*(c[i] for i in t))) != 1]
    print("   ", v, geo.fmt(c), "missing", miss)
pats = [{t for t in itertools.combinations(range(5), 3) if abs(geo.det(*(c[i] for i in t))) == 1} for c in C56]
print("the 5-point condition (common.five_ok) holds for every C(5,6) pattern:",
      all(common.five_ok(E, range(5)) for E in pats))
common.save("classes.pkl", {"C43": C43, "C56": C56, "C610": C610, "C716": C716,
                            "C824": C824, "C935": C935, "C1048a": C1048})
common.note("chain done")
