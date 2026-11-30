"""Round 583 addendum: enumerate all saturated K_4-free colourings of the fixed 3x3 grid (rows blue, columns red; 18 free pairs). Exact, brute force."""
if __name__ == "__main__":
    import itertools
    m=3; V=9; k=4
    rc=lambda v: divmod(v,m)
    pairs=[(i,j) for i in range(V) for j in range(i+1,V)]
    free=[p for p in pairs if rc(p[0])[0]!=rc(p[1])[0] and rc(p[0])[1]!=rc(p[1])[1]]
    quads=list(itertools.combinations(range(V),k)); triples=list(itertools.combinations(range(V),m))
    res=[]
    for mask in range(1<<len(free)):
        red=set()
        for p in pairs:
            if rc(p[0])[1]==rc(p[1])[1]: red.add(p)
        for b,p in enumerate(free):
            if mask>>b&1: red.add(p)
        R=[[False]*V for _ in range(V)]
        for (i,j) in red: R[i][j]=R[j][i]=True
        def mono(S,c): return all(R[a][b]==c for a,b in itertools.combinations(S,2))
        if any(mono(Q,True) or mono(Q,False) for Q in quads): continue
        redT=[sum(1<<v for v in T) for T in triples if mono(T,True)]
        bluT=[sum(1<<v for v in T) for T in triples if mono(T,False)]
        sat=True
        for A in range(1<<V):
            B=((1<<V)-1)^A
            if not any(T&A==T for T in redT) and not any(T&B==T for T in bluT): sat=False;break
        if sat: res.append((mask,len(redT),len(bluT)))
    print(len(res))
    from collections import Counter
    print(Counter((bin(m_).count('1'),r,b) for m_,r,b in res))
