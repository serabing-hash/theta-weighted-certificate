"""Deterministic checks for selected identities, not a proof of asymptotics."""
from mpmath import mp as m
from fractions import Fraction as Fr
m.dps=65
def close(x,y):
    assert abs(x-y)<m.mpf('1e-52')*(1+abs(y)), (x,y)
def distance(a,b):
    return abs(a-b)/abs(1-m.conj(b)*a)
def jump(a,c):
    return (a+m.tanh(c))/(1+a*m.tanh(c))
def pulse(c):
    return m.matrix([[m.cosh(c),m.sinh(c)],[m.sinh(c),m.cosh(c)]])
D=m.diag([1,-1])
K=m.matrix([[0,1],[1,0]])
for j in range(1,41):
    u=m.mpf(j)/20
    t=4*j+11
    a=m.mpc('0.93','-0.20')
    b=m.mpc('-0.91','0.31')
    v=m.conj(b)*a
    rate=(1-abs(v)**2)/abs(1-v)**2
    close(m.diff(lambda s:m.log(distance(a*m.exp(-2*u*s),b*m.exp(-2*u*s))),0),-2*u*rate)
    assert rate>=m.sqrt(1-distance(a,b)**2)
    length=0
    for i in range(1,12):
        c=(-1)**i*m.mpf(j+i)/19
        close(distance(jump(a,c),jump(b,c)),distance(a,b))
        d=m.mpf(i)/41
        a,b=[jump(x,c)*m.exp(-2*(u+1j*t)*d) for x in (a,b)]
        length+=d
        assert distance(a,b)<=2*m.exp(-2*u*length)
    z=u+1j*t
    w=t*m.mpf(j)/85
    k=m.sqrt(z*z+w*w)
    r=w/(z+k)
    S=m.matrix([[1,-r],[r,1]])
    close(m.norm((z*D+w*K)*S-S*(k*D)),0)
    close(m.diff(lambda x:m.sqrt((t*x)**2-w*w),1,2),-t*t*w*w/(t*t-w*w)**m.mpf('1.5'))
print('40 ratio, signed jumps, eigenbasis and curvature checks PASS')
F=lambda v:m.exp(-v)-m.exp(-2*v)
v0=m.mpf(6)/5
I=lambda y:m.quad(lambda v:F(v)/(v*v),[1,y])
C=I(2)/I(v0)
close(C*I(v0),I(2))
print('C =',m.nstr(C,22),'  c_b/b =',m.nstr(I(2),22))
primes=[101,103,107,109,113]
h=m.mpf('0.24')
def normalized(z,bs):
    P=pulse(1)
    x=0
    for p,b in zip(primes,bs):
        y=m.log(p)/2
        P=pulse(b)*m.diag([1,m.exp(-2*z*(y-x))])*P
        x=y
    return m.log(abs(P[0,0]))
maxerr=0
for j in range(1,11):
    t=m.mpf(j*j)+m.pi
    for scale in [1,3,6,12,18]:
        bs=[m.power(10,-scale)*C/(m.sqrt(p)*m.tanh(1)) for p in primes]
        exact=normalized(h+1j*t,bs)-normalized(2*h+1j*t,bs)
        main=m.tanh(1)*sum(b*F(h*m.log(p))*m.cos(t*m.log(p)) for p,b in zip(primes,bs))
        maxerr=max(maxerr,abs(exact-main)/sum(bs)**2)
assert maxerr<3
print('50 signed pulse comparisons PASS, largest normalized remainder =',m.nstr(maxerr,14))
for b in [m.mpf(1)/23,m.mpf('0.4'),1,2]:
    close(m.quad(lambda x:m.tanh(x)-1,[0,b]),m.log(m.cosh(b))-b)
    for u in [1,10,100]:
        w=4*m.pi
        exact=m.quad(lambda s:u*u/(2*(m.sqrt((u*s)**2+w*w)+w)),[0,1])
        close(exact,(u*m.asinh(u/w)+w-m.sqrt(u*u+w*w))/2)
        beta=m.atan(w/u)/2
        e=m.matrix([m.cos(beta),m.sin(beta)])
        close(m.norm((u*D+w*(K-m.eye(2)))*e-(m.sqrt(u*u+w*w)-w)*e),0)
print('real projection, baseline integral and unresolved pulse loss PASS')
a=Fr(6,5)
k=Fr(4,5)
assert a-k-a/2==-Fr(1,5)
assert k+2*(a/2-k)==Fr(2,5)<Fr(1,2)
assert 80-2*a>70 and (80-a)/2>30 and a/8<Fr(1,2)
print('exponent checks PASS')
print('GENERAL UNIFORM NONAPPROXIMATION HOLD')
print('EXTERNAL REVIEW PENDING')
