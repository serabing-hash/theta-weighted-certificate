"""Small reproducible checks. They do not establish the asymptotic estimates."""
import sys,json,hashlib,math
from pathlib import Path
from fractions import Fraction as Q
from math import pi,sin,cos,atan2,ceil,floor,hypot,comb,log
from itertools import product
P=Path(__file__).resolve().parent
def need(x,msg):
    if not x:raise ArithmeticError(msg)
def phi(x,r):
    k=floor(.5+x/pi);y=x-k*pi
    return k*pi+atan2(r*sin(y),cos(y))
def phase_diagnostic():
    # The reference input is x0. After k contractions the other input may
    # be arbitrarily close to the exceptional direction. Work projectively.
    cases=0;trials=0
    for r in [.35,.65,.88,.97]:
        for m in [4,9,18,26]:
            if r**m<1e-10:continue
            for rep in range(5):
                angles=[.2*(1-r)*sin(j+rep) for j in range(m-1)]
                def lift(x):
                    for a in angles:x=phi(x,r)+a
                    return phi(x,r)
                def matrix(x):
                    c,s=cos(x),sin(x)
                    for a in angles:
                        c,s=c*cos(a)-r*s*sin(a),c*sin(a)+r*s*cos(a)
                    return c,r*s
                x0=.1*(1-r)*cos(rep)
                c,s=matrix(x0);v=hypot(c,s)
                b=lift(x0)
                need(abs(c-v*cos(b))+abs(s-v*sin(b))<1e-10,'phase')
                e0,e1=matrix(0),matrix(pi/2)
                need(abs(e0[0]*e1[1]-e0[1]*e1[0]-r**m)<1e-12,'det')
                w=atan2(c*e0[0]+s*e0[1],-(c*e1[0]+s*e1[1]))
                for rho in [.001,.1,.5]:
                    E=r**m/(v*v*sin(rho))
                    for j in range(-2,3):
                        l=w+j*pi
                        n=round((lift(l+pi/2)-b)/pi)
                        for z in [0,1e-10,.01,.15,.5,.95,1-1e-10,1]:
                            x=l+pi*z
                            need(lift(x-rho)<=b+n*pi+E+1e-9,'left')
                            need(lift(x+rho)>=b+n*pi-E-1e-9,'right')
                            trials+=1
                cases+=1
    return [cases,trials]
def spectral():
    # W = product cos^(2m)(a_j y), m small for this diagnostic.
    errors=[]
    for weights in [[1,2,5],[1,1,2],[.1,math.sqrt(2),pi/4]]:
        m=5;T=13
        z=0
        for ks in product(range(-m,m+1),repeat=len(weights)):
            f=sum(2*k*a for k,a in zip(ks,weights))
            c=math.prod(comb(2*m,m+k)/4**m for k in ks)
            z+=c*((sin(T*f/2)/(T*f/2))**2 if f else 1)
        need(z>=(comb(2*m,m)/4**m)**len(weights)-1e-14,'constant term')
        L=20000
        v=sum((1-i/L)*math.prod(cos(a*T*i/L)**(2*m) for a in weights)*
              (1 if i in [0,L] else (4 if i%2 else 2)) for i in range(L+1))*2/(3*L)
        errors.append(abs(v-z))
    need(max(errors)<1e-9,'triangular kernel')
    return len(errors)
def exact():
    n=3000
    mu=[0]*(n+1);mu[1]=1
    for d in range(1,n+1):
        for k in range(2*d,n+1,d):mu[k]-=mu[d]
    def mobius(k):
        a=2;sgn=1
        while a*a<=k:
            if k%a==0:
                k//=a;sgn=-sgn
                if not k%a:return 0
            a+=1
        return -sgn if k>1 else sgn
    need(all(mu[k]==mobius(k) for k in range(1,n+1)),'Möbius')
    for p in range(1,18):
        for e in range(21):
            need(comb(e+p-1,e)**2<=comb(e+p*p-1,e),'divisor')
    return n

def scales():
    # Section 3. All decimals are exact rational numbers.
    b=Q(11,20)
    need(Q(1,2)<b<Q(59,100) and b*Q(7,5)<1,'two cuts')
    u=Q(3,500)
    need(100**2*u>1 and 213**2*u<300,'power envelope')
    need(Q(59,100)<100*u<213*u<Q(7,5),'empty interval')
    # Powers of R in log Fourier cost, frequency separation, and moments.
    D,m,H,X,Y,U,logTlo,logThi=2,100,75,104,105,106,210,211
    J,P=103,53
    need(D+m<J<X<Y<U,'Fourier cost')
    need(U+J<logTlo and J+Y<logTlo,'separation')
    need(P+Y<logTlo and max(P,X-P)<H<m,'Holder')
    need(logThi<212<213 and X<logTlo,'tail')
    need(Q(6,5)*Q(11,20)<1,'large ratios')
    need(Q(1,2)<Q(11,20)<Q(3,5) and Q(11,40)-1<-Q(1,2),'smooth cutoff')
    return dict(cut_exponent=str(b),R_exponent_max=str(213**2*u),
                lower=str(100*u),upper=str(213*u),
                subset_sum_exponents=[J+Y,U+J,logTlo],
                moment_exponents=[X-P,P,H])
def disk():
    import cmath
    total=0
    for r in (.09,.38,.67,.96):
        p=(1-r)/(1+r)
        for k in range(1,9):
            a=[(1+j%3)/(j+2) for j in range(k)]
            for ix in range(-80,81):
                t=.071*ix
                q=0
                for h in a:
                    q=cmath.exp(2j*h*t)*(q+p)/(1+p*q)
                x=.13*ix+.017
                w=cmath.exp(2j*x)
                jac=(1-abs(q)**2)/abs(1+q*w)**2
                deriv=1.
                for h in reversed(a):
                    x+=h*t
                    deriv*=r/(cos(x)**2+(r*sin(x))**2)
                    x=phi(x,r)
                    z=cmath.exp(2j*h*t)*w
                    w=(p+z)/(1+p*z)
                need(abs(w-cmath.exp(2j*x))<3e-8,'disk and angles')
                need(abs(jac-deriv)<2e-6*(1+deriv),'angular derivative')
                total+=1
    return total
def chain():
    # Compare direct enumeration and centre recursion, including zero weights.
    count=0
    for r in (.015,.33,.8,.98):
        for a in [[0,.125,.25,.5,.0625,0,.015625],[.1,.1,.1,.1,.1,.1,.1],
                  [.2,.0001,.31,.06,0,.11,.02]]:
            for t in (.01,1.,5.,13.,31.,62.,88.):
                direct=0.
                for sig in product([-1,1],repeat=7):
                    pr=.5*math.prod((1+r*b*c)/2 for b,c in zip(sig,sig[1:]))
                    direct+=pr*cos(t*sum(b*c for b,c in zip(sig,a)))
                amp=1.
                arg=t*a[3]
                for side in (a[:3],a[:3:-1]):
                    x=0
                    for b in side:
                        x+=t*b
                        amp*=hypot(cos(x),r*sin(x))
                        x=phi(x,r)
                    arg+=x
                need(abs(amp*cos(arg)-direct)<1e-11,'enumeration')
                count+=1
    return count
def main():
    out=dict(note='Finite checks only. Not a proof certificate.',phase=phase_diagnostic(),
             weight_cases=spectral(),mobius_max=exact(),scales=scales(),
             disk_cases=disk(),enumerated_chains=chain())
    fn=P/'checks.json'
    if '--write' in sys.argv:fn.write_text(json.dumps(out,indent=2)+'\n')
    else:need(out==json.loads(fn.read_text()),'replay')
    print('PASS finite diagnostics only',out)
if __name__=='__main__':main()
