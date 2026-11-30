#!/usr/bin/env python3
r"""Exact certificate for the local lemmas of the paper
"Polynomials with zeros within 45 degrees of the negative axis have convex coefficient ratios".

Setting.  For a positive sequence p_0..p_d put rho_0 = 0 and rho_j = p_{j-1}/p_j (1 <= j <= d).
Multiplying the polynomial by a factor acts on ratios by
    t + r            : rho'_j = rho_j (rho_{j-1} + r) / (rho_j + r)
    t^2 + s t + q    : rho'_j = rho_j (q + s rho_{j-1} + rho_{j-2} rho_{j-1}) / (q + s rho_j + rho_{j-1} rho_j)
(rho_{<=0} = 0).  Local lemma at index m: if rho is convex, non-decreasing and >= 0 on a window of
indices ending at m+1, then  T_m := rho'_{m+1} - 2 rho'_m + rho'_{m-1} >= 0.

Method.  The window hypotheses define a pointed polyhedral cone in R^w.  We enumerate its extreme
rays exactly, write rho = sum_i lambda_i ray_i (lambda_i >= 0), clear the (positive) denominators of
T_m, and check that every coefficient of the resulting polynomial in (lambda, r) resp. (lambda, s) is
>= 0.  For the quadratic factor we write q = s^2 (1/4 + v), 0 <= v <= 1/4 (complex zeros within 45
degrees; v < 0 would be real zeros, already covered by two linear factors), and check the
coefficients' Bernstein coefficients in v on [0, 1/4].  Non-negativity of all coefficients implies
T_m >= 0 on the cone.  Windows with m >= m0 (all indices >= 1) carry the same constraints for every m,
so one interior window suffices; bottom windows (where rho_0 = 0 enters) are checked one by one.

Negative controls: the quadratic with v up to 1/2 (zeros up to 60 degrees), and dropping the
convexity hypothesis at one index, must produce negative coefficients.
"""
import itertools, sys
import sympy as sp

def extreme_rays(A):
    """Extreme rays of the pointed cone {x : A x >= 0}, exact."""
    A = sp.Matrix(A); n = A.shape[1]; rays = []
    for rows in itertools.combinations(range(A.shape[0]), n - 1):
        M = A.extract(list(rows), list(range(n)))
        if M.rank() != n - 1:
            continue
        v = M.nullspace()[0]
        for cand in (v, -v):
            if all(x >= 0 for x in (A * cand)):
                g = max(abs(t) for t in cand)
                c = (cand / g).applyfunc(sp.nsimplify)
                if not any(c == rr for rr in rays):
                    rays.append(c)
    return rays

def window_cone(m, width, drop=None):
    """Indices m-width..m+1; free indices are those >= 1.  Constraints: convexity at every
    interior index of the window (except `drop`), monotone, non-negative."""
    idx = list(range(m - width, m + 2)); free = [i for i in idx if i >= 1]; n = len(free)
    def row(co):
        r = [0] * n
        for i, c in co.items():
            if i in free: r[free.index(i)] += c
        return r
    cons = []
    for j in idx[1:-1]:
        if j >= 1 and j != drop:
            cons.append(row({j + 1: 1, j: -2, j - 1: 1}))
    for k in idx[:-1]:
        if k + 1 >= 1:
            cons.append(row({k + 1: 1, k: -1}))
    for i in range(n):
        r = [0] * n; r[i] = 1; cons.append(r)
    cons = [c for c in cons if any(c)]
    return idx, free, extreme_rays(cons)

def certificate(kind, m, drop=None, vmax=sp.Rational(1, 4)):
    width = 3 if kind == "lin" else 4
    idx, free, rays = window_cone(m, width, drop)
    lam = sp.symbols(f"l0:{len(rays)}", nonnegative=True)
    rho = {i: (sum(lam[t] * rays[t][free.index(i)] for t in range(len(rays))) if i in free else sp.Integer(0))
           for i in range(m - width - 2, m + 2)}
    r, s, v = sp.symbols("r s v", nonnegative=True)
    q = s ** 2 * (sp.Rational(1, 4) + v)
    def frac(j):
        if j <= 0:
            return sp.Integer(0), sp.Integer(1)
        if kind == "lin":
            return rho[j] * (rho[j - 1] + r), rho[j] + r
        return rho[j] * (q + s * rho[j - 1] + rho[j - 2] * rho[j - 1]), q + s * rho[j] + rho[j - 1] * rho[j]
    (n1, d1), (n0, d0), (nm, dm) = frac(m + 1), frac(m), frac(m - 1)
    num = sp.expand(n1 * d0 * dm + nm * d1 * d0 - 2 * n0 * d1 * dm)
    gens = list(lam) + ([r] if kind == "lin" else [s])
    P = sp.Poly(num, *gens)
    coeffs = []
    for _, c in P.terms():
        if kind == "lin":
            coeffs.append(c)
        else:
            c = sp.expand(c)
            deg = sp.degree(c, v) if c.has(v) else 0
            t = sp.Symbol("t")
            ct = sp.Poly(sp.expand(c.subs(v, vmax * t)), t)
            a = [ct.coeff_monomial(t ** i) for i in range(deg + 1)]
            # Bernstein coefficients of sum a_i t^i on [0,1]
            coeffs += [sum(sp.binomial(k, i) / sp.binomial(deg, i) * a[i] for i in range(k + 1)) for k in range(deg + 1)]
    neg = sum(1 for c in coeffs if c < 0)
    return len(rays), len(coeffs), neg

if __name__ == "__main__":
    ok = True
    print("(1) linear factor t + r  [hand proof in the paper; certificate as a cross-check]")
    for m in (1, 2, 3, 6):
        nr, nc, ng = certificate("lin", m); ok &= ng == 0
        print(f"    m={m}: {nr} extreme rays, {nc} coefficients, {ng} negative", flush=True)
    print("(2) quadratic factor t^2 + s t + s^2 (1/4 + v), 0 <= v <= 1/4")
    for m in (1, 2, 3, 4, 5, 8):
        nr, nc, ng = certificate("quad", m); ok &= ng == 0
        print(f"    m={m}: {nr} extreme rays, {nc} Bernstein coefficients, {ng} negative", flush=True)
    print("(3) negative controls (must have negatives)")
    c1 = certificate("quad", 8, vmax=sp.Rational(1, 2))[2]
    c2 = certificate("lin", 6, drop=6)[2]
    c3 = certificate("quad", 8, drop=7)[2]
    print(f"    quadratic up to 60 degrees: {c1};  linear without convexity at m: {c2};  quadratic without convexity at m-1: {c3}")
    controls = c1 > 0 and c2 > 0 and c3 > 0
    print("CERTIFICATE VERIFIED" if ok and controls else "FAILURE")
    sys.exit(0 if ok and controls else 1)
