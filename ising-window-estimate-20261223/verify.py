"""Finite consistency checks for Mollified zeta samples on perturbed lattices.
Python >=3.10, standard library only. CC BY-NC 4.0. No input data or network.
"""
import cmath
import json
import math
from pathlib import Path
from math import pi, log, sqrt, sin, cos, exp, gcd

T, X, N, P = 512, 9, 9, 4096
errors = {}


def cis(x):
    return cmath.exp(1j*x)


def check(name, a, b):
    errors[name] = max(errors.get(name, 0.), abs(a-b)/max(1., abs(a), abs(b)))


def mu(n):
    u, d = 1, 2
    while d*d <= n:
        if n % d == 0:
            n //= d
            u = -u
            if n % d == 0:
                return 0
        d += 1
    return u if n == 1 else -u


def psi(x):
    if x <= 1:
        return 1.
    if x >= 2:
        return 0.
    a, b = exp(-1/(x-1)), exp(-1/(2-x))
    return b/(a+b)


def ratios(t):
    K = int(2*sqrt(T))
    def mask(k):
        return 1-psi(t/(2*pi*k*sqrt(T)))
    raw = sum(mu(d)*cis(t*(log(k)-log(d)))*mask(k)/sqrt(k*d)
              for d in range(1, X+1) for k in range(1, K+1))
    reduced = 0j
    for p in range(1, K+1):
        for q in range(1, X+1):
            if gcd(p, q) == 1:
                b = sum(mu(g*q)*mask(g*p)/g
                        for g in range(1, min(X//q, K//p)+1))
                reduced += b*cis(t*log(p/q))/sqrt(p*q)
    check("reduced_ratios", raw, reduced)


def transfer(t):
    # Exact finite layers, each with a free propagation followed by a mass.
    x = [0.08, 0.13, 0.245, 0.38, 0.61, 0.9, 1.]
    w = [0.07, 0.1, 0.18, 0.03, 0.26, 0.11, 0.]
    z, H, last = 1+0j, 0., 0.
    for y, m in zip(x, w):
        z *= cis(t*(y-last))
        z = complex(z.real, z.imag*exp(-2*m))
        # Conjugate component of the diagonal contraction in complex form.
        H -= cmath.phase(1+math.tanh(m)*cis(-2*(t*y-H)))
        last = y
    check("ordered_flow", z/abs(z), cis(t-H))
    return H, z.real


def windows():
    J = list(range(math.ceil(T/pi), math.floor(2*T/pi)+1))
    logs = [(log(k), 1/sqrt(k)) for k in range(1, P+1)]
    def Q(t):
        M = sum(mu(i)*w*cis(-t*l) for i, (l, w) in enumerate(logs[:X], 1))
        return M*sum(w*cis(-t*l) for l, w in logs)-1
    q = [Q(pi*j+0.27) for j in J]
    R = len(J)-N+1
    total = sum(sum(q[i:i+N]) for i in range(R))
    weighted = sum(z*min(k+1, N, len(J)-k, R) for k, z in enumerate(q))
    check("window_multiplicity", total, weighted)
    E, E0 = 0., 0.
    for i in range(R):
        u = q[i:i+N]
        E += sum(abs(sum(z*cis(2*pi*k*r/N) for r, z in enumerate(u)))**2/N
                 for k in range(N))
        E0 += sum(abs(z)**2 for z in u)
        # <x,y> = sum conj(x) y. The arithmetic pairing is bilinear.
        f = [cis(log(T)*sin(pi*j/7)) for j in J[i:i+N]]
        b = [cis(2*pi*r/N)/sqrt(N) for r in range(N)]
        s = sum(z.conjugate()*v for z, v in zip(b, f))
        a = sum(z*v for z, v in zip(u, b))
        rem = sum(z*(v-s*h) for z, v, h in zip(u, f, b))
        check("complex_projection", sum(z*v for z, v in zip(u, f)), a*s+rem)
    check("fourier_trace", E, E0)
    return len(J), R, E0/(R*N)


def main():
    for m in range(1, X+1):
        check("divisor_sum", sum(mu(d) for d in range(1, m+1) if m % d == 0),
              int(m == 1))
    for j in range(32):
        ratios(T+11.25*j)
        base = pi*(j+0.5)
        lo, hi = -1., 1.
        for _ in range(60):
            u = (lo+hi)/2
            if u > transfer(base+u)[0]:
                hi = u
            else:
                lo = u
        check("exit_root", transfer(base+(lo+hi)/2)[1], 0.)
    count, rows, energy = windows()
    result = dict(T=T, X=X, N=N, P=P, samples=count, windows=rows,
                  mean_window_energy=round(energy, 8),
                  checks=sorted(errors), tolerance=1e-9)
    print(json.dumps(result, sort_keys=True, indent=2))
    print("Maximum scaled residuals")
    for k in sorted(errors):
        print(f"{k:24s} {errors[k]:.3e}")
    expected = json.loads(Path(__file__).with_name("expected.json").read_text())
    if result != expected or not all(v < 1e-9 for v in errors.values()):
        raise SystemExit("FAIL: compare the table and the reference data")
    print("PASS (finite identities only)")


if __name__ == "__main__":
    main()
