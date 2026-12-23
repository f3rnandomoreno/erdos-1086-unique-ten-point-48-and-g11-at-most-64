# Compares the referee's classes with the package's, class by class.
# Written by the author of the package (not by the referee).  It is run from a
# directory holding the referee's outputs (chain.pkl, core_result.pkl) and the
# referee's geo_mio.py; the package's outputs are read from $WORK.
# Every point set of the package is re-canonicalised with the referee's own
# canonical form, so the comparison does not rely on the package's canon().
import os, sys, pickle
sys.path.insert(0, '.')
from geo_mio import canon, parse

WORK = os.environ['WORK']
ours = pickle.load(open(os.path.join(WORK, 'classes.pkl'), 'rb'))
ours_core = pickle.load(open(os.path.join(WORK, 'core.pkl'), 'rb'))['found']
theirs = pickle.load(open('chain.pkl', 'rb'))
theirs_core = pickle.load(open('core_result.pkl', 'rb'))['found']

def recanon(sets):
    return set(canon(parse(list(S))) for S in sets)

pairs = [('C(4,3)', 'C43', 'C43'), ('C(5,6)', 'C56', 'C56'), ('C(6,10) Type I', 'C610', 'C610'),
         ('C(7,16)', 'C716', 'C716'), ('C(8,24) not 9-regular', 'C824', 'C824'),
         ('C(9,35)', 'C935', 'C935'), ('C(10,48) part A', 'C1048a', 'C1048')]
ok = True
for name, ko, kt in pairs:
    a, b = recanon(ours[ko]), recanon(theirs[kt])
    same = a == b
    ok &= same
    print(f'{name:24s} package {len(a):3d}  referee {len(b):3d}  same classes: {same}')
a, b = recanon(ours_core), recanon(theirs_core)
ok &= a == b
print(f'{"core lemma (7 points)":24s} package {len(a):3d}  referee {len(b):3d}  same classes: {a == b}')
print('ALL EQUAL' if ok else 'MISMATCH')
sys.exit(0 if ok else 1)
