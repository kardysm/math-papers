#!/usr/bin/env python3
"""Symmetry-broken CEGAR for t-robust K_k-free colourings (same method as robust_cegar.py).

WLOG (colour swap and relabelling preserve K_k-freeness and robustness) vertex 0 attains the maximum monochromatic
degree Delta over all vertices and both colours, the colour is red, and its red neighbours are 1..Delta.  So:
  x(0,j) red for 1 <= j <= Delta, blue for j > Delta;  every vertex has red degree <= Delta and blue degree <= Delta.
Delta ranges over ceil((V-1)/2) .. R(k-1,k)-1 (a red neighbourhood has no red K_{k-1} and no blue K_k).
Run one (V, Delta) case per process.  Output: ROBUST (with the colouring) or NONE.
Usage: python3 robust_cegar_sb.py k t V Delta
"""
import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def run(k, V, t, Delta, maxit=10**7):
    pool = IDPool()
    X = {(i, j): pool.id(('x', i, j)) for i in range(V) for j in range(i + 1, V)}
    def x(i, j): return X[(min(i, j), max(i, j))]
    master = Cadical153()
    for Q in itertools.combinations(range(V), k):
        prs = list(itertools.combinations(Q, 2))
        master.add_clause([-x(*p) for p in prs]); master.add_clause([x(*p) for p in prs])
    for j in range(1, V):
        master.add_clause([x(0, j)] if j <= Delta else [-x(0, j)])
    top = pool.top
    for v in range(V):
        lits = [x(v, w) for w in range(V) if w != v]
        for L in (lits, [-l for l in lits]):
            enc = CardEnc.atmost(lits=L, bound=Delta, top_id=top, encoding=EncType.seqcounter)
            top = max(top, enc.nv); master.append_formula(enc.clauses)
    pool.occupy(pool.top + 1, top)
    pairs = list(X.keys()); it = 0
    while it < maxit:
        it += 1
        if not master.solve():
            return 'NONE', it, None
        m = set(l for l in master.get_model() if l > 0)
        chi = {p: (X[p] in m) for p in pairs}
        cp = IDPool()
        F = {p: cp.id(('f',) + p) for p in pairs}; Z = {i: cp.id(('z', i)) for i in range(V)}
        chk = Cadical153()
        def col(p, c): return -F[p] if chi[p] == c else F[p]
        for Q in itertools.combinations(range(V), k):
            prs = list(itertools.combinations(Q, 2))
            for c in (True, False): chk.add_clause([-col(p, c) for p in prs])
        for T in itertools.combinations(range(V), k - 1):
            prs = list(itertools.combinations(T, 2))
            chk.add_clause([-col(p, True) for p in prs] + [-Z[i] for i in T])
            chk.add_clause([-col(p, False) for p in prs] + [Z[i] for i in T])
        chk.append_formula(CardEnc.atmost(lits=list(F.values()), bound=t, top_id=cp.top, encoding=EncType.seqcounter).clauses)
        if not chk.solve():
            return 'ROBUST', it, chi
        cm = set(l for l in chk.get_model() if l > 0)
        flips = {p for p in pairs if F[p] in cm}; z = {i: (Z[i] in cm) for i in range(V)}
        aux = []
        for Q in itertools.combinations(range(V), k):
            prs = list(itertools.combinations(Q, 2))
            for c in (True, False):
                a = pool.id(('a', it, Q, c)); aux.append(a)
                for p in prs: master.add_clause([-a, x(*p) if (c != (p in flips)) else -x(*p)])
        for T in itertools.combinations(range(V), k - 1):
            for c in (True, False):
                if all(z[i] == c for i in T):
                    prs = list(itertools.combinations(T, 2))
                    a = pool.id(('b', it, T, c)); aux.append(a)
                    for p in prs: master.add_clause([-a, x(*p) if (c != (p in flips)) else -x(*p)])
        master.add_clause(aux); chk.delete()
    return 'TIMEOUT', it, None

if __name__ == '__main__':
    k, t, V, D = (int(a) for a in sys.argv[1:5])
    t0 = time.time(); res, it, chi = run(k, V, t, D)
    print(f"k={k} t={t} V={V} Delta={D}: {res} after {it} CEGAR iterations ({time.time()-t0:.1f}s)", flush=True)
    if chi: print("red pairs:", sorted(p for p, c in chi.items() if c), flush=True)
