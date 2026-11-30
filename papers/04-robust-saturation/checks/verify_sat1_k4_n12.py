#!/usr/bin/env python3
"""Independent checks of the 1-robust K_4-free colourings of K_12 found by robust_cegar_split.py (V=12, Delta=8).

Check A (brute force, no SAT): chi is K_4-free; and for every set F of at most t recoloured pairs such that chi xor F is
K_4-free, every one of the 2^12 colourings of the edges to a new vertex creates a monochromatic K_4, i.e. a red
triangle inside the red side or a blue triangle inside the blue side.  Run for t = 0, 1, 2 to get the robustness d.
Check B (SAT, Glucose 4, the encoding of verify_robustness.py): no K_4-free extension within distance t, t = 0, 1.
Also reports degrees and the automorphism group of each colouring.
"""
import itertools, time
import numpy as np
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher
from verify_robustness import kk_free, extendable_within

N, K = 12, 4
COLOURINGS = {
    'A (case (2,2))': [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (1, 4), (1, 5), (1, 6), (1, 9),
                       (1, 11), (2, 5), (2, 6), (2, 7), (2, 10), (2, 11), (3, 6), (3, 7), (3, 8), (3, 10), (3, 11),
                       (4, 7), (4, 8), (4, 9), (4, 11), (5, 8), (5, 9), (5, 11), (6, 10), (6, 11), (7, 10), (7, 11),
                       (8, 9), (8, 11), (9, 10)],
    'B (case (0,2))': [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (1, 4), (1, 6), (1, 10),
                       (1, 11), (2, 5), (2, 7), (2, 10), (2, 11), (3, 6), (3, 7), (3, 8), (3, 9), (3, 11), (4, 7),
                       (4, 8), (4, 9), (4, 11), (5, 8), (5, 10), (5, 11), (6, 10), (6, 11), (7, 9), (7, 11), (8, 9),
                       (8, 11), (9, 10)],
}
PAIRS = list(itertools.combinations(range(N), 2))
TRIPLES = list(itertools.combinations(range(N), 3))
Z = np.arange(1 << N, dtype=np.int64)           # bit i of z = 1: new vertex red to old vertex i


def mono_k4(red):
    return any(len({red[p] for p in itertools.combinations(Q, 2)}) == 1 for Q in itertools.combinations(range(N), K))


def saturated(red):
    """Every colouring z of the new vertex's edges creates a monochromatic K_4."""
    covered = np.zeros(1 << N, dtype=bool)
    for T in TRIPLES:
        cols = {red[p] for p in itertools.combinations(T, 2)}
        if len(cols) != 1:
            continue
        m = sum(1 << i for i in T)
        if cols == {True}:
            covered |= (Z & m) == m          # red triangle, new vertex red to all of it
        else:
            covered |= (Z & m) == 0          # blue triangle, new vertex blue to all of it
    return bool(covered.all())


def robust(red, t):
    checked = 0
    for r in range(t + 1):
        for F in itertools.combinations(PAIRS, r):
            red2 = dict(red)
            for p in F:
                red2[p] = not red2[p]
            if mono_k4(red2):
                continue
            checked += 1
            if not saturated(red2):
                return False, checked, F
    return True, checked, None


for name, rp in COLOURINGS.items():
    red = {p: (p in set(rp)) for p in PAIRS}
    G = nx.Graph(); G.add_nodes_from(range(N)); G.add_edges_from(rp)
    aut = sum(1 for _ in GraphMatcher(G, G).isomorphisms_iter())
    print(f"colouring {name}: {len(rp)} red pairs; red degrees {sorted(d for _, d in G.degree())}; "
          f"automorphisms {aut}")
    print(f"  K_4-free: {not mono_k4(red)} (brute force), {kk_free(N, red, K)} (verify_robustness.kk_free)")
    for t in (0, 1, 2):
        t0 = time.time(); ok, n, F = robust(red, t)
        print(f"  A, t={t}: {'robust' if ok else 'NOT robust, witness flips ' + str(F)}"
              f" ({n} K_4-free colourings within distance {t} checked, {time.time() - t0:.1f}s)")
    for t in (0, 1):
        print(f"  B, t={t}: K_4-free extension within distance {t}: {extendable_within(N, red, K, t)} (Glucose)")
