#!/usr/bin/env python3
"""Conlon's constant: ODE solutions t_eps(1) versus the closed form 2^{u*}/sqrt(2^{u*}-1), u* I(u*) = 1.
Also checks numerically that T(x) = 2^{-u}, x = u I(u) satisfies the ODE at sample points."""
import numpy as np
from scipy.integrate import solve_ivp
import mpmath as mp
mp.mp.dps = 30
def I(u):
    f = lambda v: 1 / (v ** 2 * (2 ** v - 1))
    return mp.quad(f, [u, 1, 10, mp.inf]) if u < 1 else mp.quad(f, [u, 10 * u + 10, mp.inf])
rhs = lambda x, t: np.log(t) * t * (1 - t) / (x - (1 + x) * t)
print("ODE t' = ln t * t(1-t)/(x-(1+x)t), t(0)=eps, LSODA rtol=1e-12:")
for eps in [1e-3, 1e-4, 1e-5, 1e-6, 1e-8, 1e-10, 1e-12]:
    s = solve_ivp(rhs, [0, 1], [eps], method='LSODA', rtol=1e-12, atol=1e-14)
    L = s.y[0, -1]
    print(f"  eps={eps:.0e}  t_eps(1)={L:.10f}  (L(1-L))^(-1/2)={1/np.sqrt(L*(1-L)):.10f}")
u = mp.findroot(lambda u: u * I(u) - 1, (mp.mpf('0.05'), mp.mpf(1)), solver='bisect')
T1 = 2 ** (-u)
print("closed form: u* =", u, " T(1)=2^-u* =", T1, " C = 2^u*/sqrt(2^u*-1) =", 2 ** u / mp.sqrt(2 ** u - 1))
print("residual of the explicit solution in the ODE at sample u:")
for uu in [mp.mpf('0.3'), mp.mpf('0.516'), mp.mpf(1), mp.mpf(2), mp.mpf(4)]:
    x = uu * I(uu); T = 2 ** (-uu)
    dxdu = I(uu) - 1 / (uu * (2 ** uu - 1)); dTdx = -mp.log(2) * T / dxdu
    rhsv = mp.log(T) * T * (1 - T) / (x - (1 + x) * T)
    print(f"  u={float(uu):5.3f} x={float(x):.6f} T={float(T):.6f} dT/dx - RHS = {mp.nstr(dTdx - rhsv, 5)}")
