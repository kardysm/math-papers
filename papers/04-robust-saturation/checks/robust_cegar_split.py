#!/usr/bin/env python3
"""robust_cegar_sb.py with a finer case split, for the slow cases V = 11, 12 of sat_1(4).

Same normalisation as robust_cegar_sb.py: vertex 0 attains the maximum monochromatic degree Delta, in red, with red
neighbourhood N_r = {1..Delta} and blue neighbourhood N_b = {Delta+1..V-1}; every monochromatic degree is <= Delta.
The permutations of N_r and of N_b keep this normalisation, so we may also fix
  - the red graph inside N_r to one representative of each isomorphism class, and
  - the blue graph inside N_b to one representative of each isomorphism class.
Inside N_r there is no red K_{k-1} and no blue K_k (with vertex 0 they would give a red K_k, resp. a blue K_k), so the
red graph there is K_{k-1}-free with independence number < k. The same holds for the blue graph inside N_b.
Each pair of classes is an independent CEGAR run (same master/checker as robust_cegar_sb.py, plus unit clauses).
(V, Delta) is NONE iff every pair is NONE.

Usage: python3 robust_cegar_split.py k t V Delta [workers]
"""
import itertools, sys, time
from multiprocessing import Pool
import networkx as nx
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool


def has_clique(G, nodes, r):
    return any(all(G.has_edge(a, b) for a, b in itertools.combinations(c, 2)) for c in itertools.combinations(nodes, r))


def has_indep(G, nodes, r):
    return any(not any(G.has_edge(a, b) for a, b in itertools.combinations(c, 2)) for c in itertools.combinations(nodes, r))


def classes(m, k):
    """Isomorphism classes of graphs on m vertices with no K_{k-1} and no independent set of size k."""
    reps = [nx.empty_graph(0)]
    for n in range(1, m + 1):
        new, buckets = [], {}
        for G in reps:
            old = list(range(n - 1))
            for r in range(n):
                for S in itertools.combinations(old, r):
                    T = [v for v in old if v not in S]
                    if has_clique(G, S, k - 2) or has_indep(G, T, k - 1):
                        continue
                    H = G.copy(); H.add_node(n - 1); H.add_edges_from((n - 1, s) for s in S)
                    key = (tuple(sorted(d for _, d in H.degree())), sum(nx.triangles(H).values()))
                    if any(nx.is_isomorphic(H, X) for X in buckets.get(key, [])):
                        continue
                    buckets.setdefault(key, []).append(H); new.append(H)
        reps = new
    return reps


def run(k, V, t, Delta, fixed, maxit=10**7):
    pool = IDPool()
    X = {(i, j): pool.id(('x', i, j)) for i in range(V) for j in range(i + 1, V)}
    def x(i, j): return X[(min(i, j), max(i, j))]
    master = Cadical153()
    for Q in itertools.combinations(range(V), k):
        prs = list(itertools.combinations(Q, 2))
        master.add_clause([-x(*p) for p in prs]); master.add_clause([x(*p) for p in prs])
    for j in range(1, V):
        master.add_clause([x(0, j)] if j <= Delta else [-x(0, j)])
    for (i, j), red in fixed.items():
        master.add_clause([x(i, j)] if red else [-x(i, j)])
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


def job(args):
    k, t, V, D, a, b, fixed = args
    t0 = time.time(); res, it, chi = run(k, V, t, D, fixed)
    return a, b, res, it, time.time() - t0, chi


if __name__ == '__main__':
    k, t, V, D = (int(s) for s in sys.argv[1:5])
    workers = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    Gr, Gb = classes(D, k), classes(V - 1 - D, k)
    Gr = [G for G in Gr if max((d for _, d in G.degree()), default=0) <= D - 1]
    jobs = []
    for a, G in enumerate(Gr):
        for b, H in enumerate(Gb):
            fixed = {}
            for i, j in itertools.combinations(range(D), 2):            # N_r = 1..D, red edges of G
                fixed[(i + 1, j + 1)] = G.has_edge(i, j)
            m = V - 1 - D
            for i, j in itertools.combinations(range(m), 2):            # N_b = D+1..V-1, blue edges of H
                fixed[(D + 1 + i, D + 1 + j)] = not H.has_edge(i, j)
            jobs.append((k, t, V, D, a, b, fixed))
    print(f"k={k} t={t} V={V} Delta={D}: {len(Gr)} classes in N_r x {len(Gb)} in N_b = {len(jobs)} cases", flush=True)
    t0 = time.time(); worst = 'NONE'; total_it = 0
    with Pool(workers) as p:
        for a, b, res, it, dt, chi in p.imap_unordered(job, jobs):
            total_it += it
            print(f"  case ({a},{b}): {res} after {it} iterations ({dt:.1f}s)", flush=True)
            if res != 'NONE':
                worst = res
                if chi: print("  red pairs:", sorted(q for q, c in chi.items() if c), flush=True)
    print(f"k={k} t={t} V={V} Delta={D}: {worst} over all {len(jobs)} cases, {total_it} CEGAR iterations "
          f"({time.time() - t0:.1f}s wall)", flush=True)
