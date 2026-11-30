# Paper 6: counterexamples (28 October 2026)

Script: [`checks/counterexamples.py`](checks/counterexamples.py) (50-digit mpmath, about 10 s). Output: [`checks/counterexamples.txt`](checks/counterexamples.txt).

## Verdict

| claim in `main.tex` | verdict |
|---|---|
| Theorem F (DC for fixed s, large t) | **no counterexample exists**: correct, given Bradač Thm 1.1 |
| Theorem I (DC ⇒ base ≥ 2^{4−2√3}) | **no counterexample exists**: correct, given Bradač Thm 1.4; constant reproduced to 20 digits |
| **A.** Remark 2(2): "Any such improvement (MSX, HMS, LN) gives, under DC, some base larger than √2" | **false for Ma–Shen–Xie; unsupported for HMS and Lin–Niu** |
| **B.** Abstract: "the diagonal case of the conjecture is at least as hard as improving that base"; §3 title "DC on the diagonal…"; Remark 2(3): "a proof of it would improve the base" | **does not follow**: the diagonal case alone is consistent with base √2 |

Bradač's statements (arXiv:2605.28793v3, Thms 1.1, 1.4, 1.5) were re-read at source and are quoted exactly. Both theorems stand or fall with that unrefereed preprint, as the paper says.

## Counterexample A: Ma–Shen–Xie gives nothing under DC

**Threshold (exact).** DC gives R(j,j) ≥ R(s, 2j−s). A bound R(s,Cs) ≥ b(C)^s with s = 2j/(1+C) gives (1/j) log₂R(j,j) ≥ 2 log₂b(C)/(1+C). That beats √2 **iff b(C) > T(C) := 2^{(1+C)/4}** for some C > 1. Model A below shows the condition is also necessary for *any* argument from DC plus the bound.

**MSX's explicit constant** (arXiv:2507.12926v2, end of §9, read at source):
ε(C) = α_C⁻⁴ p_C^{3/2}/(1.08·10⁷) · φ(Φ⁻¹(p_C))³ · f(p_C)², where f(x) = 1/x² − C/(1−x)² and α_C = max{1000, 20√(C log(10/p_C))}.

| | C = 1+a, a → 0 | C ∈ (1, 4] (grid of 1301, down to a = 10⁻¹⁰) | C ≥ 4 |
|---|---|---|---|
| gap G(C) = T(C) − p_C^{−1/2} | 0.0801 a² | > 0 | ≥ 2^{(1+C)/4} − √C ≥ 0.378 |
| MSX ε(C) | 4.96·10⁻²¹ a² | max ε/G = 6.2·10⁻²⁰ | ≤ 3.7·10⁻¹⁹ |

So p_C^{−1/2} + ε(C) < T(C) for **every** C > 1, with a margin factor of about 1.6·10¹⁹. Under DC, Theorem I's chain with MSX gives sup_C φ = 1/2, approached only as C → 1. The base is exactly √2.

**Model A** (DC everywhere; no argument can do better). Let L(s,t) be MSX's bound, imposed for every 3 ≤ s < t (stronger than MSX, which needs s large). Let F(n) be the running maximum of L over the antidiagonals s+t ≤ n. Put

  f(s,t) = min( F(s+t), C(s+t−2, s−1) ).

Then:
- f is symmetric and monotone, with f(1,t) = 1 and f(2,t) = t.
- f stays below the Erdős–Szekeres binomial, satisfies every assumed lower bound, and satisfies **DC(s,t) for every 3 ≤ s ≤ t**.
- f(k,k) ≤ 2^{k/2+1/4}, so the base is √2.

All of this was checked on 1 ≤ s,t ≤ 120. The argument extends to every k:
- f is constant along antidiagonals where F binds, and the binomial grows towards the diagonal.
- s·log₂b((t+1)/s) < (s+t+1)/4.

f does not satisfy the Erdős–Szekeres recursion at 92 cells, all with s ≤ 7. Claim A does not involve the recursion.

**HMS and Lin–Niu.**
- e^{1/24}·p_C^{−1/2} would clear T(C) only for C < 2.045.
- HMS Thm A.1 (the e^{1/24} bound) holds "for every sufficiently large constant C", with no threshold given. Its proof sets p = p_C + 1/C, which is 0.88 at C = 2.
- At large C the required factor T(C)·p_C^{1/2} grows like 2^{C/4}/√(C/log C): 1.40 at C = 5 and 12.4 at C = 20. Both papers' explicit large-C factors tend to e^{1/24} ≈ 1.0425, far short.
- Near C = 1 both papers give only ε = Ω((C−1)²), with no explicit constant. Bradač v3, after Thm 1.4, and Lin–Niu's own remark both say this.

The claim is therefore unproved for HMS and Lin–Niu. It is not shown false for them.

## Counterexample B: the diagonal case alone does not lift the base

The paper defines "the diagonal case" as R(t,t) ≥ R(t−1,t+1) (§1). Theorem I instead uses DC(j−i, j+i) for every i < j − s, i.e. **DC(s,t) on the whole band t ≤ C*·s with C* = (1+√3)/2 ≈ 1.366** (s ≥ 0.732t). Remark 2(1) already says so.

**Model B.** Off the diagonal, take the maximum of the paper's inputs and the other known bounds, each imposed for every s ≥ 3:
- Bradač 1.1 with c_s = 2^{−s²}. His c_s is only asserted to exist, and near the diagonal this bound never matters.
- Bradač 1.4 as 2^{s − s²/(2(t+1))}.
- Bradač 1.5 for a ≤ √s, without the 1+o(1).
- MSX.
- R(2,t) = t.

Then raise each diagonal cell to its (t−1, t+1) neighbour, take the monotone closure, and repeat until stable (2 rounds). On 1 ≤ s,t ≤ 121:
- **DC(t,t) holds for every t**, and every input bound holds.
- Symmetry, monotonicity and Erdős–Szekeres (binomial *and* recursion) hold, and so does Walker.
- log₂f(k,k) − k/2 ≤ log₂k, so f(k,k)^{1/k} ≤ √2·k^{1/k} → **√2**. For every k, all inputs on the box s′ ≤ k, t′ ≤ k+1 are 2^{k/2+O(log k)}.
- As Theorem I requires, DC fails off the diagonal: 419 failures with s ≥ 60 and s ≥ 0.8t, for example f(78,80) = 2^{44.317} < f(77,81) = 2^{44.720}. Bradač 1.4 increases away from the diagonal.

So the diagonal case, together with every result the paper cites, is consistent with base √2. "At least as hard as improving the base" holds for DC on the band, not for the diagonal case. This does not show that the diagonal case is easy. It shows only that the paper's argument needs the band.

## Text changes (applied to `main.tex` on 28 October 2026)

1. **Abstract.** "So the diagonal case of the conjecture is at least as hard as improving that base." → "So DC near the diagonal (for t ≤ 1.366s) is at least as hard as improving that base."
2. **§3 title.** "DC on the diagonal would beat…" → "DC near the diagonal would beat…".
3. **Remark 2(2), last two sentences.** → "An improvement R(s,Cs) ≥ b(C)^s gives, under DC, a base above √2 iff b(C) > 2^{(1+C)/4} for some C > 1. The explicit ε(C) of Ma, Shen and Xie misses this by a factor of about 10¹⁹ at every C. Hunter–Milojević–Sudakov and Lin–Niu give no explicit ε near C = 1, and their explicit large-C bounds miss it. Of the bounds cited here, only Bradač's clears it."
4. **Remark 2(3).** "explains why the diagonal case of DC has resisted: a proof of it would improve the base" → "explains why DC near the diagonal has resisted: a proof of it for t ≤ 1.366s would improve the base. The diagonal case R(t,t) ≥ R(t−1,t+1) alone would not, by this argument."

Also applied after the re-analysis:
- Theorem I is stated under DC on the band only. Its proof uses DC(a,b) only with b ≤ C(s+1) ≤ Ca.
- Remark 2(1) is rewritten. The old text said a graph on R(s,⌈C*s⌉)−1 vertices was needed (one on 2^{(4−2√3−o(1))j} vertices suffices) and that DC "quantifies over all extremal graphs" (DC(s,t) is an existence statement).
- The remark after Theorem F no longer says "exactly what is needed", which contradicted its next sentence.
- §1 now credits Wang's 2008 claim, as LRX do, and quotes current DS1 rev. 18 bounds, including the open case DC(6,6).
- The paper now says that Theorem 1(a) is new in Bradač v3 (v1 and v2 give only Ω(k^{s−2}/(log k)^{2s−6}), too weak for Theorem F). Bradač credits that step to an internal OpenAI model.
- Remark 2(4) now uses only the diagonal case. The 50·R(k,k) bound is "proved in a companion paper", no longer "is known".
- HMS, Lin–Niu, MSX and LRX are cited with versions or arXiv numbers.

## Side finding: erdos77 Round 26 misreads MSX's f

`erdos77/src/msx_constant.py` and log/02 §26 use f(x) = 1/x² − 1/(1−x)². MSX define f(x) = 1/x² − **C**/(1−x)² (§9, "Proof Completion", line 2198 of `main.tex` in the v2 source). Near C = 1 the true f is (8 ln 2 − 4)(C−1) ≈ 1.545(C−1), not 5.545(C−1). The implied constant is therefore 4.96·10⁻²¹, not 6.39·10⁻²⁰ (12.9× smaller). Round 26's conclusion holds, with a larger margin. The erdos77 log was not edited.

## Sources read at source (arXiv LaTeX, 28 Oct 2026)

- Bradač, arXiv:2605.28793v3 (16 Jun 2026): Thms 1.1, 1.4, 1.5 and the remark after 1.4.
- Ma–Shen–Xie, arXiv:2507.12926v2 (26 Apr 2026): Thm 1.1, Lemma 4.2, §9 constant.
- Hunter–Milojević–Sudakov, arXiv:2512.17718v2 (18 May 2026): Thm 1.1, §1 remark on C → 1, Thm A.1.
- Lin–Niu, arXiv:2605.25843v2 (2 Jul 2026): Thm 1.1 and the remark conceding C → 1⁺ to Bradač. Paper 6 cites this preprint with no version number; v2 is current.
