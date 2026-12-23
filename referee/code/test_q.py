import sys, time
sys.path.insert(0, '.')
from geo_mio import *
# Q with doubled area 2 for area 1 -> scale y by 1/2 so doubled area 1
Q0 = [(i,0) for i in range(4)] + [(i,2) for i in range(4)] + [(F(1,2),1),(F(5,2),1)]
Q = parse([(x, F(y)/2) for x,y in Q0])
print('e(Q)=', count(Q), 'degrees', sorted(degrees(Q)), 'mult', line_multiplicity(Q))
# direct check with original coords: area 1 triangles
Qr = parse(Q0)
D,P = scaled(Qr)
c=0
for i,j,k in combinations(range(10),3):
    if abs(det3(Qr[i],Qr[j],Qr[k]))==2: c+=1
print('triangles of area 1 in original Q:', c)
t=time.time()
for need in (13, 12, 11, 10):
    out, m = extend(Q, need)
    ds = sorted(set(d for x,d in out))
    print('need',need,'mult',m,'#points',len(out),'d values',ds, [ (str(x[0]), str(x[1]*2), d) for x,d in out if d==max(ds)] if out else '')
print(time.time()-t)
