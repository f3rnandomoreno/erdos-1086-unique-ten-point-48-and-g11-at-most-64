"""Algebraic step for patterns that stay flexible (needs sympy).
From a start edge, realise.realise places every vertex confined to finitely many points.  At each
flexible node every unplaced vertex x gets symbolic coordinates: on one of the two lines of its
first edge with a placed pair (one parameter) or free (two parameters).  The remaining edge
conditions det^2 - 1 = 0 generate an ideal over Q; a reduced Groebner basis {1} means there is no
complex solution, hence no realisation through that node."""
import itertools
import sympy as sp
from realise import realise


def _sdet(o, a, b):
    return sp.expand((a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]))


def _q(x):
    return sp.Rational(x.numerator, x.denominator)


def algebraic_check(n, E, start):
    """Returns (exact realisations from `start`, number of flexible nodes, non-trivial bases)."""
    E = set(E)
    done, flex = realise(n, E, start)
    nontrivial = []
    for P in flex:
        placed = {v: (_q(p[0]), _q(p[1])) for v, p in P.items()}
        U = [v for v in range(n) if v not in P]
        options, params = [], []
        for x in U:
            ed = [(p, q) for p, q in itertools.combinations(sorted(P), 2)
                  if tuple(sorted((x, p, q))) in E]
            t = sp.Symbol(f"t{x}")
            params.append(t)
            if ed:
                p, q = ed[0]
                A, B = placed[p], placed[q]
                u = (B[0] - A[0], B[1] - A[1])
                w = (0, 1 / u[0]) if u[0] != 0 else (-1 / u[1], 0)
                assert u[0] * w[1] - u[1] * w[0] == 1
                # det(u, X - A) = s on the line X = A + s*w + t*u
                options.append([(sp.expand(A[0] + s * w[0] + t * u[0]),
                                 sp.expand(A[1] + s * w[1] + t * u[1])) for s in (1, -1)])
            else:
                t2 = sp.Symbol(f"s{x}")
                params.append(t2)
                options.append([(t, t2)])
        for choice in itertools.product(*options):
            X = dict(placed)
            X.update(zip(U, choice))
            eqs = [sp.expand(_sdet(X[a], X[b], X[c]) ** 2 - 1)
                   for a, b, c in sorted(E) if a in U or b in U or c in U]
            eqs = [q for q in eqs if q != 0]
            G = sp.groebner(eqs, *params, order="grevlex")
            if list(G.exprs) != [1]:
                nontrivial.append((dict(placed), choice, list(G.exprs)))
    return done, len(flex), nontrivial
