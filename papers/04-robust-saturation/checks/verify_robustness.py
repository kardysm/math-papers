#!/usr/bin/env python3
"""Independent check of the robustness d(chi) of named circulant colourings.

chi on Z_n: pair {i,j} red iff (j-i) mod n lies in D or in n-D.  chi is t-robust if chi is K_k-free
(no monochromatic K_k) and no K_k-free colouring on n+1 vertices agrees with chi on all but <= t old pairs.
d(chi) is the largest t for which chi is t-robust.  We compute d by increasing t until a K_k-free
extension within distance t exists (SAT, Glucose 4; the original search used CaDiCaL).
K_k-freeness is checked by brute force over all k-subsets.
"""
import itertools, sys, time
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def colouring(n, D):
    Df = set(D) | {n - d for d in D}
    return {(i, j): ((j - i) % n in Df) for i in range(n) for j in range(i + 1, n)}

def kk_free(n, red, k):
    for Q in itertools.combinations(range(n), k):
        cols = {red[p] for p in itertools.combinations(Q, 2)}
        if len(cols) == 1:
            return False
    return True

def extendable_within(n, red, k, t):
    """Is there a set F of <= t flips and colours z of a new vertex giving a K_k-free colouring on n+1 vertices?"""
    pool = IDPool(); pairs = list(red)
    F = {p: pool.id(('f', p)) for p in pairs}; Z = {i: pool.id(('z', i)) for i in range(n)}
    s = Glucose4()
    def has(p, c):            # literal: after flips, pair p has colour c (True = red)
        return -F[p] if red[p] == c else F[p]
    for Q in itertools.combinations(range(n), k):
        prs = list(itertools.combinations(Q, 2))
        for c in (True, False):
            s.add_clause([-has(p, c) for p in prs])
    for T in itertools.combinations(range(n), k - 1):
        prs = list(itertools.combinations(T, 2))
        s.add_clause([-has(p, True) for p in prs] + [-Z[i] for i in T])     # new vertex red to all of T + red K_{k-1}
        s.add_clause([-has(p, False) for p in prs] + [Z[i] for i in T])     # new vertex blue to all of T + blue K_{k-1}
    s.append_formula(CardEnc.atmost(lits=list(F.values()), bound=t, top_id=pool.top, encoding=EncType.seqcounter).clauses)
    res = s.solve(); s.delete()
    return res

def robustness(n, D, k, tmax):
    red = colouring(n, D)
    if not kk_free(n, red, k):
        return None
    for t in range(0, tmax + 1):
        if extendable_within(n, red, k, t):
            return t - 1          # t-1 robust, not t-robust (t-1 = -1 means not even saturated)
    return f">={tmax}"

if __name__ == "__main__":
    cases = [(4, 13, [1, 2, 4], 3), (5, 22, [2, 4, 5, 6, 7, 9], 3), (5, 26, [2, 3, 4, 6, 7, 9, 10, 11], 4),
             (5, 28, [1, 2, 4, 5, 7, 8, 9], 7), (5, 29, [1, 4, 5, 6, 7, 9, 13], 8)]
    for k, n, D, tmax in cases:
        t0 = time.time()
        d = robustness(n, D, k, tmax)
        print(f"k={k} n={n} D={D}: K_k-free and robustness d = {d}   ({time.time()-t0:.1f}s)", flush=True)
