import sys, time, pickle
sys.path.insert(0, '.')
from geo_mio import *
ch = pickle.load(open('chain.pkl','rb'))
Q0 = [(i,0) for i in range(4)] + [(i,2) for i in range(4)] + [(F(1,2),1),(F(5,2),1)]
Qc = canon(parse([(x, F(y)/2) for x,y in Q0]))
assert Qc in ch['C1048']

def step(bases, need, total, label):
    t = time.time()
    res = {}
    maxmult = 0
    for B in bases:
        out, m = extend(B, need, total)
        maxmult = max(maxmult, m)
        for x, d in out:
            S = tuple(B) + (x,)
            res[canon(S)] = True
    cl = list(res.keys())
    print('  ', label, 'need', need, 'total', total, ': bases', len(bases), 'maxmult', maxmult, '->', len(cl), '(%.1fs)' % (time.time()-t), flush=True)
    return cl

def final(cl, name):
    rep = []
    for S in cl:
        rep.append(('Q' if S == Qc else fmt(S), min(degrees(S))))
    print('  ', name, 'final:', rep, flush=True)

which = sys.argv[1:] or ['B1','B2','B3','9reg']
C610 = ch['C610']
if 'B1' in which:
    print('B1')
    a = step(ch['C824'], 6, None, 'B1a')
    b = step(a, 14, 48, 'B1b'); final(b, 'B1')
if 'B3' in which:
    for s in (10, 11, 12):
        print('B3 s=%d' % s)
        X = [S for S in C610 if count(S) == s]
        print('   start classes', len(X))
        a = step(X, 4 if s < 12 else 3, None, 'B3a')
        b = step(a, 7, None, 'B3b')
        c = step(b, 7, None, 'B3c')
        d = step(c, 14, 48, 'B3d'); final(d, 'B3 s=%d' % s)
if '9reg' in which:
    print('9-regular lemma, case c(u,v)>=4')
    tot = {}
    for s in (10, 11, 12):
        X = [S for S in C610 if count(S) == s]
        a = step(X, 15 - s, None, '9reg s=%d a' % s)
        b = step(a, 9, 24, '9reg s=%d b' % s)
        for S in b: tot[S] = True
    nreg = [S for S in tot if sorted(degrees(S)) == [9]*8]
    print('   total sets', len(tot), 'nine-regular among them', len(nreg), 'e-values', sorted(set(count(S) for S in tot)))
if 'B2' in which:
    print('B2')
    a = step(ch['C716'], 4, None, 'B2a')
    b = step(a, 5, None, 'B2b')
    pickle.dump(b, open('B2b.pkl','wb'))
    c = step(b, 14, 48, 'B2c'); final(c, 'B2')
