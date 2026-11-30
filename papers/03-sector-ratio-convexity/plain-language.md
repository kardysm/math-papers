# Paper 3 in plain language

*A plain-language companion to "Polynomials with zeros within 45° of the negative axis have convex coefficient
ratios" ([`main.pdf`](main.pdf); Polish translation [`main-pl.pdf`](main-pl.pdf)). The paper is a draft: it has
not been peer reviewed, submitted to a journal or posted on arXiv. Polish version of this page:
[`plain-language-pl.md`](plain-language-pl.md).*

## Coefficients and where the roots are

Take a polynomial with positive coefficients, $p(t)=p_0+p_1t+\dots+p_dt^d$. Its **coefficient ratios** are
$\rho_k=p_{k-1}/p_k$, with $\rho_0=0$. Many classical properties of the coefficients are statements about these
ratios:

- the coefficients are **log-concave** (they rise and fall smoothly, with one peak) exactly when the ratios
  increase;
- they are **ultra-log-concave**, a stronger property, exactly when $\rho_k/k$ increases;
- if all roots of $p$ are real, **Newton's inequalities** give much stronger control.

Because the coefficients are positive, no root is a positive real number. The roots are somewhere else in the
complex plane, and their position decides how well behaved the coefficients are. All roots on the negative real
axis is the best case. In 2011 Bahls, Devitt-Ryder and Nguyen showed that roots within 60° of the negative axis
are already enough for log-concavity.

## The result

**Theorem 1.1.** If every root of $p$ lies within 45° of the negative real axis, then the ratios
$\rho_0,\rho_1,\dots,\rho_d$ form a **convex** sequence: each increase is at least as large as the one before. The
paper calls this **ratio-convex** (RC).

**Proposition 1.2.** 45° cannot be widened: for every angle between 45° and 90° there is a quadratic with roots at that angle
whose ratios are not convex.

Ratio-convexity sits between the known properties:

$$\text{all roots real}\ \Rightarrow\ \text{RC}\ \Rightarrow\ \text{ultra-log-concave}\ \Rightarrow\ \text{log-concave},$$

and every implication is strict. So the result is the 60°-log-concavity theorem moved one level up: a narrower
angle buys a stronger property.

## Why it works

Every such polynomial is a product of simple factors: a linear factor $t+r$ for each real root, and a quadratic
factor for each pair of complex roots. The proof starts from the constant 1 and multiplies the factors in one at a
time, showing that each step keeps the ratios convex.

- **Linear factors:** a short proof by hand.
- **Quadratic factors (roots within 45°):** the step is reduced to finitely many polynomial inequalities. A computer
  checks them in exact arithmetic by writing each as a polynomial with no negative coefficient (a "certificate").
  As controls, the same check *fails* when the 45° condition is relaxed to 60° or when the convexity assumption is
  dropped, which shows that the certificate really uses both.

## A conjecture

The paper conjectures that multiplying **any** two ratio-convex polynomials gives a ratio-convex polynomial. That
would make the main theorem a short corollary. The evidence:

- it is proved, again by an exact computer certificate, when one factor has degree at most 3;
- 20,000 random pairs and 3,000 random triples never broke it;
- a targeted search for counterexamples (1,920 optimisation runs, with degrees up to 9) found none.

## What the paper does not claim

- The quadratic step is a computer-checked certificate, not a hand proof. A referee may ask for a
  human-readable argument; proving the conjecture would supply one.
- The conjecture is not proved; it is supported by the evidence above.
- The paper has not been peer reviewed.

## Glossary

- **Root (zero):** a value of $t$ where $p(t)=0$; it may be a complex number.
- **Within 45° of the negative axis:** the root's direction from 0 makes an angle of at most 45° with the
  negative real axis.
- **Convex sequence:** a sequence whose successive differences never decrease.
- **Certificate:** a finite computation that proves an inequality when it succeeds, here by exhibiting a polynomial
  whose coefficients are all non-negative.
