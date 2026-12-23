"""Step 6: g(11) <= 64.  An 11-point set with T >= 65 unit triangles has a 10-subset with at least
ceil(8T/11) >= 48 of them (each triangle lies in 8 of the 11 ten-subsets), so, by g(10) = 48 and
the classification, a copy of the unique configuration of C(10,48); the remaining point then lies
in T - 48 >= 17 unit triangles with its pairs.  We list the best extensions."""
import common
import geo

C = common.load("classes.pkl")["C1048a"]
assert len(C) == 1
best = None
for need in range(17, 1, -1):
    out, st = geo.extend(C, 0, need)
    if out:
        best = (need, out, st)
        break
    print(f"no point lies in >= {need} unit triangles with pairs of the C(10,48) configuration "
          f"(line multiplicity {st['maxmult']})")
need, out, st = best
print(f"largest: {need} unit triangles, attained by {len(out)} class(es) of 11 points:")
for c, v in sorted(out.items()):
    print("   ", v, geo.fmt(c))
print("hence every 11-point set containing a 48-triangle 10-subset spans at most", 48 + need,
      "and g(11) <= 64")
common.note("g11 done")
