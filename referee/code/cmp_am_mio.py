import sys, json, pickle
sys.path.insert(0, '.')
from geo_mio import *
ch = pickle.load(open('chain.pkl','rb'))
g9 = json.load(open('../am_repo/results/g9_classes.json')); g10 = json.load(open('../am_repo/results/g10_classes.json'))
def conv(L): return set(canon(parse([(F(x),F(y)) for x,y in d['points']])) for d in L)
for name, mine, th in (('C(6,10)', ch['C610'], g9['six_points_at_least_10']), ('C(7,16)', ch['C716'], g9['seven_points_at_least_16']),
                       ('C(8,24)', ch['C824'], g10['eight_points_at_least_24']), ('C(9,35)', ch['C935'], g10['nine_points_at_least_35']),
                       ('C(10,48)', ch['C1048'], g10['ten_point_extensions_with_48'])):
    T = conv(th)
    print(name, 'mine', len(mine), 'AM', len(T), 'equal sets:', set(mine) == T)
