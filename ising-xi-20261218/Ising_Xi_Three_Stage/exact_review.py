"""Exact auxiliary identities. These do not test the asymptotic theorems."""
from fractions import Fraction as F
import sympy as sp

def verify(cond, label):
    if not cond:
        raise ArithmeticError(label)

def identity(expr, label):
    verify(sp.cancel(expr)==0,label)

x,y,u,v,c,s=sp.symbols('x y u v c s')
X,Y=x*c+u*s,y*c+v*s
identity(x*X+y*Y-(x**2+y**2)*c-(x*u+y*v)*s,'projection')
identity(x*Y-y*X-(x*v-y*u)*s,'oriented area')
q,b,z=sp.symbols('q b z')
def disk(z):
    return (z+b)/(1+q*z)
identity(disk(z)-disk(1)-(z-1)*(1-q*b)/((1+q*z)*(1+q)),'chord')
identity(sp.diff(disk(z),z)-(1-q*b)/(1+q*z)**2,'Jacobian')
r,t=sp.symbols('r t')
def transition(r):
    return sp.Matrix([[1+r,1-r],[1-r,1+r]])/2
for e in transition(r)*transition(t)-transition(r*t):
    identity(e,'transition composition')
identity(sum((j-i)**2*transition(r)[i,j]/2 for i in range(2) for j in range(2))-(1-r)/2,'spin change')
# Common factors cancel from the relative main bound.
h,M,A,B=sp.symbols('h M A B', positive=True)
identity((h*M-h*M*A-h**2*M*B)/(h*M)-(1-A-h*B),'normalization')
verify(F(11,20)-F(1,2)==F(1,20),'final exponent')
verify(2+100<103 and 103+105<210 and 103+106<210,'height')
verify(104-53<53<75 and 53+105<210 and 75<100<212<213,'trace and drift')
verify(F(3,5)-1==-F(2,5) and F(9,10)-1==-F(1,10),'rectangles')
verify(F(6,5)*F(11,20)-1==-F(17,50),'divisor loss')
# Fixed finite dyadic collections, including L=1 and nonpowers of 2.
for L in range(1,130):
    d=(L-1).bit_length()
    for k in range(L+1):
        end=0
        for j in reversed(range(d+1)):
            w=1<<j
            if k&w:
                verify(end%w==0 and end+w<=L,'aligned block')
                end+=w
        verify(end==k,'prefix')
    for j in range(d+1):
        w=1<<j
        count=sum(min(w,L-i)**2 for i in range(0,L,w))
        verify(count==sum((a//w==b//w) for a in range(L) for b in range(L)),'pair count')
print('PASS auxiliary identities, rational scale comparisons and dyadic checks through L=129')
