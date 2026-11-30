#!/usr/bin/env python3
"""Exact certificate: multiplication by ANY ratio-convex cubic b preserves ratio-convexity.

Same method as sector_certificate.py: the window of a's ratios (indices m-5..m+1, convex, non-decreasing,
>= 0, rho_0 = 0) is a polyhedral cone with extreme rays; b's ratios (rho^b_1..rho^b_3, convex with rho^b_0 = 0,
b_3 = 1) form a second cone.  The cleared numerator of rho'_{m+1} - 2 rho'_m + rho'_{m-1} is a polynomial in
the two families of ray weights; we check that every coefficient is >= 0.  For m >= 6 all window indices are
>= 1 and the constraints do not depend on m, so m = 1..6 cover every window (m = 9 is a cross-check).
Top windows follow by the limiting argument of the paper (Lemma 4.1).
Output per window: (a-rays, b-rays, number of coefficients, number negative, seconds).
"""
import sys, itertools, time
import sympy as sp
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sector_certificate import extreme_rays, window_cone

def run(m, qdeg=3, width=5):
    idx, free, rays = window_cone(m, width)
    lam = sp.symbols(f"l0:{len(rays)}", nonnegative=True)
    rho = {i: (sum(lam[t]*rays[t][free.index(i)] for t in range(len(rays))) if i in free else sp.Integer(0))
           for i in range(m-width-qdeg-1, m+2)}
    # b via its own ratio cone: rho^b_1..rho^b_q convex nondecreasing, rho^b_0=0
    _, freeb, raysb = window_cone(qdeg-1, qdeg-1)  # indices 0..q
    mu = sp.symbols(f"u0:{len(raysb)}", nonnegative=True)
    rb = {i: sum(mu[t]*raysb[t][freeb.index(i)] for t in range(len(raysb))) for i in freeb}
    b = [None]*(qdeg+1); b[qdeg] = sp.Integer(1)
    for i in range(qdeg, 0, -1): b[i-1] = b[i]*rb[i]
    def ca(j):  # c_j / a_j
        if j < 0: return sp.Integer(0)
        tot = sp.Integer(0); prod = sp.Integer(1)
        for i in range(qdeg+1):
            if i > 0:
                if j-i+1 <= 0: break
                prod = prod*rho[j-i+1]
            tot += b[i]*prod
        return tot
    def frac(j):
        if j <= 0: return sp.Integer(0), sp.Integer(1)
        return rho[j]*ca(j-1), ca(j)
    (n1,d1),(n0,d0),(nm,dm) = frac(m+1), frac(m), frac(m-1)
    t0=time.time()
    num = sp.expand(n1*d0*dm + nm*d1*d0 - 2*n0*d1*dm)
    P = sp.Poly(num, *(list(lam)+list(mu)))
    neg = [(mo,c) for mo,c in P.terms() if c < 0]
    return len(rays), len(raysb), len(P.terms()), len(neg), time.time()-t0

if __name__ == "__main__":
    for m in [int(x) for x in sys.argv[1:]] or [1,2,3,4,5,6,9]:
        print("m=",m, run(m), flush=True)
