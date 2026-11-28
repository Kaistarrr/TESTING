"""Second, independent verification of the two closed forms (no code shared with round 1).
Distances: networkx all-pairs BFS.  Segment sequence: walk each edge out of a non-degree-2 vertex.
Formulas: re-implemented from the written statement."""
import sys, random, itertools
import networkx as nx
from fractions import Fraction

def seg_seq(G):
    ends = {v for v in G if G.degree(v) != 2}
    out = []
    for u in ends:
        for w in G[u]:
            path = [u, w]
            while path[-1] not in ends:
                a, b = path[-2], path[-1]
                path.append(next(x for x in G[b] if x != a))
            if u < path[-1] or (u == path[-1] and path[1] < path[-2]):   # count each segment once
                out.append(len(path) - 1)
    return tuple(sorted(out, reverse=True))

def extremes(G):
    n = G.number_of_nodes()
    sums = [sum(d.values()) for _, d in nx.all_pairs_shortest_path_length(G)]
    return Fraction(min(sums), n - 1), Fraction(max(sums), n - 1)

# ---- formulas, written again from the statement ----
def PI(D):
    l = sorted(D, reverse=True); n = sum(l) + 1
    m = 2 * l[0] - n
    if m < -1: m = -1
    return Fraction(sum(x * (x + 1) for x in l) // 2 - (m + 1) ** 2 // 4, n - 1)

def RHO(D):
    l = [0] + sorted(D, reverse=True); k = len(D); n = sum(D) + 1
    P = list(itertools.accumulate(l))            # P[i] = l1+...+li
    c = (k + 1) // 2                             # ceil(k/2)
    tot = sum(x * (x + 1) for x in l[1:]) // 2
    tot += sum(l[i] * P[i - 1] for i in range(2, c + 1))
    tot += sum(l[k + 1 - i] * P[i] for i in range(1, c))
    if k % 2 == 0:
        tot += l[k // 2 + 1] * P[k // 2 - 1]
    return Fraction(tot, n - 1)

def check_family(trees, label):
    best = {}
    for G in trees:
        D = seg_seq(G)
        if len(D) < 3: continue
        lo, hi = extremes(G)
        b = best.setdefault(D, [lo, hi])
        b[0] = min(b[0], lo); b[1] = max(b[1], hi)
    bad = [D for D, (lo, hi) in best.items() if lo != PI(D) or hi != RHO(D)]
    print(f"{label}: {len(best)} segment sequences, mismatches: {len(bad)}", bad[:5], flush=True)
    return len(best), len(bad)

if __name__ == "__main__":
    # Part A: exhaustive, all trees n = 4..15 (networkx generator)
    tot = 0
    for n in range(4, 16):
        a, b = check_family(nx.nonisomorphic_trees(n), f"A exhaustive n={n}")
        assert b == 0; tot += a
    print("Part A total sequences:", tot)
    # Part B: for random D (k up to 7, long segments), generate EVERY D-tree from its own
    # series-reduced shapes (built from random Pruefer sequences, deduplicated up to isomorphism)
    random.seed(20261128)
    def reduced_shapes(k, tries=4000):
        reps = []
        for _ in range(tries):
            T = nx.from_prufer_sequence([random.randrange(k + 1) for _ in range(k - 1)]) if k >= 2 else nx.path_graph(2)
            if any(d == 2 for _, d in T.degree()): continue
            if not any(nx.is_isomorphic(T, R) for R in reps): reps.append(T)
        return reps
    sh = {k: reduced_shapes(k) for k in range(3, 8)}
    print("series-reduced shapes found (expect 1,2,2,4,5 for k=3..7):", {k: len(v) for k, v in sh.items()})
    cnt = bad = 0
    for trial in range(250):
        k = random.choice([3, 4, 5, 6, 7])
        D = sorted((random.randint(1, 3) if random.random() < 0.5 else random.randint(1, 35)) for _ in range(k))
        if k == 7: D = [D[0]] * 3 + D[3:]            # keep permutations manageable
        trees = []
        for S in sh[k]:
            E = list(S.edges())
            for perm in set(itertools.permutations(D)):
                G = nx.Graph(); nxt = k + 1
                for (u, v), L in zip(E, perm):
                    nodes = [u] + list(range(nxt, nxt + L - 1)) + [v]; nxt += L - 1
                    nx.add_path(G, nodes)
                trees.append(G)
        best_lo = min(extremes(G)[0] for G in trees); best_hi = max(extremes(G)[1] for G in trees)
        assert all(seg_seq(G) == tuple(sorted(D, reverse=True)) for G in trees[:3])
        cnt += 1
        if best_lo != PI(D) or best_hi != RHO(D):
            bad += 1; print("MISMATCH", D, best_lo, PI(D), best_hi, RHO(D))
    print(f"Part B: {cnt} random D (k<=7, segments up to 35), mismatches: {bad}")
