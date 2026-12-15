#!/usr/bin/env python3
"""Finite arithmetic diagnostics for paper.tex; no external dependencies."""
import cmath
from fractions import Fraction as Q
from math import gcd, isqrt, pi, sqrt

def e(x):
    return cmath.exp(2j*pi*x)

def leg(x,p):
    t=pow(x % p,(p-1)//2,p)
    return t if t < 2 else -1

def primes(n):
    return [i for i in range(2,n+1) if all(i%j for j in range(2,isqrt(i)+1))]

count_exponents=0
for n in range(3,301):
    for k in (1,2):
        d=Q(k,n)
        if not 0<d<Q(1,2):
            continue
        sig=Q(1,2)+d
        power=Q(1,8)*d
        p1=1+power*(1-2*sig+d)
        p2=(Q(1,2)+power)*(3-2*sig+d)
        p3=Q(3,2)-sig+2*power*(1-sig)
        assert p1==1-d*d/8 < 1
        assert p2==1-d/4-d*d/8 < 1
        assert p3==1-7*d/8-d*d/4 < 1
        count_exponents+=1

count_mellin=0
for n in range(1,81):
    for s in range(2,8):
        w=Q(1,n**s)
        assert w/(s-1)-w/s==w/(s*(s-1))
        count_mellin+=1
for b in [Q(1,2)+Q(k,1024) for k in range(1,512)]:
    assert Q(1,4)/(b*(b-1))<0
for h in (Q(1,2),Q(1,13),Q(-1,7),Q(1,9239)):
    s=1+h
    a=Q(1,32); c=Q(-7,13)
    assert -(a*s/h+c)/(s*h)+a/h**2+c/h==c/s

count_crt=0
for q in (8,12,16,24,40,48):
    for d in [p for p in primes(53) if p%8==7 and gcd(q,p)==1]:
        qinv=pow(q,-1,d)
        dinv=pow(d,-1,q)
        qx=[leg(a,3) if q%3==0 and gcd(a,q)==1 else int(gcd(a,q)==1)
            if q%3 else 0 for a in range(q)]
        for b in (0,1,2,5,7,d-1,d,d+1,-3,-d):
            direct=sum(qx[x%q]*leg(x,d)*e(b*x/(q*d)) for x in range(q*d))
            qpart=sum(qx[a]*e(b*a*dinv/q) for a in range(q))
            dpart=sum(leg(a,d)*e(b*a*qinv/d) for a in range(d))
            tau=sum(leg(a,d)*e(a/d) for a in range(d))
            assert abs(abs(tau)-sqrt(d))<2e-9
            assert abs(direct-qpart*dpart)<3e-8
            assert abs(dpart-tau*leg(b,d)*leg(q,d))<3e-8
            count_crt+=1

print(f"{count_exponents} exact exponent checks")
print(f"{count_mellin} exact Mellin checks; 511 residue signs; 4 centering checks")
print(f"{count_crt} finite CRT/Gauss checks; floating tolerance 3e-8")
print("No claim of proof certification.")
