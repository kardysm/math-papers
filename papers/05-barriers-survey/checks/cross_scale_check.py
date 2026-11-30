#!/usr/bin/env python3
"""Do the no-limit model functions of the barrier theorem also satisfy the known CROSS-SCALE inequalities?
Exact integers for all arguments up to N0.  Model: Theorem 163 version (satisfies (A1)-(A9), DC and (U)).
Checked (statements as in Radziszowski's survey DS1.18, item 2.3, and the classical product bound):
  (X1) Abbott product:  r(s1 s2 + 1, t1 t2 + 1) - 1 >= (r(s1+1,t1+1) - 1)(r(s2+1,t2+1) - 1)
  (X2) disjoint union:  r(k, p+q-1) >= r(k,p) + r(k,q) - 1;  Xu-Xie: r(k,p+q-1) >= r(k,p) + r(k,q) + k - 3 (2<=p<=q, k>=3)
  (X3) Burr-Erdos-Faudree-Schelp: r(k,l) >= r(k,l-1) + 2k - 3  (k,l >= 3)
  (X4) r(2k-1, l) >= 4 r(k, l-1) - 3   (l >= 5, k >= 2)
  (X5) r(3,3k+1) >= 4 r(3,k+1) - 3 (k>=2);  r(3,4k+1) >= 6 r(3,k+1) - 5 (k>=1)
  (X6) the bounded ratio of the companion paper: r(k+1,k+1) <= 50 r(k,k)
"""
import sys
from model163 import r_exact

def main(N0):
    R = {}
    def r(s, t):
        if s > t: s, t = t, s
        if (s, t) not in R: R[s, t] = r_exact(s, t)
        return R[s, t]
    res = {}
    # X1
    bad = tot = 0; ex = None
    for s1 in range(1, N0):
        for s2 in range(1, N0):
            if s1 * s2 + 1 > N0: break
            for t1 in range(1, N0):
                for t2 in range(1, N0):
                    if t1 * t2 + 1 > N0: break
                    tot += 1
                    if r(s1*s2+1, t1*t2+1) - 1 < (r(s1+1, t1+1) - 1) * (r(s2+1, t2+1) - 1):
                        bad += 1; ex = ex or (s1, s2, t1, t2)
    res['X1 Abbott product'] = (tot, bad, ex)
    # X2
    bad = bad2 = tot = 0; ex = ex2 = None
    for k in range(3, N0 + 1):
        for p in range(2, N0 + 1):
            for q in range(p, N0 + 1):
                if p + q - 1 > N0: break
                tot += 1
                v = r(k, p + q - 1)
                if v < r(k, p) + r(k, q) - 1: bad += 1; ex = ex or (k, p, q)
                if v < r(k, p) + r(k, q) + k - 3: bad2 += 1; ex2 = ex2 or (k, p, q)
    res['X2 disjoint union'] = (tot, bad, ex); res['X2 Xu-Xie'] = (tot, bad2, ex2)
    # X3
    bad = tot = 0; ex = None
    for k in range(3, N0 + 1):
        for l in range(3, N0 + 1):
            tot += 1
            if r(k, l) < r(k, l - 1) + 2 * k - 3: bad += 1; ex = ex or (k, l)
    res['X3 BEFS increment'] = (tot, bad, ex)
    # X4
    bad = tot = 0; ex = None
    for k in range(2, (N0 + 1) // 2 + 1):
        for l in range(5, N0 + 1):
            tot += 1
            if r(2 * k - 1, l) < 4 * r(k, l - 1) - 3: bad += 1; ex = ex or (k, l)
    res['X4 r(2k-1,l) >= 4r(k,l-1)-3'] = (tot, bad, ex)
    # X5
    bad = tot = 0; ex = None
    for k in range(1, N0):
        if 3 * k + 1 <= N0 and k >= 2:
            tot += 1
            if r(3, 3 * k + 1) < 4 * r(3, k + 1) - 3: bad += 1; ex = ex or ('3k+1', k)
        if 4 * k + 1 <= N0:
            tot += 1
            if r(3, 4 * k + 1) < 6 * r(3, k + 1) - 5: bad += 1; ex = ex or ('4k+1', k)
    res['X5 R(3,.) constructions'] = (tot, bad, ex)
    # X6
    bad = tot = 0; ex = None
    for k in range(1, N0):
        tot += 1
        if r(k + 1, k + 1) > 50 * r(k, k): bad += 1; ex = ex or k
    res['X6 r(k+1,k+1) <= 50 r(k,k)'] = (tot, bad, ex)
    print(f"Theorem 163 model, exact integers, arguments <= {N0}")
    for kname, (tot, bad, ex) in res.items():
        print(f"  {kname:34s} instances {tot:7d}  violations {bad:6d}" + (f"  first: {ex}" if ex else ""))

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 40)
