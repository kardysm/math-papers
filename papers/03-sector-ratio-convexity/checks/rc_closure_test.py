#!/usr/bin/env python3
"""Evidence for Conjecture (RC closed under convolution), exact rationals.

RC: positive p_0..p_d with rho_0 = 0, rho_j = p_{j-1}/p_j convex on {0,...,d}.
Random RC sequences are generated from non-decreasing increment lists of several shapes
(equal increments = truncated Poisson, two levels, jumps, random); we test a*b and a*b*c.
Also: random polynomials with ALL zeros in the 45-degree sector (the theorem), and
pi/3-sector polynomials as a control (must fail sometimes).
"""
import random, math, sys
from fractions import Fraction as F

def rho_of(p): return [F(0)] + [p[k - 1] / p[k] for k in range(1, len(p))]
def rc(p):
    r = rho_of(p); return all(r[k + 1] + r[k - 1] >= 2 * r[k] for k in range(1, len(p) - 1))
def conv(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i + j] += x * y
    return c
def from_inc(inc):
    rho = [F(0)]
    for x in inc: rho.append(rho[-1] + x)
    p = [F(1)]
    for k in range(1, len(rho)): p.append(p[-1] / rho[k])
    return p
def gen(rng, d, mode):
    if mode == 'affine':
        c = F(rng.randint(1, 20), rng.randint(1, 20)); inc = [c] * d
    elif mode == 'twolevel':
        c = F(rng.randint(1, 20), rng.randint(1, 20)); j = rng.randint(0, d)
        inc = [c] * j + [c * rng.choice([1, 2, 10, 100, 1000])] * (d - j)
    elif mode == 'jump':
        base = F(rng.randint(1, 20), rng.randint(1, 40))
        inc = sorted(base * rng.choice([1, 1, 1, F(1001, 1000), 3, 50, 10 ** 4]) for _ in range(d))
    else:
        inc = sorted(F(rng.randint(1, 1000), rng.randint(1, 1000)) for _ in range(d))
    return from_inc(inc)
def sector_poly(rng, nq, nl, theta):
    P = [F(1)]
    for _ in range(nq):
        ph = rng.uniform(0, theta); r = F(10 ** rng.uniform(-1.5, 1.5)); c = F(math.cos(ph))
        P = conv(P, [r * r, 2 * r * c, F(1)])
    for _ in range(nl):
        P = conv(P, [F(10 ** rng.uniform(-1.5, 1.5)), F(1)])
    return P
if __name__ == "__main__":
    rng = random.Random(7); modes = ['affine', 'twolevel', 'jump', 'rand']
    bad2 = 0
    for _ in range(20000):
        a = gen(rng, rng.randint(1, 9), rng.choice(modes)); b = gen(rng, rng.randint(1, 9), rng.choice(modes))
        assert rc(a) and rc(b)
        bad2 += not rc(conv(a, b))
    bad3 = 0
    for _ in range(3000):
        a, b, c = (gen(rng, rng.randint(1, 5), rng.choice(modes)) for _ in range(3))
        bad3 += not rc(conv(conv(a, b), c))
    print(f"pairs a*b: 20000 tested, RC lost {bad2}")
    print(f"triples a*b*c: 3000 tested, RC lost {bad3}")
    s45 = sum(not rc(sector_poly(rng, rng.randint(1, 8), rng.randint(0, 6), math.pi / 4)) for _ in range(500))
    s45b = sum(not rc(sector_poly(rng, rng.randint(1, 8), 0, 0.0) ) for _ in range(100))
    s60 = sum(not rc(sector_poly(rng, rng.randint(1, 8), rng.randint(0, 6), math.pi / 3)) for _ in range(500))
    print(f"45-degree sector polynomials: 500 tested, not RC: {s45}  (real-rooted: 100 tested, not RC: {s45b})")
    print(f"60-degree sector polynomials (control): 500 tested, not RC: {s60} (expected > 0)")
