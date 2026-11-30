# Paper 4 in plain language

*A plain-language companion to "Robust Ramsey saturation" ([`main.pdf`](main.pdf); Polish translation
[`main-pl.pdf`](main-pl.pdf)). The paper is a draft: it has not been peer reviewed, submitted to a journal
or posted on arXiv. Polish version of this page: [`plain-language-pl.md`](plain-language-pl.md).*

## Colouring a complete graph

Take a set of $n$ people. Colour every pair red if the two people know each other and blue if they do not.
A **clique** of size $k$ is a set of $k$ people all of whose pairs have the same colour. A colouring is
**$K_k$-free** if it has no such one-colour clique of size $k$.

The **Ramsey number $R(k)$** is the smallest $n$ for which every red/blue colouring of $K_n$ contains a
one-colour $K_k$. Ramsey numbers grow very fast, and computing them is notoriously hard.

## Saturation

A $K_k$-free colouring is **saturated** if adding one new vertex, with any colours on its $n$ pairs, always
creates a one-colour $K_k$. In other words, the colouring is maximal with respect to avoiding $K_k$: you
cannot extend it without creating the forbidden clique.

Damásdi, Keszegh, Malec, Tompkins, Wang and Zamora proved that the smallest saturated colouring has exactly
$(k-1)^2$ vertices. The extremal example is a **grid**: arrange the vertices in a $(k-1)\times(k-1)$ array,
make every row a blue clique and every column a red clique. This is far smaller than the Ramsey number, so
saturation by itself says nothing about how large $R(k)$ is.

## Robustness: what if a few pairs are changed?

The paper asks how much of this survives perturbation. A colouring is **$t$-robust** if every $K_k$-free
colouring obtained from it by recolouring at most $t$ pairs is still saturated. Write $\mathrm{sat}_t(k)$
for the smallest number of vertices of a $t$-robust $K_k$-free colouring.

Two extremes are immediate. With $t=0$ this is ordinary saturation, so $\mathrm{sat}_0(k)=(k-1)^2$. With
$t$ at least the total number of pairs, the condition says that no $K_k$-free colouring on one more vertex
exists, so $\mathrm{sat}_t(k)=R(k)-1$. The paper studies the range in between.

## First result: minimum saturated colourings are grids

**Lemma.** Every saturated $K_k$-free colouring on exactly $(k-1)^2$ vertices is a grid: its vertices split
into $k-1$ blue cliques (rows) and $k-1$ red cliques (columns), and every row meets every column once.

Why: take a largest blue clique, remove it, take a largest blue clique of what remains, and repeat. If fewer
than $k-1$ of these cliques have size $k-1$, one can add a new vertex that is red to the large cliques and
blue to the rest; neither colour creates a $K_k$. That contradicts saturation. So the blue cliques already
form $k-1$ rows, and the same argument gives $k-1$ red columns.

This lemma is what makes the next result finite: to show that no minimum saturated colouring is $1$-robust,
it is enough to check grids, not all colourings.

## Second result: the first few values

**Theorem.** For $k=3,4,5,6$, no grid on $(k-1)^2$ vertices is $1$-robust. Hence
$\mathrm{sat}_1(k)\ge(k-1)^2+1$ for these $k$. The paper also determines
$\mathrm{sat}_1(3)=5$ and $\mathrm{sat}_1(4)=12$.

For $k=5$ the paper does not determine the exact value. It searches **circulant** colourings (colourings
of $\mathbb Z_n$ where the colour of a pair depends only on the difference of its vertices) and finds least
orders $22,26,28,28,28,29$ for $t=1,\dots,6$. These give upper bounds such as
$\mathrm{sat}_1(5)\le22$ and $\mathrm{sat}_2(5)\le26$, not exact values.

Why: the checks are exact SAT computations. A program proposes a colouring; a second program looks for a
small set of recolourings and a colouring of one new vertex that would violate robustness; each such
counterexample is added as a constraint, and the loop repeats until a robust colouring or an impossibility
proof is found. The $12$-vertex example for $k=4$ is verified independently by brute force, and its
robustness is exactly $1$ because recolouring two particular pairs destroys saturation.

## Third result: robustness cannot be assembled from pieces

**Corollary.** No $K_k$-free colouring contains two disjoint induced saturated subcolourings.

Why: if a saturated piece sits inside a larger $K_k$-free colouring, adding a vertex outside the piece would
extend the piece without creating a $K_k$, contradicting saturation. So the tempting construction — take
several disjoint saturated copies and join them so that an adversary must spend one recolouring per copy —
cannot work.

## The main open question

The paper asks how $\mathrm{sat}_t(k)$ grows with $t$, and in particular whether $t$-robustness for
$t$ polynomial in $k$ already forces exponential size. It conjectures that
$\mathrm{sat}_1(k)>(k-1)^2$ for every $k\ge3$, and proposes a quantitative version: in a saturated grid,
the number of row and column pairs whose recolouring creates a forbidden clique is at most
$m\binom m2$, where $m=k-1$. The quantitative conjecture implies the first one.

A heuristic remark explains why an exponential lower bound is not available from a simple random-partition
argument: that argument gives only order $\Omega(k)$ when $t=k^{O(1)}$.

## What the paper does not claim

- It does not prove that no minimum saturated colouring is $1$-robust for every $k$. The theorem covers
  $k=3,4,5,6$ by computation, and the general statement is a conjecture.
- It does not determine $\mathrm{sat}_1(5)$ or $\mathrm{sat}_2(5)$ exactly. The values $22$ and $26$ are
  upper bounds from circulant colourings.
- It does not give an exponential lower bound for $\mathrm{sat}_t(k)$; that is the main open question.
- The computations are computer-assisted. They are exact SAT checks, not a hand proof; the scripts and
  outputs are in `checks/`.
- The paper is a draft and has not been peer reviewed.

## Glossary

- **Complete graph $K_n$:** $n$ vertices with every pair joined.
- **Clique $K_k$:** $k$ vertices with every pair joined.
- **$K_k$-free:** contains no one-colour $K_k$.
- **Saturated:** maximal $K_k$-free; adding any vertex creates a $K_k$.
- **Critical colouring:** a $K_k$-free colouring on $R(k)-1$ vertices; adding any vertex creates a $K_k$.
- **$t$-robust:** every $K_k$-free colouring within $t$ recolourings is still saturated.
- **Circulant:** a colouring of $\mathbb Z_n$ whose colour depends only on the difference of the two vertices.
- **SAT / CEGAR:** a Boolean satisfiability solver, used in a counterexample-guided loop.
