import sys, collections
from sympy import isprime
from check import passes
def complete_lines(f):
    data = open(f).read()
    if not data.endswith("\n"):
        data = data[:data.rfind("\n") + 1]   # drop a partially written last line
    return [int(x) for x in data.split()]
ns = sorted({n for f in sys.argv[1:] for n in complete_lines(f)})
cnt = collections.Counter(); hits = []
for n in ns:
    assert n % 2 == 1 and n > 3 and pow(2, n - 1, n) == 1 and not isprime(n)   # condition A, re-checked
    ok, r = passes(n)
    cnt[r] += 1
    if ok:
        hits.append((n, r)); print("HIT", n, r, flush=True)
print("tested", len(ns), "psp(2), max", ns[-1] if ns else None)
print("r distribution", sorted(cnt.items()))
print("hits", hits)
