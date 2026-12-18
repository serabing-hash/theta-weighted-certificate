"""Optional 50-digit spot checks, using mpmath 1.3.0. No interval claims."""
from pathlib import Path
import sys, json
import mpmath as mp
mp.mp.dps=50
def require(x,name):
    if not x: raise ArithmeticError(name)
def chi(z):
    return 2*(2*mp.pi)**(z-1)*mp.sin(mp.pi*z/2)*mp.gamma(1-z)
def xi(z):
    return z*(z-1)*mp.pi**(-z/2)*mp.gamma(z/2)*mp.zeta(z)/2
def B(x):
    return mp.erfc(mp.log(x)/2)/2
def calc():
    h=mp.mpf(1)/2
    normalizer=xi(h)
    require(normalizer>0,'xi normalization')
    rows=[]
    for t in (37,217,1601,10007):
        z=h+1j*t
        val=mp.zeta(z)
        f=xi(z)/normalizer
        require(abs(f.imag)<abs(f)*mp.mpf('1e-40'),'reality')
        residual=abs(val-chi(z)*mp.zeta(1-z))
        require(residual<mp.mpf('1e-39'),'functional equation')
        d=mp.log(2*mp.pi)+mp.pi/2*mp.cot(mp.pi*z/2)-mp.digamma(1-z)
        require(abs(mp.diff(chi,z)/chi(z)-d)<mp.mpf('1e-38'),'logarithmic derivative')
        require(abs(d+mp.log(t/(2*mp.pi)))<1/t,'sample derivative error')
        L=int(mp.sqrt(t/(2*mp.pi)))
        P=mp.fsum(mp.power(n,-z) for n in range(1,L+1))
        err=abs(val-P-chi(z)*P.conjugate())
        rows.append([t,L,mp.nstr(abs(val),14),mp.nstr(err,14),mp.nstr(t**mp.mpf('0.25')*err,14)])
    for a in [-3,-1,0,1,3]:
        x=mp.exp(a)
        def fun(v):
            w=1+1j*v
            return mp.exp(w*w-w*a)/w/(2*mp.pi)
        approx=mp.quad(fun,[-12,-6,-2,0,2,6,12])
        require(abs(approx-B(x))<mp.mpf('1e-38'),'Gaussian Mellin integral')
        require(abs(B(x)+B(1/x)-1)<mp.mpf('1e-40'),'weight symmetry')
    return dict(xi_half=mp.nstr(normalizer,28),mellin_samples=5,
                columns=['t','cutoff','abs_zeta','sharp_error','scaled_sharp_error'],rows=rows)
data=calc()
target=Path(__file__).with_name('analytic.json')
if '--write' in sys.argv:target.write_text(json.dumps(data,indent=2)+'\n')
else:require(data==json.loads(target.read_text()),'expected analytic samples')
print('PASS finite analytic checks',data)
