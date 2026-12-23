import sys, pickle, time, itertools
sys.path.insert(0, '.')
from sympy import symbols, groebner, Rational, expand
from realise_mio import *
E = pickle.load(open('flexrep.pkl','rb'))
P = Pattern(7, E)
def det(p,q,r):
    return expand((q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]))
def run(start, signed=False):
    reals, flex = search(P, start)
    assert not reals
    tot = 0; nontriv = 0
    t0 = time.time()
    for placed, states in flex:
        unpl = sorted(states)
        X = {x: symbols('x%d y%d' % (x, x)) for x in unpl}
        pts = dict((k, (Rational(v[0].numerator, v[0].denominator), Rational(v[1].numerator, v[1].denominator))) for k, v in placed.items())
        pts.update(X)
        # line choices: for vertices in 'lines' state, choose one of its lines (as linear eq)
        choices = []
        for x in unpl:
            st = states[x]
            if st[0] == 'lines':
                choices.append([(x, L) for L in st[1]])
            else:
                choices.append([(x, None)])
        alle = [tuple(sorted(e)) for e in P.E]
        rest = [e for e in alle if any(v in unpl for v in e)]
        for ch in itertools.product(*choices):
            base = []
            for x, L in ch:
                if L is not None:
                    a, b, c = [Rational(t.numerator, t.denominator) for t in L]
                    base.append(a*X[x][0] + b*X[x][1] - c)
            vars_ = [s for x in unpl for s in X[x]]
            if not signed:
                eqs = base + [det(pts[a], pts[b], pts[c])**2 - 1 for a, b, c in rest]
                G = groebner(eqs, *vars_, order='grevlex', domain='QQ')
                tot += 1
                if not (len(G.exprs) == 1 and G.exprs[0] == 1):
                    nontriv += 1
            else:
                for sg in itertools.product((1, -1), repeat=len(rest)):
                    eqs = base + [det(pts[a], pts[b], pts[c]) - s for (a, b, c), s in zip(rest, sg)]
                    G = groebner(eqs, *vars_, order='grevlex', domain='QQ')
                    tot += 1
                    if not (len(G.exprs) == 1 and G.exprs[0] == 1):
                        nontriv += 1
    print('start', start, 'signed' if signed else 'det^2-1', 'flex nodes', len(flex), 'systems', tot, 'non-trivial bases', nontriv, '%.1fs' % (time.time()-t0), flush=True)
mode = sys.argv[1]
if mode == 'a':
    for st in [(0,1,2), (0,1,4), (0,5,6), (3,4,5)]:
        run(st)
elif mode == 'b':
    run((0,1,2), signed=True)
