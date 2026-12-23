"""Exact realisation of a 3-graph pattern as unit triangles (doubled area 1), deciding rigidity
from the actual coordinates.  DFS: place a start edge at (0,0),(1,0),(0,1); repeatedly take an
unplaced vertex whose edges with placed pairs confine it to finitely many points (intersection
of the unions of line pairs); branch over those points, keeping only exact matches (edges AND
non-edges with placed pairs, distinct points).  A node where no unplaced vertex is confined is
reported as flexible."""
import itertools
from fractions import Fraction as F

def det(o, a, b):
    return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])

def norm_line(a, b, c):
    """line a*X + b*Y = c, normalised (Fractions)"""
    if a != 0:
        return (F(1), F(b) / a, F(c) / a)
    return (F(0), F(1), F(c) / b)

def line_pair(P, Q):
    # det(Q-P, X-P) = s  <=>  -(Q1-P1) X + (Q0-P0) Y = s - (Q1-P1) P0 + (Q0-P0) P1
    u0, u1 = Q[0]-P[0], Q[1]-P[1]
    base = -u1*P[0] + u0*P[1]
    return {norm_line(-u1, u0, s + base) for s in (1, -1)}

def meet(L1, L2):
    a1, b1, c1 = L1; a2, b2, c2 = L2
    d = a1*b2 - a2*b1
    if d == 0:
        return None
    return ((c1*b2 - c2*b1) / d, (a1*c2 - a2*c1) / d)

def on(L, X):
    return L[0]*X[0] + L[1]*X[1] == L[2]

def confine(P, x, E):
    """None if x is not confined to finitely many points; else the candidate points"""
    lps = []
    for p, q in itertools.combinations(sorted(P), 2):
        if tuple(sorted((x, p, q))) in E:
            lps.append(line_pair(P[p], P[q]))
    if len(lps) < 2:
        return None
    lines = set(lps[0]); pts = set()
    for lp in lps[1:]:
        nl, npts = set(), set()
        for L in lines:
            for M in lp:
                if L == M:
                    nl.add(L)
                else:
                    X = meet(L, M)
                    if X is not None:
                        npts.add(X)
        for X in pts:
            if any(on(M, X) for M in lp):
                npts.add(X)
        lines, pts = nl, npts
    if lines:
        return None
    return pts

def realise(n, E, start=None):
    E = set(E)
    start = start or min(E)
    a, b, c = start
    root = {a: (F(0), F(0)), b: (F(1), F(0)), c: (F(0), F(1))}
    done, flex = [], []
    stack = [root]
    while stack:
        P = stack.pop()
        if len(P) == n:
            done.append(P)
            continue
        best = None
        for x in range(n):
            if x in P:
                continue
            cand = confine(P, x, E)
            if cand is not None and (best is None or len(cand) < len(best[1])):
                best = (x, cand)
        if best is None:
            flex.append(P)
            continue
        x, cand = best
        for X in cand:
            if X in P.values():
                continue
            if all((abs(det(P[p], P[q], X)) == 1) == (tuple(sorted((x, p, q))) in E)
                   for p, q in itertools.combinations(sorted(P), 2)):
                Q = dict(P); Q[x] = X
                stack.append(Q)
    return done, flex
