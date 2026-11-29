"""Finite arithmetic replay; not a test of RH or any asymptotic bound."""
from fractions import Fraction
from functools import reduce
from math import comb, factorial, gcd, isqrt, lcm


def primes_through(n):
    return [p for p in range(2, n + 1)
            if all(p % d for d in range(2, 1 + isqrt(p)))]


def mu(n, primes):
    out = 1
    for p in primes:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            out = -out
        if n == 1:
            break
    return out


def layer_primes(lo, hi, primes, min_exponent=1):
    for p in primes:
        q = p**min_exponent
        while q <= hi:
            if q > lo:
                yield p
            q *= p


def prod(xs):
    return reduce(lambda a, b: a * b, xs, 1)


def main():
    N = 500
    ps = primes_through(4*N)
    L = [1] * (4*N + 1)
    for n in range(1, len(L)):
        L[n] = lcm(L[n-1], n)
    T = lambda n: L[2*n] // L[n]
    counts = [0, 0, 0]
    for y in range(1, 161):
        for Y in (Fraction(y), Fraction(2*y+1, 2)):
            odds = range(1, int(Y) + 1, 2)
            a = 0
            b = Fraction(0)
            u = Fraction(1)
            for m in odds:
                v = Y/m
                ds = range(1, int(v)+1, 2)
                m_mu = mu(m, ps)
                a += m_mu * len(ds)
                b += m_mu * sum((Fraction(1, d*m) for d in ds), Fraction(0))
                k = Fraction(factorial(int(v)) * factorial(int(v/4)),
                             factorial(int(v/2))**2)
                u *= k**m_mu
            assert a == b == 1
            assert u == L[int(Y)] // L[int(Y/2)]
            counts[0] += 1
    for n in range(4, N+1):
        J = (n.bit_length()-1)//2
        ks = [n//2**j for j in range(J+1)]
        C = comb(2*n,n)
        assert C % T(n) == 0
        D = C//T(n)
        assert L[n] % D == 0
        B0 = prod(comb(2*k,k)**(1+(j==J)) for j,k in enumerate(ks) if j)
        R0 = L[ks[-1]] * prod(k for k in ks[:-1] if k % 2)
        F0 = prod(layer_primes(n,2*n,ps,2))
        G = gcd(C,B0)
        assert (B0*R0) % L[n] == 0
        assert G % (D//gcd(D,R0)) == 0 and (D*F0) % G == 0
        counts[1] += 1
    for n in range(1,81):
        g = 0
        mul = 1
        for h in range(n+1):
            g = gcd(g,T(n+h))
            mul = lcm(mul,T(n+h))
            assert g == lcm(2,L[2*n]//L[n+h])
            assert mul == prod(set(layer_primes(n,2*n+2*h,ps)))
            counts[2] += 1
    print(f"PASS: inversion={counts[0]}, gcd={counts[1]}, shift={counts[2]}")


if __name__ == "__main__":
    main()
