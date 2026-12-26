#!/usr/bin/env python3
"""Exact thresholds W(c): least N such that every 2-colouring of [1,N]
contains a monochromatic x,x+d,x+2d with d > c*x, c=p/q rational.
Backtracking with unit propagation on triples; colour of 1 fixed by symmetry."""
import sys
sys.setrecursionlimit(100000)

def find(p, q, N):
    triples = []
    for x in range(1, N + 1):
        for d in range((p * x) // q + 1, (N - x) // 2 + 1):
            triples.append((x, x + d, x + 2 * d))
    by = [[] for _ in range(N + 1)]
    for t in triples:
        for v in t:
            by[v].append(t)
    col = [-1] * (N + 1)
    nodes = [0]
    def propagate(stack):
        trail = []
        while stack:
            v = stack.pop()
            for t in by[v]:
                vals = [col[u] for u in t]
                if vals.count(-1) == 0:
                    if vals[0] == vals[1] == vals[2]:
                        for u in trail: col[u] = -1
                        return None
                elif vals.count(-1) == 1:
                    others = [z for z in vals if z != -1]
                    if others[0] == others[1]:
                        u = t[vals.index(-1)]
                        col[u] = 1 - others[0]; trail.append(u); stack.append(u)
        return trail
    def dfs():
        nodes[0] += 1
        v, best = -1, -1
        for u in range(1, N + 1):
            if col[u] == -1 and len(by[u]) > best:
                best, v = len(by[u]), u
        if v == -1:
            return True
        for cc in (0, 1):
            col[v] = cc
            trail = propagate([v])
            if trail is not None:
                if dfs(): return True
                for u in trail: col[u] = -1
            col[v] = -1
        return False
    col[1] = 0
    if propagate([1]) is None:
        return None, nodes[0], len(triples)
    ok = dfs()
    return (''.join(str(col[i]) for i in range(1, N + 1)) if ok else None), nodes[0], len(triples)

CASES = [(1,1,46),(3,2,61),(2,1,114),(5,2,138),(3,1,226)]
if __name__ == "__main__":
    for p,q,W in CASES:
        wit,nodes,nt = find(p,q,W-1)
        unsat,nodes2,nt2 = find(p,q,W)
        print(f"c={p}/{q} W={W} witness_N={W-1} triples={nt} nodes_sat={nodes} nodes_unsat={nodes2}")
        print(wit)
        assert wit is not None and unsat is None
    print("ALL PASS")
