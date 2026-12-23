import sys, itertools, time
sys.path.insert(0, '.')
from itertools import combinations, permutations
from sympy import symbols, groebner, Rational, expand
from realise_mio import *
TR = list(combinations(range(6),3))
lab = [E for E in combinations(TR, 10) if all(sum(1 for t in E if v in t)==5 for v in range(6))]
print('labelled 5-regular 10-edge:', len(lab))
seen=set(); reps=[]
for E in lab:
    if E in seen: continue
    orb=set(tuple(sorted(tuple(sorted(pm[v] for v in t)) for t in E)) for pm in permutations(range(6)))
    seen|=orb; reps.append((E,len(orb)))
print('classes', len(reps), 'orbit sum', sum(o for _,o in reps))
def det(p,q,r): return expand((q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]))
for E,o in reps:
    cod=sorted(sum(1 for t in E if set(p)<=set(t)) for p in combinations(range(6),2))
    P=Pattern(6,E)
    res=[]
    for st in sorted(E):
        reals,flex=search(P,st)
        res.append((len(reals),len(flex)))
        if not flex: break
    design = cod==[2]*15
    line = 'class orbit %d design=%s codeg=%s search: %s' % (o, design, cod, res[-1] if not res[-1][1] else 'flexible from all %d starts' % len(res))
    if res[-1][1]:
        # groebner from two start edges
        for st in sorted(E)[:3]:
            reals,flex=search(P,st)
            nt=0; tot=0
            for placed,states in flex:
                unpl=sorted(states)
                X={x:symbols('x%d y%d'%(x,x)) for x in unpl}
                Pt={k:(Rational(v[0].numerator,v[0].denominator),Rational(v[1].numerator,v[1].denominator)) for k,v in placed.items()}; Pt.update(X)
                choices=[[(x,L) for L in states[x][1]] if states[x][0]=='lines' else [(x,None)] for x in unpl]
                rest=[e for e in E if any(v in unpl for v in e)]
                for ch in itertools.product(*choices):
                    base=[Rational(L[0].numerator,L[0].denominator)*X[x][0]+Rational(L[1].numerator,L[1].denominator)*X[x][1]-Rational(L[2].numerator,L[2].denominator) for x,L in ch if L is not None]
                    G=groebner(base+[det(Pt[a],Pt[b],Pt[c])**2-1 for a,b,c in rest],*[s for x in unpl for s in X[x]],order='grevlex',domain='QQ')
                    tot+=1
                    if not (len(G.exprs)==1 and G.exprs[0]==1): nt+=1
            line += ' | start %s: flex nodes %d systems %d nontrivial %d' % (st, len(flex), tot, nt)
    print(line, flush=True)
