#!/usr/bin/env python3
"""Recompute, in exact rational arithmetic, the best optimisers saved by rc_adversarial.py.
The ray weights are converted exactly from their floating-point values, so the exact sign is that of a genuine pair of
RC sequences.  A negative exact value would be a counterexample to Conjecture 6.1."""
import json, math, sys
from fractions import Fraction as Fr

def seq(logw):
    e = [Fr(math.exp(max(-40, min(40, w)))) for w in logw]
    d = len(e)
    rho = [sum(e[i] * max(0, k - i) for i in range(d)) for k in range(1, d + 1)]
    a = [Fr(1)]
    for r in rho:
        a.append(a[-1] / r)
    return a, e

res = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'rc_adversarial_best.json'))
for v, (da, db, x) in res:
    a, ea = seq(x[:da]); b, eb = seq(x[da:da + db])
    c = [sum(a[i] * b[k - i] for i in range(len(a)) if 0 <= k - i < len(b)) for k in range(len(a) + len(b) - 1)]
    rho = [Fr(0)] + [c[k - 1] / c[k] for k in range(1, len(c))]
    d2 = [(rho[k + 1] - 2 * rho[k] + rho[k - 1]) / (rho[k + 1] + rho[k - 1]) for k in range(1, len(rho) - 1)]
    m = min(d2)
    print(f"degrees {da},{db}: float objective {v:.2e}; exact minimum {float(m):.3e} at index {d2.index(m) + 1} "
          f"of {len(rho) - 1}; non-negative: {m >= 0}; largest later/first ray weight a {float(max(ea[1:]) / ea[0]):.1e},"
          f" b {float(max(eb[1:]) / eb[0]):.1e}")
