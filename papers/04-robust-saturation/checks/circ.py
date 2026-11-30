import itertools
from pysat.solvers import Cadical153
def circ(n,D):
    S=set(d%n for d in D)|set((-d)%n for d in D)
    return lambda u,v: 1 if (v-u)%n in S else 0   # 1=red
def cliques(n,col,c,k):
    out=[]
    def ext(cl,cand):
        if len(cl)==k: out.append(tuple(cl)); return
        for i,v in enumerate(cand):
            ext(cl+[v],[w for w in cand[i+1:] if col(v,w)==c])
    ext([],list(range(n))); return out
def check(n,D,k=5):
    col=circ(n,D)
    r=cliques(n,col,1,k); b=cliques(n,col,0,k)
    print(f"n={n} D={D}: red K{k}: {len(r)}, blue K{k}: {len(b)}",end="; ")
    # extension x: var v+1 true = edge x-v red. Need no red K_{k-1} among red-nbrs and no blue K_{k-1} among blue-nbrs
    s=Cadical153()
    for cl in cliques(n,col,1,k-1): s.add_clause([-(v+1) for v in cl])
    for cl in cliques(n,col,0,k-1): s.add_clause([(v+1) for v in cl])
    ext=s.solve(); print("K5-free one-vertex extension exists:",ext,"-> saturated:",not ext)
check(29,[1,4,5,6,7,9,13])
check(28,[1,2,4,5,7,8,9])
