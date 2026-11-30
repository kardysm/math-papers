"""Round 583: is any saturated K_k-free 2-colouring on exactly (k-1)^2 vertices 1-robust?
Lemma 583A (PROVED, via the greedy argument of Damasdi et al., EJC 2021, Thm 1): a saturated K_k-free colouring on
(k-1)^2 vertices is a grid -- V = [k-1] x [k-1], rows blue K_{k-1}, columns red K_{k-1}; only the pairs in different
rows AND different columns are free. So sat_1(k) > (k-1)^2 iff no grid colouring is 1-robust.
Exact CEGAR (same as round580_robust.run) with the grid fixed; colour True = red."""
import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def run(k, t, maxit=200000, allowed='all'):
    m1 = k - 1; V = m1 * m1
    rc = lambda v: divmod(v, m1)
    pool = IDPool()
    X = {(i, j): pool.id(('x', i, j)) for i in range(V) for j in range(i + 1, V)}
    def x(i, j): return X[(min(i, j), max(i, j))]
    master = Cadical153()
    for (i, j) in X:
        (ri, ci), (rj, cj) = rc(i), rc(j)
        if ri == rj: master.add_clause([-X[(i, j)]])      # same row: blue
        elif ci == cj: master.add_clause([X[(i, j)]])     # same column: red
    for Q in itertools.combinations(range(V), k):
        prs = list(itertools.combinations(Q, 2))
        master.add_clause([-x(*p) for p in prs]); master.add_clause([x(*p) for p in prs])
    pairs = list(X.keys())
    it = 0
    while it < maxit:
        it += 1
        if not master.solve():
            return ('NONE', it, None)
        m = set(l for l in master.get_model() if l > 0)
        chi = {p: (X[p] in m) for p in pairs}
        cp = IDPool()
        F = {p: cp.id(('f',) + p) for p in pairs}
        Z = {i: cp.id(('z', i)) for i in range(V)}
        chk = Cadical153()
        def col_lits(p, colour):
            return -F[p] if chi[p] == colour else F[p]
        for Q in itertools.combinations(range(V), k):
            prs = list(itertools.combinations(Q, 2))
            for colour in (True, False):
                chk.add_clause([-col_lits(p, colour) for p in prs])
        for T in itertools.combinations(range(V), k - 1):
            prs = list(itertools.combinations(T, 2))
            chk.add_clause([-col_lits(p, True) for p in prs] + [-Z[i] for i in T])
            chk.add_clause([-col_lits(p, False) for p in prs] + [Z[i] for i in T])
        for p in pairs:
            (ri, ci), (rj, cj) = rc(p[0]), rc(p[1])
            kind = 'row' if ri == rj else ('col' if ci == cj else 'off')
            if allowed != 'all' and kind not in allowed.split('+'): chk.add_clause([-F[p]])
        card = CardEnc.atmost(lits=list(F.values()), bound=t, top_id=cp.top, encoding=EncType.seqcounter)
        chk.append_formula(card.clauses)
        if not chk.solve():
            return ('ROBUST', it, chi)
        cm = set(l for l in chk.get_model() if l > 0)
        flips = {p for p in pairs if F[p] in cm}
        z = {i: (Z[i] in cm) for i in range(V)}
        aux = []
        for Q in itertools.combinations(range(V), k):
            prs = list(itertools.combinations(Q, 2))
            for colour in (True, False):
                lits = [(x(*p) if (colour != (p in flips)) else -x(*p)) for p in prs]
                a = pool.id(('a', it, Q, colour)); aux.append(a)
                for l in lits: master.add_clause([-a, l])
        for T in itertools.combinations(range(V), k - 1):
            for colour in (True, False):
                if all(z[i] == colour for i in T):
                    prs = list(itertools.combinations(T, 2))
                    lits = [(x(*p) if (colour != (p in flips)) else -x(*p)) for p in prs]
                    a = pool.id(('b', it, T, colour)); aux.append(a)
                    for l in lits: master.add_clause([-a, l])
        master.add_clause(aux)
        chk.delete()
        if it % 200 == 0: print(f"  it={it}", flush=True)
    return ('TIMEOUT', it, None)

if __name__ == '__main__':
    k = int(sys.argv[1]); t = int(sys.argv[2]); allowed = sys.argv[3] if len(sys.argv) > 3 else 'all'
    t0 = time.time()
    res, it, chi = run(k, t, allowed=allowed)
    print(f"k={k} t={t} V={(k-1)**2} (grid) flips={allowed}: {res} after {it} CEGAR iterations ({time.time()-t0:.1f}s)", flush=True)
    if chi: print("red pairs:", sorted(p for p, c in chi.items() if c))
