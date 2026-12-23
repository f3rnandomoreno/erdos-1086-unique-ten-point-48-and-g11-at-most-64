"""Step 4: no 8-point set has 24 unit triangles with every point in exactly 9 of them.
For a pair u,v of such a set V, e(V - {u,v}) = 24 - 18 + c(u,v), where c(u,v) counts the unit
triangles through u and v.
 (a) some c(u,v) >= 4: X = V - {u,v} is in C(6,10) with s = e(X) = 6 + c(u,v); u lies in
     9 - c(u,v) = 15 - s unit triangles with pairs of X, and v in 9 with pairs of X + u.
 (b) all c(u,v) <= 3: every 7-subset has exactly 15 unit triangles, all its 6-subsets have at most
     9 and its points have degree >= 6, so it is one of the core classes (step 3); the eighth point
     lies in 9 unit triangles with pairs of it."""
import common
import geo

C = common.load("classes.pkl")
core = common.load("core.pkl")["found"]
total = 0
union_a = set()
for s in (10, 11, 12):
    cur = {c: v for c, v in C["C610"].items() if v == s}
    n0 = len(cur)
    cur, st1 = geo.extend(cur, 0, 15 - s)
    cur, st2 = geo.extend(cur, 24, 9)
    reg = [c for c in cur if set(geo.degrees(c)) == {9}]
    print(f"(a) s = {s}: {n0} bases; needs {15 - s} and 9 against line multiplicities "
          f"{st1['maxmult']} and {st2['maxmult']}; 8-point sets with >= 24: {len(cur)}; 9-regular: {len(reg)}")
    total += len(reg)
    union_a |= set(cur)
print(f"(a) distinct classes over s = 10, 11, 12: {len(union_a)}")
cur, st = geo.extend({c: 15 for c in core}, 24, 9)
reg = [c for c in cur if set(geo.degrees(c)) == {9}]
print(f"(b) {len(core)} core classes; need 9 against line multiplicity {st['maxmult']}; "
      f"8-point sets with >= 24: {len(cur)}; 9-regular: {len(reg)}")
total += len(reg)
print("9-regular 8-point sets with 24 unit triangles:", total)
common.note("nine-regular done")
