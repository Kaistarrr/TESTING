"""Closed forms for the extremal values in arXiv:2611.27685 (exact rationals)."""
from fractions import Fraction as F
def pi_min(D):
    D = sorted(D, reverse=True); n = 1 + sum(D)
    S = sum(l * (l + 1) // 2 for l in D)
    m = max(2 * D[0] - n, -1)
    return F(S - (m + 1) ** 2 // 4, n - 1)
def rho_max(D):
    D = sorted(D, reverse=True); k = len(D); n = 1 + sum(D)
    l = [None] + D; P = [0] * (k + 1)
    for i in range(1, k + 1): P[i] = P[i - 1] + l[i]
    S = sum(x * (x + 1) // 2 for x in D)
    p = (k + 1) // 2
    S += sum(l[i] * P[i - 1] for i in range(2, p + 1))
    S += sum(l[k + 1 - i] * P[i] for i in range(1, p))
    if k % 2 == 0: S += l[k // 2 + 1] * P[k // 2 - 1]
    return F(S, n - 1)
