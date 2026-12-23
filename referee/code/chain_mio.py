import sys, time, pickle
sys.path.insert(0, '.')
from geo_mio import *

def ext_classes(bases, need_fn, total, label):
    t = time.time()
    res = {}
    maxmult = 0
    ncand = 0
    for B in bases:
        need = need_fn(B)
        out, m = extend(B, need, total)
        maxmult = max(maxmult, m)
        for x, d in out:
            ncand += 1
            S = tuple(B) + (x,)
            assert count(S) >= total
            res[canon(S)] = True
    cl = list(res.keys())
    es = sorted(count(S) for S in cl)
    print(label, ': bases', len(bases), 'max mult', maxmult, '-> classes', len(cl), 'e-values', dict((e, es.count(e)) for e in sorted(set(es))), '(%.1fs)' % (time.time()-t), flush=True)
    return cl

T0 = parse([(0,0),(1,0),(0,1)])
C43 = ext_classes([T0], lambda B: 2, 3, 'C(4,3)')
C56 = ext_classes(C43, lambda B: 2, 6, 'C(5,6)')
C610I = ext_classes(C56, lambda B: 3, 10, 'C(6,10) TypeI')
C716 = ext_classes(C610I, lambda B: 4, 16, 'C(7,16)')
C824 = ext_classes(C716, lambda B: 6, 24, 'C(8,24) non-9reg')
C935 = ext_classes(C824, lambda B: 7, 35, 'C(9,35)')
C1048 = ext_classes(C935, lambda B: 12, 48, 'C(10,48) partA')
C1049 = ext_classes(C935, lambda B: 13, 49, 'C(10,49)')
for S in C1048:
    print('  10-pt:', fmt(S), 'deg', sorted(degrees(S)))
pickle.dump(dict(C43=C43,C56=C56,C610=C610I,C716=C716,C824=C824,C935=C935,C1048=C1048), open('chain.pkl','wb'))
