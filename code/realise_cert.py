"""A second realisation routine, written independently of realise.py, used as a cross-check.
It orders the vertices combinatorially: after a start edge, each vertex x must have a certificate
of type (i): three earlier vertices a, b, c with edges xab, xac and (abc or xbc).  Then the lines
det(b-a, X-a) = +-1 and det(c-a, X-a) = +-1 are distinct (they could only coincide if a were the
midpoint of bc, which would make abc collinear and xbc of doubled area 2), so x is one of at most
four points; each is kept only if it matches the pattern exactly.
Certificates of type (ii) are also allowed: edges xpq and xrs with disjoint pairs.  Their lines are
intersected when pq and rs are not parallel; when they are parallel the routine checks whether
two of the lines coincide and, if so, raises Unresolved (the step would not be rigid)."""
import itertools
from fractions import Fraction as F


def _t(*v):
    return tuple(sorted(v))


def _det(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


class Unresolved(Exception):
    pass


def cert(x, Y, E, allow_ii=False):
    for a, b, c in itertools.permutations(sorted(Y), 3):
        if b < c and _t(x, a, b) in E and _t(x, a, c) in E and (_t(a, b, c) in E or _t(x, b, c) in E):
            return ((a, b), (a, c))
    if allow_ii:
        for (p, q), (r, s) in itertools.combinations(itertools.combinations(sorted(Y), 2), 2):
            if len({p, q, r, s}) == 4 and _t(x, p, q) in E and _t(x, r, s) in E:
                return ((p, q), (r, s))
    return None


def order(n, E, allow_ii=False):
    for start in sorted(E):
        seq, certs = list(start), []
        rest = [v for v in range(n) if v not in start]
        while rest:
            for x in rest:
                c = cert(x, seq, E, allow_ii)
                if c:
                    seq.append(x); certs.append(c); rest.remove(x)
                    break
            else:
                break
        if not rest:
            return seq, certs
    return None


def realise_cert(n, E, seq, certs):
    sols = [{seq[0]: (F(0), F(0)), seq[1]: (F(1), F(0)), seq[2]: (F(0), F(1))}]
    for x, ((a, b), (c, d)) in zip(seq[3:], certs):
        new = []
        for P in sols:
            A, B, C, Dp = P[a], P[b], P[c], P[d]
            u = (B[0] - A[0], B[1] - A[1]); w = (Dp[0] - C[0], Dp[1] - C[1])
            dd = u[0] * w[1] - u[1] * w[0]
            if dd == 0:
                # parallel lines: no point unless two of them coincide (then not rigid)
                for s1 in (1, -1):
                    X0 = (A[0], A[1] + F(s1) / u[0]) if u[0] != 0 else (A[0] - F(s1) / u[1], A[1])
                    assert _det(A, B, X0) == s1
                    if abs(_det(C, Dp, X0)) == 1:
                        raise Unresolved
                continue
            for s1 in (1, -1):
                for s2 in (1, -1):
                    # det(u, X - A) = s1 and det(w, X - C) = s2: a 2x2 linear system in X
                    r1 = s1 + u[0] * A[1] - u[1] * A[0]
                    r2 = s2 + w[0] * C[1] - w[1] * C[0]
                    X0 = (r1 * w[0] - u[0] * r2) / dd
                    X1 = (w[1] * r1 - u[1] * r2) / dd
                    X = (X0, X1)
                    assert _det(A, B, X) == s1 and _det(C, Dp, X) == s2
                    if X in P.values():
                        continue
                    if all((abs(_det(P[p], P[q], X)) == 1) == (_t(x, p, q) in E)
                           for p, q in itertools.combinations(sorted(P), 2)):
                        Q = dict(P); Q[x] = X
                        new.append(Q)
        sols = new
    return sols
