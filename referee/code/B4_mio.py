import sys, time, pickle
sys.path.insert(0, '.')
from geo_mio import *
core = [parse([(F(-13,2),F(7,2)),(-3,2),(F(-5,2),F(3,2)),(-1,1),(0,0),(0,1),(1,0)]),
        parse([(F(-9,2),2),(-4,2),(-1,1),(0,0),(0,1),(F(1,2),0),(1,0)]),
        parse([(-3,2),(F(-5,2),F(3,2)),(-1,1),(0,0),(0,1),(F(1,2),F(1,2)),(1,0)])]
for S in core:
    print('core', fmt(S), 'e', count(S), 'deg', degrees(S), 'mult', line_multiplicity(S),
          'max e of 6-subsets', max(count(tuple(S[i] for i in range(7) if i!=j)) for j in range(7)))
print('pairwise inequivalent:', len(set(canon(S) for S in core)) == 3)
def step(bases, need, total, label):
    res = {}; mm = 0
    for B in bases:
        out, m = extend(B, need, total); mm = max(mm, m)
        for x, d in out:
            res[canon(tuple(B)+(x,))] = True
    cl = list(res.keys())
    print(label, 'need', need, 'total', total, 'bases', len(bases), 'maxmult', mm, '->', len(cl), [count(S) for S in cl])
    return cl
a = step(core, 8, 23, 'B4a')
b = step(a, 11, 34, 'B4b')
c = step(b, 14, 48, 'B4c')
# 9-regular lemma second case: core + point with 9
r = step(core, 9, 24, '9reg-core')
print('nine-regular among them:', [sorted(degrees(S)) for S in r])
pickle.dump(core, open('core_claimed.pkl','wb'))
