#!/usr/bin/env python3
"""Exact geometry for equal-area triangles (standard library only).

A configuration is a tuple of points with Fraction coordinates, normalised so that the
counted triangles are those with |det| = 1 (doubled area 1).  For speed, the candidate
search works on an integer copy: all points multiplied by the lcm L of the denominators,
so that the counted triangles become those with |det| = L^2.  Everything is exact.
"""
import itertools
from fractions import Fraction as F
from math import gcd
from collections import Counter


class NonRigid(Exception):
    pass


def det(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def e(S):
    return sum(1 for a, b, c in itertools.combinations(S, 3) if abs(det(a, b, c)) == 1)


def degrees(S):
    d = [0] * len(S)
    for i, j, k in itertools.combinations(range(len(S)), 3):
        if abs(det(S[i], S[j], S[k])) == 1:
            d[i] += 1; d[j] += 1; d[k] += 1
    return d


def lcm(a, b):
    return a * b // gcd(a, b)


def to_int(S):
    L = 1
    for x, y in S:
        L = lcm(L, lcm(F(x).denominator, F(y).denominator))
    P = [(int(F(x) * L), int(F(y) * L)) for x, y in S]
    return P, L * L


def _norm_line(al, be, rhs):
    g = gcd(gcd(al, be), rhs)
    al, be, rhs = al // g, be // g, rhs // g
    if al < 0 or (al == 0 and be < 0):
        al, be, rhs = -al, -be, -rhs
    return (al, be, rhs)


def int_lines(P, A):
    """All lines {p : det(b-a, p-a) = s*A}, s = +-1, for pairs a,b of P, normalised."""
    out = []
    for i, j in itertools.combinations(range(len(P)), 2):
        (ax, ay), (bx, by) = P[i], P[j]
        al, be = -(by - ay), bx - ax
        base = al * ax + be * ay
        for s in (1, -1):
            out.append(_norm_line(al, be, s * A + base))
    return out


def max_multiplicity(S):
    P, A = to_int(S)
    return max(Counter(int_lines(P, A)).values())


def candidates(S, need):
    """All points p not in S lying in at least `need` triangles of |det| = 1 with pairs of S.
    Raises NonRigid unless need >= 2 and no line serves `need` pairs (placement lemma)."""
    if need < 2:
        raise NonRigid(f"need={need} < 2")
    P, A = to_int(S)
    L = int_lines(P, A)
    mult = Counter(L)
    mm = max(mult.values())
    if mm >= need:
        raise NonRigid(f"a line serves {mm} >= need={need} pairs")
    lines = list(mult)                     # distinct geometric lines
    # a point on k >= need lines (no geometric line carrying >= need of them) lies on at least
    # two distinct geometric lines, and then on at least k-1 >= need-1 intersecting pairs of them
    cnt = Counter()
    for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(lines, 2):
        D = a1 * b2 - a2 * b1
        if D == 0:
            continue
        X = c1 * b2 - c2 * b1
        Y = a1 * c2 - a2 * c1
        if D < 0:
            D, X, Y = -D, -X, -Y
        g = gcd(gcd(X, Y), D)
        cnt[(X // g, Y // g, D // g)] += mult[(a1, b1, c1)] * mult[(a2, b2, c2)]
    Pset = set(P)
    out = []
    for (X, Y, D), c in cnt.items():
        if c < need - 1:
            continue
        if D == 1 and (X, Y) in Pset:
            continue
        deg = 0
        AD = A * D
        for (ax, ay), (bx, by) in itertools.combinations(P, 2):
            v = (bx - ax) * (Y - ay * D) - (by - ay) * (X - ax * D)
            if v == AD or v == -AD:
                deg += 1
        if deg >= need:
            out.append((X, Y, D, deg))
    # back to the Fraction coordinates of S
    Lr = int(round(A ** 0.5))
    assert Lr * Lr == A
    return [((F(X, D * Lr), F(Y, D * Lr)), deg) for X, Y, D, deg in out]


def canon(S):
    """Least sorted image of S over the affine maps sending an ordered triangle with
    |det| = 1 to (0,0),(1,0),(0,1).  Complete invariant for maps of determinant +-1."""
    P, A = to_int(S)
    n = len(P)
    best = None
    for i, j, k in itertools.permutations(range(n), 3):
        a, b, c = P[i], P[j], P[k]
        D = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        if D != A and D != -A:
            continue
        ux, uy, vx, vy = b[0] - a[0], b[1] - a[1], c[0] - a[0], c[1] - a[1]
        sg = 1 if D > 0 else -1
        img = sorted((sg * ((px - a[0]) * vy - (py - a[1]) * vx),
                      sg * (ux * (py - a[1]) - uy * (px - a[0]))) for px, py in P)
        t = tuple(img)
        if best is None or t < best:
            best = t
    if best is None:
        raise ValueError("no unit triangle")
    return tuple((F(x, A), F(y, A)) for x, y in best)


def extend(bases, t, a=2):
    """All canonical forms of B + p with B in `bases`, p forming at least max(a, t - e(B))
    unit triangles with pairs of B, and e(B + p) >= t.  Returns dict canon -> e."""
    out = {}
    stats = {"bases": 0, "points": 0, "maxmult": 0}
    for B in bases:
        eB = e(B)
        need = max(a, t - eB)
        stats["bases"] += 1
        stats["maxmult"] = max(stats["maxmult"], max_multiplicity(B))
        for p, deg in candidates(B, need):
            stats["points"] += 1
            if eB + deg >= t:
                S = B + (p,)
                c = canon(S)
                if c not in out:
                    out[c] = eB + deg
    return out, stats


STD = ((F(0), F(0)), (F(1), F(0)), (F(0), F(1)))


def fmt(S):
    return "[" + ", ".join(f"({x},{y})" for x, y in S) + "]"
