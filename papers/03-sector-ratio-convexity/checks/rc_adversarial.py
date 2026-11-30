#!/usr/bin/env python3
# Usage: python3 rc_adversarial.py 48 rc_adversarial_best.json   (48 workers x 40 starts; output in rc_adversarial.txt)
# Then: python3 rc_adversarial_exact.py   (recomputes the best optimisers in exact rationals)
"""Adversarial search for a counterexample to Conjecture 6.1 (RC closed under convolution).
An RC sequence of degree d is parametrised by ray weights e_1..e_d >= 0:
  rho_k = sum_i e_i * max(0, k-i+1)  (convex, rho_0 = 0),  a_0 = 1, a_k = a_{k-1}/rho_k.
Objective: min_k Delta_k(c) / (rho_{k+1}(c) + rho_{k-1}(c)) for c = a*b (scale-free).  Negative = counterexample.
Minimised from many random starts with Nelder-Mead over log-weights, degrees 4..9."""
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool

def seq(logw):
    e = np.exp(np.clip(logw, -40, 40)); d = len(e)
    k = np.arange(1, d + 1)
    rho = np.array([np.sum(e * np.maximum(0, kk - np.arange(1, d + 1) + 1)) for kk in k])
    la = np.concatenate([[0.0], -np.cumsum(np.log(rho))])
    return la  # log a_k

def obj(theta, da, db):
    la, lb = seq(theta[:da]), seq(theta[da:da + db])
    m = max(la.max(), 0) ; a = np.exp(la - la.max()); b = np.exp(lb - lb.max())
    c = np.convolve(a, b)
    if np.any(c <= 0): return 1.0
    rho = np.concatenate([[0.0], c[:-1] / c[1:]])
    d2 = rho[2:] - 2 * rho[1:-1] + rho[:-2]
    return float(np.min(d2 / (rho[2:] + rho[:-2])))

def worker(seed):
    rng = np.random.default_rng(seed)
    best = (1.0, None)
    for _ in range(40):
        da, db = rng.integers(4, 10, size=2)
        x0 = rng.normal(0, 4, size=da + db)
        r = minimize(obj, x0, args=(da, db), method='Nelder-Mead', options={'maxiter': 4000, 'xatol': 1e-10, 'fatol': 1e-14})
        if r.fun < best[0]: best = (r.fun, (int(da), int(db), r.x.tolist()))
    return best

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    with Pool(12) as p: res = p.map(worker, range(n))
    res.sort(key=lambda t: t[0])
    print(f"{n} workers x 40 starts; smallest normalised second difference found:")
    for v, w in res[:8]: print(f"  {v:.3e}  degrees {w[0]},{w[1]}")
    import json; json.dump(res[:5], open(sys.argv[2] if len(sys.argv) > 2 else 'rc_adversarial_best.json', 'w'))
