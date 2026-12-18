"""Separate diagnostics for the revised proofs. No imports from the original tests."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod, log, pi, gcd, sin, sqrt
from cmath import exp
from pathlib import Path
import json, sys

def require(ok,what):
    if not ok: raise ArithmeticError(what)

def transfer():
    # Exact rational comparisons: full Gibbs law against spin pairing.
    counts=[0,0]
    for r in (F(1,100),F(1,2),F(99,100)):
        for n in (3,5,7):
            law=[(s,F(1,2)*prod((1+r*a*b)/2 for a,b in zip(s,s[1:])))
                 for s in product((-1,1),repeat=n)]
            for mask in range(1<<n):
                j=[i for i in range(n) if mask>>i&1]
                v=sum(p*prod(s[i] for i in j) for s,p in law)
                target=0 if len(j)%2 else r**sum(y-x for x,y in zip(j[::2],j[1::2]))
                require(v==target,'ordered spin correlations')
                counts[0]+=1
            for w in ([1]*n,list(range(n)),[2**j for j in range(n)]):
                obs=[(sum(a*b for a,b in zip(s,w)),p) for s,p in law]
                var=sum(x*x*p for x,p in obs)
                for k in range(1,7):
                    mu=sum(x**(2*k)*p for x,p in obs)
                    require(mu<=prod(range(1,2*k,2))*var**k,'Gaussian domination')
                    counts[1]+=1
    return counts

def marks():
    # Extremal integer inequalities, with floor losses, on log_2 scales.
    u=F(3,500)
    require(10000*u>=1 and 45369*u<=300,'range for R')
    require(100*u-F(100,10001)>F(59,100),'lower margin for log2(J)>10000')
    require(213*u<F(7,5) and F(7,5)*F(11,20)<1,'upper margin')
    # Explicit rounding checks for J=2^e.
    for e in [10001,10511,23333,45369]:
        lo=e*3//500
        require(100*lo>F(59,100)*e and 213*(lo+1)<F(7,5)*e,'floor')
    return 4

def kernel(x,h):
    return exp(0.5j*x*h)*(sin(x*h/2)/(x*h/2) if x else 1.)

def ratios():
    # Positive kernel for small ratios, including exact and near coincidences.
    v=[(0,1),(log(2),2),(log(3)/2,1),(log(2)+1e-10,3)]
    amax=18; T=128.; H=7.
    div=lambda n:sum(n%d==0 for d in range(1,n+1))
    pairs=0; small=0
    for sign in (1,-1):
        def energy(y):
            c=sum(w*exp(1j*l*y) for l,w in v)
            q=sum(div(a)/sqrt(a)*exp(sign*1j*y*log(a)) for a in range(1,amax+1))
            return abs(c*q)**2
        avg=near=0.
        for l,w in v:
            for z,u in v:
                for a,b in product(range(1,amax+1),repeat=2):
                    d=l-z+sign*log(a/b)
                    val=w*u*div(a)*div(b)/sqrt(a*b)
                    avg+=val*abs(kernel(d,T))**2
                    if abs(d)<1/(4*T): near+=val;small+=1
                    pairs+=1
        M=16384
        direct=2*sum((1-j/M)*energy(T*j/M)*(1 if j==0 else (4 if j%2 else 2))
                     for j in range(M))/(3*M)
        require(abs(avg-direct)<1e-5 and near<=2*avg,'positive average')
    return [pairs,small]

def local():
    # Compute the shifted integral before and after collecting log frequencies.
    # Compare its pair expansion by reduced fractions to the squared magnitude.
    H=3.75; t=83.; cut=21; X=6
    mu=[0,1,-1,-1,0,-1,1]
    A=[(-1.25,1+1j),(log(6),-0.5j),(0.,0.25)]
    P=[(-log(d),mu[d]/sqrt(d)) for d in range(1,X+1) if mu[d]]
    def at(y,Z): return sum(w*exp(1j*l*y) for l,w in Z)
    cases=[]
    for sign in (-1,1):
        omega=0 if sign<0 else log(t/(2*pi))
        def raw(v):
            y=t+v
            p=at(y,P)
            q=sum(exp(sign*1j*log(n)*y)/sqrt(n) for n in range(1,cut+1))
            return at(y,A)*(p*q-int(sign<0))*exp(-1j*omega*v)
        M=2048
        ref=sum(raw(j*H/M)*(1 if j in (0,M) else (4 if j%2 else 2))
                for j in range(M+1))/(3*M)
        if sign<0:
            freqs=A
            coeff=[(n,sum(mu[d] for d in range(1,X+1) if n%d==0 and n//d<=cut))
                   for n in range(X+1,X*cut+1)]
        else:
            freqs=[(l+q,w*u) for l,w in A for q,u in P]
            coeff=[(n,1) for n in range(1,cut+1)]
        terms=[]
        for l,w in freqs:
            for n,c in coeff:
                if c:
                    x=l+sign*log(n)
                    terms.append((l,n,w*c/sqrt(n)*kernel(x-omega,H)))
        calc=sum(w*exp(1j*(l+sign*log(n))*t) for l,n,w in terms)
        require(abs(ref-calc)<1e-8,'shift, phase sign or Mobius')
        total=0j
        for l,n,w in terms:
            for q,m,u in terms:
                k=gcd(n,m);a=n//k;b=m//k
                total+=w*u.conjugate()*exp(1j*t*(l-q+sign*log(a/b)))
        require(abs(total-abs(calc)**2)<1e-8,'reduced ratio')
        cases.append(len(terms)**2)
    return cases

def mixing():
    # Three sites at -L-1,0,L+1. The central sign is not independent of the tails.
    rows=0
    for r in (F(1,50),F(1,2),F(49,50)):
        for L in (1,2,5,20):
            p=r**(L+1)
            law=[(a,b,c,(1+a*b*p)*(1+b*c*p)/8)
                 for a,b,c in product((-1,1),repeat=3)]
            for mask in range(16):
                f=lambda a,c:1 if mask>>(2*int(a>0)+int(c>0))&1 else -1
                cov=sum(b*f(a,c)*w for a,b,c,w in law)
                require(abs(cov)<=4*r**(L+1),'mixing')
                rows+=1
    return rows

if __name__=='__main__':
    result=dict(spin_checks=transfer(),rounding=marks(),triangle=ratios(),
                local_pairs=local(),mixing=mixing(),scope='finite diagnostics only')
    f=Path(__file__).with_name('crosscheck.json')
    if '--write' in sys.argv: f.write_text(json.dumps(result,indent=2)+'\n')
    else: require(json.loads(f.read_text())==result,'unexpected count')
    print('PASS new finite checks',result)
