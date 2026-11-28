# Independent check of the paper's certificates (bytearray sieve + numpy-free second pass by CRT-free counting)
import sys, os
from math import lcm
from functools import reduce
def load(fn):
    return [tuple(map(int, l.split())) for l in open(fn) if l.strip() and not l.startswith('#')]
for fn, m, L in [("certificate_m8_full.txt",8,20160),("certificate_m8_reduced.txt",8,20160),
                 ("certificate_m9_full.txt",9,75600),("certificate_m9_reduced.txt",9,75600),
                 ("certificate_m10_full.txt",10,302400),("certificate_m10_reduced.txt",10,302400),
                 ("certificate_m11_full.txt",11,3326400),("certificate_m11_reduced.txt",11,3326400)]:
    cl = load(os.path.join(sys.argv[1], fn)); mods = [d for _, d in cl]
    ok_distinct = len(mods) == len(set(mods)); ok_range = all(0 <= a < d for a, d in cl)
    Lc = reduce(lcm, mods)
    mark = bytearray(Lc)
    for a, d in cl: mark[a::d] = b'\x01' * len(range(a, Lc, d))
    unc = mark.count(0)
    # second, different method: count covered points with inclusion of each class into a set of residues mod Lc via pow-free loop (only for L <= 302400)
    unc2 = None
    if Lc <= 302400:
        unc2 = sum(1 for x in range(Lc) if not any(x % d == a for a, d in cl))
    print(f"{fn}: classes={len(cl)} distinct={ok_distinct} residues_ok={ok_range} min={min(mods)} (want {m}) "
          f"LCM={Lc} (want {L}) uncovered={unc} second-method={unc2}")
