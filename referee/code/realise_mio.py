# Referee's own exact realisation of a 3-graph pattern by unit triangles.
# Written without reading the candidate's code.
from fractions import Fraction as F
from itertools import combinations

def nline(a, b, c):
    a, b, c = F(a), F(b), F(c)
    if a != 0:
        return (F(1), b/a, c/a)
    return (F(0), F(1), c/b)

def lines_of(p, q):
    """the two lines {x : det(q-p, x-p) = +-1}"""
    dx = q[0]-p[0]; dy = q[1]-p[1]
    a, b = -dy, dx
    c0 = a*p[0] + b*p[1]
    return (nline(a, b, c0+1), nline(a, b, c0-1))

def on(L, x):
    return L[0]*x[0] + L[1]*x[1] == L[2]

def parallel(L1, L2):
    return L1[0]*L2[1] - L1[1]*L2[0] == 0

def inter(L1, L2):
    a1, b1, c1 = L1; a2, b2, c2 = L2
    dt = a1*b2 - a2*b1
    return ((c1*b2 - c2*b1)/dt, (a1*c2 - a2*c1)/dt)

def det3(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])

STD = ((F(0), F(0)), (F(1), F(0)), (F(0), F(1)))

class Pattern:
    def __init__(self, n, edges):
        self.n = n
        self.E = set(frozenset(e) for e in edges)
        # for each vertex, list of (p,q) with {x,p,q} edge
        self.inc = {x: [] for x in range(n)}
        for e in self.E:
            for x in e:
                p, q = sorted(e - {x})
                self.inc[x].append((p, q))

    def is_edge(self, a, b, c):
        return frozenset((a, b, c)) in self.E

def candidates(P, placed, x):
    """returns ('free',None) | ('lines', [L...]) | ('points', [pts])"""
    unions = []
    for (p, q) in P.inc[x]:
        if p in placed and q in placed:
            unions.append(lines_of(placed[p], placed[q]))
    if not unions:
        return ('free', None)
    cur = list(unions[0])
    pts = None
    for U in unions[1:]:
        if pts is None:
            if parallel(cur[0], U[0]):
                cur = [L for L in cur if L in U]
                if not cur:
                    return ('points', [])
            else:
                pts = [inter(L, M) for L in cur for M in U]
        else:
            pts = [z for z in pts if on(U[0], z) or on(U[1], z)]
        if pts is not None and not pts:
            return ('points', [])
    if pts is None:
        return ('lines', cur)
    # dedupe
    seen = []
    for z in pts:
        if z not in seen:
            seen.append(z)
    return ('points', seen)

def valid(P, placed, x, z):
    if any(z == w for w in placed.values()):
        return False
    pl = list(placed.items())
    for i in range(len(pl)):
        for j in range(i+1, len(pl)):
            (p, zp), (q, zq) = pl[i], pl[j]
            d = det3(z, zp, zq)
            u = (d == 1 or d == -1)
            if u != P.is_edge(x, p, q):
                return False
    return True

def search(P, start):
    """start = (u,v,w) an edge. Returns (realisations, flexible_nodes).
    realisations: list of dict vertex->point; flexible nodes: list of
    (placed dict, {x: state})."""
    u, v, w = start
    assert P.is_edge(u, v, w)
    placed = {u: STD[0], v: STD[1], w: STD[2]}
    reals = []
    flex = []
    def rec(placed):
        unpl = [x for x in range(P.n) if x not in placed]
        if not unpl:
            # full check
            for a, b, c in combinations(range(P.n), 3):
                d = det3(placed[a], placed[b], placed[c])
                assert (d == 1 or d == -1) == P.is_edge(a, b, c)
            reals.append(dict(placed))
            return
        best = None
        states = {}
        for x in unpl:
            st = candidates(P, placed, x)
            states[x] = st
            if st[0] == 'points':
                ok = [z for z in st[1] if valid(P, placed, x, z)]
                if not ok:
                    return  # dead
                if best is None or len(ok) < len(best[1]):
                    best = (x, ok)
        if best is None:
            flex.append((dict(placed), states))
            return
        x, ok = best
        for z in ok:
            placed[x] = z
            rec(placed)
            del placed[x]
    rec(placed)
    return reals, flex
