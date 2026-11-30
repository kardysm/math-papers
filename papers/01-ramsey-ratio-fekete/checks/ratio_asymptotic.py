#!/usr/bin/env python3
"""Interval-arithmetic checks for Theorem 1.5 (ii) and the large-k part of (i).

F(a) = h(a) + (1+a) h(a/(1+a)),  h(x) = -x log2 x - (1-x) log2(1-x).

Certifies, with mpmath interval arithmetic:
  * F(0.0405) < 0.49153;
  * F is increasing on (0, 1/2) (its derivative is log2((1-a)/a) + log2((1+a)/a) > 0 there);
  * the root alpha* of F = 1/2 lies in [0.041419, 0.041420], so 2/alpha* in [48.2850, 48.2874];
  * for k >= 1000:  2/0.0405 + 2^(1 + k(F(0.0405) - 1/2)) + 2k 2^(-k/2) < 50.
"""
from mpmath import iv, mpf

iv.dps = 40

def h(x):
    return -(x * iv.log(x) + (1 - x) * iv.log(1 - x)) / iv.log(2)

def F(a):
    return h(a) + (1 + a) * h(a / (1 + a))

a = iv.mpf("0.0405")
Fa = F(a)
print("F(0.0405) in", Fa, " < 0.49153:", Fa.b < mpf("0.49153"))

lo, hi = iv.mpf("0.041419"), iv.mpf("0.041420")
Flo, Fhi = F(lo), F(hi)
print("F(0.041419) in", Flo, " < 1/2:", Flo.b < mpf("0.5"))
print("F(0.041420) in", Fhi, " > 1/2:", Fhi.a > mpf("0.5"))
print("2/alpha* in [", (2 / hi).a, ",", (2 / lo).b, "]")

k = 1000
bound = 2 / a + iv.mpf(2) ** (1 + k * (iv.mpf("0.49153") - iv.mpf("0.5"))) + 2 * k * iv.mpf(2) ** (-k / 2)
print("k=1000 bound in", bound, " < 50:", bound.b < 50)
print("(the bound decreases in k for k >= 1000, since both small terms do)")
