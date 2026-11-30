r"""Round 163 -- H398: a fake Ramsey function satisfying the class A AND (U) (hence DC), with no limit.

    r(s,t) = ceil( C(s+t-2, s-1) * 2^{-H(s,t)} ),   H(s,t) = h( min(HM(s,t), 2 min(s,t) - 3) ) + G(s,t),
    HM(s,t) = 2st/(s+t) (harmonic mean),  h = Theorem 156's h extended piecewise linearly (h = 0 on [0,3], slope d_k on [k-1,k]),
    G(s,t) = sum_{j=3}^{min} log2(1 + ln^+(max/w_j)), w_3 = 3, w_j = j^2.
On the diagonal H(k,k) = h(k) + G(k,k): the diagonal is Theorem 156's, so lambda oscillates (limit points 1.2, 1.5) and (Sub) fails.
Along an antidiagonal s+t = 2u, HM = u - e^2/u, so the penalty moves by <= 0.9 e^2/u while log2 of the binomial falls by >= e^2/(u ln 2).
This script: exact integer checks of (A1)-(A6), (U), DC and antidiagonal log-concavity (P7) for s,t <= N0; asymptotic rows for (A7)-(A9).
"""
import sys
from fractions import Fraction as Fr
from math import comb, lgamma, log, log2, floor
from mpmath import mp, mpf, log as mlog, ceil as mceil, power
from model156 import d, h as h_int, g, r_exact as r156


def h_real(x):  # Fraction in, Fraction out
    if x <= 3: return Fr(0)
    k = floor(x)
    return h_int(k) + (x - k) * d(k + 1)


def arg(s, t):
    m = min(s, t)
    return min(Fr(2 * s * t, s + t), Fr(2 * m - 3))


def Hmp(s, t):
    m, M = min(s, t), max(s, t)
    hv = h_real(arg(s, t))
    tot = mpf(hv.numerator) / hv.denominator
    for j in range(3, m + 1):
        x = mpf(M) / (3 if j == 3 else j * j)
        if x > 1: tot += mlog(1 + mlog(x), 2)
    return tot


def r_exact(s, t):
    c = comb(s + t - 2, s - 1)
    mp.dps = len(str(c)) + 30
    return int(mceil(c * power(2, -Hmp(s, t))))


def logr(s, t):  # double, large arguments
    m, M = min(s, t), max(s, t)
    H = float(h_real(arg(s, t))) + sum(g(M / (3 if j == 3 else j * j)) for j in range(3, min(m, int(M ** 0.5) + 1) + 1))
    return (lgamma(s + t - 1) - lgamma(s) - lgamma(t)) / log(2) - H


if __name__ == "__main__":
    N0 = int(sys.argv[1]) if len(sys.argv) > 1 else 90
    R = {(s, t): r_exact(s, t) for s in range(1, N0 + 1) for t in range(s, N0 + 1)}
    for s in range(1, N0 + 1):
        for t in range(1, s): R[s, t] = R[t, s]
    rng = range(1, N0 + 1)
    print(f"Theorem 163 model, exact integers for 1 <= s,t <= {N0}")
    print("  (A2) r(1,t)=1, r(2,t)=t:", all(R[1, t] == 1 and R[2, t] == t for t in rng))
    print("  (A3) monotone:", all(R[s, t + 1] >= R[s, t] for s in rng for t in range(1, N0)))
    print("  (A4) Erdos-Szekeres:", all(R[s, t] <= R[s - 1, t] + R[s, t - 1] for s in range(2, N0 + 1) for t in range(2, N0 + 1)))
    par = [(s, t) for s in range(2, N0 + 1) for t in range(2, N0 + 1)
           if R[s - 1, t] % 2 == 0 and R[s, t - 1] % 2 == 0 and not R[s, t] <= R[s - 1, t] + R[s, t - 1] - 1]
    print("  (A4') parity:", "holds" if not par else f"FAILS at {par[:6]}")
    print("  (A5) Walker r(k,k) <= 4 r(k,k-2) + 2:", all(R[k, k] <= 4 * R[k, k - 2] + 2 for k in range(3, N0 + 1)))
    lo = [k for k in range(3, N0 + 1) if not R[k, k] > 2 ** (k / 2)]
    up = [k for k in range(1, N0 + 1) if not R[k, k] <= 3.7992 ** k]
    print(f"  (A6) 2^(k/2) < r(k,k) fails at {lo or 'none'} (k>=3); r(k,k) <= 3.7992^k fails at {up or 'none'}")
    same = all(R[k, k] == r156(k, k) for k in range(1, N0 + 1))
    print("  diagonal identical to Theorem 156's model:", same)
    U = [(u, e) for u in range(2, N0 + 1) for e in range(1, u) if u + e <= N0 and not R[u - e, u + e] <= R[u, u]]
    print("  (U) r(u-e,u+e) <= r(u,u):", "holds" if not U else f"FAILS at {U[:8]} ({len(U)} pairs)")
    print("  DC r(m+1,m-1) <= r(m,m):", all(R[m + 1, m - 1] <= R[m, m] for m in range(2, N0)))
    p7 = [(s, t) for s in range(2, N0) for t in range(2, N0) if s + 1 <= N0 and t + 1 <= N0
          and not R[s - 1, t + 1] * R[s + 1, t - 1] <= R[s, t] ** 2]
    print("  (P7) antidiagonal log-concavity r(s-1,t+1) r(s+1,t-1) <= r(s,t)^2:",
          "holds" if not p7 else f"fails at {len(p7)} cells, e.g. {p7[:6]}")
    p7big = [(s, t) for (s, t) in p7 if min(s, t) >= 6]
    print(f"      of which with min(s,t) >= 6: {len(p7big)} {p7big[:6]}")
    print("Proof windows (mpmath, 40 digits; the analytic arguments of log/36 §163.3 cover everything outside them)")
    mp.dps = 40
    worst, cnt = mpf(10), 0
    for s_ in range(4, 36):
        for t_ in range(s_, (2 * s_ * s_ - 3 * s_) // 3):
            c_ = max(1, int(mp.floor(mp.sqrt(t_))) - 2) if t_ >= 16 else 1
            lhs = mpf(18) / 10 * s_ * s_ / ((s_ + t_) * (s_ + t_ + 1)) + mpf(c_) / (t_ * mlog(2))
            rhs = mlog(1 + mpf(s_ - 1) / t_, 2)
            worst = min(worst, rhs - lhs); cnt += 1
    print(f"  (A3) sufficient inequality 1.8 s^2/((s+t)(s+t+1)) + c/(t ln2) <= log2(1+(s-1)/t), 4<=s<=35, s<=t<(2s^2-3s)/3:"
          f" {cnt} cells, min margin {mp.nstr(worst, 5)} ({'holds' if worst > 0 else 'FAILS'})")
    Umax = max(u for u in range(2, N0 + 1) if 2 * u - 1 <= N0)
    print(f"  (U) analytic bound holds for u >= 63; exact integer check above covers u <= {Umax}:", "complete" if Umax >= 62 else "INCOMPLETE")
    print("Asymptotic rows (double precision)")
    for s in (3, 4, 6, 10):
        for t in (10 ** 4, 10 ** 8):
            lr = logr(s, t); ref = (s - 1) * log2(t) - (s - 2) * log2(log(t)) - lgamma(s) / log(2)
            print(f"  (A7) s={s} t={t:.0e}: log2 r - log2[t^(s-1)/((s-1)!(ln t)^(s-2))] = {lr - ref:+.3f}")
    for C in (1, 2, 3, 5, 10, 30):
        s = 4000
        lr = logr(s, C * s)
        from math import sqrt
        # first-moment exponent per s: max_p min(-log2 p /2, -C log2(1-p)/2)
        best = 0
        for i in range(1, 10000):
            p = i / 10000
            best = max(best, min(-log2(p) / 2, -C * log2(1 - p) / 2))
        print(f"  (A9) C={C}: log2 r(s,Cs)/s = {lr / s:.4f}, first moment {best:.4f}, margin {lr / s - best:.4f} (s={s})")
    mins = []
    for u in (1000, 4000, 16000):
        worst = min(logr(u, u) - logr(u - e, u + e) for e in range(1, u - 2, max(1, u // 400)))
        mins.append(f"u={u}: min over e of log2 r(u,u) - log2 r(u-e,u+e) = {worst:+.3f}")
    print("  (U) large u, pre-ceiling:", ";  ".join(mins))
    print("  lambda(k) (diagonal, double):", ", ".join(f"k={k}: {logr(k, k) / k:.4f}" for k in (4 ** 5, 4 ** 6, 4 ** 7, 4 ** 8)))
