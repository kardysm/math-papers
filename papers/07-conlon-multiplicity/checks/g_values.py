#!/usr/bin/env python3
"""The one-sided exponent g: values, the identity 2^{-g'} + 2^{-(2g - t g')} = 1, and Conlon's recursion
M_{k,l} = (M_{k,l-1}^{-1/mu} + M_{k-1,l}^{-1/mu})^{-mu}, mu = max(k,l) (Conlon, Theorem 4), with the shift of
the corresponding balanced thresholds."""
import mpmath as mp, math
mp.mp.dps = 30
def I(u):
    f = lambda v: 1 / (v ** 2 * (2 ** v - 1))
    return mp.quad(f, [u, 1, 10, mp.inf]) if u < 1 else mp.quad(f, [u, 10 * u + 10, mp.inf])
def u_of_t(t): return mp.findroot(lambda u: u * I(u) - t, (mp.mpf('1e-4'), mp.mpf(60)), solver='bisect')
def g(t):
    u = u_of_t(t); w = -mp.log(1 - 2 ** (-u), 2); return (t * u + w) / 2, u, w
for t in [1, 2, 3, 4]:
    gv, u, w = g(mp.mpf(t))
    print(f"t={t}: g={mp.nstr(gv,10)} 2^g={mp.nstr(2**gv,8)} u=g'={mp.nstr(u,10)} identity residual={mp.nstr(2**(-u)+2**(-(2*gv-t*u))-1,3)}")
# derivative check g'(t) = u by finite difference
t0 = mp.mpf('1.3'); h = mp.mpf('1e-8')
print("g'(1.3) finite difference vs u:", mp.nstr((g(t0+h)[0]-g(t0-h)[0])/(2*h),10), mp.nstr(u_of_t(t0),10))
tt = mp.findroot(lambda t: g(t)[0] - mp.log(mp.mpf('3.7992'), 2), (mp.mpf(3.8), mp.mpf(4.0)), solver='bisect')
print("g(t) = log2 3.7992 at t =", mp.nstr(tt, 12))
# Conlon's Theorem 4 recursion in log form, and the shift of its balanced thresholds
T = 1600
lm = {}  # -log2 M
lc = {}  # log2 of shift c (approx via max-plus of log2(1/s) + log2(k+l))
W = {}
for k in range(1, T + 1):
    for l in range(1, T + 1):
        if k == 1 or l == 1:
            lm[k, l] = 0.0; W[k, l] = 0.0; continue
        mu = max(k, l)
        a, b = lm[k, l - 1], lm[k - 1, l]
        # M = (M1^{-1/mu} + M2^{-1/mu})^{-mu}:  -log2 M = mu*log2(2^{a/mu} + 2^{b/mu})
        m = max(a, b) / mu
        val = mu * (m + math.log2(2 ** (a / mu - m) + 2 ** (b / mu - m)))
        lm[k, l] = val
        # balanced threshold: tau^mu M_{k,l-1} = M_{k,l}  ->  -log2 tau = (val - a)/mu
        ca = (val - a) / mu; cb = (val - b) / mu   # -log2 tau, -log2 (1-tau)
        W[k, l] = max(W[k, l - 1] + ca, W[k - 1, l] + cb)
for t in [100, 400, 1600]:
    print(f"t={t}: -log2 M_tt/t^2 = {lm[t,t]/t**2:.5f}   (log2 c_tt)/(2t) <= {(W[t,t]+math.log2(2*t))/(2*t):.4f}")
print("log2 C = g(1) =", mp.nstr(g(mp.mpf(1))[0], 10))
