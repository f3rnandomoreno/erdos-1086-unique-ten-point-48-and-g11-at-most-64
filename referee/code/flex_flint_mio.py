# Second Groebner engine (FLINT's Buchberger) for the flexible patterns: core class and Type II design.
import sys, pickle, itertools, time
sys.path.insert(0, '.')
import flint
from sympy import symbols, Rational, expand, Poly
from realise_mio import *

def det(p,q,r): return expand((q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]))

def to_flint(polys, vars_):
    names = tuple(str(v) for v in vars_)
    ctx = flint.fmpz_mpoly_ctx.get(names, 'degrevlex')
    out = []
    for f in polys:
        P = Poly(f, *vars_, domain='QQ')
        _, P = P.clear_denoms(convert=True)
        d = {tuple(m): int(c) for m, c in P.terms()}
        out.append(ctx.from_dict(d))
    return flint.fmpz_mpoly_vec(out, ctx), ctx

def systems(P, E, start):
    reals, flex = search(P, start)
    assert not reals
    for placed, states in flex:
        unpl = sorted(states)
        X = {x: symbols('x%d y%d' % (x, x)) for x in unpl}
        Pt = {k: (Rational(v[0].numerator, v[0].denominator), Rational(v[1].numerator, v[1].denominator)) for k, v in placed.items()}
        Pt.update(X)
        choices = [[(x, L) for L in states[x][1]] if states[x][0] == 'lines' else [(x, None)] for x in unpl]
        rest = [e for e in sorted(E) if any(v in unpl for v in e)]
        vars_ = [s for x in unpl for s in X[x]]
        for ch in itertools.product(*choices):
            base = [Rational(L[0].numerator, L[0].denominator)*X[x][0] + Rational(L[1].numerator, L[1].denominator)*X[x][1] - Rational(L[2].numerator, L[2].denominator) for x, L in ch if L is not None]
            yield base + [det(Pt[a], Pt[b], Pt[c])**2 - 1 for a, b, c in rest], vars_

def check(n, E, starts, label):
    P = Pattern(n, E)
    for st in starts:
        t0 = time.time(); tot = 0; unit = 0; fail = 0
        for eqs, vars_ in systems(P, E, st):
            vec, ctx = to_flint(eqs, vars_)
            res = vec.buchberger_naive(limits=(2000, 5000, 4000))
            G, ok = res
            tot += 1
            if not ok:
                fail += 1; continue
            if any(g.is_constant() and g != 0 for g in G):
                unit += 1
        print(label, 'start', st, 'systems', tot, 'unit ideal (FLINT)', unit, 'limit hit', fail, '%.1fs' % (time.time()-t0), flush=True)

E = pickle.load(open('flexrep.pkl', 'rb'))
check(7, E, [(0,1,2), (0,1,4), (3,4,5)], 'core flexible class')
D = [(0,1,2),(0,1,3),(0,2,4),(0,3,5),(0,4,5),(1,2,5),(1,3,4),(1,4,5),(2,3,4),(2,3,5)]
check(6, D, [(0,1,2), (0,1,3)], 'design 2-(6,3,2)')
# control: realisable flexible pattern must NOT give unit ideals
from fractions import Fraction as F
from geo_mio import unit_triples
ctrl = unit_triples([(F(0),F(0)),(F(1),F(0)),(F(2),F(0)),(F(0),F(1)),(F(1),F(1)),(F(7,3),F(1))])
check(6, ctrl, [(0,1,5), (0,1,3)], 'control (realisable)')
