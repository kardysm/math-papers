# Paper 6 in plain language

*A plain-language companion to "Two remarks on the diagonal conjecture for Ramsey numbers"
([`main.pdf`](main.pdf); Polish translation [`main-pl.pdf`](main-pl.pdf)). The paper is a draft: it has not
been peer reviewed, submitted to a journal or posted on arXiv. Polish version of this page:
[`plain-language-pl.md`](plain-language-pl.md).*

## Ramsey numbers

Picture a party. Any two guests either know each other or they don't. Ramsey's theorem says that a large
enough party always contains either a group of $s$ guests who all know each other, or a group of $t$ guests
no two of whom have met. The **Ramsey number $R(s,t)$** is the smallest party size that guarantees this.

The classic example is $R(3,3)=6$. Among any 6 people there are 3 mutual friends or 3 mutual strangers. With
5 people this can fail.

Ramsey numbers grow very fast and are extremely hard to compute. Nobody knows $R(5,5)$ exactly; it is at least 43.
The "balanced" numbers $R(k,k)$ are known to grow exponentially, roughly like $b^k$ for some base $b$ between about
1.414 and 3.8.

- The lower end, $\sqrt2\approx1.414$, is Paul Erdős's 1947 bound, obtained from random parties. **Nobody has
  improved this base since.**
- The upper end has come down from 4 (Erdős and Szekeres, 1935) to about 3.8 in recent work.

## The diagonal conjecture

Fix the total $s+t$, say $s+t=10$, and compare the pairs $(5,5)$, $(4,6)$ and $(3,7)$. The **diagonal
conjecture** of Liang, Radziszowski and Xu (2019) says that the balanced pair needs the largest party, and that
the numbers shrink as the pair becomes more lopsided:

$$R(s,t)\ \ge\ R(s-1,\,t+1)\qquad\text{whenever } 3\le s\le t.$$

For example, $R(5,5)\ge43$ while $R(4,6)\le40$. The conjecture is proved when $s$ is 3 or 4, and in a few cases
with $s=5$. It is already open for $R(6,6)$ against $R(5,7)$.

## First remark: the conjecture holds for lopsided pairs

**Theorem 2.** For each fixed $s$, the conjecture holds once $t$ is large enough.

Why: a 2026 preprint by Bradač shows that $R(s,t)$ grows at least about as fast as $t^{s-1}$, up to logarithmic
factors. A 1935 bound of Erdős and Szekeres shows that $R(s-1,t+1)$ grows at most like $t^{s-2}$. One extra
power of $t$ always wins in the end, so for large $t$ the left side is the bigger one.

The argument is two lines long. It was not possible before, because older lower bounds grew too slowly: the best
of them, by Bohman and Keevash, only settled the cases $s\le4$, which were already known. Bradač reports that the
step that makes his bound strong enough was found by an internal OpenAI model.

Limits: the paper cannot say *how* large $t$ must be, because Bradač's constant is not explicit. And this
argument never reaches the balanced pairs.

## Second remark: near the balance point, the conjecture is as hard as an 80-year-old problem

**Theorem 3.** If the conjecture holds for all pairs with $t\le1.366\,s$ (pairs that are not too lopsided), then
the balanced Ramsey numbers grow at least like $1.4498^k$, faster than Erdős's $\sqrt2^{\,k}\approx1.414^k$.

Why: the conjecture lets you walk from the balanced pair $(k,k)$, keeping the total fixed, to a lopsided pair,
and the number can only go down along the way:

$$R(k,k)\ \ge\ R(k-1,k+1)\ \ge\ R(k-2,k+2)\ \ge\ \dots$$

For lopsided pairs, Bradač proved strong lower bounds, and the chain carries them back to $R(k,k)$. Stop too
early and Bradač's bound is weak, because the pair is still nearly balanced. Go too far and the smaller entry of
the pair, $s$, becomes too small. The best stopping point is the ratio $(1+\sqrt3)/2\approx1.366$, which gives the
base $2^{4-2\sqrt3}\approx1.4498$.

What this means:

- **Proving** the conjecture on that band would improve a lower bound that has stood since 1947. So the
  conjecture near the balanced line is at least as hard as that famous problem, which may explain why it has
  resisted proof.
- **Disproving** it would follow from showing that $R(k,k)\le1.4498^k$ for infinitely many $k$.

## The balanced step alone is not enough

One might hope that the balanced step $R(t,t)\ge R(t-1,t+1)$ alone gives the same conclusion. It does not. The
paper builds a "fake" Ramsey function that satisfies that step and the lower bounds of Bradač and of Ma, Shen
and Xie. For small values (up to 121) it also satisfies the classical upper bounds of Erdős–Szekeres and Walker.
Yet on the diagonal it grows only like $\sqrt2^{\,k}$. So the argument needs the whole band, not just the
diagonal step.

## Only Bradač's construction is strong enough

The argument needs a lower bound for lopsided pairs that is well above what random parties give. The paper
checks the alternatives:

- The plain random-party method (the first-moment method) gives nothing: at best it reproduces $\sqrt2$.
- The improvement of Ma, Shen and Xie is less than a $10^{-19}$ fraction of what is needed.
- Two other recent improvements (Hunter–Milojević–Sudakov and Lin–Niu) give no explicit gain near the balance
  point.

## What the paper does not claim

- It does not prove the conjecture near the balanced line, and it does not improve Erdős's 1947 bound.
  Theorem 3 is conditional: *if* the conjecture holds on the band, *then* the bound improves.
- Both results depend on Bradač's preprint, which has not been peer reviewed. It was still at version 3 on
  26 November 2026. For s ≥ 5 the first result also follows from two OpenAI preprints of September 2026, which
  are not peer reviewed either.
- The numbers in the paper are checked by [`checks/counterexamples.py`](checks/counterexamples.py) in 50-digit
  arithmetic.

## Glossary

- **Lower bound, upper bound:** a proven "at least" and "at most".
- **Base:** if a quantity grows like $b^k$, then $b$ is its base. Raising the base from 1.414 to 1.4498 is a
  large improvement, because the gap multiplies with every step of $k$.
- **Preprint:** a paper made public before peer review.
