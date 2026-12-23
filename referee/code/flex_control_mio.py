import sys, pickle, itertools
sys.path.insert(0, '.')
from sympy import symbols, groebner, Rational, expand
from realise_mio import *
from fractions import Fraction as F
from geo_mio import unit_triples
pts = [(F(0),F(0)),(F(1),F(0)),(F(2),F(0)),(F(0),F(1)),(F(1),F(1)),(F(7,3),F(1))]
E = unit_triples(pts)
print('control pattern edges', len(E), E)
P = Pattern(6, E)
def det(p,q,r):
    return expand((q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]))
allflex = True
for st in sorted(E):
    reals, flex = search(P, st)
    if not flex: allflex = False
    nt = 0; tot = 0
    for placed, states in flex:
        unpl = sorted(states)
        X = {x: symbols('x%d y%d' % (x, x)) for x in unpl}
        Pt = {k: (Rational(v[0].numerator, v[0].denominator), Rational(v[1].numerator, v[1].denominator)) for k, v in placed.items()}
        Pt.update(X)
        choices = [[(x, L) for L in states[x][1]] if states[x][0]=='lines' else [(x,None)] for x in unpl]
        rest = [e for e in E if any(v in unpl for v in e)]
        for ch in itertools.product(*choices):
            base = [Rational(L[0].numerator,L[0].denominator)*X[x][0] + Rational(L[1].numerator,L[1].denominator)*X[x][1] - Rational(L[2].numerator,L[2].denominator) for x, L in ch if L is not None]
            G = groebner(base + [det(Pt[a],Pt[b],Pt[c])**2-1 for a,b,c in rest], *[s for x in unpl for s in X[x]], order='grevlex', domain='QQ')
            tot += 1
            if not (len(G.exprs)==1 and G.exprs[0]==1): nt += 1
    print('start', st, 'reals', len(reals), 'flex', len(flex), 'systems', tot, 'non-trivial', nt)
print('flexible from every start edge:', allflex)
