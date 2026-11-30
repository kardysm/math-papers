import numpy as np, itertools
n=9; m=3
pairs=list(itertools.combinations(range(n),2)); pid={p:i for i,p in enumerate(pairs)}
row=lambda v:v//3; col=lambda v:v%3
fixed={}; free=[]
for (u,v) in pairs:
    if row(u)==row(v): fixed[pid[u,v]]=1      # blue
    elif col(u)==col(v): fixed[pid[u,v]]=0    # red
    else: free.append(pid[u,v])
assert len(free)==18
N=1<<18
C=np.zeros((N,36),dtype=np.uint8)
for i,v in fixed.items(): C[:,i]=v
idx=np.arange(N)
for b,p in enumerate(free): C[:,p]=(idx>>b)&1
tris=list(itertools.combinations(range(n),3)); quads=list(itertools.combinations(range(n),4))
def tri_cols(C):
    B=np.stack([C[:,pid[a,b]]&C[:,pid[a,c]]&C[:,pid[b,c]] for a,b,c in tris],1)
    R=np.stack([(1-C[:,pid[a,b]])&(1-C[:,pid[a,c]])&(1-C[:,pid[b,c]]) for a,b,c in tris],1)
    return B,R
def k4free(C):
    bad=np.zeros(len(C),bool)
    for q in quads:
        es=[pid[e] for e in itertools.combinations(q,2)]
        s=C[:,es].sum(1); bad|=(s==6)|(s==0)
    return ~bad
# superset matrix: M[T,S]=1 if triangle T subset of S (S = set of vertices BLUE to new vertex x)
tmask=np.array([sum(1<<v for v in t) for t in tris])
S=np.arange(512)
Msup=((tmask[:,None] & ~S[None,:])==0).astype(np.float32)      # T ⊆ S
Mcomp=((tmask[:,None] & S[None,:])==0).astype(np.float32)      # T ⊆ complement(S)
def saturated(C):
    B,R=tri_cols(C)
    cov=(B.astype(np.float32)@Msup>0)|(R.astype(np.float32)@Mcomp>0)
    return cov.all(1)
ok=k4free(C)
Cf=C[ok]; print("K4-free grid colourings:",len(Cf))
sat=np.zeros(len(Cf),bool)
for s in range(0,len(Cf),20000): sat[s:s+20000]=saturated(Cf[s:s+20000])
Cs=Cf[sat]; print("saturated:",len(Cs))
robust=0
for c in Cs:
    flips=np.repeat(c[None,:],36,0); flips[np.arange(36),np.arange(36)]^=1
    kf=k4free(flips)
    if kf.any() and not saturated(flips[kf]).all(): continue
    robust+=1
print("1-robust among saturated grids:",robust)
