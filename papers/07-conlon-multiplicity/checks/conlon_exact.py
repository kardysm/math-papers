#!/usr/bin/env python3
"""Theorem 4.1: the exact solutions of Conlon's ODE  t' = ln t * t(1-t)/(x-(1+x)t),  t(0) = eps.

With F(t) = int_0^t ds/((1-s) ln^2 s), the solution is the inverse of x_eps(t) = (-ln t)(F(t) - F(eps)).
This script checks, in 40-digit arithmetic:
  1. x_eps really solves the ODE (dt/dx = 1/x_eps'(t) equals the right-hand side);
  2. F < G = t/((1-t)(-ln t)) on (0,1), the inequality that makes x_eps increasing;
  3. I(u) = ln 2 * F(2^-u), which identifies T = x_0^{-1} with the curve x = u I(u), T = 2^-u;
  4. t_eps(1) from the exact formula against the LSODA values in conlon_ode.txt;
  5. the limit T(1), u* and C = (T(1)(1-T(1)))^(-1/2) = 2^g(1).
"""
from mpmath import mp, mpf, quad, log, findroot, diff, inf, sqrt, nstr

mp.dps = 40
F = lambda t: quad(lambda s: 1 / ((1 - s) * log(s) ** 2), [0, t])
G = lambda t: t / ((1 - t) * (-log(t)))
x_eps = lambda t, eps: (-log(t)) * (F(t) - F(eps))
rhs = lambda x, t: log(t) * t * (1 - t) / (x - (1 + x) * t)
I = lambda u: quad(lambda v: 1 / (v ** 2 * (2 ** v - 1)), [u, u + 1, u + 10, inf])

print("1. ODE residual of the inverse of x_eps:")
worst = mpf(0)
for eps in [mpf('1e-1'), mpf('1e-3'), mpf('1e-6'), mpf('1e-12')]:
    for t in [mpf('0.001'), mpf('0.05'), mpf('0.3'), mpf('0.6'), mpf('0.69'), mpf('0.9'), mpf('0.99')]:
        if t <= eps:
            continue
        x = x_eps(t, eps)
        r = abs(1 / diff(lambda s: x_eps(s, eps), t) - rhs(x, t))
        worst = max(worst, r)
print("   max |dt/dx - RHS| over 25 sample points:", nstr(worst, 3))

print("2. min of G - F on a grid of 999 points in (0,1):",
      nstr(min(G(mpf(k) / 1000) - F(mpf(k) / 1000) for k in range(1, 1000)), 6))

print("3. max |I(u) - ln2 F(2^-u)| at u = 0.1, 0.5, 1, 2, 5, 10:",
      nstr(max(abs(I(mpf(u)) - log(2) * F(2 ** (-mpf(u)))) for u in ['0.1', '0.5', '1', '2', '5', '10']), 3))

print("4. t_eps(1): exact formula vs LSODA (checks/conlon_ode.txt):")
lsoda = {'1e-3': '0.6992330609', '1e-4': '0.6992320046', '1e-5': '0.6992319426',
         '1e-6': '0.6992319385', '1e-8': '0.6992319382'}
T1 = findroot(lambda t: (-log(t)) * F(t) - 1, mpf('0.699'))
for e, v in lsoda.items():
    eps = mpf(e)
    t1 = findroot(lambda t: x_eps(t, eps) - 1, mpf('0.699'))
    print(f"   eps={e}: exact {nstr(t1, 13)}  LSODA {v}   t_eps(1)-T(1) = {nstr(t1 - T1, 4)}"
          f"  (eps/ln^2 eps = {nstr(eps / log(eps) ** 2, 4)})")

u = -log(T1) / log(2)
print("5. T(1) =", nstr(T1, 25))
print("   u*   =", nstr(u, 25), "  u* I(u*) - 1 =", nstr(u * I(u) - 1, 3))
print("   C    = (T(1)(1-T(1)))^(-1/2) =", nstr((T1 * (1 - T1)) ** mpf(-0.5), 25))
print("   2^u*/sqrt(2^u*-1)            =", nstr(2 ** u / sqrt(2 ** u - 1), 25))
w = -log(1 - 2 ** (-u)) / log(2)
print("   2^g(1), g(1) = (u*+w(u*))/2   =", nstr(2 ** ((u + w) / 2), 25), "  g(1) =", nstr((u + w) / 2, 20))
