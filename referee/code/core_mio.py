import sys, time, pickle
sys.path.insert(0, '.')
from realise_mio import *
from geo_mio import canon, count, fmt, unit_triples
d = pickle.load(open('patterns.pkl','rb'))
pats = d['pats']
t0 = time.time()
found = {}
flexpats = []
nstarts = []
for k, E in enumerate(pats):
    P = Pattern(7, E)
    ok = False
    for st, e in enumerate(sorted(E)):
        reals, flex = search(P, e)
        if not flex:
            ok = True
            nstarts.append(st+1)
            for r in reals:
                S = tuple(r[i] for i in range(7))
                assert sorted(unit_triples(S)) == sorted(E)
                c = canon(S)
                found.setdefault(c, []).append(k)
            break
    if not ok:
        flexpats.append(k)
    if k % 2000 == 0:
        print(k, len(found), len(flexpats), '%.1fs' % (time.time()-t0), flush=True)
print('patterns', len(pats), 'settled', len(pats)-len(flexpats), 'flexible from every start edge', len(flexpats))
print('start edges needed histogram', {s: nstarts.count(s) for s in sorted(set(nstarts))})
print('realised classes', len(found))
for c, ks in found.items():
    print('  ', fmt(c), 'e', count(c), 'from', len(ks), 'labelled patterns')
core = pickle.load(open('core_claimed.pkl','rb'))
print('match claimed 3 classes:', set(found.keys()) == set(canon(S) for S in core))
pickle.dump(dict(found=found, flexpats=flexpats), open('core_result.pkl','wb'))
