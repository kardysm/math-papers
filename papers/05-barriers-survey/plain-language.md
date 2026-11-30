# Paper 5 in plain language

*A plain-language companion to "Three barriers for proving that $\lim R(k,k)^{1/k}$ exists"
([`main.pdf`](main.pdf); Polish translation [`main-pl.pdf`](main-pl.pdf)). The paper is a draft: it has not
been peer reviewed, submitted to a journal or posted on arXiv. Polish version of this page:
[`plain-language-pl.md`](plain-language-pl.md).*

## The diagonal Ramsey limit

Let $R(k,k)$ be the smallest $n$ such that every red/blue colouring of the pairs of an $n$-vertex set
contains a one-colour clique of size $k$. The numbers grow exponentially, but nobody knows whether the
**base** of the exponential has a limit: does $R(k,k)^{1/k}$ converge as $k\to\infty$?

This is Erdős problem #77. The best known bounds put the lower limit at least $\sqrt2$ and the upper limit
at most $3.8$. A positive answer would follow from a **Fekete-type inequality**: if $\log_2R(k,k)$ is
approximately subadditive or superadditive on a window of splits, the limit exists.

## What the paper proves

The paper does not prove that the limit exists, and it does not prove that it fails. It proves three
**barriers**: three natural ways of trying to prove the needed inequality cannot work.

### Barrier 1: the known inequalities are not enough

The paper builds an explicit integer-valued function $r(s,t)$ that satisfies a long list of properties
known to hold for the true Ramsey numbers: symmetry, the Erdős–Szekeres recursion with the
Greenwood–Gleason parity refinement, Walker's inequality, the best known diagonal and off-diagonal
asymptotic bounds, the bounded ratio $r(k+1,k+1)\le50r(k,k)$, and the diagonal conjecture of Liang,
Radziszowski and Xu together with its antidiagonal iterate.

Yet $r(k,k)^{1/k}$ oscillates between $2^{1.2}$ and $2^{1.5}$; it has no limit. So any argument that uses
only those inequalities, and nothing else about the true Ramsey numbers, would apply to $r$ as well and
would therefore “prove” a false conclusion.

Why: this is a **relativisation** argument, the same idea as in logic and computability. A proof that only
manipulates the listed inequalities cannot distinguish the true Ramsey function from a model that satisfies
the same inequalities but behaves differently.

### Barrier 2: twisted products always create the forbidden clique

One natural way to prove superadditivity is to compose critical colourings for $K_n$ and $K_m$ into a
colouring for $K_{n+m}$, using a **twisted product**: colour the cross pairs by a mixture of the two base
colourings and a twist. The paper shows that every such twisted product contains a one-colour clique of
size at least $n+m$ once the smaller side is large. So it cannot witness superadditivity.

Why: a critical colouring for $K_m$ always contains a one-colour $K_{m-1}$ in each colour. The twist can
delay the forbidden clique, but Ramsey's theorem applied to the twist forces a large set on which the
twist is constant, and then the two base cliques line up to form a clique of size $p(m-1)\ge n+m$.

The same dichotomy is checked, by a case analysis in the Lean proof assistant, for all local rules that
colour cross pairs by a Boolean function of the two base colours and the twist. It does not cover
**doubly twisted** products, which use a second base colouring; that case is left open.

### Barrier 3: counting alone is priced at Conlon's constant

A third route is **count-based deletion**: find a large induced subcolouring with no $K_b$ using only the
number of one-colour $K_b$ in the whole colouring. If such a count-only certificate could prove the needed
inheritance inequality, the paper shows that it would imply
$\limsup R(k,k)^{1/k}\le2.18058\ldots$, Conlon's multiplicity constant. With only the elementary threshold
$\tau=1/2$, the conclusion is $\limsup\le2\sqrt2$.

That would be a spectacular new upper bound, far below the current $3.8$. The point is not that the bound
is true; it is that a count-only proof would have to prove it, which is implausible. So this route is
unlikely to give the desired inequality without a new idea.

Why: at exponential scale, Ramsey multiplicity forces many one-colour $K_b$ once the graph is larger than
$C^{2b}$. A certificate that sees only their number can keep at most about $C^b$ vertices, while sharp
inheritance asks for a factor $R(2b)/R(b)$, about $2^{\Lambda b}$ where $2^\Lambda$ is the unknown Ramsey base. The two
are compatible only if that base is at most $C$, which is why the conclusion is $\limsup R(k,k)^{1/k}\le C$.

## Further remarks

- **A halving gap is a lower bound.** If
  $\log_2R(k,k+1)-\log_2R(\lceil k/2\rceil,k+1)\ge\gamma k$ for all large $k$, then
  $\liminf R(k,k)^{1/k}\ge4^\gamma$. So any $\gamma>1/4$ would beat Erdős's 1947 lower bound. A
  dependent-random-choice argument on the degree floor of critical graphs needs such a gap; the paper
  shows that this particular route cannot beat the constant $4$ that Walker's inequality would give from
  the diagonal conjecture.
- **Per-vertex deletion.** A Caro–Tuza-type bound might prove inheritance from per-vertex clique counts.
  The paper sketches a conditional consequence but explicitly says that the cancellation step has not been
  verified independently, so it is not claimed.

## What the paper does not claim

- It does not prove that $\lim R(k,k)^{1/k}$ does not exist. It proves that three specific kinds of proof
  cannot establish that it does.
- The model $r$ is not a counterexample to the real Ramsey numbers. It is a counterexample to arguments
  that use only the listed inequalities. It is far below the true values at small parameters.
- The count-based barrier is conditional: if a count-only certificate proved sharp inheritance, then the
  upper bound would follow. The paper does not claim that such a certificate exists.
- The twisted-product theorem covers a broad family of local rules, but not doubly twisted products; that
  question is open.
- Some properties of the model use Bradač's preprint, which is unrefereed. The exact checks cover
  parameters up to $124$; the asymptotic statements are proved analytically.
- Parts of the model verification are computer-assisted (the scripts are in `checks/`), and the Lean case
  analysis is a formal check, not a hand proof.
- The paper is a draft and has not been peer reviewed.

## Glossary

- **Ramsey number $R(s,t)$:** the smallest $n$ such that every red/blue colouring of $K_n$ has a red $K_s$
  or a blue $K_t$.
- **Diagonal limit:** the limit of $R(k,k)^{1/k}$, which controls the exponential base.
- **Subadditive / superadditive:** $L(a+b)\le L(a)+L(b)$ or $L(a+b)\ge L(a)+L(b)$, up to a small error.
- **Critical colouring:** a colouring of $K_{R(k)-1}$ with no one-colour $K_k$; adding any vertex creates
  one.
- **Relativisation:** a proof that would apply equally to a model with the same stated properties but a
  different conclusion.
- **Twisted product:** a construction that combines two colourings and a twist on the cross pairs.
- **Inheritance:** a statement that a large colouring without $K_{a+b}$ contains a large induced
  subcolouring without $K_b$.
- **Multiplicity:** the number of one-colour copies of a clique.
- **Conlon's constant:** the constant $C\approx2.18$ in Conlon's lower bound on Ramsey multiplicity.
- **Lean:** a proof assistant that checks a formal proof step by step.
