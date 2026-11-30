"""Round 585: over ALL K_4-free colourings of the 3x3 grid (rows blue, columns red), count blocked row pairs
(flip blue->red creates a red K_4) and blocked column pairs (flip red->blue creates a blue K_4); flag saturated ones.
Output per colouring: S/n, (R) all rows blocked, (C) all columns blocked, #blocked rows, #blocked cols. Exact."""
if __name__ == "__main__":
    import itertools
    m=3; V=9; k=4
    rc=lambda v: divmod(v,m)
    pairs=[(i,j) for i in range(V) for j in range(i+1,V)]
    free=[p for p in pairs if rc(p[0])[0]!=rc(p[1])[0] and rc(p[0])[1]!=rc(p[1])[1]]
    quads=list(itertools.combinations(range(V),k)); triples=list(itertools.combinations(range(V),m))
    for mask in range(1<<len(free)):
        R=[[False]*V for _ in range(V)]
        for (i,j) in pairs:
            if rc(i)[1]==rc(j)[1]: R[i][j]=R[j][i]=True
        for b,(i,j) in enumerate(free):
            if mask>>b&1: R[i][j]=R[j][i]=True
        mono=lambda S,c: all(R[a][b]==c for a,b in itertools.combinations(S,2))
        if any(mono(Q,True) or mono(Q,False) for Q in quads): continue
        redT=[sum(1<<v for v in T) for T in triples if mono(T,True)]
        bluT=[sum(1<<v for v in T) for T in triples if mono(T,False)]
        sat=all(any(T&A==T for T in redT) or any(T&(511^A)==T for T in bluT) for A in range(512))
        # (R): row pair u,v: exists w,x (T) with T∪{u,v} red except uv  <=> flipping uv creates red K4
        def creates(u,v,c):
            others=[w for w in range(V) if w not in (u,v) and R[u][w]==c and R[v][w]==c]
            return any(R[a][b]==c for a,b in itertools.combinations(others,2))
        Rr=all(creates(u,v,True) for u,v in pairs if rc(u)[0]==rc(v)[0])
        Cc=all(creates(u,v,False) for u,v in pairs if rc(u)[1]==rc(v)[1])
        Rsome=sum(creates(u,v,True) for u,v in pairs if rc(u)[0]==rc(v)[0])
        Csome=sum(creates(u,v,False) for u,v in pairs if rc(u)[1]==rc(v)[1])
        print('S' if sat else 'n', 'R' if Rr else '-', 'C' if Cc else '-', Rsome, Csome)
