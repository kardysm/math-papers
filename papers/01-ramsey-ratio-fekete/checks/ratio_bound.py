#!/usr/bin/env python3
"""Exact check of the corollary  R(k+1,k+1) <= 50 R(k,k)  for 2 <= k <= KMAX.

Theorem 1.5 of the paper (proved in Section 6): for all k >= 2 and all integers j >= 0,

    R(k+1,k+1) <= (2(k-1)/(j+1)) R(k,k) + E(k,j),
    E(k,j)      = 2 T(k,j) + 2(k-1) j/(j+1) + 2,
    T(k,j)      = sum_{i=0}^{j} C(k-1,i) (C(i+k,i) - 1).

(j = 0 gives the elementary bound 2(k-1) R(k,k) + 2.)

Hence R(k+1,k+1) <= D(k) R(k,k) with

    D(k) = min_j [ 2(k-1)/(j+1) + E(k,j)/R_low(k) ],

where R_low(k) <= R(k,k) is a proven lower bound.  We use the simple form of Erdos (1947):
R(k,k) > 2^{k/2} for k >= 3, i.e. R_low(k) = floor(2^{k/2}) + 1 (k >= 3), and the exact small
values R(2,2) = 2, R(3,3) = 6 for k = 2, 3.  Everything is exact (integers and Fractions); the
floor of 2^{k/2} is computed with integer square roots.

Usage:  python3 ratio_bound.py [KMIN] [KMAX] [DTARGET]
Prints one line per k and a final RESULT line.
"""
import sys
from math import comb, isqrt
from fractions import Fraction as F

def r_low(k):
    """A proven lower bound for R(k,k)."""
    if k == 2:
        return 2
    if k == 3:
        return 6
    # floor(2^{k/2}) = isqrt(2^k)
    return isqrt(1 << k) + 1

def D_of_k(k, target=None):
    RL = r_low(k)
    best, bestj = None, None
    T = 0
    for j in range(0, k):
        T += comb(k - 1, j) * (comb(j + k, j) - 1)
        E = 2 * T + F(2 * (k - 1) * j, j + 1) + 2
        if E > 60 * RL:          # additive term already too large; D only grows from here
            break
        D = F(2 * (k - 1), j + 1) + E / RL
        if best is None or D < best:
            best, bestj = D, j
    return best, bestj

if __name__ == "__main__":
    kmin = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 1200
    target = F(sys.argv[3]) if len(sys.argv) > 3 else F(50)
    worst = (F(0), None)
    ok = True
    for k in range(kmin, kmax + 1):
        D, j = D_of_k(k)
        good = D <= target
        ok &= good
        if D > worst[0]:
            worst = (D, k)
        print(f"k={k} j*={j} D(k)<={float(D):.6f} {'ok' if good else 'FAIL'}", flush=True)
    print(f"RESULT range=[{kmin},{kmax}] all D(k)<={target}: {ok}; worst D={float(worst[0]):.6f} at k={worst[1]}")
