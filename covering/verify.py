"""Independent verifier for a distinct covering system (pure integer arithmetic).
Input file: lines 'a d' (residue, modulus); lines starting with '#' or 'COVER' ignored.
Checks: moduli distinct, all >= 2, min modulus, LCM, and coverage of Z/LZ two independent ways."""
import sys
from math import lcm
from functools import reduce
def load(fn):
    out = []
    for line in open(fn):
        s = line.split()
        if not s or s[0].startswith('#') or s[0] == 'COVER': continue
        out.append((int(s[0]), int(s[1])))
    return out
def verify(cl, want_min, want_lcm):
    mods = [d for _, d in cl]
    assert len(mods) == len(set(mods)), "moduli not distinct"
    assert all(d >= 2 and 0 <= a < d for a, d in cl)
    L = reduce(lcm, mods)
    assert min(mods) == want_min, f"min modulus {min(mods)}"
    assert L == want_lcm, f"lcm {L}"
    # method 1: sieve-marking
    mark = bytearray(L)
    for a, d in cl:
        mark[a::d] = b'\x01' * len(range(a, L, d))
    m1 = mark.count(0)
    # method 2: per-point test x mod d == a
    m2 = sum(1 for x in range(L) if not any(x % d == a for a, d in cl))
    return len(cl), L, m1, m2
if __name__ == "__main__":
    n, L, m1, m2 = verify(load(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
    print(f"{n} classes, LCM {L}, uncovered (method1) = {m1}, uncovered (method2) = {m2}",
          "=> VALID COVERING" if m1 == m2 == 0 else "=> NOT a covering")
