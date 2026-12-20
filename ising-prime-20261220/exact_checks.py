"""Two finite computations of the moment polynomial for each discrete row."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from math import prod
from hashlib import sha256

def distribution(a,r):
    d=defaultdict(Q)
    for row in product((-1,1),repeat=len(a)):
        prob=Q(1,2)*prod((1+r*x*y)/2 for x,y in zip(row,row[1:]))
        d[sum(x*y for x,y in zip(a,row))]+=prob
    return dict(d)

def propagate(a,r):
    p={(1,0):Q(1,2),(-1,0):Q(1,2)}
    for w in a:
        q=defaultdict(Q)
        for (sign,k),v in p.items():
            q[sign,k+w*sign]+=v*(1+r)/2
            q[-sign,k+w*sign]+=v*(1-r)/2
        p=q
    d=defaultdict(Q)
    for (sign,k),v in p.items():
        d[k]+=v
    return dict(d)

def check(a,r):
    d=distribution(a,r)
    assert d==propagate(a,r) and sum(d.values())==1 and all(d[-k]==v for k,v in d.items())
    v=sum(k*k*m for k,m in d.items())
    assert v==sum(x*y*r**abs(i-j) for i,x in enumerate(a) for j,y in enumerate(a))
    for k in range(1,6):
        assert sum(m*x**(2*k) for x,m in d.items())<=prod(range(1,2*k,2))*v**k
    def G(z):
        return sum(m*z**k for k,m in d.items())
    return G(Q(2)),G(Q(4))

def main():
    h=sha256()
    count=0
    for r in [Q(1,7),Q(2,3),Q(127,128)]:
        for a in product(range(3),repeat=4):
            g,g2=check(a,r)
            h.update(f"{r} {a} {g} {g2}\n".encode())
            for j in range(len(a)):
                b=a[:j]+(a[j]+1,)+a[j+1:]
                u,u2=check(b,r)
                assert u2*g*g>=g2*u*u
            count+=1
    print("Exact base rows",count,"and single-weight increments",4*count,"PASS")
    print("Laurent polynomial evaluation digest",h.hexdigest())
if __name__=="__main__":
    main()
