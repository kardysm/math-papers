# Paper 2 in plain language

*A plain-language companion to "Convolution powers of a log-concave sequence are log-concave relative to the
negative binomial" ([`main.pdf`](main.pdf); Polish translation [`main-pl.pdf`](main-pl.pdf)). The paper is a
draft: it has not been peer reviewed, submitted to a journal or posted on arXiv. Polish version of this page:
[`plain-language-pl.md`](plain-language-pl.md).*

## Smooth, single-peaked sequences

A sequence of non-negative numbers $u_0,u_1,u_2,\dots$ is **log-concave** if every term squared is at least the
product of its two neighbours: $u_i^2\ge u_{i-1}u_{i+1}$. Equivalently, the ratio of each term to the one before
never goes up. Such a sequence rises and falls smoothly, with a single peak and no dips. Binomial coefficients and
Poisson probabilities are typical examples, and a geometric sequence $1,c,c^2,\dots$ is the borderline case, with
all those ratios equal.

Log-concavity is useful partly because it survives addition: the sum of two independent random numbers with
log-concave distributions again has a log-concave distribution. In the language of sequences, the **convolution**
of two log-concave sequences is log-concave.

**Relative log-concavity** compares a distribution $f$ with a reference distribution $g$: $f$ is log-concave
relative to $g$ if the ratio $f_i/g_i$ is log-concave. With a geometric reference this is ordinary log-concavity;
with a binomial or Poisson reference it is a stronger property called ultra-log-concavity.

## The question

In 2010 Yu asked when relative log-concavity survives convolution, and for interesting instances where it
does. Two were known. Liggett's theorem covers the binomial reference, and a theorem of Davenport and Pólya covers
the **negative binomial** in the opposite direction. (The negative binomial distribution $\mathrm{nb}(N,r)$ is the
distribution of a sum of $N$ independent geometric random numbers.) The missing case was: is a sum of
log-concave random numbers log-concave relative to the negative binomial?

## The result

**Theorem 1.** Let $f$ be a log-concave distribution on $0,1,2,\dots$ with $f_0>0$. Add $N$ independent copies.
The distribution of the sum is log-concave relative to $\mathrm{nb}(N,r)$, for every whole number $N\ge1$ and
every $r$ between 0 and 1.

There is also a counting version. Take a log-concave sequence $a$ with $a_0=1$, and look at all the ways of
splitting $j$ into $N$ ordered non-negative parts. Give each splitting the weight $a_{X_1}a_{X_2}\cdots a_{X_N}$,
where the $X_m$ are its parts. Then the **average weight** is log-concave in $j$. **Theorem 2** adds that it is also
log-concave in $N$, and that the whole table of averages has a stronger joint property (it is "totally positive of
order two").

A concrete case: count the ways to write $j$ as an ordered sum of $N$ parts, each between 0 and $q$. As a
proportion of all ordered splittings of $j$ into $N$ parts, this count is log-concave in $j$ and in $N$.

## Why it works

The proof grows a random splitting one unit at a time, like a Pólya urn: each new ball goes into a box with
probability proportional to the box's content plus one. Each box's weight changes in a way that depends only on its
own content. A lemma with two parts compares the resulting distributions in the "likelihood-ratio order", and the three
inequalities follow from those comparisons.

## The conditions are needed

- **$N$ must be a whole number.** For $N=3/2$ the statement already fails.
- **The copies must be identical.** For two different geometric distributions the ratio is log-*convex*, not
  log-concave, so the version with different summands is false.

## What the paper does not claim

- It answers one natural instance of Yu's open problem (his equation 2.9), not the general problem.
- The proofs are by hand. A computer check in exact arithmetic (23,400 cases, plus 22,315 checked independently)
  found no failure; it confirms the results but is not part of the proof.
- A literature search found no earlier statement of the result. The community working on these questions is small,
  so a thesis or a talk could still contain it.
- The paper has not been peer reviewed.

## Glossary

- **Distribution:** the list of probabilities of the values $0,1,2,\dots$ of a random number.
- **Convolution:** the operation that gives the distribution of a sum of independent random numbers.
- **Geometric and negative binomial distributions:** the number of failures before the first success in repeated
  trials is geometric; the number before the $N$-th success is negative binomial.
- **Likelihood-ratio order:** one distribution is "larger" than another if the ratio of their probabilities
  increases with the value.
