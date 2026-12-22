"""Deterministic finite diagnostics. Run with Python 3 and NumPy 2."""
import json
from fractions import Fraction as F
from math import log,cosh
import numpy as np
from mpmath import mp
if not __debug__: raise RuntimeError("Use Python with assertions enabled")
D=np.diag([1.,-1.])
def R(z):return np.diag([np.exp(z),np.exp(-z)])
def flip(x):return np.eye(2)*np.cosh(x)+np.array([[0.,1.],[1.,0.]])*np.sinh(x)
def real(H):return (H+H.conj().T)/2
def trnorm(B):return np.linalg.svd(B,compute_uv=False).sum()
def diag(a):return np.diag(np.repeat(a,2))
def block(mats):
    n=len(mats);M=np.zeros((2*n,2*n),complex)
    for j,m in enumerate(mats):M[2*j:2*j+2,2*j:2*j+2]=m
    return M
def product(mats):
    P=np.eye(2)
    for m in mats:P=m@P
    return P
def cells(n,z,kind=0):
    mats=[]
    for i in range(n):
        phi=0.0 if i%4<2 else .93
        length=(1+.09*(i%3-1))/n
        a=.26+.11*(i%5)
        q=(.12/n)*(1+(i%3))
        if kind and i%3!=1:q=.42/n
        mats.append(R((1-a)*length*z+.6j*phi)@flip(q)@R(a*length*z+.4j*phi)@flip(.72/n**.5))
    return mats
def green(M):
    # Solve for all left limits of the forced equation in one linear system.
    n=len(M);L=np.zeros((2*n,2*n),complex);B=np.zeros_like(L)
    L[0,:2]=np.linalg.inv(M[0])[1]; L[-1,-2]=1;B[-1,-2]=-1
    for i in range(1,n):
        seg=slice(2*i-1,2*i+1);pr=slice(2*i-2,2*i)
        L[seg,pr]=-M[i];L[seg,2*i:2*i+2]=np.eye(2);B[seg,pr]=M[i]
    return np.linalg.solve(L,B)
def H(n,z):
    return -np.kron(np.eye(n),D)@(green(cells(n,z))+.5*np.eye(2*n))
def ports():
    data=[]
    for n in [4,8,16,32,64]:
        z=.13+1.8j;M=cells(n,z);P=cells(n,z,1);G=green(M);G2=green(P)
        V=block([p@np.linalg.inv(m)-np.eye(2) for p,m in zip(P,M)])
        I=np.eye(2*n)
        ratio=product(P)[0,0]/product(M)[0,0]
        assert abs(np.linalg.det(I-G@V)-ratio)<1e-10
        assert np.linalg.norm(np.linalg.inv(I-G@V)-I-np.linalg.solve(I+V,G2@V))<1e-9
        A=H(n,z);assert np.min(np.linalg.eigvalsh(real(A)))> -1e-11
        for m in M:assert np.min(np.linalg.eigvalsh(m.conj().T@D@m-D))>0
        data.append(n)
    return dict(cells=data,determinant_error="below 1e-10",inverse_frobenius_error="below 1e-9",flux=True)
def trace():
    data=[]
    for n in [4,8,16,32]:
        u=.18;delta=diag(np.sqrt([(1+i%4)/n for i in range(n)]))
        def B(z):return delta@H(n,z)@delta
        for tau in (0.,1.82,-7.43):
            z=u+1j*tau;v=.5*u;der=(B(z+1e-5)-B(z-1e-5))/2e-5
            est=sum(BB*np.exp(-1j*t) for t,BB in [(t,real(B(z+v*np.exp(1j*t)))) for t in np.pi*np.arange(48)/24])*(4/u/48)
            assert np.linalg.norm(est-der)<1e-6
            assert u*trnorm(der)<=4*np.trace(real(B(z))).real+1e-7
            # Integral in the trace bound in Section 4.1 prior to the half jump adjustment
            x,w=np.polynomial.legendre.leggauss(40)
            a=log(u);b=log(n)
            integ=(b-a)/2*sum(ww*real(B(np.exp((a+b+(b-a)*xx)/2)+1j*tau)).trace().real for xx,ww in zip(x,w))
            assert trnorm(B(z))<=trnorm(B(n+1j*tau))+4*integ+1e-7
            data.append((n,tau))
    return dict(cases=len(data),derivative_vs_circle="below 1e-6",nuclear_inequality=True)
def repeated():
    ans=[]
    for n in [32,64,128,256]:
        angles=2*np.pi*(np.arange(16384)+.362)/16384
        C=np.zeros((len(angles),8,2,2),complex)
        for i in range(8):
            phase=angles+(0 if i%8<4 else 1.037)
            C[:,i,0,:]=np.exp(1j*phase)[:,None]*flip(.65/n**.5)[0,:]
            C[:,i,1,:]=np.exp(-1j*phase)[:,None]*flip(.65/n**.5)[1,:]
        max_error=0.0
        threshold=.39
        fail=np.zeros(len(angles),dtype=int);scale=1
        while True:
            x=np.maximum(1,np.abs(C[:,:,0,0]))
            max_error=max(max_error,float(np.max(np.abs(np.log(x).mean(axis=0)-scale*log(cosh(.65/n**.5))))))
            assert max_error<2e-6
            fail[(fail==0)&(np.arccosh(x).max(axis=1)>=threshold)]=scale
            if scale==n:break
            C=C@C if C.shape[1]==1 else C[:,1::2]@C[:,::2]
            scale*=2
        assert fail.max()>0
        ans.append(dict(cells=n,same_phase_runs=n//8,jensen_error="below 2e-6",first_hit_counts={str(k):int((fail==k).sum()) for k in np.unique(fail)}))
    return ans
def empirical():
    import math,itertools
    h=.13;g=.13
    def Dval(f):
        def val(u):
            mats=cells(10,u+1.6j)
            mats[2]=flip(g*f[0])@mats[2]
            mats[3]=flip(g*(1-f[0]))@mats[3]
            mats[6]=flip(g*f[1])@mats[6]
            mats[8]=flip(g*(1-f[1]))@mats[8]
            return log(abs(product(mats)[0,0]))
        return val(h)-val(2*h)
    # The 4 allowed insertions have fixed positions. Enumerate count laws.
    target=Dval((.5,.5));out=[]
    for n in [1,2,4,8,16]:
        weights=[math.comb(n,j)/2**n for j in range(n+1)]
        avg=sum(weights[i]*weights[j]*Dval((i/n,j/n)) for i,j in itertools.product(range(n+1),repeat=2))
        assert abs(avg-target)*n/g**2<5
        out.append([n,round(n*(avg-target)/g**2,8)])
    return out
def exponents():
    rows=[]
    for y,a,b,g in [(96,30,94,5)]:
        y,a,b,g=[F(i,100) for i in (y,a,b,g)]
        p=F(4,5)-2*g-b+2*a;q=F(4,5)-g-a
        assert a<b<y and max(p,q)<y/2
        rows.append([str(i) for i in (p,q,y/2,y/2-max(p,q))])
    return rows
def mirrors():
    mp.dps=100
    def diag2(x):return mp.diag([mp.exp(x),mp.exp(-x)])
    def refl(b):return mp.matrix([[mp.cosh(b),mp.sinh(b)],[mp.sinh(b),mp.cosh(b)]])
    out=[]
    for j in (2,3,4,6,8,12,16,24):
        x=mp.mpf(j)**mp.mpf('1.25');b=x**-8
        m=j**19;h=1/mp.log(x/mp.mpf('.31'));c=x**mp.mpf('-.05')/(j-1)
        def line(u):
            a=u*b*b;S=diag2(a/2)*refl(b)*diag2(a/2)
            lam=mp.acosh(mp.cosh(b)*mp.cosh(a))
            chi=mp.cosh(b)*mp.sinh(a)/mp.sinh(lam)
            # matrix exponentiation with an arbitrary scalar removed identically
            # from both chains on a given line
            V=S**m;V=V/V[0,0]
            def logentry(y):
                Q=diag2(1j*mp.pi/4);C=Q*refl(y)*Q
                return mp.log(abs((V*(C*V)**(j-1))[0,0]))
            return ((logentry(c)-logentry(0))/(j-1),mp.log1p((mp.sinh(c)/chi)**2)/2)
        x1,p1=line(h);x2,p2=line(2*h)
        assert abs(x1-x2-(p1-p2))<mp.mpf('1e-43')
        out.append(dict(j=j,per_boundary=mp.nstr(x1-x2,15),total=mp.nstr((j-1)*(x1-x2),15)))
    return out
print(json.dumps(dict(ports=ports(),trace=trace(),repeated=repeated(),empirical=empirical(),exponents=exponents(),mirrors=mirrors()),indent=2))
