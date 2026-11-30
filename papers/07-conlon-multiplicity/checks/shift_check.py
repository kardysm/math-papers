#!/usr/bin/env python3
"""Brute-force check of Theorem 2.1 (Conlon's recursion with an explicit shift): every red/blue colouring of K_n
has >= U_{k,l}(n-c_{k,l})_+^k ordered red K_k or >= V_{k,l}(n-c_{k,l})_+^l ordered blue K_l.
All colourings for n <= 6; random colourings for n = 7..9.  Three threshold arrays.  Exact rationals."""
import itertools, random
from fractions import Fraction as F
from math import factorial

def tables(K, L, tau):
    U, V, c = {}, {}, {}
    for k in range(1, K + 1):
        for l in range(1, L + 1):
            if k == 1 or l == 1:
                U[k, l] = V[k, l] = F(1); c[k, l] = F(0); continue
            t = tau(k, l)
            U[k, l] = min(t ** k * U[k, l - 1], (1 - t) ** k * U[k - 1, l])
            V[k, l] = min(t ** l * V[k, l - 1], (1 - t) ** l * V[k - 1, l])
            c[k, l] = max(1 + c[k, l - 1] / t, 1 + c[k - 1, l] / (1 - t))
    return U, V, c

def count(n, red, k, colour):
    tot = 0
    for Q in itertools.combinations(range(n), k):
        if all(red[p] == colour for p in itertools.combinations(Q, 2)):
            tot += 1
    return tot * factorial(k)   # ordered

arrays = {'1/2': lambda k, l: F(1, 2), 'k/(k+l)': lambda k, l: F(k, k + l), 'skew': lambda k, l: F(2, 3) if k > l else F(1, 3)}
rng = random.Random(5)
bad = tests = 0
for n in range(2, 10):
    pairs = list(itertools.combinations(range(n), 2))
    cols = itertools.product([True, False], repeat=len(pairs)) if n <= 6 else (tuple(rng.random() < 0.5 for _ in pairs) for _ in range(3000))
    tabs = {name: tables(4, 4, f) for name, f in arrays.items()}
    for col in cols:
        red = dict(zip(pairs, col))
        cnt = {(k, c): count(n, red, k, c) for k in (2, 3, 4) for c in (True, False)}
        for name, (U, V, c) in tabs.items():
            for k in (2, 3, 4):
                for l in (2, 3, 4):
                    s = max(F(0), n - c[k, l]); tests += 1
                    if not (cnt[k, True] >= U[k, l] * s ** k or cnt[l, False] >= V[k, l] * s ** l):
                        bad += 1
print(f"Theorem 2.1 brute force: {tests} (colouring, array, k, l) cases, {bad} violations")
