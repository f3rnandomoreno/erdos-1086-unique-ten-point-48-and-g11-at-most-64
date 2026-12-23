# Referee's own exact geometry, written without reading the candidate's code.
# Points: pairs of Fractions.  A "unit triangle" has |det(q-p, r-p)| == 1.
from fractions import Fraction as F
from itertools import combinations
from math import gcd

def lcm(a, b):
    return a // gcd(a, b) * b

def det3(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])

def is_unit(p, q, r):
    d = det3(p, q, r)
    return d == 1 or d == -1

def scaled(S):
    """Return (D, list of integer points) with integer = D * rational point."""
    D = 1
    for p in S:
        D = lcm(D, p[0].denominator)
        D = lcm(D, p[1].denominator)
    P = [(int(p[0]*D), int(p[1]*D)) for p in S]
    return D, P

def unit_triples(S):
    D, P = scaled(S)
    D2 = D*D
    out = []
    for i, j, k in combinations(range(len(P)), 3):
        a, b, c = P[i], P[j], P[k]
        d = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
        if d == D2 or d == -D2:
            out.append((i, j, k))
    return out

def count(S):
    return len(unit_triples(S))

def degrees(S):
    deg = [0]*len(S)
    for t in unit_triples(S):
        for v in t:
            deg[v] += 1
    return deg

def _norm_line(a, b, c):
    g = gcd(gcd(abs(a), abs(b)), abs(c))
    if g == 0:
        g = 1
    a //= g; b //= g; c //= g
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    return (a, b, c)

def line_map(P, D2):
    """lines (in scaled integer coords) -> list of pairs (i,j) they serve."""
    L = {}
    n = len(P)
    for i in range(n):
        for j in range(i+1, n):
            dx = P[j][0]-P[i][0]; dy = P[j][1]-P[i][1]
            a, b = -dy, dx
            c0 = a*P[i][0] + b*P[i][1]
            for s in (1, -1):
                key = _norm_line(a, b, c0 + s*D2)
                L.setdefault(key, []).append((i, j))
    return L

def line_multiplicity(S):
    D, P = scaled(S)
    L = line_map(P, D*D)
    return max(len(v) for v in L.values())

def d_of(S, x):
    """number of pairs of S forming a unit triangle with x (exact)."""
    c = 0
    n = len(S)
    for i in range(n):
        for j in range(i+1, n):
            if is_unit(x, S[i], S[j]):
                c += 1
    return c

class MultError(Exception):
    pass

def extend(S, need, total=None, allow_refuse=False):
    """All x not in S with d_S(x) >= need (and count(S)+d >= total).
    Requires need > line multiplicity of S (placement lemma)."""
    D, P = scaled(S)
    D2 = D*D
    L = line_map(P, D2)
    mult = max(len(v) for v in L.values())
    if mult >= need:
        raise MultError((mult, need))
    keys = list(L.keys())
    w = [len(L[k]) for k in keys]
    pts = {}
    nL = len(keys)
    for i in range(nL):
        a1, b1, c1 = keys[i]
        for j in range(i+1, nL):
            a2, b2, c2 = keys[j]
            dt = a1*b2 - a2*b1
            if dt == 0:
                continue
            X = c1*b2 - c2*b1
            Y = a1*c2 - a2*c1
            if dt < 0:
                dt, X, Y = -dt, -X, -Y
            g = gcd(gcd(abs(X), abs(Y)), dt)
            key = (X//g, Y//g, dt//g)
            s = pts.get(key)
            if s is None:
                pts[key] = {i, j}
            else:
                s.add(i); s.add(j)
    eS = count(S)
    Sset = set(S)
    out = []
    for (X, Y, dt), ls in pts.items():
        d = sum(w[l] for l in ls)
        if d < need:
            continue
        if total is not None and eS + d < total:
            continue
        x = (F(X, dt*D), F(Y, dt*D))
        if x in Sset:
            continue
        d2 = d_of(S, x)
        assert d2 == d, (d2, d)
        out.append((x, d))
    return out, mult

def canon(S):
    """least sorted image of S under affine maps of det +-1 sending an ordered
    unit triangle to (0,0),(1,0),(0,1).  Returns tuple of Fraction pairs."""
    D, P = scaled(S)
    D2 = D*D
    best = None
    for (i, j, k) in unit_triples(S):
        for (p, q, r) in ((i, j, k), (i, k, j), (j, i, k), (j, k, i), (k, i, j), (k, j, i)):
            Pp, Qq, Rr = P[p], P[q], P[r]
            m11 = Qq[0]-Pp[0]; m21 = Qq[1]-Pp[1]
            m12 = Rr[0]-Pp[0]; m22 = Rr[1]-Pp[1]
            dt = m11*m22 - m12*m21
            sg = 1 if dt > 0 else -1
            # inverse = adj/dt ; adj = [[m22,-m12],[-m21,m11]]
            img = []
            for X in P:
                ux = X[0]-Pp[0]; uy = X[1]-Pp[1]
                img.append((sg*(m22*ux - m12*uy), sg*(-m21*ux + m11*uy)))
            img.sort()
            t = tuple(img)
            if best is None or t < best:
                best = t
    return tuple((F(a, D2), F(b, D2)) for a, b in best)

def classes_of(sets):
    """dedupe by canonical form; returns dict canon -> canon set"""
    out = {}
    for S in sets:
        c = canon(S)
        out[c] = c
    return out

def parse(pts):
    return tuple((F(x), F(y)) for x, y in pts)

def fmt(S):
    return '{' + ', '.join('(%s,%s)' % (x, y) for x, y in S) + '}'
