"""Comparison with the classifications published in incrediblecrab/armchair-mathematics,
results/erdos-1086 (MIT licence; copies of the two files used are in third_party/)."""
import json, os
from fractions import Fraction as F
import common
import geo

C = common.load("classes.pkl")
base = os.path.join(common.ROOT, "third_party", "armchair-mathematics")
g9 = json.load(open(os.path.join(base, "g9_classes.json")))
g10 = json.load(open(os.path.join(base, "g10_classes.json")))


def conv(L):
    return {geo.canon(tuple((F(x), F(y)) for x, y in d["points"])): d["edges"] for d in L}


for name, mine, theirs in (("C(6,10)", C["C610"], g9["six_points_at_least_10"]),
                           ("C(7,16)", C["C716"], g9["seven_points_at_least_16"]),
                           ("C(8,24)", C["C824"], g10["eight_points_at_least_24"]),
                           ("C(9,35)", C["C935"], g10["nine_points_at_least_35"]),
                           ("C(10,48)", C["C1048a"], g10["ten_point_extensions_with_48"])):
    th = conv(theirs)
    print(f"{name}: ours {len(mine)}, theirs {len(th)}, same classes with the same counts: {th == mine}")
