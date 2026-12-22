"""Finite regression checks for the local audit. These do not certify limits."""
from fractions import Fraction as F
from math import pi, ceil
from collections import Counter
import json
import numpy as np
if not __debug__:raise RuntimeError("Do not disable assertions")
def tree(a,b,h=0):
    yield (a,b,h)
    if b-a>1:
        m=(a+b)//2
        yield from tree(a,m,h+1)
        yield from tree(m,b,h+1)
def part(a,b,l,r,h=0):
    if l<=a and b<=r:
        yield a,b,h
    elif max(l,a)<min(r,b):
        m=(a+b)//2
        yield from part(a,m,l,r,h+1)
        yield from part(m,b,l,r,h+1)
def balanced():
    intervals=ties=ends=0
    for n in range(2,130):
        lengths=set(r-l for l,r,_ in tree(0,n) if r-l>=2)
        for k in lengths:
            for i in range(n+1):
                assert max(i,n-i)>=ceil(k/2)
                ends+=1
        for l in range(n):
            for r in range(l+1,n+1):
                intervals+=1
                p=list(part(0,n,l,r))
                assert p[0][0]==l and p[-1][1]==r
                assert all(c[1]==e[0] for c,e in zip(p,p[1:]))
                assert max(Counter(j[2] for j in p).values())<=2
                if r-l>=2 and len(p)==1:
                    ties+=1
                    m=(l+r)//2
                    assert 0<m-l<r-l and 0<r-m<r-l
    return dict(sizes=[2,129],contiguous_lists=intervals,
                equal_size_splits=ties,one_sided_tests=ends)
def cover():
    # Integer intervals, counted on a lattice, with both ends of the window included.
    for shift in range(19):
        groups={}
        for j in range(191):
            if (j*j+shift)%11<4 or j in (0,190):
                groups.setdefault((3*j+shift)%7+1,[]).append(j)
        chosen=[]
        q=lambda t:F(1,1+abs(t-110))
        all_centers=set()
        for r in sorted(groups,reverse=True):
            centers=groups[r];all_centers.update(centers)
            for t in centers:
                if all(abs(t-t0)>r+r0 for t0,r0 in chosen):
                    chosen.append((t,r))
            # Same radius, two orders of counting the incidence relation.
            lhs=(2*r+1)*sum(q(t) for t in centers)
            rhs=sum(q(t) for y in range(-r,191+r) for t in centers if abs(t-y)<=r)
            assert lhs==rhs
        for r,centers in groups.items():
            assert all(any(abs(t-u)+r<=3*v for u,v in chosen) for t in centers)
    return dict(windows=19,endpoint_and_fubini=True)
def diagonal(z):
    n=17
    def R(x):return np.diag([np.exp(x),np.exp(-x)])
    def H(b):return np.array([[np.cosh(b),np.sinh(b)],[np.sinh(b),np.cosh(b)]])
    cells=[]
    for j in range(n):
        L=(1+.17*(j%3-1))/n
        p=.32*(j%5)
        g=.12 if j in (0,6,16) else .01
        m=R(.62*L*z+1j*p)@H(g)@R(.38*L*z-.3j*p)@H(.21)@R(.23j*j)
        cells.append(m)
    left=[np.eye(2)]
    for m in cells:left.append(m@left[-1])
    right=np.eye(2); vals=[]
    for j in reversed(range(n)):
        A=left[j+1][:,0];B=right[0,:]
        r=A[1]/A[0]*B[1]/B[0]
        vals.append((1-abs(r)**2)/abs(1+r)**2)
        right=right@cells[j]
    return np.array(vals[::-1]),cells
def harmonic():
    D=np.diag([1.,-1.]);n=17
    for z in (.013+3.2j, .1-7.1j, .31+4j, 17+.54j):
        q,cells=diagonal(z)
        L=np.zeros((2*n,2*n),complex);B=np.zeros_like(L)
        L[0,:2]=np.linalg.inv(cells[0])[1];L[-1,-2]=1;B[-1,-2]=-1
        for j in range(1,n):
            t=slice(2*j-1,2*j+1);pr=slice(2*j-2,2*j)
            L[t,pr]=-cells[j];L[t,2*j:2*j+2]=np.eye(2);B[t,pr]=cells[j]
        G=np.linalg.solve(L,B)
        v=np.array([-np.trace(D@(G[i:i+2,i:i+2]+.5*np.eye(2))).real for i in range(0,2*n,2)])
        assert min(q)>0 and np.max(abs(q-v))<1e-10
    # Truncated integral of the Poisson kernel against the true diagonal.
    points,weights=np.polynomial.legendre.leggauss(56)
    tests=0
    for k in (2,3,5,8,9,17):
        a=k/n
        for tau in (0.,4.91,-2.68):
            q0=diagonal(2/a+1j*tau)[0]
            for u in (.01/a,.99/a):
                b=2/a-u
                radius=.36/a
                integral=np.zeros(n)
                for y,w in zip(points,weights):
                    t=radius*y
                    kernel=b/(pi*(b*b+t*t))
                    assert kernel>=a/(pi*(4+.36**2))
                    integral+=radius*w*kernel*diagonal(u+1j*(tau+t))[0]
                assert np.all(integral<=q0+1e-10)
                tests+=n
    return dict(diagonal_comparisons=n*4,tolerance=1e-10,poisson_checks=tests)
def exponents():
    for C in range(1,65):
        assert (5*C+5)+1-(5*C+15)==-9
        assert C+1+F(7,2)-F(2*C+28,2)==F(-19,2)
    return dict(log_powers=[3,4,5],degree_loss_before_log=-9,prime_power="-19/2")
print(json.dumps(dict(tree=balanced(),cover=cover(),harmonic=harmonic(),powers=exponents()),indent=2))
