"""Round 580b: are small K_k-free circulant colourings t-robust? (kill test for candidate A at k = 5)
For each n and connection set D (red iff |i-j| mod n in D), keep K_k-free ones (exact SAT check via clique search),
then ask the checker SAT: is there an extension of one new vertex after <= t flips that stays K_k-free?
A t-robust colouring on n << R(k)-1 vertices kills the idea that robustness carries size information. Exact."""
import itertools, sys
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def has_mono(n, red, k):
    # red: set of pairs (i<j); exhaustive clique search with simple pruning
    adj = {c: [set() for _ in range(n)] for c in (True, False)}
    for i in range(n):
        for j in range(i+1, n):
            c = (i, j) in red
            adj[c][i].add(j); adj[c][j].add(i)
    def ext(c, clique, cand):
        if len(clique) == k: return True
        for v in sorted(cand):
            if ext(c, clique + [v], {u for u in cand if u > v and u in adj[c][v]}): return True
        return False
    return any(ext(c, [v], {u for u in adj[c][v] if u > v}) for c in (True, False) for v in range(n))

def robust(n, red, k, t):
    pairs = [(i, j) for i in range(n) for j in range(i+1, n)]
    cp = IDPool()
    F = {p: cp.id(('f',) + p) for p in pairs}; Z = {i: cp.id(('z', i)) for i in range(n)}
    s = Cadical153()
    def lit(p, colour):  # pair p has 'colour' after flip
        return -F[p] if ((p in red) == colour) else F[p]
    for Q in itertools.combinations(range(n), k):
        prs = list(itertools.combinations(Q, 2))
        for c in (True, False): s.add_clause([-lit(p, c) for p in prs])
    for T in itertools.combinations(range(n), k-1):
        prs = list(itertools.combinations(T, 2))
        s.add_clause([-lit(p, True) for p in prs] + [-Z[i] for i in T])
        s.add_clause([-lit(p, False) for p in prs] + [Z[i] for i in T])
    s.append_formula(CardEnc.atmost(lits=list(F.values()), bound=t, top_id=cp.top, encoding=EncType.seqcounter).clauses)
    return not s.solve()

if __name__ == '__main__':
    k = int(sys.argv[1]); t = int(sys.argv[2]); ns = [int(x) for x in sys.argv[3].split(',')]
    for n in ns:
        half = n // 2
        seen = 0; good = 0; rob = []
        for mask in range(1 << half):
            D = {d+1 for d in range(half) if mask >> d & 1}
            Dfull = D | {n - d for d in D}
            red = {(i, j) for i in range(n) for j in range(i+1, n) if (j - i) % n in Dfull}
            if has_mono(n, red, k): continue
            good += 1
            if robust(n, red, k, t): rob.append(sorted(D))
        print(f"k={k} t={t} n={n}: K_k-free circulants {good}, {t}-robust {len(rob)}" + (f", e.g. D={rob[0]}" if rob else ""), flush=True)
