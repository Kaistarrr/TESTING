"""Conjecture (arXiv:2611.02280, Conj. 'Fixed-base test'):
n>3 odd, r = least positive integer not dividing n(n-1).
If 2^(n-1) = 1 (mod n) and (1+X)^n = 1+X^n in (Z/nZ)[X]/(X^r-2), then n is prime.
All arithmetic below is exact integer arithmetic."""
import sys

def least_nondivisor(m):
    r = 1
    while m % r == 0:
        r += 1
    return r

def mul(a, b, r, n):
    # product in (Z/n)[X]/(X^r - 2): X^(r+j) -> 2*X^j
    c = [0] * (2 * r - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                c[i + j] += ai * bj
    for k in range(2 * r - 2, r - 1, -1):
        c[k - r] += 2 * c[k]
    return [x % n for x in c[:r]]

def power(base, e, r, n):
    res = [1 % n] + [0] * (r - 1)
    while e:
        if e & 1:
            res = mul(res, base, r, n)
        base = mul(base, base, r, n)
        e >>= 1
    return res

def lhs_rhs(n):
    r = least_nondivisor(n * (n - 1))
    if r == 1:
        raise ValueError
    base = [1 % n, 1 % n] + [0] * (r - 2) if r >= 2 else None
    lhs = power(base, n, r, n)
    rhs = [0] * r
    rhs[0] = 1
    q, s = divmod(n, r)                      # X^n = 2^q * X^s
    rhs[s] = (rhs[s] + pow(2, q, n)) % n
    rhs = [x % n for x in rhs]
    return r, lhs, rhs

def passes(n):
    r, l, rr = lhs_rhs(n)
    return l == rr, r

if __name__ == "__main__":
    # sanity: every odd prime 5..20000 must pass (Frobenius)
    from sympy import isprime
    bad = [p for p in range(5, 20000, 2) if isprime(p) and not passes(p)[0]]
    print("primes failing (should be empty):", bad[:10])
    # composites in general: how many odd composites < 20000 pass the poly congruence alone?
    comp = [m for m in range(5, 20000, 2) if not isprime(m) and passes(m)[0]]
    print("odd composites <20000 passing poly congruence alone:", comp[:20], len(comp))
