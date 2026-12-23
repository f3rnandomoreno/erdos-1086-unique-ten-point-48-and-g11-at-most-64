import sys, pickle
sys.path.insert(0, '.')
from geo_mio import *
ch = pickle.load(open('chain.pkl','rb'))
for S in ch['C56']:
    T = set(unit_triples(S))
    allT = set(combinations(range(5),3))
    miss = allT - T
    k4 = [q for q in combinations(range(5),4) if all(t in T for t in combinations(q,3))]
    common = set.intersection(*[set(combinations(m,2)) for m in miss]) if miss else None
    print(fmt(S), 'e', len(T), 'missing', sorted(miss), 'K4s', k4, 'common pair of missing', common)
