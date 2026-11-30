# Paper 1 in plain language

*A plain-language companion to "Fekete's lemma on narrow, off-centre and averaged windows, and the ratio of
consecutive diagonal Ramsey numbers" ([`main.pdf`](main.pdf); Polish translation [`main-pl.pdf`](main-pl.pdf)).
The paper is a draft: it has not been peer reviewed, submitted to a journal or posted on arXiv. Polish version of
this page: [`plain-language-pl.md`](plain-language-pl.md).*

The paper has two parts: a family of results about when averages settle down (Fekete-type lemmas), and an explicit
bound on how fast the diagonal Ramsey numbers can grow from one size to the next. The second part is what lets the
first part be applied to a famous open problem of Erdős.

## Part 1: when does an average settle down?

Suppose $a(n)$ is the cost of a job of size $n$, and splitting never hurts: $a(n+m)\le a(n)+a(m)$. **Fekete's
lemma** says that the cost per unit, $a(n)/n$, then tends to a limit. De Bruijn and Erdős (1952) showed that
a small error term is allowed, and that it is enough to require the inequality for **balanced splits**, where the
two parts differ by at most a factor of 2. Füredi and Ruzsa (2020) showed that any fixed factor $\mu>1$ will do,
and asked whether even narrower windows could work: splits where $m$ is at most $n+r(n)$, with $r(n)$ growing more
slowly than $n$. They guessed that the answer was no.

The paper answers their question for sequences that do not jump (each step $a(n+1)-a(n)$ is bounded):

- **Theorem 1.1 and 1.2 (narrow windows).** The answer is decided exactly by whether the series
  $\sum_N (r(N)/N)^2/N$ diverges. If it diverges, the limit exists; this allows, for example,
  $r(N)=N/\sqrt{\log N}$. If it converges, there is a counterexample: an increasing sequence that satisfies the
  inequality exactly on the window, yet whose cost per unit oscillates forever.
- **Theorem 1.3 (fixed windows).** Any fixed range of split ratios is enough, even one that excludes balanced
  splits altogether (for example, only splits where one part is 2 to 3 times the other). No monotonicity or
  bounded-step assumption is needed; only the small-error condition remains.
- **Theorem 1.4 (averaged windows).** It is enough that the inequality holds *on average* over a range of splits,
  and only at sizes where $a(n)/n$ is close to its highest long-run level.

**Why there is a sharp threshold.** On a logarithmic scale, a sequence that obeys only perfectly balanced splits
can carry a repeating wave that never dies out. Each slightly unbalanced split nudges that wave like one step of a
random walk, with a spread proportional to the imbalance. Whether the wave is eventually flattened depends on the
total spread, which is the series above.

## Part 2: consecutive Ramsey numbers

The **Ramsey number $R(k,k)$** is the smallest party size that guarantees $k$ guests who all know each other or
$k$ guests who are all strangers. These numbers grow exponentially, somewhere between about $1.41^k$ and $3.8^k$.
Whether $R(k,k)^{1/k}$ tends to a limit is **Erdős problem #77**, and it is open.

Taking logarithms, $L(k)=\log_2R(k,k)$, turns questions about this limit into questions about $L(k)/k$, which is
exactly the setting of Part 1. But the window theorems need $L$ to have bounded steps, which means that
$R(k+1,k+1)/R(k,k)$ must stay bounded.

**Theorem 1.5.** $R(k+1,k+1)\le 50\,R(k,k)$ for every $k$, and for large $k$ the ratio is at most about 48.29.

That the ratio is bounded already followed from an old theorem of Erdős and Szemerédi, but without an explicit
constant; a 2026 explicit version of that theorem gives about 4718. The classical bound, $2(k-1)R(k,k)+2$, grows
with $k$. The paper's argument is short and self-contained: in a colouring with no large one-coloured group, it
counts the people around a largest red group, with a tuning parameter chosen near $0.041k$. "At most 50 for every
$k$" combines an exact computer check for $k\le1500$ (the worst ratio is 47.63, at $k=1478$) with an estimate for
$k\ge1000$.

**Corollary 1.6.** Combining the two parts gives several conditions, each weaker than the classical one, that
would imply that the limit in Erdős problem #77 exists.

## What the paper does not claim

- It does not solve Erdős problem #77. The corollary is a reduction: its conditions are still statements about
  Ramsey numbers that would have to be proved from colourings. The averaged condition is only modestly weaker than
  the pointwise one at the sizes that matter.
- That the ratio is bounded may be regarded as folklore. The new parts are the explicit constant 50 and the window
  theorems; no earlier explicit constant or window version of Fekete's lemma was found in the literature.
- The computer checks use exact rational and interval arithmetic. A formal proof in Lean covers an earlier, cruder
  constant (8000) and the fixed-window and averaged-window lemmas, not the constant 50 or the narrow-window
  theorems.
- The paper has not been peer reviewed.

## Glossary

- **Subadditive:** splitting a job never costs more than doing it whole: $a(n+m)\le a(n)+a(m)$.
- **Window:** the set of splits $n+m$ for which the inequality is required.
- **Highest long-run level (limit superior):** the largest value that $a(n)/n$ keeps returning close to.
- **Explicit constant:** a number actually written down, as opposed to one that is only known to exist.
