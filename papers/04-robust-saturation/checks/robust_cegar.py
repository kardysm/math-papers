"""Round 580: t-robust saturated K_k-free 2-colourings (candidate A of the R579 independent brainstorm).
chi on V vertices is t-robust if NO K_k-free colouring on V+1 vertices agrees with chi on all but <= t old pairs.
Critical colourings (V = R(k)-1) are t-robust for every t. Question: what is the least V admitting a t-robust one?
If it is ~ (k-1)^2 + O(k) (far below R(k)-1), robustness carries no size information (kill criterion).
CEGAR: master SAT proposes chi; checker SAT looks for (<= t flips, new-vertex colours) giving a K_k-free extension;
each counterexample is added to the master as 'this extension must contain a monochromatic K_k'.
Exact (SAT); known answer: t = 0 is plain saturation, where the (k-1)x(k-1) grid exists (Prop 289A)."""
import itertools, sys, time
sys.path.insert(0, '../pylibs') if False else None
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def run(k, V, t, maxit=20000, verbose=False):
    pool = IDPool()
    X = {(i, j): pool.id(('x', i, j)) for i in range(V) for j in range(i + 1, V)}
    def x(i, j): return X[(min(i, j), max(i, j))]
    master = Cadical153()
    # chi K_k-free
    for Q in itertools.combinations(range(V), k):
        prs = list(itertools.combinations(Q, 2))
        master.add_clause([-x(*p) for p in prs]); master.add_clause([x(*p) for p in prs])
    # symmetry breaking: vertex 0's first edge red
    master.add_clause([x(0, 1)])
    pairs = list(X.keys())
    it = 0
    while it < maxit:
        it += 1
        if not master.solve():
            return ('NONE', it, None)
        m = set(l for l in master.get_model() if l > 0)
        chi = {p: (X[p] in m) for p in pairs}
        # checker: flips f_p (<= t), new vertex colours z_i, extension K_k-free
        cp = IDPool()
        F = {p: cp.id(('f',) + p) for p in pairs}
        Z = {i: cp.id(('z', i)) for i in range(V)}
        chk = Cadical153()
        # literal for "old pair p is red after flips": red iff chi xor f
        def red_lit_clauses(p):
            return F[p]  # handled inline below
        # K_k-free on old 4-sets: forbid all-red and all-blue
        def col_lits(p, colour):
            # returns literal meaning pair p has 'colour' after flip
            # red after flip <-> (chi and not f) or (not chi and f); since chi fixed: red <-> f if chi false, <-> not f if chi true
            if chi[p] == colour: return -F[p]
            else: return F[p]
        for Q in itertools.combinations(range(V), k):
            prs = list(itertools.combinations(Q, 2))
            for colour in (True, False):
                chk.add_clause([-col_lits(p, colour) for p in prs])
        for T in itertools.combinations(range(V), k - 1):
            prs = list(itertools.combinations(T, 2))
            chk.add_clause([-col_lits(p, True) for p in prs] + [-Z[i] for i in T])
            chk.add_clause([-col_lits(p, False) for p in prs] + [Z[i] for i in T])
        if t >= 0:
            card = CardEnc.atmost(lits=list(F.values()), bound=t, top_id=cp.top, encoding=EncType.seqcounter)
            chk.append_formula(card.clauses)
        if not chk.solve():
            return ('ROBUST', it, chi)
        cm = set(l for l in chk.get_model() if l > 0)
        flips = {p for p in pairs if F[p] in cm}
        z = {i: (Z[i] in cm) for i in range(V)}
        # master constraint: under these flips and z, chi must contain a mono K_k
        aux = []
        for Q in itertools.combinations(range(V), k):
            prs = list(itertools.combinations(Q, 2))
            for colour in (True, False):
                # pair p has colour after flip <-> x_p == colour xor (p in flips)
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
    return ('TIMEOUT', it, None)

if __name__ == '__main__':
    k = int(sys.argv[1]); t = int(sys.argv[2]); Vs = [int(v) for v in sys.argv[3].split(',')]
    for V in Vs:
        t0 = time.time()
        res, it, chi = run(k, V, t)
        print(f"k={k} t={t} V={V}: {res} after {it} CEGAR iterations ({time.time()-t0:.1f}s)", flush=True)
