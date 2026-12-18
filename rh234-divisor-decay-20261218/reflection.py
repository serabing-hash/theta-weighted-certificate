#!/usr/bin/env python3
"""Optional complex checks, mpmath 1.3.0. No network access."""
from itertools import product
import mpmath as mp
mp.mp.dps=80
J=mp.j
pi=mp.pi

def test(q,k,B,s):
    rs=list(product(range(1,q+1),repeat=k))
    w=1-s
    def source(z):
        return q**(-k*z)*sum(B(r)*mp.fprod(mp.zeta(z,mp.mpf(a)/q) for a in r) for r in rs)
    def L(z,eps,r):
        # Split each additive series into residue classes, using +e(eps*n*r/q).
        return q**(-z)*sum(mp.exp(2*pi*J*eps*n*r/q)*mp.zeta(z,mp.mpf(n)/q)
                           for n in range(1,q+1))
    vals={}
    for e in (-1,1):
        for a in range(1,q+1):
            vals[e,a]=L(w,e,a),mp.diff(lambda z:L(z,e,a),w)
    h=dh=0
    for sig in product((-1,1),repeat=k):
        v=-pi*J*sum(sig)/2
        for r in rs:
            pairs=[vals[e,a] for e,a in zip(sig,r)]
            t=mp.fprod(x for x,y in pairs)
            dt=sum(y*mp.fprod(x for i,(x,_) in enumerate(pairs) if i!=j)
                   for j,(_,y) in enumerate(pairs))
            h+=mp.exp(v*w)*B(r)*t
            dh+=mp.exp(v*w)*B(r)*(dt+v*t)
    c=q**(-k*s)*(mp.gamma(w)/(2*pi)**w)**k
    dc=c*k*(-mp.log(q)+mp.log(2*pi)-mp.digamma(w))
    pairs=[(source(s),c*h),(-mp.diff(source,s)/k,(c*dh-dc*h)/k)]
    for a,b in pairs:
        if not (mp.isfinite(a) and mp.isfinite(b)) or abs(a-b)>mp.mpf('1e-52')*max(1,abs(a),abs(b)):
            raise ArithmeticError((q,k,s,a,b))
    return len(pairs)
tests=0
for sign in (-1,1):
    s=mp.mpc(-3,sign*mp.mpf('5.25'))
    tests+=test(2,2,lambda r:int(r[0]==2),s)
    tests+=test(3,2,lambda r:(r[0]-2)+J*(r[1]**2-4),s)
    tests+=test(2,3,lambda r:int(sum(r)%2==1)+J*r[0],s)
print('PASS: %d complex comparisons at 80 decimal digits, scaled tolerance 1e-52'%tests)
