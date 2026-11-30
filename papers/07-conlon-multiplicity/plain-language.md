# Paper 7 in plain language

*A plain-language companion to "Conlon's threshold recursion for Ramsey multiplicity: explicit scale, the
exact one-sided exponent, and a closed form for Conlon's constant" ([`main.pdf`](main.pdf); Polish
translation [`main-pl.pdf`](main-pl.pdf)). The paper is a draft: it has not been peer reviewed, submitted to
a journal or posted on arXiv. Polish version of this page:
[`plain-language-pl.md`](plain-language-pl.md).*

## Counting one-colour cliques

A red/blue colouring of a complete graph on $n$ vertices always contains many one-colour copies of a small
clique. Let $k_t(n)$ be the smallest possible number of one-colour $K_t$ in such a colouring, and let
$c_t$ be the limiting fraction $k_t(n)/\binom nt$.

Erdős observed that the Ramsey bound gives $c_t\ge4^{-(1+o(1))t^2}$. Conlon improved this to
$c_t\ge C^{-(1+o(1))t^2}$ with $C\approx2.18$. His proof splits the vertex set again and again, using a
**threshold** at each step: the threshold decides what fraction of the current set to keep on each side.
The threshold depends on the current pair $(k,l)$ of clique sizes still being sought.

Conlon defined his constant indirectly, through the limiting solution of a differential equation. He noted
that his exact recursion for the best thresholds “appears to be very difficult to solve explicitly.” The
paper studies that recursion directly.

## First result: the recursion works for every $n$

**Theorem.** For every threshold array, every $k,l\ge1$ and every $n$, every red/blue colouring of $K_n$
has at least $U_{k,l}(n-c_{k,l})_+^k$ ordered red $K_k$, or at least $V_{k,l}(n-c_{k,l})_+^l$ ordered blue
$K_l$. Here $U,V,c$ are computed from the thresholds by an explicit recursion.

This is Conlon's theorem with the error term replaced by an explicit **shift** $c_{k,l}$. Counting ordered
cliques, rather than unordered ones, makes the induction exact.

Why: at each step, either many vertices have large blue degree, or many have large red degree. In the first
case, apply induction inside the blue neighbourhoods; if one of them has enough red cliques, we are done, and
otherwise the blue cliques combine into enough blue $K_l$. The second case is the same with the colours
exchanged. The shift pays for the vertices lost at each step.

For any thresholds the bound says nothing below about $4^t/(4\sqrt{\pi t})$ vertices, because there the shift
is larger than $n$. With the thresholds that are best for multiplicity, the bound needs about
$C^{2t}\approx4.75^t$ vertices before it applies.

## Second result: the exact one-sided exponent

Sometimes one only wants to count red $K_k$ in a colouring that has no blue $K_l$. The recursion for $U$
alone handles this **one-sided** problem.

**Theorem.** For every threshold array and all $K,L\ge2$,
$$-\log_2U_{K,L}\ \ge\ K^2g(L/K)-O\bigl((K+L)\log(K+L)\bigr),$$
and there is an explicit array that attains this up to the same error. So the optimal exponent is exactly
$K^2g(L/K)$, up to lower-order terms.

The function $g$ is defined by an explicit integral. It satisfies
$2^{-g'(t)}+2^{-(2g(t)-t g'(t))}=1$, is increasing and concave, and has $g(1)=1.1247168648\ldots$. The
paper gives both a lower bound valid for every array and an upper bound for one explicit array; the two
match up to $O((K+L)\log(K+L))$.

Why: the recursion is a shortest-path problem on a lattice. A random walk with the right probabilities
turns the recursion into an average, and the duality lemma says the maximum is at least the average. For
the upper bound, a carefully chosen potential function decreases by at least the step cost along every
path.

## Third result: Conlon's constant in closed form

**Theorem.** Conlon's differential equation becomes linear when the roles of the two variables are
exchanged. All its solutions are therefore explicit. In particular,
$$C=\frac{2^{u^*}}{\sqrt{2^{u^*}-1}}=2^{g(1)}=2.1805874735\ldots,$$
where $u^*$ is the unique root of $u^*\int_{u^*}^\infty \frac{dv}{v^2(2^v-1)}=1$.

This shows that Conlon's constant is exactly the optimal one-sided diagonal exponent, and that no choice of
thresholds can improve it within the threshold method. The paper also checks the closed form numerically:
the exact values agree with a numerical solution of the differential equation to all printed digits.

## What the paper does not claim

- It does not improve Conlon's constant. It proves that Conlon's constant is optimal **within the threshold
  method**; a better bound would need a different argument.
- It does not solve the joint optimisation of the exponent and the shift. The explicit array is optimal for
  the exponent, but its shift is not optimal in general; the paper states this as an open question.
- The numerical tables and the ODE comparisons are checks, not proofs. The proofs are analytic; the scripts
  are in `checks/`.
- It does not give new bounds on Ramsey numbers beyond what the threshold method already gives.
- The paper is a draft and has not been peer reviewed.

## Glossary

- **Ramsey multiplicity:** the smallest number of one-colour copies of $K_t$ in a colouring of $K_n$.
- **Threshold:** the fraction used to split a vertex set at one step of the recursion.
- **Ordered clique:** a clique counted together with an ordering of its vertices; this makes the recursion
  exact without binomial factors.
- **One-sided:** counting red cliques while assuming there is no large blue clique.
- **Exponent:** the constant $g(1)$ in $c_t\ge2^{-(g(1)+o(1))t^2}$; the base is $2^{g(1)}$.
- **ODE:** ordinary differential equation; Conlon's constant is defined through the limit of its solutions.
- **Binary entropy:** $h(p)=-p\log_2p-(1-p)\log_2(1-p)$.
