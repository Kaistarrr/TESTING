"""Targeted search for arXiv:2611.27685 conjecture via series-reduced shapes.
A D-tree = series-reduced tree shape with k edges + an assignment of the lengths in D to edges."""
import itertools, networkx as nx
from sympy.utilities.iterables import multiset_permutations
from functools import lru_cache

@lru_cache(None)
def shapes(k):
    """series-reduced trees with k edges (no degree-2 vertex), as (edge list, degrees)."""
    if k == 1:
        return (((0, 1),),)
    out = []
    for T in nx.nonisomorphic_trees(k + 1):
        if all(d != 2 for _, d in T.degree()):
            out.append(tuple(T.edges()))
    return tuple(out)

def max_sigma(edges, lengths, nnodes):
    adj = [[] for _ in range(nnodes)]
    for (a, b), L in zip(edges, lengths):
        adj[a].append((b, L)); adj[b].append((a, L))
    best = -1
    for v in range(nnodes):
        if len(adj[v]) != 1:
            continue                      # maximum transmission is attained at a leaf
        dist = {v: 0}; stack = [v]; s = 0
        while stack:
            x = stack.pop()
            for y, L in adj[x]:
                if y not in dist:
                    dist[y] = dist[x] + L
                    s += dist[y] + (L - 1) * dist[x] + L * (L - 1) // 2
                    stack.append(y)
        best = max(best, s)
    return best

def nbranch(edges, nnodes):
    deg = [0] * nnodes
    for a, b in edges: deg[a] += 1; deg[b] += 1
    return sum(1 for d in deg if d >= 3)

def analyse(D):
    """return (min sigma over all D-trees, min over h<=2, min over h>=3, argmin info)"""
    k = len(D)
    res = {"all": None, "le2": None, "ge3": None, "arg": None}
    for edges in shapes(k):
        nn = k + 1; h = nbranch(edges, nn)
        for perm in multiset_permutations(list(D)):
            s = max_sigma(edges, perm, nn)
            if res["all"] is None or s < res["all"]:
                res["all"], res["arg"] = s, (h, edges, perm)
            key = "le2" if h <= 2 else "ge3"
            if res[key] is None or s < res[key]:
                res[key] = s
    return res
