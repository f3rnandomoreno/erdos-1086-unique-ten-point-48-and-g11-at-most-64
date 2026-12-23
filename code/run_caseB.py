"""Step 5: no 10-point set has 48 unit triangles with every point in at least 14 of them.
Write d for degrees, c(u,v) for codegrees.  Then the degrees add up to 144, every degree is
between 14 and 18, and e(V - {u,v}) = 48 - d(u) - d(v) + c(u,v).
 B1  some 8-subset U has e(U) >= 24: U is in C(8,24); the two other points z, w have
     d_U(z) = d(z) - c(z,w) >= 6 and d(w) >= 14.
 B2  all 8-subsets <= 23, some 7-subset X has e(X) >= 16: some outside point has >= 4 unit
     triangles with pairs of X (written proof), the next >= 7 >= 5, the last >= 14.
 B3  all 8-subsets <= 23, all 7-subsets <= 15, some 6-subset X has s = e(X) >= 10: the next points
     have >= 4 (s = 10, 11) or >= 3 (s = 12), then >= 7, >= 7, >= 14 (written proof).
 B4  all 8-subsets <= 23, all 7-subsets <= 15, all 6-subsets <= 9: deleting points of minimum
     degree gives S9 > S8 > S7 with 34, 23, 15 unit triangles; S7 is a core class (step 3), and the
     points added back have 8, 11 and 14 unit triangles with the earlier ones.
Every route must end at 48 with all degrees >= 14; the only 10-point set reached at all is the
part-A configuration, whose minimum degree is 12."""
import common
import geo

C = common.load("classes.pkl")
core = common.load("core.pkl")["found"]


def run(name, start, steps):
    cur = dict(start)
    line = f"{name}: {len(cur)} start classes"
    for a, t in steps:
        cur, st = geo.extend(cur, t, a)
        line += f" -> [need >= {a}, total >= {t}, line mult. {st['maxmult']}] {len(cur)}"
    print(line)
    return cur


final = {}
final.update(run("B1 from C(8,24)", C["C824"], [(6, 0), (14, 48)]))
final.update(run("B2 from C(7,16)", C["C716"], [(4, 0), (5, 0), (14, 48)]))
for s, a7 in ((10, 4), (11, 4), (12, 3)):
    start = {c: v for c, v in C["C610"].items() if v == s}
    final.update(run(f"B3 from C(6,10), s = {s}", start, [(a7, 0), (7, 0), (7, 0), (14, 48)]))
final.update(run("B4 from the core classes", {c: 15 for c in core}, [(8, 23), (11, 34), (14, 48)]))
print("10-point sets reached:", len(final))
for c, v in sorted(final.items()):
    d = geo.degrees(c)
    print("   ", v, geo.fmt(c), "minimum degree", min(d))
print("10-point sets with 48 and minimum degree >= 14:",
      sum(1 for c, v in final.items() if v >= 48 and min(geo.degrees(c)) >= 14))
common.note("case B done")
