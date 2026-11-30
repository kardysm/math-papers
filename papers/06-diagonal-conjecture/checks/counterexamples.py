#!/usr/bin/env python3
"""Counterexamples to two claims of paper 6 ("Two remarks on the diagonal conjecture"), 50-digit arithmetic.

Theorems F and I are correct as conditional statements: Bradac's Theorems 1.1 and 1.4 are quoted exactly
(arXiv:2605.28793v3, read at source), and Part 0 reproduces Theorem I's constant. Two other claims fail.

  Claim A (Remark 2(2)): "Any such improvement (Ma-Shen-Xie; Hunter-Milojevic-Sudakov; Lin-Niu) gives,
           under DC, some base larger than sqrt 2."
  Claim B (abstract; Section 3 title; Remark 2(3)): the diagonal case R(t,t) >= R(t-1,t+1) of DC
           "is at least as hard as improving that base"; "a proof of it would improve the base".

  0. Known-answer row: Theorem I's optimisation with Bradac 1.4 gives 2^(4-2 sqrt 3).
  1. Threshold: R(s,Cs) >= b(C)^s gives a base > sqrt 2 through Theorem I's chain iff b(C) > T(C) = 2^((1+C)/4).
  2. Ma-Shen-Xie's explicit eps(C) (arXiv:2507.12926v2, end of Sec. 9) stays below T(C) - p_C^(-1/2) for all C > 1.
  3. Model A: DC for every 3 <= s <= t, MSX's bound for every s, Erdos-Szekeres; yet f(k,k) <= 2^(k/2 + 1/4).
  4. HMS and Lin-Niu: their explicit bounds hold only for large C, where they fall short of T(C).
  5. Model B: DC(t,t) for every t, Bradac 1.1, 1.4 (for every s) and 1.5, MSX, Erdos-Szekeres; yet
     f(k,k) = 2^(k/2 + O(log k)). It violates DC off the diagonal, as Theorem I says it must.

Model values are log2 of real numbers; ceil(2^f) is an integer model with the same properties.
Rounding: a bound stated for r(s, Cs) is imposed as r(s, t) >= bound((t+1)/s), which covers both the
r(s, floor(Cs)) and r(s, ceil(Cs)) readings, because t >= floor(Cs) gives (t+1)/s > C and the bounds increase in C.
"""
import math
import time
from fractions import Fraction
from mpmath import mp, mpf, log, sqrt, findroot, npdf, erfinv, e as E, binomial, nstr, exp

mp.dps = 50
T0 = time.time()
LOG2 = lambda x: log(x, 2)


def p_of_C(C):
    """p_C in (0, 1/2]: the root of log p = C log(1-p)."""
    C = mpf(C)
    if C == 1:
        return mpf(1) / 2
    lo, hi = 1e-300, 0.5
    h = lambda p: math.log(p) - float(C) * math.log1p(-p)
    for _ in range(200):  # float bisection for a seed
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if h(mid) < 0 else (lo, mid)
    return findroot(lambda p: log(p) - C * log(1 - p), mpf(lo))


def phi_inv_density(p):
    """phi(Phi^{-1}(p)), the standard normal density at the p-quantile."""
    return npdf(sqrt(2) * erfinv(2 * p - 1))


def eps_msx(C, f_misread=False):
    """MSX v2, end of Sec. 9: eps(C) = alpha^-4 p^(3/2) / 1.08e7 * phi(Phi^-1(p))^3 * f(p)^2,
    alpha = max{1000, 20 sqrt(C log(10/p))} (Lemma 4.2), f(x) = 1/x^2 - C/(1-x)^2.
    Natural log in alpha: it gives the smaller alpha, so the larger (conservative) eps.
    f_misread=True uses f(x) = 1/x^2 - 1/(1-x)^2, the form used in erdos77 src/msx_constant.py."""
    C = mpf(C)
    p = p_of_C(C)
    a = max(mpf(1000), 20 * sqrt(C * log(10 / p)))
    f = 1 / p**2 - (1 if f_misread else C) / (1 - p) ** 2
    return a**-4 * p**1.5 / mpf('1.08e7') * phi_inv_density(p) ** 3 * f**2


def T(C):
    return mpf(2) ** ((1 + mpf(C)) / 4)


hr = lambda title: print(f"\n{'=' * 100}\n{title}\n{'=' * 100}")

# ---------------------------------------------------------------------------------------------------
hr("0. Known-answer row: Theorem I with Bradac Thm 1.4, b(C) = 2^(1-1/(2C))")
phi = lambda C: (2 - 1 / C) / (1 + C)
Cstar = findroot(lambda C: mp.diff(phi, C), mpf('1.4'))
print(f"  argmax phi = {nstr(Cstar, 20)}   (1+sqrt3)/2 = {nstr((1 + sqrt(3)) / 2, 20)}")
print(f"  max phi    = {nstr(phi(Cstar), 20)}   4-2sqrt3   = {nstr(4 - 2 * sqrt(3), 20)}")
print(f"  base       = {nstr(2 ** phi(Cstar), 20)}   (paper: 1.44984...)")
assert abs(Cstar - (1 + sqrt(3)) / 2) < mpf(10) ** -30 and abs(phi(Cstar) - (4 - 2 * sqrt(3))) < mpf(10) ** -30
bB = 2 ** (1 - 1 / (2 * Cstar))
print(f"  Bradac b(C*)/T(C*) = {nstr(bB / T(Cstar), 12)}  > 1, so Bradac clears the Part 1 threshold (as it must)")

# ---------------------------------------------------------------------------------------------------
hr("1. Threshold for Theorem I's chain")
print("""  DC gives R(j,j) >= R(s, 2j-s). With R(s,Cs) >= b(C)^s and s = 2j/(1+C):
      (1/j) log2 R(j,j) >= 2 log2 b(C) / (1+C),
  which exceeds 1/2 (base > sqrt 2) iff  b(C) > T(C) := 2^((1+C)/4).
  First moment: b = p_C^(-1/2) <= T(C), equality only at C = 1 (Remark 2(2), first sentence).
  So an improvement p_C^(-1/2) + eps(C) helps iff eps(C) > G(C) := T(C) - p_C^(-1/2) for some C > 1.
  Part 3 shows this is also necessary for ANY argument from DC + the bound, not just this chain.""")

# ---------------------------------------------------------------------------------------------------
hr("2. Claim A, Ma-Shen-Xie: eps(C) against the gap G(C)")
L2 = log(2)
G_lim = sqrt(2) * L2 * (2 - L2) / 16                      # G(1+a) ~ G_lim a^2
eps_lim = mpf(1000) ** -4 * mpf(2) ** -1.5 / mpf('1.08e7') * npdf(0) ** 3 * (8 * L2 - 4) ** 2  # eps(1+a) ~ eps_lim a^2
eps_lim_misread = eps_lim * (8 * L2) ** 2 / (8 * L2 - 4) ** 2
print(f"  as C = 1+a -> 1:  G ~ {nstr(G_lim, 6)} a^2,  eps ~ {nstr(eps_lim, 6)} a^2,  ratio -> {nstr(eps_lim / G_lim, 6)}")
print(f"  (erdos77 Round 26 used f = 1/x^2 - 1/(1-x)^2: eps ~ {nstr(eps_lim_misread, 6)} a^2;"
      f" MSX's f has C in the second term, {nstr(eps_lim_misread / eps_lim, 4)}x smaller)")
print(f"\n  {'C':>14} {'p_C':>12} {'f(p_C)':>12} {'eps(C)':>12} {'G(C)':>12} {'eps/G':>12}")
worst, worstC, fpos, gpos, binc, bprev = mpf(0), None, True, True, True, None
for i in range(0, 1301):                       # a = C-1 from 1e-10 to 3, log-spaced
    a = mpf(10) ** (-10 + i * (10 + math.log10(3)) / 1300)
    C = 1 + a
    p = p_of_C(C)
    fp = 1 / p**2 - C / (1 - p) ** 2
    ep, G = eps_msx(C), T(C) - p ** -0.5
    fpos &= fp > 0
    gpos &= G > 0
    r = ep / G
    if r > worst:
        worst, worstC = r, C
    bC = p ** -0.5 + ep
    if i and bC <= bprev: binc = False
    bprev = bC
    if i % 130 == 0:
        print(f"  {nstr(C, 12):>14} {nstr(p, 8):>12} {nstr(fp, 6):>12} {nstr(ep, 4):>12} {nstr(G, 4):>12} {nstr(r, 4):>12}")
print(f"\n  on 1+1e-10 <= C <= 4 (1301 points): f(p_C) > 0: {fpos};  G > 0: {gpos};"
      f"  max eps/G = {nstr(worst, 6)} at C = {nstr(worstC, 8)};  b(C) increasing: {binc}")
# tail C >= 4: 0 < f(p) <= 1/p^2 and alpha >= 1000 give eps <= E* = 1e-12/1.08e7 * sup_p p^(-5/2) phi(Phi^-1(p))^3
pgrid = [mpf(10) ** (-mpf(k) / 20) for k in range(7, 400)]  # p from 0.447 down to 1e-20
sup = max(p ** -2.5 * phi_inv_density(p) ** 3 for p in pgrid)
Estar = mpf(10) ** -12 / mpf('1.08e7') * sup * 2          # factor 2: slack over the grid maximum
print(f"  tail C >= 4: eps(C) <= E* = {nstr(Estar, 4)};  p_C > 1/C there ((1-1/C)^C > 1/C), so"
      f"\n    G(C) >= 2^((1+C)/4) - sqrt(C), increasing, and = {nstr(T(4) - 2, 4)} at C = 4  >>  E*")
assert fpos and gpos and binc and worst < mpf(10) ** -18 and T(4) - 2 > 10**15 * Estar
assert (1 - mpf(1) / 4) ** 4 > mpf(1) / 4
print("  => for every C > 1, MSX's b(C) = p_C^(-1/2) + eps(C) < T(C): under DC, Theorem I's chain with MSX gives"
      "\n     sup_C 2 log2 b(C)/(1+C) = 1/2, approached only as C -> 1. Base exactly sqrt 2. Claim A fails for MSX.")

# ---------------------------------------------------------------------------------------------------
N = 120
_cache = {}


def lb_msx(s, t):
    """log2 of (p_C^(-1/2) + eps(C))^s at C = (t+1)/s, as a hypothesis for EVERY 3 <= s < t (see Rounding)."""
    q = Fraction(t + 1, s)
    if q not in _cache:
        C = mpf(q.numerator) / q.denominator
        _cache[q] = LOG2(p_of_C(C) ** -0.5 + eps_msx(C))
    return s * _cache[q]


def lbinom(s, t):
    return LOG2(binomial(s + t - 2, s - 1))


def check_model(name, f, M, lower_bounds, dc_cells):
    """f: dict (s,t)->log2 value on [1..M]^2. Returns dict of violation counts."""
    bad = {}
    cnt = lambda k: bad.__setitem__(k, bad.get(k, 0) + 1)
    for s in range(1, M + 1):
        for t in range(1, M + 1):
            v = f[s, t]
            if v != f[t, s]: cnt("symmetry")
            if s == 1 and v != 0: cnt("f(1,t)=1")
            if s == 2 and abs(2 ** v - t) > mpf(10) ** -30: cnt("f(2,t)=t")
            if t < M and f[s, t + 1] < v: cnt("monotone")
            if v > lbinom(s, t) + mpf(10) ** -40: cnt("Erdos-Szekeres upper bound")
            for lbname, lb in lower_bounds:
                w = lb(s, t)
                if w is not None and v < w: cnt(f"lower bound: {lbname}")
    for (s, t) in dc_cells:
        if f[s, t] < f[s - 1, t + 1]: cnt("DC on the required cells")
    # bonus facts (reported, not required by either claim)
    es_bad = [(s, t) for s in range(2, M + 1) for t in range(s, M + 1)
              if 2 ** f[s, t] > 2 ** f[s - 1, t] + 2 ** f[s, t - 1] + mpf(10) ** -30]
    es_rec = 2 * len(es_bad) - sum(1 for s, t in es_bad if s == t)
    walker = sum(1 for k in range(3, M + 1) if 2 ** f[k, k] > 4 * 2 ** f[k, k - 2] + 2)
    print(f"  {name}: box 1..{M}; required-property violations: {bad if bad else 'none'}")
    print(f"    bonus (not required): Erdos-Szekeres recursion violations {es_rec}, Walker violations {walker}")
    if es_bad:
        print(f"      recursion misses (s <= t) lie at s = {min(s for s, _ in es_bad)}..{max(s for s, _ in es_bad)},"
              f" s/(s+t) <= {nstr(max(mpf(s) / (s + t) for s, t in es_bad), 3)}: where f switches from the binomial to F")
    return bad


hr("3. Model A: DC everywhere + MSX's bound for every s, and f(k,k) = 2^(k/2)")
LA = {}
for n in range(2, 2 * N + 1):
    for s in range(1, n // 2 + 1):
        t = n - s
        LA[s, t] = (mpf(0) if s == 1 else LOG2(t) if s == 2 else mpf(s) / 2 if s == t else lb_msx(s, t))
F, run = {}, mpf(0)
for n in range(2, 2 * N + 1):
    run = max([run] + [LA[s, n - s] for s in range(1, n // 2 + 1)])
    F[n] = run
fA = {(s, t): min(F[s + t], lbinom(s, t)) for s in range(1, N + 1) for t in range(1, N + 1)}
lbA = [("MSX (p^-1/2+eps)^s, all 3<=s<t", lambda s, t: lb_msx(min(s, t), max(s, t)) if 3 <= min(s, t) < max(s, t) else None),
       ("Erdos 1947 2^(k/2)", lambda s, t: mpf(s) / 2 if s == t >= 3 else None)]
dcA = [(s, t) for s in range(3, N + 1) for t in range(s, N)]
badA = check_model("Model A", fA, N, lbA, dcA)
print(f"    DC checked on {len(dcA)} cells (all 3 <= s <= t, t+1 <= {N})")
print(f"    {'k':>5} {'log2 f(k,k) - k/2':>20} {'f(k,k)^(1/k)':>16}")
for k in (10, 20, 40, 60, 80, 100, 120):
    print(f"    {k:>5} {nstr(fA[k, k] - mpf(k) / 2, 6):>20} {nstr(2 ** (fA[k, k] / k), 10):>16}")
assert not badA and all(fA[k, k] - mpf(k) / 2 <= mpf(1) / 4 for k in range(10, N + 1))
print("""  Why it holds for every k (not only the box): f = min(F(s+t), binom) is constant on antidiagonals where F binds
  and the binomial grows towards the diagonal, so DC holds; F is a running maximum, so f is monotone; f >= every
  assumed bound because F is the antidiagonal maximum of the bounds and every bound is <= binom. By Part 2,
  s*log2 b((t+1)/s) < (s+t+1)/4 for every s < t, so F(2k) <= k/2 + 1/4 for every k.
  Hence DC + MSX (even for every s) is consistent with base sqrt 2: Claim A fails for MSX by any argument.""")

# ---------------------------------------------------------------------------------------------------
hr("4. Claim A, HMS and Lin-Niu: where their explicit bounds live")
r24 = exp(mpf(1) / 24)
Cx = findroot(lambda C: r24 * p_of_C(C) ** -0.5 - T(C), mpf(2.1))
print(f"  e^(1/24) p_C^(-1/2) > T(C) only for 1 < C < {nstr(Cx, 8)}")
print("  HMS Thm A.1 (the e^(1/24) bound) is stated 'for every sufficiently large constant C' with no threshold;"
      "\n  its proof takes p = p_C + 1/C:")
for C in (2, 3, 5, 6):
    print(f"    C = {C}: p_C + 1/C = {nstr(p_of_C(C) + mpf(1) / C, 6)}")
print(f"  {'C':>6} {'needed factor T/p^-1/2':>24} {'HMS/Lin-Niu large-C factor':>28}")
for C in (3, 5, 10, 20, 50):
    print(f"  {C:>6} {nstr(T(C) * p_of_C(C) ** 0.5, 8):>24} {'e^(1/24)(1+Theta(1/log C)) -> 1.0425':>28}")
print("""  The needed factor grows like 2^(C/4)/sqrt(C/log C); the explicit factors tend to e^(1/24). Near C = 1 both
  papers give only eps = Omega((C-1)^2) with no explicit constant (HMS Sec. 1; Bradac v3 after Thm 1.4;
  Lin-Niu's remark concedes C -> 1+ to Bradac). So for HMS and Lin-Niu, Claim A is unsupported; for MSX it is false.""")

# ---------------------------------------------------------------------------------------------------
hr("5. Model B: the diagonal case DC(t,t) for every t is consistent with base sqrt 2")
M = N + 1


def b11(row, k):
    """Bradac Thm 1.1 with c_s = 2^(-s^2): log2 of c_s k^(s-1)/(ln k)^(2s-4), any k >= 2."""
    if row < 3 or k < 2:
        return None
    return -mpf(row) ** 2 + (row - 1) * LOG2(k) - (2 * row - 4) * LOG2(log(k))


b14 = lambda s, t: mpf(s) - mpf(s) ** 2 / (2 * (t + 1))    # >= (2^(1-1/(2C)))^s whenever t >= floor(Cs)


def b15(s, t):
    a = t - s
    return LOG2(mpf(s) / E) + mpf(s + a - 1) / 2 - mpf(a) ** 2 / (2 * s) if 0 <= a <= math.isqrt(s) else None


g0 = {}
for s in range(1, M + 1):
    for t in range(s, M + 2):
        if s == 1: v = mpf(0)
        elif s == 2: v = LOG2(t)
        else:
            v = max(x for x in (b11(s, t), b11(t, s), b14(s, t), b15(s, t),
                                lb_msx(s, t) if t > s else None) if x is not None)
        g0[s, t] = v
g1 = {}
for s in range(1, M + 1):
    for t in range(1, M + 1):
        a, b = min(s, t), max(s, t)
        v = g0[a, b]
        if a == b >= 3:
            v = max(v, g0[a - 1, a + 1])                   # the only DC instance imposed: R(t,t) >= R(t-1,t+1)
        g1[s, t] = v
def closure(g):
    """Smallest function >= g that is non-decreasing in both arguments (symmetric if g is)."""
    h = {}
    for s in range(1, M + 1):
        for t in range(1, M + 1):
            h[s, t] = max([g[s, t]] + ([h[s - 1, t]] if s > 1 else []) + ([h[s, t - 1]] if t > 1 else []))
    return h


# Raise each diagonal cell to its (t-1,t+1) neighbour, re-close, repeat until stable (finitely many values).
fB, rounds = closure(g1), 1
while True:
    lift = [t for t in range(3, M) if fB[t, t] < fB[t - 1, t + 1]]
    if not lift:
        break
    for t in lift:
        g1[t, t] = fB[t - 1, t + 1]
    fB, rounds = closure(g1), rounds + 1
print(f"  diagonal lifted and re-closed in {rounds} rounds")
sym = lambda h: (lambda s, t: h(min(s, t), max(s, t)) if min(s, t) >= 3 else None)
lbB = [("Bradac 1.1, c_s=2^(-s^2)", lambda s, t: b11(s, t)),
       ("Bradac 1.4 (as 2^(s-s^2/2t), every s)", sym(b14)),
       ("Bradac 1.5 (a <= sqrt s, without 1+o(1))", sym(b15)),
       ("MSX for every s", lambda s, t: lb_msx(min(s, t), max(s, t)) if 3 <= min(s, t) < max(s, t) else None)]
dcB = [(t, t) for t in range(3, M)]
badB = check_model("Model B", fB, M, lbB, dcB)
offdc = [(s, t) for s in range(3, M) for t in range(s + 1, M) if fB[s, t] < fB[s - 1, t + 1]]
band = [(s, t) for s, t in offdc if s >= 60 and 5 * s >= 4 * t]
print(f"    DC(t,t) checked for 3 <= t <= {M - 1}; DC(s,t) with s < t fails at {len(offdc)} cells,"
      f" {len(band)} of them in the band s >= 0.8t, s >= 60 that Theorem I uses, e.g. (log2 values)")
for s, t in band[:: max(1, len(band) // 4)][:4]:
    print(f"      f({s},{t}) = {nstr(fB[s, t], 8)}  <  f({s - 1},{t + 1}) = {nstr(fB[s - 1, t + 1], 8)}")
print(f"    {'k':>5} {'log2 f(k,k) - k/2':>20} {'log2 k':>8} {'f(k,k)^(1/k)':>14} {'sqrt2 * k^(1/k)':>16}")
for k in (10, 20, 40, 60, 80, 100, 120):
    print(f"    {k:>5} {nstr(fB[k, k] - mpf(k) / 2, 6):>20} {nstr(LOG2(k), 4):>8} {nstr(2 ** (fB[k, k] / k), 8):>14}"
          f" {nstr(sqrt(2) * mpf(k) ** (mpf(1) / k), 8):>16}")
print("    (f(k,k)^(1/k) <= sqrt2 * k^(1/k) -> sqrt 2; the excess is the polynomial factor s/e of Bradac 1.5)")
assert not badB and band and all(fB[k, k] - mpf(k) / 2 <= LOG2(k) for k in range(10, M + 1))
print("""  Why the base is sqrt 2 for every k: f(k,k) is the largest assumed bound on the box s' <= k, t' <= k+1.
  There, Bradac 1.4 is <= k/2 + 1; Bradac 1.5 is <= k/2 + log2 k; MSX is <= (s'+t'+1)/4 <= k/2 + 1/2 (Part 2); Bradac 1.1
  with c_s = 2^(-s^2) is <= (log2 k)^2/4. So log2 f(k,k) = k/2 + O(log k). Since Model B obeys Bradac 1.4 and has
  base sqrt 2, Theorem I says it must violate DC somewhere; it does, off the diagonal (listed above).""")

print(f"\nAll assertions passed. {len(_cache)} MSX ratios evaluated. Time {time.time() - T0:.1f} s.")
