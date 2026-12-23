# Random check of the counting identities used in B2/B3 and of (eq:pair) on random 3-graphs.
import random
from itertools import combinations
random.seed(1)
V = list(range(10)); T = list(combinations(V, 3))
for trial in range(3000):
    E = set(random.sample(T, random.randint(20, 80)))
    d = {v: sum(1 for t in E if v in t) for v in V}
    c = {p: sum(1 for t in E if set(p) <= set(t)) for p in combinations(V, 2)}
    eS = lambda S: sum(1 for t in E if set(t) <= set(S))
    dX = lambda y, X: sum(1 for t in E if y in t and set(t) - {y} <= set(X))
    u, v = random.sample(V, 2)
    assert eS([w for w in V if w not in (u, v)]) == len(E) - d[u] - d[v] + c[tuple(sorted((u, v)))]
    Y = random.sample(V, 3); X = [w for w in V if w not in Y]
    N3 = 1 if tuple(sorted(Y)) in E else 0
    assert sum(d[y] for y in Y) == sum(dX(y, X) for y in Y) + 2*sum(c[tuple(sorted(p))] for p in combinations(Y, 2)) - 3*N3
    Y = random.sample(V, 4); X = [w for w in V if w not in Y]
    s = eS(X); a = {y: dX(y, X) for y in Y}
    b = {p: sum(1 for x in X if tuple(sorted(p + (x,))) in E) for p in combinations(sorted(Y), 2)}
    C = sum(1 for t in combinations(sorted(Y), 3) if t in E)
    Cy = {y: sum(1 for t in combinations(sorted(Y), 3) if t in E and y in t) for y in Y}
    assert len(E) == s + sum(a.values()) + sum(b.values()) + C
    assert sum(d[y] for y in Y) == sum(a.values()) + 2*sum(b.values()) + 3*C
    for y in Y:
        lhs = sum(dX(y2, X + [y]) for y2 in Y if y2 != y)
        assert lhs == sum(a.values()) - a[y] + d[y] - a[y] - Cy[y]
print('identities OK on 3000 random 3-graphs')
# arithmetic of the case split
assert 144 - 9*14 == 18 and 3*48 == 144
assert (3*34)//9 == 11 and (3*23)//8 == 8 and 34-11 == 23 and 23-8 == 15
for s in (10, 11, 12):
    lo = 36 - 2*s; hi = 15 - s
    print('B3 s=%d: sum a >= %d, each a <= %d' % (s, lo, hi))
print('g11: 8*65 =', 8*65, '> 11*47 =', 11*47, '; 8*64 =', 8*64)
