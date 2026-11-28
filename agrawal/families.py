# Structured families of base-2 pseudoprimes (far beyond 1e10), exact arithmetic
from sympy import isprime, primerange
from check import passes
def test(name, n):
    if n % 2 == 0 or n <= 3 or isprime(n) or pow(2, n-1, n) != 1:
        return None
    ok, r = passes(n)
    if ok: print("HIT", name, n, r, flush=True)
    return ok
tot = 0
# 1) composite Mersenne numbers 2^p-1, p prime
for p in primerange(3, 1300):
    n = 2**p - 1
    if test(f"M{p}", n) is not None: tot += 1
print("Mersenne done", tot, flush=True)
# 2) Cipolla numbers (4^p-1)/3, p prime >= 5
c = 0
for p in primerange(5, 800):
    if test(f"Cipolla{p}", (4**p - 1)//3) is not None: c += 1
print("Cipolla done", c, flush=True)
# 3) composite Fermat numbers F_m, m=5..13
f = 0
for m in range(5, 14):
    if test(f"F{m}", 2**(2**m) + 1) is not None: f += 1
print("Fermat done", f, flush=True)
# 4) Chernick Carmichael numbers (6k+1)(12k+1)(18k+1) all prime
ch = 0
for k in range(1, 400000):
    a, b, d = 6*k+1, 12*k+1, 18*k+1
    if isprime(a) and isprime(b) and isprime(d):
        if test(f"Chernick{k}", a*b*d) is not None: ch += 1
print("Chernick done", ch, flush=True)
# 5) psp(2) of form p*(2p-1)? and p*q with q-1 = k(p-1): semiprimes n=p*q, ord_p(2) | q-1 and ord_q(2) | p-1
