"""Audit theorems of arXiv:2611.27685 by exhaustive enumeration of all trees on n vertices."""
import sys, networkx as nx
from collections import defaultdict
from tree import adjlist, segment_sequence

def transmissions(adj):
    n = len(adj); par = [-1]*n; par[0] = 0; order = [0]
    for v in order:
        for w in adj[v]:
            if par[w] == -1 and w != 0: par[w] = v; order.append(w)
    size = [1]*n
    for v in reversed(order[1:]): size[par[v]] += size[v]
    depth = [0]*n
    for v in order[1:]: depth[v] = depth[par[v]] + 1
    s = [0]*n; s[0] = sum(depth)
    for v in order[1:]: s[v] = s[par[v]] + n - 2*size[v]
    return s

def subdivide(edges_with_len):
    G = nx.Graph(); nxt = [max(max(a, b) for a, b, _ in edges_with_len) + 1]
    for a, b, L in edges_with_len:
        prev = a
        for _ in range(L - 1):
            G.add_edge(prev, nxt[0]); prev = nxt[0]; nxt[0] += 1
        G.add_edge(prev, b)
    return nx.convert_node_labels_to_integers(G)

def R(D):
    """Paper's R_o(D) (k odd) / R_e(D) (k even); vertex u_i = i; edge u_i u_j (i<j) gets length l_j."""
    k = len(D); l = {j + 1: D[j] for j in range(k)}
    E = []
    if k % 2 == 1:
        top = (k + 1) // 2
        for i in range(top): E.append((i, i + 1))                     # dominating path u0..u_top
        for i in range(1, (k - 1) // 2 + 1): E.append((i, k + 1 - i))  # leaf u_{k+1-i} at u_i
    else:
        top = k // 2
        for i in range(top): E.append((i, i + 1))                     # path u0..u_{k/2}
        for i in range(1, top): E.append((i, k + 1 - i))               # leaf u_{k+1-i} at u_i
        E.append((top - 1, top + 1))                                    # extra leaf: u_{k/2-1} has degree 4
    assert len(E) == k
    return subdivide([(a, b, l[max(a, b)]) for a, b in E])

def run(n):
    stats = defaultdict(int)
    best_rho = {}; best_pi = {}
    for T in nx.nonisomorphic_trees(n):
        adj = adjlist(T); D, h = segment_sequence(adj)
        if len(D) < 3: continue
        s = transmissions(adj); mx, mn = max(s), min(s)
        r = best_rho.setdefault(D, [-1, []])
        if mx > r[0]: best_rho[D] = [mx, [T]]
        elif mx == r[0]: r[1].append(T)
        p = best_pi.setdefault(D, [10**9, []])
        if mn < p[0]: best_pi[D] = [mn, [(T, h)]]
        elif mn == p[0]: p[1].append((T, h))
    issues = []
    for D, (mx, Ts) in best_rho.items():
        RD = R(D)
        assert segment_sequence(adjlist(RD))[0] == D, ("R(D) has wrong segment sequence", D)
        rmx = max(transmissions(adjlist(RD)))
        if len(Ts) > 1: issues.append(("rho-max NOT unique", D, mx, len(Ts), "R(D) value", rmx))
        if rmx != mx: issues.append(("R(D) NOT optimal", D, "best", mx, "R(D)", rmx))
        elif not any(nx.is_isomorphic(RD, T) for T in Ts): issues.append(("R(D) not among maximizers?", D))
        stats["rho"] += 1
    for D, (mn, Ts) in best_pi.items():
        if len(Ts) > 1 or Ts[0][1] != 1: issues.append(("pi-min not unique starlike", D, [h for _, h in Ts]))
        stats["pi"] += 1
    return stats, issues

if __name__ == "__main__":
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        st, iss = run(n)
        print(f"n={n}: segment sequences checked rho:{st['rho']} pi:{st['pi']}, issues: {len(iss)}", flush=True)
        for x in iss[:8]: print("   ", x, flush=True)
