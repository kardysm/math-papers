r"""Round 156 -- a fake Ramsey function: every black-box fact in the class A holds, the limit does not exist, (Sub) fails.

    r(s,t) = ceil( C(s+t-2, s-1) * 2^{-H(s,t)} ),   H(s,t) = h(min) + sum_{j=3}^{min} g(max / w_j),   g(x) = log2(1 + ln^+ x),
    w_3 = 3, w_j = j^2 (j >= 4)
    h(1)=h(2)=h(3)=0,  h(k) = h(k-1) + d_k (k>=4),  d_k = 0.9 if floor(log4 k) is even, 0.4 if odd.

H is non-decreasing in each coordinate, which with Pascal gives Erdos-Szekeres; monotonicity, Walker and the fixed-s
bounds are proved in log/35 Round 156; this script is the known-answer/sanity layer (exact integers for s,t <= N0,
50+-digit logs beyond).  lambda(k) = log2 r(k,k)/k has limit points 1.2 and 1.5, so (Sub) fails linearly.
"""
import sys, math
from fractions import Fraction as Fr
from math import comb, lgamma, log, log2, floor, ceil
from mpmath import mp, mpf, log as mlog, ceil as mceil, power

def d(k):
    return Fr(9, 10) if int(math.floor(math.log(k, 4) + 1e-12)) % 2 == 0 else Fr(2, 5)

HCACHE = [Fr(0)] * 4
def h(k):
    while len(HCACHE) <= k: HCACHE.append(HCACHE[-1] + d(len(HCACHE)))
    return HCACHE[k]

def g(x):  # log2(1 + ln^+ x), float
    return log2(1 + log(x)) if x > 1 else 0.0

def H(s, t):
    m, M = min(s, t), max(s, t)
    return float(h(m)) + (g(M / 3) if m >= 3 else 0.0) + sum(g(M / (j * j)) for j in range(4, min(m, int(math.isqrt(M)) + 1) + 1))

def Hmp(s, t):
    m, M = min(s, t), max(s, t)
    tot = mpf(h(m).numerator) / h(m).denominator
    for j in range(3, m + 1):
        x = mpf(M) / (3 if j == 3 else j * j)
        if x > 1: tot += mlog(1 + mlog(x), 2)
    return tot

def r_exact(s, t):
    c = comb(s + t - 2, s - 1)
    mp.dps = len(str(c)) + 30
    return int(mceil(c * power(2, -Hmp(s, t))))

def logr(s, t):  # log2 of the pre-ceiling value; exact binomial when it is small enough to form, lgamma otherwise
    if min(s, t) <= 64:
        return log2(comb(s + t - 2, min(s, t) - 1)) - H(s, t)
    return (lgamma(s + t - 1) - lgamma(s) - lgamma(t)) / log(2) - H(s, t)

if __name__ == "__main__":
    N0 = int(sys.argv[1]) if len(sys.argv) > 1 else 90
    R = {(s, t): r_exact(s, t) for s in range(1, N0 + 1) for t in range(1, N0 + 1)}
    sym = all(R[s, t] == R[t, s] for s in range(1, N0 + 1) for t in range(1, N0 + 1))
    bnd = all(R[1, t] == 1 and R[2, t] == t for t in range(1, N0 + 1))
    mono = all(R[s, t + 1] >= R[s, t] and R[s + 1, t] >= R[s, t] for s in range(1, N0) for t in range(1, N0))
    es = all(R[s, t] <= R[s - 1, t] + R[s, t - 1] for s in range(2, N0 + 1) for t in range(2, N0 + 1))
    walker = all(R[k, k] <= 4 * R[k, k - 2] + 2 for k in range(3, N0 + 1))
    parity = all(R[s, t] <= R[s - 1, t] + R[s, t - 1] - 1 for s in range(2, N0 + 1) for t in range(2, N0 + 1)
                 if R[s - 1, t] % 2 == 0 and R[s, t - 1] % 2 == 0)
    k_lo = [k for k in range(3, N0 + 1) if not R[k, k] > 2 ** (k / 2)]
    k_up = [k for k in range(1, N0 + 1) if not R[k, k] <= 3.7992 ** k]
    print(f"  exact, s,t <= {N0}: symmetric {sym}; r(1,t)=1, r(2,t)=t {bnd}; monotone {mono}; Erdos-Szekeres {es}; Walker {walker}; Greenwood-Gleason parity {parity}")
    print(f"  r(k,k) > 2^(k/2) fails at k = {k_lo or 'none'} (k>=3); r(k,k) <= 3.7992^k fails at k = {k_up or 'none'}")
    print(f"  small values: r(3,3)={R[3,3]} r(4,4)={R[4,4]} r(3,4)={R[3,4]} r(5,5)={R[5,5]}  (true 6, 18, 9, 43..46 -- not in the class)")
    # pre-ceiling margins: the real-valued inequalities, not ceiling accidents
    mES = min(log2(2 ** (logr(s - 1, t) - logr(s, t)) + 2 ** (logr(s, t - 1) - logr(s, t))) for s in range(3, 400, 7) for t in range(3, 400, 5))
    mMo = min(min(logr(s, t + 1) - logr(s, t), logr(s + 1, t) - logr(s, t)) for s in range(3, 400, 7) for t in range(3, 400, 5))
    print(f"  pre-ceiling, 3<=s,t<400 sampled: min log2((r(s-1,t)+r(s,t-1))/r(s,t)) = {mES:.4f} (>= 0);  min monotone step (bits) = {mMo:.4f} (>= 0)")
    print("  fixed s, t -> infinity (log domain): ratio r / [t^(s-1)/(ln t)^(s-2)] (must stay <= 1+o(1)); r(3,t) / [t^2/(2 ln t)] (must stay >= 1-o(1))")
    for s in (3, 4, 5, 6, 8):
        row = []
        for e in (4, 8, 16, 32, 64):
            t = 2 ** e
            row.append(2 ** (logr(s, t) - ((s - 1) * log2(t) - (s - 2) * log2(log(t)))))
        print(f"      s={s}: t=2^4..2^64: " + "  ".join(f"{v:.3f}" for v in row))
    print("      r(3,t)/(t^2/(2 ln t)): " + "  ".join(f"{2 ** (logr(3, 2 ** e) - (2 * e - 1 - log2(log(2 ** e)))):.3f}" for e in (8, 16, 32, 64, 128)))
    worst = max(logr(s, k) - (lgamma(k + s - 1) - lgamma(s) - lgamma(k)) / log(2) + 0.25 * s / log(2)
                for k in (500, 2000, 8000) for s in range(10, k + 1, max(1, k // 200)))
    print(f"  Morris-type bound r <= e^(-0.25 s) C(k+s-2,s-1), 10<=s<=k, k in 500..8000 sampled: worst log2 excess = {worst:.3f} (<= 0)")
    print("  diagonal lambda(k) = log2 r(k,k)/k and the (Sub) defect D(K) = L(2K) - 2L(K):")
    for m in range(2, 12):
        K = 4 ** m
        lam = logr(K, K) / K; lam2 = logr(2 * K, 2 * K) / (2 * K)
        D = logr(2 * K, 2 * K) - 2 * logr(K, K)
        print(f"      K=4^{m:<2} lambda(K)={lam:.4f} lambda(2K)={lam2:.4f}  D(K)/K = {D / K:+.4f}")
    # (A9): margin over the Erdos first-moment exponent for r(s, Cs), bits per s (limsup h(s)/s = 0.8)
    from scipy.optimize import brentq
    H2 = lambda p: -p * log2(p) - (1 - p) * log2(1 - p)
    def fm(C):
        p = brentq(lambda p: 0.5 * log2(1 / p) - 0.5 * C * log2(1 / (1 - p)), 1e-12, 0.5)
        return 0.5 * log2(1 / p)
    margins = [((1 + C) * H2(1 / (1 + C)) - 0.8) - fm(C) for C in (1, 1.1, 1.25, 1.5, 2, 3, 5, 10, 30, 100, 1000)]
    print("  (A9) model exponent - first-moment exponent, C = 1..1000: " + " ".join(f"{m:.3f}" for m in margins) + f"   min {min(margins):.3f}")
    # not in the class: DC and (U)
    dc = [m for m in range(3, N0) if not R[m, m] >= R[m - 1, m + 1]]
    U = [(u, e) for u in range(3, N0 // 2) for e in range(1, u) if not R[u - e, u + e] <= R[u, u]]
    print(f"  (not in the class) DC fails at {len(dc)} of {N0 - 3} values m < {N0}; (U) fails at {len(U)} pairs (u,e) with u < {N0 // 2}")
