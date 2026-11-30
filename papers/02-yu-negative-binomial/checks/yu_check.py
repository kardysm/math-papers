#!/usr/bin/env python3
"""Exact-arithmetic checks for the paper "Convolution powers of a log-concave sequence are
log-concave relative to the negative binomial".

Checks, over random log-concave sequences a (a_0 = 1, ratios rho_m = a_m/a_{m-1} non-increasing,
several shapes including finite support) and integers N, j:
  (T1) psi_j(N)^2 >= psi_{j-1}(N) psi_{j+1}(N)
  (T2) psi_{j+1}(N+1) psi_j(N) >= psi_{j+1}(N) psi_j(N+1)
  (T3) psi_j(N)^2 >= psi_j(N-1) psi_j(N+1)
  (LA) Lemma A: q^N_j is a probability law and psi_{j+1}/psi_j = sum_k rho_{k+1} q^N_j(k)
  (LB) Lemma B: q^N_{j+1} >=_lr q^N_j and q^{N+1}_j <=_lr q^N_j
  (LC) Lemma C: psi_j(N+1)/psi_j(N) = sum_k gamma(k) q^N_j(k), gamma non-decreasing (full support)
and two counterexamples: real N (B_3(3/2) = -1/16 for A = 1+z) and non-identical summands
(f_i = p^i, g_i = q^i). A non-log-concave control must break (T1).
psi_j(N) = B_j(N)/C(N+j-1,j), B_j(N) = [z^j] A(z)^N.  All arithmetic is exact (Fractions).
"""
import random, sys
from fractions import Fraction as F
from math import comb

def conv(x, y, J):
    z = [F(0)] * (J + 1)
    for i, xi in enumerate(x[:J + 1]):
        if xi == 0:
            continue
        for k, yk in enumerate(y[:J + 1 - i]):
            z[i + k] += xi * yk
    return z

def powers(a, Nmax, J):
    B = [[F(1)] + [F(0)] * J]
    for _ in range(Nmax):
        B.append(conv(B[-1], a, J))
    return B

def rand_lc(J, rng):
    kind = rng.choice(['smooth', 'drop', 'plateau', 'finite', 'tiny', 'big', 'geometric'])
    r = F(rng.randint(1, 40), rng.randint(1, 10)); rhos = []
    cut = rng.randint(2, 8)
    for m in range(1, J + 3):
        if kind == 'smooth': r = r * F(rng.randint(70, 100), 100)
        elif kind == 'drop': r = r if rng.random() < 0.7 else r * F(rng.randint(1, 30), 100)
        elif kind == 'plateau': r = r if rng.random() < 0.9 else r * F(1, 2)
        elif kind == 'finite': r = r * F(rng.randint(50, 100), 100) if m < cut else F(0)
        elif kind == 'tiny': r = r * F(1, rng.randint(1, 4))
        elif kind == 'big': r = r * F(rng.randint(95, 100), 100) * (10 if m == 1 else 1)
        rhos.append(r)
    rhos = sorted(rhos, reverse=True)
    a = [F(1)]
    for rr in rhos:
        a.append(a[-1] * rr)
    return a, rhos

def lr_geq(p, q):
    """p >=_lr q for pmfs on 0..n: p(k) q(l) >= p(l) q(k) for all k > l."""
    n = max(len(p), len(q))
    p = p + [F(0)] * (n - len(p)); q = q + [F(0)] * (n - len(q))
    return all(p[k] * q[l] >= p[l] * q[k] for k in range(n) for l in range(k))

def main(trials=200, Nmax=9, J=14, seed=142):
    rng = random.Random(seed)
    fails = dict(T1=0, T2=0, T3=0, LA=0, LB=0, LC=0); tests = 0
    for _ in range(trials):
        a, rhos = rand_lc(J, rng)
        rho = lambda m: rhos[m - 1] if 1 <= m <= len(rhos) else F(0)
        B = powers(a, Nmax + 1, J + 1)
        psi = lambda j, N: B[N][j] / comb(N + j - 1, j) if N >= 1 else (F(1) if j == 0 else F(0))
        full = all(x > 0 for x in a[:J + 2])
        aa = conv(a, a, J + 1)
        gamma = [aa[x] / ((x + 1) * a[x]) for x in range(J + 1)] if full else None
        if full and any(gamma[x + 1] < gamma[x] for x in range(J)):
            fails['LC'] += 1
        def q(N, j):
            if B[N][j] == 0: return None
            return [N * (k + 1) * a[k] * B[N - 1][j - k] / ((N + j) * B[N][j]) for k in range(j + 1)]
        for N in range(1, Nmax + 1):
            for j in range(1, J):
                tests += 1
                if psi(j, N) ** 2 < psi(j - 1, N) * psi(j + 1, N): fails['T1'] += 1
                if psi(j + 1, N + 1) * psi(j, N) < psi(j + 1, N) * psi(j, N + 1): fails['T2'] += 1
                if N >= 2 and psi(j, N) ** 2 < psi(j, N - 1) * psi(j, N + 1): fails['T3'] += 1
                qj = q(N, j)
                if qj is not None:
                    ok = sum(qj) == 1 and (psi(j + 1, N) / psi(j, N) == sum(rho(k + 1) * qj[k] for k in range(j + 1)))
                    if not ok: fails['LA'] += 1
                    qj1 = q(N, j + 1)
                    if qj1 is not None and not lr_geq(qj1, qj): fails['LB'] += 1
                    qN1 = q(N + 1, j) if N + 1 <= Nmax + 1 else None
                    if qN1 is not None and not lr_geq(qj, qN1): fails['LB'] += 1
                    if full and N + 1 <= Nmax + 1:
                        if psi(j, N + 1) / psi(j, N) != sum(gamma[k] * qj[k] for k in range(j + 1)):
                            fails['LC'] += 1
    print(f"random log-concave sequences: {trials}, (N, j) cases: {tests}")
    print("failures:", fails)
    # counterexample 1: real N
    def gbinom(x, k):
        r = F(1)
        for i in range(k): r *= (x - i)
        for i in range(1, k + 1): r /= i
        return r
    print("real N: B_3(3/2) for A = 1+z equals", gbinom(F(3, 2), 3))
    # counterexample 2: non-identical summands f_i = p^i, g_i = q^i -> (f*g)_j/(j+1) strictly log-convex
    p, qq = F(1, 2), F(1, 3); J2 = 8
    fg = conv([p ** i for i in range(J2 + 1)], [qq ** i for i in range(J2 + 1)], J2)
    c = [fg[j] / (j + 1) for j in range(J2 + 1)]
    viol = sum(1 for j in range(1, J2) if c[j] ** 2 < c[j - 1] * c[j + 1])
    print(f"non-identical summands (p=1/2, q=1/3): log-concavity of (f*g)_j/(j+1) fails at {viol}/{J2-1} indices")
    # control: a non-log-concave a must break (T1) somewhere
    a = [F(1), F(1, 10), F(5), F(1, 2)] + [F(0)] * (J + 2)
    B = powers(a, 4, J + 1)
    bad = sum(1 for N in range(1, 5) for j in range(1, J)
              if (B[N][j] / comb(N + j - 1, j)) ** 2 < (B[N][j - 1] / comb(N + j - 2, j - 1)) * (B[N][j + 1] / comb(N + j, j + 1)))
    print(f"non-log-concave control a=(1,1/10,5,1/2): (T1) violated at {bad} (N,j) pairs (must be > 0)")
    ok = all(v == 0 for v in fails.values()) and viol > 0 and bad > 0
    print("ALL CHECKS PASSED" if ok else "SOMETHING FAILED")
    return ok

if __name__ == "__main__":
    t = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    sys.exit(0 if main(trials=t) else 1)
