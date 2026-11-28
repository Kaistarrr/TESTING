"""arXiv:2611.27685 Conjecture: for every segment sequence D, the D-tree with minimum
remoteness is starlike or a (Delta,2)-D-tree, i.e. has <= 2 branch vertices.
Remoteness = max_v sigma(v)/(n-1); n is fixed by D, so compare max transmission (integers)."""
import sys, networkx as nx
from collections import defaultdict

def adjlist(T):
    return [list(T[v]) for v in range(T.number_of_nodes())]

def max_transmission(adj):
    n = len(adj); par = [-1]*n; order = [0]; par[0] = 0
    for v in order:
        for w in adj[v]:
            if par[w] == -1 and w != 0:
                par[w] = v; order.append(w)
    size = [1]*n
    for v in reversed(order[1:]): size[par[v]] += size[v]
    depth = [0]*n
    for v in order[1:]: depth[v] = depth[par[v]] + 1
    sig = [0]*n; sig[0] = sum(depth)
    for v in order[1:]: sig[v] = sig[par[v]] + n - 2*size[v]
    return max(sig)

def segment_sequence(adj):
    deg = [len(a) for a in adj]; n = len(adj)
    ends = [v for v in range(n) if deg[v] != 2]
    segs = []; seen = set()
    for u in ends:
        for w in adj[u]:
            prev, cur, L = u, w, 1
            while deg[cur] == 2:
                nxt = adj[cur][0] if adj[cur][0] != prev else adj[cur][1]
                prev, cur, L = cur, nxt, L+1
            key = (min(u, cur), max(u, cur), L, min(w, prev))
            if key not in seen:
                seen.add(key); segs.append(L)
    return tuple(sorted(segs, reverse=True)), sum(1 for d in deg if d >= 3)

def run(n):
    best = {}   # D -> [min sigma overall, min sigma among h<=2, example h, example tree edges]
    count = 0
    for T in nx.nonisomorphic_trees(n):
        count += 1
        adj = adjlist(T)
        D, h = segment_sequence(adj)
        assert sum(D) == n - 1
        s = max_transmission(adj)
        b = best.setdefault(D, [10**18, 10**18, None, None])
        if s < b[0]: b[0], b[2], b[3] = s, h, list(T.edges())
        if h <= 2 and s < b[1]: b[1] = s
    bad = [(D, v) for D, v in best.items() if v[1] > v[0]]
    return count, len(best), bad

if __name__ == "__main__":
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        c, nd, bad = run(n)
        print(f"n={n}: trees={c}, segment sequences={nd}, counterexamples={len(bad)}", flush=True)
        for D, v in bad[:5]:
            print("   COUNTEREX D=", D, "min sigma", v[0], "(h=%d)" % v[2], "best h<=2:", v[1], "edges", v[3], flush=True)
