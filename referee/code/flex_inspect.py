import sys, pickle
sys.path.insert(0, '.')
from realise_mio import *
from itertools import permutations
d = pickle.load(open('patterns.pkl','rb')); r = pickle.load(open('core_result.pkl','rb'))
pats = d['pats']
def canon7(E):
    best=None
    for pm in permutations(range(7)):
        img = tuple(sorted(tuple(sorted(pm[v] for v in t)) for t in E))
        if best is None or img<best: best=img
    return best
cs = set()
for k in r['flexpats']:
    E = pats[k]
    cs.add(canon7(E))
print('iso classes among flexible:', len(cs))
E = sorted(cs)[0]
print('representative edges:', E)
deg=[sum(1 for t in E if v in t) for v in range(7)]
print('degrees', deg)
from itertools import combinations
cod={p:sum(1 for t in E if set(p)<=set(t)) for p in combinations(range(7),2)}
print('codegrees', cod)
# automorphisms
aut=[pm for pm in permutations(range(7)) if tuple(sorted(tuple(sorted(pm[v] for v in t)) for t in E))==tuple(sorted(E))]
print('|Aut|', len(aut))
P = Pattern(7, E)
for e in sorted(E):
    reals, flex = search(P, e)
    print('start', e, 'reals', len(reals), 'flex nodes', len(flex), [ (sorted(f[0].keys()), {x: s[0] for x, s in f[1].items()}) for f in flex][:3])
pickle.dump(E, open('flexrep.pkl','wb'))
