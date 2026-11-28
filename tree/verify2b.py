import sys, random, itertools
from collections import Counter
import networkx as nx
from verify2 import seg_seq, extremes, PI, RHO

def all_reduced_shapes(k):
    """Every series-reduced tree with k edges, from ALL Pruefer sequences of length k-1 on k+1 labels
    (deg(v) = 1 + #occurrences; no vertex may have degree 2), deduplicated up to isomorphism."""
    reps = []
    for seq in itertools.product(range(k + 1), repeat=k - 1):
        if 1 in Counter(seq).values(): continue          # some vertex would have degree 2
        T = nx.from_prufer_sequence(list(seq))
        if not any(nx.is_isomorphic(T, R) for R in reps): reps.append(T)
    return reps

sh = {k: all_reduced_shapes(k) for k in range(3, 8)}
print("shape counts k=3..7:", [len(sh[k]) for k in range(3, 8)], "(OEIS A000014: 1,1,2,2,4)")
print("k=7 degree sequences:", [sorted((d for _, d in S.degree()), reverse=True) for S in sh[7]])
# show the round-2 sampler really missed the star: is K_{1,7} among the 3 sampled? (re-run sampler)
random.seed(20261128)
reps = []
for _ in range(4000):
    T = nx.from_prufer_sequence([random.randrange(8) for _ in range(6)])
    if any(d == 2 for _, d in T.degree()): continue
    if not any(nx.is_isomorphic(T, R) for R in reps): reps.append(T)
print("round-2 sampler found for k=7:", [max(d for _, d in S.degree()) for S in reps], "-> star (max degree 7) present?", any(max(d for _, d in S.degree()) == 7 for S in reps))

random.seed(20261128 + 1)
cnt = bad = 0
for trial in range(250):
    k = random.choice([3, 4, 5, 6, 7])
    D = sorted((random.randint(1, 3) if random.random() < 0.5 else random.randint(1, 35)) for _ in range(k))
    if k == 7: D = [D[0]] * 3 + D[3:]
    lo, hi = None, None
    for S in sh[k]:
        E = list(S.edges())
        for perm in set(itertools.permutations(D)):
            G = nx.Graph(); nxt = k + 1
            for (u, v), L in zip(E, perm):
                nx.add_path(G, [u] + list(range(nxt, nxt + L - 1)) + [v]); nxt += L - 1
            a, b = extremes(G)
            lo = a if lo is None else min(lo, a); hi = b if hi is None else max(hi, b)
    cnt += 1
    if lo != PI(D) or hi != RHO(D):
        bad += 1; print("MISMATCH", D, lo, PI(D), hi, RHO(D))
print(f"Part B (fixed): {cnt} random D (k<=7, segments up to 35), mismatches: {bad}")
