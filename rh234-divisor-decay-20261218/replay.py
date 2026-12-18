#!/usr/bin/env python3
"""Exact small-integer checks. Python 3.10+, standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt
from functools import lru_cache
import json

LIMIT = 4096

def require(test, where):
    if not test:
        raise ArithmeticError(where)

@lru_cache(None)
def factors(n):
    q, p, out = n, 2, []
    while p*p <= q:
        a = 0
        while q % p == 0:
            q //= p
            a += 1
        if a:
            out.append((p,a))
        p += 1
    if q > 1:
        out.append((q,1))
    return tuple(out)

def mu(n):
    f = factors(n)
    return 0 if any(a > 1 for p,a in f) else (-1)**len(f)

def add(z, x, alpha=1):
    for p,a in x.items():
        z[p] += alpha*a

def clean(x):
    return {p:a for p,a in x.items() if a}

# A mapping p -> a represents the formal sum of a log p.
def logn(n):
    return Counter(dict(factors(n)))

def mangoldt(n):
    f = factors(n)
    return Counter({f[0][0]:1}) if len(f)==1 else Counter()

def conv(u,v):
    # scalar * scalar
    out = [0]*(LIMIT+1)
    for d,x in enumerate(u):
        if d and x:
            for n in range(1,LIMIT//d+1):
                out[d*n] += x*v[n]
    return out

def times(u,v):
    # scalar * vector
    out = [Counter() for _ in range(LIMIT+1)]
    for d,x in enumerate(u):
        if d and x:
            for n in range(1,LIMIT//d+1):
                if v[n]:
                    add(out[d*n],v[n],x)
    return out

unit = [0,1]+[0]*(LIMIT-1)
ones = [0]+[1]*LIMIT
logs = [Counter()]+[logn(n) for n in range(1,LIMIT+1)]
lam = [Counter()]+[mangoldt(n) for n in range(1,LIMIT+1)]

def prod(seq):
    z=unit
    for x in seq:
        z=conv(z,x)
    return z

def short(y,idx=None):
    a=[0]*(LIMIT+1)
    for n in range(1,y+1):
        a[n]=mu(n) if idx is None else ((n+idx)**2+n)%3-1
    return a

@lru_cache(None)
def zsharp(y):
    # Independent construction, by summing large divisors.
    z=[0]*(LIMIT+1)
    for d in range(y+1,LIMIT+1):
        for n in range(d,LIMIT+1,d):
            z[n]+=mu(d)
    return z

def check_binomial(k,ys,sharp):
    m=[short(y,None if sharp else i) for i,y in enumerate(ys)]
    Z=[zsharp(y) for y in ys] if sharp else [
        [a-b for a,b in zip(unit,conv(x,ones))] for x in m]
    lhs=times(prod(Z),lam)
    for j in range(1,k+1):
        for subset in combinations(m,j):
            v=times(prod([*subset]+[ones]*(j-1)),logs)
            for n in range(1,LIMIT+1):
                add(lhs[n],v[n],(-1)**(j+1))
    for n in range(1,LIMIT+1):
        require(clean(lhs[n])==clean(lam[n]),('convolution',k,ys,sharp,n))
    return LIMIT

def tau_k(n,k):
    from math import comb
    a=1
    for p,t in factors(n):
        a*=comb(t+k-1,k-1)
    return a

def check_corner(k,d,Q):
    # No cancellation through a floating-point tolerance is allowed.
    require(d%Q==1 and mu(d)!=0,('bad corner',d,Q))
    total=[Counter() for _ in range(LIMIT+1)]
    for ys in product((d-1,d),repeat=k):
        sign=(-1)**ys.count(d-1)
        part=times(prod([zsharp(y) for y in ys]),lam)
        for n in range(1,LIMIT+1):
            add(total[n],part[n],sign)
    active=0
    for n in range(1,LIMIT+1):
        expected=Counter()
        if n%d**k==0:
            m=n//d**k
            require(m%Q==n%Q,('period',k,d,n))
            add(expected,logn(m),F((-mu(d))**k*tau_k(m,k),k))
            active+=int(bool(clean(expected)))
        require(clean(expected)==clean(total[n]),('corner',k,d,n))
    require(active>0,('empty',k,d))
    return active

def parity_example():
    for n in range(1,257):
        c=0
        for a in range(1,n+1):
            if n%a==0:
                b=n//a
                c+=sum((-1)**(a*r+b*s) for r,s in product((1,2),repeat=2) if r==2)
        require(c==(2*tau_k(n//2,2) if n%2==0 else 0),('dual',n))
    return 256

def character_check():
    q,d=18480,9239
    require(d%q==9239 and all(d%i for i in range(2,isqrt(d)+1)),'prime')
    require(gcd(13,q*d)==1 and q%7==0,'modulus')
    for r in range(1,1001):
        require(pow(13,r,q)!=1 or pow(13,r*((d-1)//2),d)==1,('13',r))
    return 1000

def moments():
    # Derivative of (1-s)^h P(s) at s=1, in the ring of polynomials.
    # P multiplies the four degree-ten Taylor polynomials of the box transforms.
    from math import comb,factorial
    p=[F(1)]
    for n in range(1,5):
        b=F(1,8*n*n)
        a=[b**i/factorial(i+1) if i%2==0 else F(0) for i in range(11)]
        p=[sum((p[t]*a[i-t] for t in range(len(p)) if 0<=i-t<len(a)),F(0))
           for i in range(len(p)+len(a)-1)]
    for h in (2,3,4,5):
        v=[F(0)]*(len(p)+h)
        for t,x in enumerate(p):
            for j in range(h+1):
                v[t+j]+=x*(-1)**j*comb(h,j)
        for r in range(h+1):
            coeff=sum(x*comb(t,r) for t,x in enumerate(v) if t>=r)
            require(coeff==(0 if r<h else (-1)**h*sum(p)),('moments',h,r))
    return 4

def crossings():
    steps=0
    for word in product((-1,0,1),repeat=8):
        height=0
        net=Counter()
        for step in word:
            u=height+step
            p=min(u,height)
            require(step==int(u>p)-int(height>p),('step',word))
            net[p]+=step
            height=u
            steps+=1
        for p in range(-8,9):
            require(net[p]==int(height>p)-int(0>p),('endpoint',word,p))
    return steps

def localized():
    """Check the divisor grouping before and after deleting pairs, coefficientwise."""
    Y, H, G, Q = 3, 1, 4, 2
    def keep(m,n):
        return abs(m-n)>H and gcd(m,n)<G
    # Path 1. Use the complementary small-divisor formula for Z.
    z=[a-b for a,b in zip(unit,conv(short(Y),ones))]
    direct=[[Counter() for _ in range(LIMIT+1)] for _ in (0,1)]
    for m in range(Y+1,LIMIT//(Y+1)+1):
        for n in range(Y+1,LIMIT//m+1):
            for ell in range(1,LIMIT//(m*n)+1):
                t=m*n*ell
                if t%Q==1 and lam[ell]:
                    add(direct[0][t],lam[ell],z[m]*z[n])
                    if keep(m,n):
                        add(direct[1][t],lam[ell],z[m]*z[n])
    # Path 2. Form the classes from scratch, then expand m=h*i and n=v*u.
    classes={}
    U=Y
    while U<=LIMIT//(Y+1):
        height=Counter()
        for h in range(U+1,min(2*U,LIMIT//(Y+1))+1):
            a=h%Q
            if mu(h):
                p=min(height[a],height[a]+mu(h))
                classes.setdefault((U,a,p),[]).append(h)
                height[a]+=mu(h)
        U*=2
    grouped=[[Counter() for _ in range(LIMIT+1)] for _ in (0,1)]
    for E in classes.values():
        for D in classes.values():
            for h,v in product(E,D):
                sign=mu(h)*mu(v)
                for i in range(1,LIMIT//(h*v)+1):
                    # For the unrestricted sum, collapse u*ell into w.
                    for w in range(1,LIMIT//(h*v*i)+1):
                        t=h*v*i*w
                        if t%Q==1:
                            add(grouped[0][t],logs[w],sign)
                    for u in range(1,LIMIT//(h*v*i)+1):
                        if keep(h*i,v*u):
                            for ell in range(1,LIMIT//(h*v*i*u)+1):
                                t=h*v*i*u*ell
                                if t%Q==1:
                                    add(grouped[1][t],lam[ell],sign)
    counts=[0,0]
    for j in (0,1):
        for n in range(1,LIMIT+1):
            require(clean(direct[j][n])==clean(grouped[j][n]),('localized',j,n))
            counts[j]+=int(bool(clean(direct[j][n])))
    require(min(counts)>0 and counts[0]!=counts[1],('vacant deletion',counts))
    return dict(equalities=2*LIMIT,unrestricted_sites=counts[0],restricted_sites=counts[1])

def main():
    cases=0
    for k in (2,3,4):
        for sharp in (True,False):
            cases+=check_binomial(k,(2,3,5,6)[:k],sharp)
    active={}
    for k in (2,3,4):
        for d,Q in [(3,2),(6,5)]:
            active[f'k{k}_d{d}']=check_corner(k,d,Q)
    return dict(localized=localized(),unit_steps=crossings(),limit=LIMIT,convolution_equalities=cases,
                corner_equalities=len(active)*LIMIT,nonzero_corner_sites=active,
                dual_coefficients=parity_example(),powers_of_13=character_check(),
                polynomial_moment_cases=moments(),status='PASS')
if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
