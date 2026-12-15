#!/usr/bin/env python3
"""Deterministic finite checks for the RH234 fixed-window manuscript.

Uses Python 3.9+ and only its standard library. These computations check
algebraic conventions and give numerical illustrations, not a proof of any
asymptotic estimate or of the imported CM statement.
"""
from __future__ import annotations

import argparse
import cmath
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Callable

A = Fraction(13, 20)
B = Fraction(27, 20)
R = Fraction(3, 2)


def require(ok: bool, context: str) -> None:
    if not ok:
        raise ArithmeticError(context)


def sieve(N: int) -> tuple[list[int], list[int]]:
    spf = list(range(N + 1))
    for p in range(2, math.isqrt(N) + 1):
        if spf[p] == p:
            for m in range(p * p, N + 1, p):
                if spf[m] == m:
                    spf[m] = p
    return spf, [p for p in range(2, N + 1) if spf[p] == p]


def factors(n: int, spf: list[int]) -> dict[int, int]:
    out: dict[int, int] = {}
    while n > 1:
        p = spf[n]
        out[p] = out.get(p, 0) + 1
        n //= p
    return out


def divisors(fs: dict[int, int]) -> list[int]:
    out = [1]
    for p, e in fs.items():
        out = [d * p**k for d in out for k in range(e + 1)]
    return out


def unit_fns(facts: list[dict[int, int]]):
    liouville = [(-1) ** sum(f.values()) for f in facts]
    moebius = [(-1) ** len(f) if all(e == 1 for e in f.values()) else 0 for f in facts]
    return liouville, moebius


def legendre(n: int, p: int) -> int:
    a = pow(n, (p - 1) // 2, p)
    return -1 if a == p - 1 else a


def mellin_checks() -> int:
    """An exact antiderivative check, including epsilon-free integer exponents."""
    cases = 0
    for n in (1, 2, 3, 8, 49, 243):
        for s in range(2, 10):
            for Y in (n, n + 1, 2 * n + 3, 100 * n):
                left = (Fraction(1, n**s) - Fraction(1, n * Y**(s - 1))) / (s - 1)
                left -= (Fraction(1, n**s) - Fraction(1, Y**s)) / s
                right = Fraction(1, n**s * s * (s - 1))
                tail = Fraction(1, n * (s - 1) * Y**(s - 1)) - Fraction(1, s * Y**s)
                require(left + tail == right, f"Mellin kernel n={n}, s={s}, Y={Y}")
                cases += 1
    # Check the signs in the original weights, including chi_d=0 at d.
    q, residue = 18480, 9239
    spf, _ = sieve(residue)
    require(spf[residue] == residue and math.gcd(residue, q) == 1, "fixed sample d")
    require(residue % 4 == 3 and (2 * (residue + 1)) % q == 0, "parity/modulus")
    require((residue + 1) % q != 0, "non-divisibility")
    require([1 - legendre(n, residue) for n in (1, -1, residue)] == [0, 2, 1],
            "quadratic weight at +1, -1 and 0")
    return cases


def gauss_checks() -> int:
    """Check CRT factorisation at tractable toy moduli, not the analytic tail."""
    e = lambda z: cmath.exp(2j * math.pi * z)
    cases = 0
    for q, d in [(8, 11), (8, 19), (16, 7), (16, 23)]:
        iq, id_ = pow(q, -1, d), pow(d, -1, q)
        chi = [legendre(j, d) for j in range(d)]
        tau = sum(chi[b] * e(b / d) for b in range(d))
        require(abs(abs(tau) - math.sqrt(d)) < 1e-11, "quadratic Gauss magnitude")
        for principal in [True, False]:
            psi = [0 if math.gcd(a, q) > 1 else
                   (1 if principal else (-1) ** ((a - 1) // 2)) for a in range(q)]
            for h in sorted(set(range(-11, 12)) | {-2*d, -d, d, 2*d}):
                direct = sum(psi[n % q] * chi[n % d] * e((h * n % (q * d)) / (q * d))
                             for n in range(q * d))
                cq = sum(psi[a] * e((h * a * id_ % q) / q) for a in range(q))
                predicted = cq * tau * chi[h % d] * chi[q % d]
                require(abs(direct - predicted) < 1e-10, f"CRT at q,d,h={q,d,h}")
                cases += 1
    return cases


def term_checks(N: int) -> dict[str, int]:
    """Exact arithmetic audits of the cut-off divisor normalization."""
    spf, _ = sieve(N)
    facts = [factors(n, spf) for n in range(N + 1)]
    lam, mu = unit_fns(facts)
    half_m = [0] * (N + 1)  # stores 2*M_0
    prefix = [0] * (N + 1)
    count = 0
    for n in range(1, N + 1):
        ds = divisors(facts[n])
        root = math.isqrt(n)
        sq = root*root == n
        require(sum(lam[d] for d in ds) == int(sq), f"Liouville divisor sum n={n}")
        half_m[n] = sum(lam[d] * (1 if d*d == n else 2) for d in ds if d <= root)
        if lam[n] == 1:
            require(half_m[n] == int(sq), f"even-Omega half sum n={n}")
        prefix[n] = prefix[n - 1] + half_m[n]
        half_star = sum(mu[a] * half_m[n // (a*a)] for a in ds if n % (a*a) == 0)
        grouped = sum(lam[k] * 2 ** len(facts[math.gcd(k, n//k)]) *
                      (1 if k*k == n else 2) for k in ds if k <= root)
        require(half_star == grouped, f"square-divisor regrouping n={n}")
        if n > 1 and max(facts[n])**2 > n:
            require(half_star == 2 * int(len(facts[n]) == 1 and spf[n] == n),
                    f"large-prime classification n={n}")
        if n > 1 and lam[n] == 1:
            require(half_star == 0, f"even-Omega corrected sum n={n}")
        count += 1
    tests_x = sorted({Fraction(i) for i in range(1, min(N + 1, 129))}
                     | {Fraction(d*d) for d in range(1, math.isqrt(N) + 1)}
                     | {Fraction(11*k + 3, 11) for k in range(1, N, 39)})
    for x in tests_x:
        root = math.isqrt(math.floor(x))
        integral = sum((lam[d] * (x / d - d) for d in range(1, root + 1)), Fraction())
        tail = -sum((lam[d] * (x / d - math.floor(x / d) - Fraction(1, 2))
                     for d in range(1, root + 1)), Fraction())
        require(Fraction(prefix[math.floor(x)], 2) - integral == tail,
                f"strict/tied sawtooth x={x}")
    return {"integers": count, "sawtooth_cutoffs": len(tests_x)}


def jackson_checks() -> int:
    """Integer autocorrelation of the fourth power, and support and normalization."""
    checks = 0
    for m in (1, 2, 3, 5, 12):
        sq = {j: m - abs(j) for j in range(1 - m, m)}
        quartic: dict[int, int] = {}
        for j, a in sq.items():
            for k, b in sq.items():
                quartic[j+k] = quartic.get(j+k, 0) + a*b
        require(quartic[0] * 3 == 2*m**3 + m, "Jackson average")
        require(sum(quartic.values()) == m**4, "Jackson value at 0")
        require(max(quartic) == 2*(m-1), "Jackson degree")
        require(all(v >= 0 and quartic[-k] == v and v <= quartic[0]
                    for k, v in quartic.items()), "Jackson coefficient bound")
        for z in (0.0, 0.073, 0.2, 0.49, 0.5, 0.9):
            representation = sum(v * cmath.exp(2j * math.pi * j * z)
                                 for j, v in quartic.items())
            direct = abs(sum(cmath.exp(2j * math.pi * j * z) for j in range(m))) ** 4
            require(abs(representation-direct) <= 1e-12 * m**4,
                    f"Jackson coefficient reconstruction m={m}, z={z}")
            checks += 1
    return checks


def smooth(z: float) -> float:
    x = (2.0*z - float(A+B))/float(B-A)
    return 0.0 if abs(x) >= 1.0 else math.exp(1.0 - 1.0/(1.0-x*x))


def kernel(u: float, t: float, X: int) -> float:
    product = u*t
    return smooth(product / (X*X)) / math.log(product)


def integrand(u: int, t: int, X: int, H: int) -> float:
    if t - u <= H or R.denominator*t > R.numerator*u:
        return 0.0
    return kernel(u, t, X)


def simpson(fun: Callable[[float], float], a: float, b: float, n: int) -> float:
    if b <= a:
        return 0.0
    h = (b-a)/n
    return (h/3.0)*math.fsum([fun(a), fun(b)] +
                             [(4 if j % 2 else 2)*fun(a+j*h) for j in range(1, n)])


def inner(u: float, X: int, r: float, H: int, points: int) -> float:
    """Inner Lebesgue mass after intersection with the support/ratio/effective cut."""
    den = X*X/u
    lo0 = max(u/r, float(A)*den)
    hi0 = min(r*u, float(B)*den)
    if H == 0:
        return simpson(lambda t: kernel(u,t,X), lo0, hi0, points)
    return (simpson(lambda t: kernel(u,t,X), lo0, min(hi0,u-H), points) +
            simpson(lambda t: kernel(u,t,X), max(lo0,u+H), hi0, points))


def paired_continuous(X: int, ps: list[int], H: int, points: int) -> float:
    """Let H=0 denote the full kernel, *including* its discrete diagonal."""
    r = float(R)
    if H:
        aa = math.fsum(2*math.log(u)*math.log(t)*integrand(u,t,X,H)
                       for k,u in enumerate(ps) for t in ps[k+1:])
    else:
        aa = math.fsum(math.log(u)*math.log(t)*kernel(u,t,X)
                       for u in ps for t in ps
                       if R.denominator*t <= R.numerator*u
                       and R.denominator*u <= R.numerator*t)
    ab = math.fsum(math.log(u)*inner(u,X,r,H,points) for u in ps)
    # Split the outer interval where any two active endpoints can exchange
    # order. This avoids scoring quadrature error at ratio or H corners.
    xs = [0.5*X, 2.0*X, H/(r-1.0), H/(1.0-1.0/r)]
    for c in (float(A), float(B)):
        xs.extend([math.sqrt(c/r)*X, math.sqrt(c*r)*X])
        xs.extend([(math.sqrt(H*H+4*c*X*X)-H)/2,
                   (math.sqrt(H*H+4*c*X*X)+H)/2])
    cuts = sorted(set(x for x in xs if 0.5*X <= x <= 2.0*X))
    bb = math.fsum(simpson(lambda u: inner(u,X,r,H,points), lo, hi, points)
                   for lo,hi in zip(cuts,cuts[1:]))
    return aa-2*ab+bb


def cell_form(X: int, primes: list[int], Delta: int, L: int):
    c0 = X // 2
    starts = list(range(c0, 2*X, Delta))
    ends = [min(a+Delta, 2*X) for a in starts]
    e = [math.fsum(math.log(p) for p in primes if a<p<=b)-(b-a)
         for a,b in zip(starts,ends)]
    v = e[:]
    for i in range(0,len(v),L):
        js = min(i+L,len(v))
        v[i:js] = [math.fsum(e[i:js])/(js-i)]*(js-i)
    centers = [(a+b)/2 for a,b in zip(starts,ends)]
    W = [[kernel(u,t,X) if 2*ends[j] <= 3*starts[i] and 2*ends[i] <= 3*starts[j]
          else 0.0 for j,t in enumerate(centers)] for i,u in enumerate(centers)]
    for i in range(len(W)):
        for j in range(len(W)):
            require(W[i][j] == W[j][i], "cell matrix symmetry")
    form = lambda a,b: math.fsum(a[i] * W[i][j] * b[j]
                                 for i in range(len(e)) for j in range(len(e)))
    before, after = form(e,e), form(v,v)
    pol = form([a+b for a,b in zip(e,v)],[a-b for a,b in zip(e,v)])
    require(math.isclose(before-after, pol, rel_tol=2e-12, abs_tol=2e-11),
            "polarization of the matrix error")
    return before, after


def odd_grid(X: int, spf: list[int], primes: list[int], D: int, H: int):
    N = 2*X
    require((D+1)**3 > N, "three large primes excluded at this experiment scale")
    ys = list(range(X//2 + (1-X//2)%2, N+1, 2))
    ys = [m for m in ys if m > D]
    b = {m: -2.0 + (math.log(m) if spf[m] == m else 0.0) for m in ys}
    qweights = {m: math.fsum(b[n]*integrand(n,m,X,H) for n in ys if n<m-H)
                for m in ys}
    arithm = 0.0
    for p in primes:
        if p == 2:
            continue
        k0 = p*p
        if p <= D:
            arithm += math.log(p)/p
        while k0 <= N:
            arithm += math.log(p)/k0
            k0 *= p
    S1, S2, SQ, CE, Lodd, grid = ([] for _ in range(6))
    for m in ys:
        z = qweights[m]
        f = factors(m,spf)
        small = math.fsum((e-1+int(p <= D))*math.log(p) for p,e in f.items())
        large = [p for p in f if p>D]
        kind_1 = (len(large) == 1 and f[large[0]] == 1 and len(f)>1)
        kind_2 = len(large) == 2
        kind_sq = len(large) == 1 and f[large[0]] == 2
        v1 = math.log(large[0]) if kind_1 else 0.0
        v2 = math.log(large[0]*large[1]) if kind_2 else 0.0
        vsq = math.log(large[0]) if kind_sq else 0.0
        require(abs(b[m]-(math.log(m)-2-small-v1-v2-vsq)) < 1e-12,
                f"pointwise repeated-prime-square normalization at m={m}")
        S1.append(z*v1)
        S2.append(z*v2)
        SQ.append(z*vsq)
        CE.append(z*(small-arithm))
        Lodd.append(z*(math.log(m)-2-arithm))
        grid.append(z*b[m])
    s1,s2,sq,ce,lo,g = [math.fsum(a) for a in (S1,S2,SQ,CE,Lodd,grid)]
    require(math.isclose(g,lo-s1-s2-sq-ce,rel_tol=2e-11,abs_tol=2e-10),
            "weighted odd-grid identity")
    double = math.fsum(b[m]*b[n]*integrand(n,m,X,H)
                       for m in ys for n in ys if n<m-H)
    require(math.isclose(g,double,rel_tol=2e-12,abs_tol=1e-11),
            "one ordered orientation, no extra factor 2")
    return {"one_direction":g,"S1":s1,"S2":s2,"R_square":sq,"R_center":ce,"L_odd":lo}


def experiment(X: int, points: int):
    spf,ps = sieve(2*X)
    Delta = math.isqrt(X)
    L = math.ceil(math.log(X))
    primes = [p for p in ps if p>X/2]
    full = paired_continuous(X,primes,0,points)
    off = paired_continuous(X,primes,Delta,points)
    full2 = paired_continuous(X,primes,0,2*points)
    off2 = paired_continuous(X,primes,Delta,2*points)
    e,v = cell_form(X,primes,Delta,L)
    og = odd_grid(X,spf,ps,Delta,Delta)
    return {"X":X,"D":Delta,"L":L,"Q_approx":full2,"F_approx":off2,
            "quadrature_delta_Q":abs(full2-full),"quadrature_delta_F":abs(off2-off),
            "Q_minus_F_over_XH_over_logX":(full2-off)*math.log(X)/(X*Delta),
            "raw_cell_form":e,"block_averaged_form":v,
            "half_F_minus_grid_approx":off2/2-og["one_direction"],"odd_grid":og}


def compare(a,b,path="root"):
    if isinstance(a,dict) and isinstance(b,dict):
        require(a.keys()==b.keys(),f"key mismatch at {path}")
        for k in a:
            compare(a[k],b[k],f"{path}/{k}")
    elif isinstance(a,list) and isinstance(b,list):
        require(len(a)==len(b),f"length mismatch at {path}")
        for i,(x,y) in enumerate(zip(a,b)):
            compare(x,y,f"{path}/{i}")
    elif isinstance(a,float) and isinstance(b,(int,float)):
        require(math.isclose(a,b,rel_tol=2e-9,abs_tol=2e-10),
                f"numeric mismatch {path}: {a} != {b}")
    else:
        require(a==b,f"mismatch {path}: {a} != {b}")


def main() -> None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scales",nargs="+",type=int,default=[128,256,512])
    p.add_argument("--quadrature",type=int,default=128)
    p.add_argument("--max-arithmetic",type=int,default=10000)
    p.add_argument("--output",type=Path)
    p.add_argument("--compare",type=Path,help="check against an expected JSON output")
    a=p.parse_args()
    if a.quadrature<8 or a.quadrature%2:
        p.error("--quadrature must be even and >=8")
    if min(a.scales)<16 or a.max_arithmetic<2:
        p.error("scales must be >=16 and --max-arithmetic >=2")
    out={"schema":1,
         "finite_checks":{"mellin":mellin_checks(),"crt_gauss":gauss_checks(),
                          "jackson":jackson_checks(),
                          "divisor_coefficient":term_checks(a.max_arithmetic)},
         "test_window":{"a":str(A),"b":str(B),"r":str(R),"quadrature":a.quadrature},
         "diagnostics":[experiment(X,a.quadrature) for X in a.scales]}
    if a.compare is not None:
        compare(out,json.loads(a.compare.read_text(encoding="utf-8")))
    payload=json.dumps(out,indent=2,sort_keys=True,allow_nan=False)+"\n"
    if a.output is not None:
        a.output.write_text(payload,encoding="utf-8")
    else:
        print(payload,end="")


if __name__ == "__main__":
    main()
