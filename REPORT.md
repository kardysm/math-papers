# Publication report: paper candidates from the Erdős #77 and BDC programmes

*State on 30 November 2026, branch `publication-candidates`. Prepared on 24 October and updated on 26 October. Re-reviewed
against the literature on 30 October ([`REVIEW-2026-10-30.md`](REVIEW-2026-10-30.md)) and on 26 November
([`REVIEW-2026-11-26.md`](REVIEW-2026-11-26.md)) and on 30 November ([`REVIEW-2026-11-30.md`](REVIEW-2026-11-30.md)).
Papers 1, 5, 6 and 8 were revised on 26 November. Nothing here has been submitted or posted.*

> **30 November 2026: paper 8 is on hold.** Aghajan–Duman, arXiv:2611.36585 (submitted 26 November, after the previous re-check), prove
> lim<sub>d→1</sub> C(Del(d))/(1−d) = lim<sub>λ→0</sub> C(Pois(λ))/λ = sup<sub>λ</sub> C(Pois(λ))/λ (Corollary 6 and Lemma 2). That is paper 8's
> Proposition 4.2 and Corollary 4.3. Do not post paper 8 as it stands. Papers 1–7 are unaffected. The record is in `REVIEW-2026-11-30.md`.

> **Public copy, 30 November 2026.** This is the publication report as kept in the private working copy. Paper 8, the
> Erdős #77 research record (`erdos77/`), the BDC folders and the 23 October review are not in this public repository;
> references to them are provenance. See [`README.md`](README.md) for what is here.

## 1. Summary

Eight paper drafts are written, compiled and checked: seven from the Erdős #77 programme and one from the binary
deletion channel (BDC) programme.

| # | paper | pages | main result | before submission |
|---|---|---|---|---|
| 1 | [Fekete's lemma on narrow, off-centre and averaged windows, and the ratio of consecutive diagonal Ramsey numbers](papers/01-ramsey-ratio-fekete/main.pdf) | 13 | **R(k+1,k+1) ≤ 50·R(k,k) for all k** (limsup ≤ 48.29); a sharp answer to Füredi–Ruzsa's question on o(n) windows | usual review; expert read recommended |
| 2 | [Convolution powers of a log-concave sequence are log-concave relative to the negative binomial](papers/02-yu-negative-binomial/main.pdf) | 5 | an instance of Yu's open problem (2.9) | usual review; expert read recommended |
| 3 | [Polynomials with zeros within 45° of the negative axis have convex coefficient ratios](papers/03-sector-ratio-convexity/main.pdf) | 5 | π/4 sector ⇒ convex coefficient ratios (sharp); multipliers of degree ≤ 3; a closure conjecture | usual review |
| 4 | [Robust Ramsey saturation](papers/04-robust-saturation/main.pdf) | 5 | a new problem; the grid lemma; exact small values including **sat₁(4) = 12** | usual review |
| 5 | [Three barriers for proving that lim R(k,k)^{1/k} exists](papers/05-barriers-survey/main.pdf) | 7 | relativisation barrier; twisted products fail; count-based deletion priced at 2.18 | usual review; send with or after 1 and 7 |
| 6 | [Two remarks on the diagonal conjecture for Ramsey numbers](papers/06-diagonal-conjecture/main.pdf) | 4 | DC holds for fixed s and large t; DC on the band t ≤ 1.366s ⇒ diagonal base 1.4498 > √2 (the diagonal case alone does not suffice) | usual review; **post first** (active area); rests on unrefereed preprints |
| 7 | [Conlon's threshold recursion for Ramsey multiplicity](papers/07-conlon-multiplicity/main.pdf) | 7 | exact one-sided exponent; **Conlon's constant in closed form, proved**: C = 2^{g(1)} = 2.1805874735… | usual review |
| 8 | The high-deletion constant of the binary deletion channel (on hold; not in this public copy) | 6 | status of c = lim C(d)/(1−d); **c ≤ 0.2217654** from Papailiopoulos's tables; **the Poisson route is exact as λ → 0** | **on hold**: anticipated by Aghajan–Duman, arXiv:2611.36585 (26 Nov 2026) |

Results that go beyond the source material:

- **The ratio constant drops from 8000 to 50** (paper 1). Re-optimising the same counting gives, for every j ≥ 0,
  R(k+1,k+1) ≤ (2(k−1)/(j+1))·R(k,k) + 2T(k,j) + 2(k−1)j/(j+1) + 2.
  - j = 0 is the classical 2(k−1)R(k,k)+2.
  - j ≈ 0.0414k gives the asymptotic constant 48.29.
  - "≤ 50 for all k" combines an exact check for k ≤ 1500 with an entropy estimate for k ≥ 1000.
- **sat₁(4) = 12** (paper 4), not 13 as expected. No 1-robust K₄-free colouring has 11 vertices. An explicit one on 12 vertices was checked two independent ways.
- **Conlon's constant is now a theorem** (paper 7). Conlon's ODE is linear in x as a function of t, so every solution is explicit and C = 2^{g(1)} exactly. Conlon's thresholds are therefore optimal for his method.
- **Two results on the BDC constant** (paper 8).
  - c ≤ 0.22176541 follows in one line from Papailiopoulos's certified Table 3; his paper does not state it.
  - (1−e^{−λ})(c − H₊(λ)) ≤ C(PRC_λ) ≤ λc. So the Poisson-repeat reduction behind every lower bound loses nothing as λ → 0, and mixed-Poisson repetition cannot beat it.
- **Theorem 152 has partial hand proofs and new evidence** (paper 3).
  - Linear factors now have a short hand proof.
  - Multiplication by a convex-ratio cubic is computer-certified to preserve convex ratios.
  - The closure conjecture survives 23,000 random tests and a targeted counterexample search.

**State of the record (26 November 2026).** No paper was refuted, anticipated or made obsolete. The re-check queried:
- the arXiv API: topic sweeps since 26 October, plus the version and journal ref of every cited arXiv ID;
- the Erdős Problems database;
- GitHub;
- the web.

Bradač, Papailiopoulos and Soysal are still at v3, v1 and v2, and Erdős #77 is still open. Three things changed:
- **Diagonal upper bound.** Claims below 3.5 appeared, all AI-generated and on GitHub only: 3.4986 (Zhao–Booth-Clibborn–Schwahn, 8 October) and 3.4827 (Canli, 19 November). Lu–Wang's 3.69507 is still arXiv v1. Gupta–Ndiaye–Norin–Wei's 3.7992 is a preprint, not published as paper 1 had said; the only refereed improvement is CGMS's 3.9921. None of these enters a proof. Papers 1 and 5 now say so, and paper 5's model satisfies all of them.
- **Off-diagonal lower bound.** OpenAI's preprints of 24 September, r(s,t) = t^{s−1}/(log t)^{s−2+o(1)} for fixed s ≥ 5, are public on GitHub and cited by two arXiv papers. They give paper 6's Theorem F for s ≥ 5 independently of Bradač. Neither they nor any citing paper read states the diagonal conjecture. Papers 5 and 6 now cite them, and paper 5's (A7) includes the sharp exponent.
- **Paper 8's sources.** Tian–Narayanan is now v2 (6 November). The cited passages are unchanged.

Every paper names Michał Kardyś as author and carries the same AI-use statement: Claude and DeepSeek were
assistants, not authors. Before submission each paper still needs an affiliation and a corresponding-author
email, the journal's style file, and a decision on how to publish the code and the Lean tree (the Erdős Lean tree
is in the working repository, not here).

## 2. The papers

Every paper compiles with `./build.sh <paper-dir>` (TeX Live in a podman container). Each paper's `checks/`
folder holds the scripts and outputs it cites.

### Paper 1 — Fekete windows and the Ramsey ratio
- **Proofs**, all re-derived:
  - Theorem 1.1's Fourier argument, with the rounding and summation-by-parts steps written out;
  - the exact-subadditivity counterexample of Theorem 1.2, which is new;
  - fixed windows (Theorem 1.3) and averaged windows (Theorem 1.4);
  - the Ramsey family bound (Lemma 6.1).
- **Computations.** `checks/ratio_bound.py` covers 2 ≤ k ≤ 1500 in exact rationals; the worst value is 47.63 at k = 1478. `checks/ratio_asymptotic.py` gives interval bounds for the asymptotic constant and for the k ≥ 1000 estimate.
- **Novelty.** No explicit bounded ratio was found. Füredi–Ruzsa's window question appears unanswered; their 13 citing papers were checked. The closest result is OpenAI's fixed-k note, R(k,ℓ+1)/R(k,ℓ) → 1 (Erdős #1014), which the paper cites.
- **Revised 26 November 2026.** The introduction now:
  - names CGMS's 3.9921 as the best refereed upper bound and GNNW's 3.7992 as a preprint;
  - lists the unrefereed claims down to 3.4827 (GitHub, AI-generated);
  - says that no bound of this kind enters the argument (it never did).
- **Remaining.**
  - Optional: a Ramsey specialist's read (§3). The broader search of 26 October found no explicit constant and no window version of Fekete's lemma (`resources/references.md`). One 2011 paper (Kratsch) remarks that general results on gaps between consecutive diagonal Ramsey numbers are not known.
  - The Lean formalisation covers the 8000 version only.
- **Venue.** Combinatorics, Probability and Computing, or Electron. J. Combin. The Fekete part alone would suit Acta Math. Hungar., where Füredi–Ruzsa appeared.

### Paper 2 — Yu's problem
- Proof re-derived. `checks/yu_check.py` checks 23,400 exact cases and every lemma separately, and confirms both counterexamples.
- **Remaining.** Optional: a read by someone in the relative log-concavity community (§3). The broader search of 26 October read all 18 papers citing Yu and searched the combinatorics literature on powers of series. Nothing states the result.
- **Venue.** Bernoulli, Electron. Commun. Probab. or Statist. Probab. Lett.

### Paper 3 — zeros within 45°
- **Proofs.**
  - The linear-factor lemma has a hand proof.
  - The quadratic-factor lemma has an exact certificate, independently re-implemented. It reproduces the project's counts and negative controls.
  - Cubic multipliers have a new certificate: up to 52,140 coefficients, none negative.
- **Evidence for the closure conjecture.**
  - 20,000 random pairs and 3,000 triples of convex-ratio sequences, tested exactly.
  - 1,920 Nelder–Mead minimisations with both degrees between 4 and 9, beyond the cubic certificate. Recomputed exactly, the best candidates stay positive; the smallest value is 8·10⁻¹⁹, reached only by degenerate pairs (`checks/rc_adversarial*.py`).
- **Remaining.** A human proof of the quadratic lemma or of the conjecture would much improve the paper.
- **Venue.** Proc. AMS, J. Math. Anal. Appl. or Linear Algebra Appl.

### Paper 4 — robust saturation
- **Proofs.** The grid lemma was re-derived. Circulant robustness values were recomputed with a second solver: d = 2 at n = 13 for k = 4, and d = 5 at n = 28 for k = 5.
- **sat₁(4) = 12** (Theorem 3.1(c), Table 1).
  - **Lower bound.** `checks/robust_cegar_split.py` breaks symmetry at vertex 0. It also fixes the colouring inside vertex 0's red and blue neighbourhoods to one representative per isomorphism class: the 1, 1, 2, 3, 6, 9, 15, 9, 3 (3,4)-Ramsey graphs on 0–8 vertices.
  - It reproduces every earlier result at n = 9, 10, and at n = 11 for Δ = 5, 8 (`checks/split_known_answers.txt`).
  - At n = 11 all 204 cases end with NONE, so sat₁(4) ≥ 12.
  - **Upper bound.** At n = 12, 13 of 198 cases give 1-robust colourings.
  - One of them, in Table 1, has 35 red pairs, red degrees 5, 6 and 8, and an automorphism group of order 16; it is not a circulant. It was checked by brute force and with Glucose (`checks/verify_sat1_k4_n12.py`): K₄-free, 1-robust, not 2-robust.
- **Remaining.** Nothing of substance. The slower unsplit search for n = 11 confirmed NONE for Δ = 7; the Δ = 6 run did not finish (§7).
- **Venue.** Electron. J. Combin. or Discrete Math., as a problem paper.

### Paper 5 — barriers
- Twisted products (Theorem 3.2) and the count-based price (Theorem 4.1) were re-derived in full.
- Model checks were re-run up to parameter 124. The cross-scale checks are new (§5).
- Remark 5.1 gives the corrected form of the withdrawn Theorem 345A (§5).
- **Revised 26 November 2026.**
  - Property (A7) now includes the sharp fixed-s exponent r(s,t) ≥ t^{s−1}/(log t)^{s−2+o(1)}: OpenAI for s ≥ 5, Lin–Zhang for s = 4. The model satisfies it, because ρ = Θ_s(t^{s−1}/(ln t)^{s−2}). The gap log₂ρ − log₂[t^{s−1}/((s−1)!(ln t)^{s−2})] was evaluated in 320-digit arithmetic up to t = 10^256 and converges (to about −0.80 for s = 4 and −6.6 for s = 10). The double-precision rows of `model163.py` are only reliable up to about t = 10⁸.
  - The (A6) check now also covers the GitHub claims below 3.5: 2^{1.6k+1} ≤ 3.4827^k for k ≥ 5, and the values for k ≤ 5 are smaller.
- **Remaining.** Send it with or after papers 1 and 7, on which it depends.
- **Venue.** A combinatorics journal as a short note, or the closing section of paper 1.

### Paper 6 — diagonal conjecture
- **Revised 28 October 2026** after a re-analysis ([`COUNTEREXAMPLES.md`](papers/06-diagonal-conjecture/COUNTEREXAMPLES.md), [`checks/counterexamples.py`](papers/06-diagonal-conjecture/checks/counterexamples.py)).
  - Two claims were false or unsupported and are corrected. First, Ma–Shen–Xie's gain is about 10⁻¹⁹ of what Theorem I needs; HMS and Lin–Niu give no explicit near-diagonal constant. Second, the diagonal case alone does not give Theorem I.
  - Theorem I is now stated under DC on the band t ≤ C*s only.
  - The paper now says that Theorem F needs Bradač v3: versions 1 and 2 have exponent s−2, and Bradač credits the step to s−1 to an internal OpenAI model.
  - Section 1 bounds were refreshed from DS1 rev. 18, Wang (2008) was credited, and versions were added to the preprint citations.
- Both theorems were re-derived.
  - Bradač's statements were read at source (v3).
  - Liang–Radziszowski–Xu list the fixed-s, large-t case only as evidence.
- **Remaining.**
  - Both results depend on Bradač's unrefereed preprint, which was still at v3 on 26 November 2026. For s ≥ 5, Theorem F also follows from OpenAI's preprints, which are unrefereed too.
  - It is time-sensitive. Fourteen papers cited Bradač in September and October 2026, and several build on his construction. None of them, read in full text where closest, states Theorem F. Since October more groups work directly with the sharp exponents, so post it first.
  - **Watch item resolved (26 November 2026).**
    - OpenAI's two preprints (24 September 2026, `github.com/openai/math`) prove r(s,t) = t^{s−1}/(log t)^{s−2+o(1)} for every fixed s ≥ 5. Chen (arXiv:2610.15293) and Mulrenin–Pohoata (arXiv:2611.32594) cite them.
    - The paper now cites them, with Lin–Zhang and Chen for s = 4. It notes that Theorem F follows from them for s ≥ 5 independently of Bradač, with the ratio at least t^{1−o(1)}.
    - Neither preprint mentions the diagonal conjecture. Both were read; the s ≥ 6 paper cites Bradač's Theorem 1.1 as established. Chen's note (full text) and Mulrenin–Pohoata (first half verbatim) do not mention it either.
    - Bradač was still v3 on 26 November.
- **Venue.** A short note in Electron. J. Combin. or Discrete Math.

### Paper 7 — Conlon multiplicity
- **Proofs.**
  - The explicit-shift theorem was re-derived and brute-forced on 1.16 million cases.
  - The one-sided exponent (Theorems 3.4–3.5) was re-derived.
  - Theorem 4.1 solves Conlon's ODE exactly: t_ε is the inverse of x_ε(t) = (−ln t)(F(t) − F(ε)), F(t) = ∫₀ᵗ ds/((1−s) ln²s). As ε ↓ 0 these decrease to T, so C = 2^{g(1)} exactly, and T is the only solution through the corner (0, 0).
- **Computations.** `checks/conlon_exact.py` checks every step in 40-digit arithmetic and reproduces the earlier LSODA values to all ten printed digits. Conlon's own recursion gives 1.12452 at t = 1600, approaching g(1) = 1.12472.
- **Remaining.**
  - Conlon's Combinatorica version (doi:10.1007/s00493-012-2465-x) is behind a login; arXiv has only v1, which was read.
  - A referee may find the linearisation routine. The paper's weight is the exact one-sided exponent and the optimality of Conlon's thresholds.
- **Venue.** Combinatorica, J. Combin. Theory Ser. B or Electron. J. Combin.

### Paper 8 — the BDC high-deletion constant
- **Contents.**
  - The record upper and lower bounds on c from 2006 to 2026, with method and refereed or preprint status (Tables 1–2). The refereed bracket is 0.1221 ≤ c ≤ 0.3578. Preprints give 0.12515 ≤ c ≤ 1/4, with the upper bound formalised in Lean.
  - How each 2026 bound was checked (Table 3).
  - **Proposition 3.1:** c ≤ 0.22176541. Papailiopoulos's certified upper endpoints at d = 0.7, 0.8 and 0.9 are each exactly 0.22176541(1−d), and C(d)/(1−d) is non-increasing.
  - **Proposition 4.2:** (1−e^{−λ})(c − H₊(λ)) ≤ C(PRC_λ) ≤ λc. So inequality (33) of Cheraghchi–Ribeiro is an equality, and mixed-Poisson repetition (Mecke; Kella–Löpker) cannot exceed c. This settles BDC candidate 7's open question at the level of capacity.
  - Remarks: Rubinstein–Con's 0.1221 is a rounded 0.12219, and Soysal's 1/4 is 7/80 at d = 13/20, propagated.
- **Sources read on 26 October.**
  - Papailiopoulos's Table 3, Corollary 9.8 and Lemma 11.1 (HTML);
  - Rubinstein–Con's Table 2 and §4.2 (PDF);
  - Khodaiemehr–Feng–Duman v2;
  - the abstracts of the other cited preprints;
  - Crossref records for every journal reference.

  The arXiv listing shows no capacity paper after 26 September 2026.
- **Novelty.** Cheraghchi (J. ACM 2019) and Cheraghchi–Ribeiro (2021) state only the inequality, and the broader search found Proposition 4.2 nowhere. The paper says it was not found.
  - Kazemi–Duman (ISIT 2023) use the same side-information device at fixed λ, without the limit. The paper now cites them for the technique.
  - Tian–Narayanan (arXiv:2610.25490) discuss Papailiopoulos's paper as AI-assisted research. The paper now cites them in §5.
- **Computations.** `checks/bracket_arithmetic.py` recomputes every derived number in exact rationals.
- **Remaining.**
  - The literature was refreshed on 26 November 2026: no capacity paper on the binary deletion channel appeared on
    arXiv after 26 September 2026. The adjacent new papers were Ma–Zhang (two-deletion input entropy, arXiv:2611.01064) and
    Con–Doron–Ribeiro v2 (adversarial list decoding, arXiv:2607.03989). Neither bounds c. The paper's cut-off and its
    Tian–Narayanan citation (now v2) are updated. Refresh again right before submission, because the field moves monthly.
  - Decide whether to send `note-to-papailiopoulos.md`, a draft that has not been sent.
- **Venue.** IEEE Trans. Inform. Theory (correspondence), Problems of Information Transmission, or arXiv cs.IT.

## 3. When an expert's read before submission is worth it

Peer review happens when a paper is submitted to a journal; posting to arXiv needs none. A read by an expert *before*
submission is optional. It is recommended for papers 1, 2 and 6 because it is cheap insurance against three risks
that a literature search cannot remove.

1. **Nobody outside this project has read these proofs.** They were written and re-checked by AI systems (Claude,
   Hermes, DeepSeek), and those checks miss errors.
   - Theorem 345A passed a re-derivation and the 23 October review, and was found wrong only on 24 October.
   - Füredi–Ruzsa's error-removal step was cited unrepaired.

   An error a referee finds costs months; an expert's email costs days. arXiv and the journals also require human
   authors who take full responsibility for the content (§9).
2. **Folklore and priority.** A search finds stated results, not things experts know but never wrote down.
   - Paper 1: the broader search of 26 October found no explicit constant, and the paper already credits
     boundedness to Erdős–Szemerédi. The residual risk is that specialists consider the explicit constant routine.
   - Paper 2: nothing was found in any of the 18 papers citing Yu or in the combinatorics literature on powers of
     series. The community is small, so a thesis or a talk could still have it.
3. **Reliance on unrefereed work.** Paper 6 is correct only if Bradač's preprint is. Nobody has refereed it, but
   several groups now build on it.

For papers 3, 4, 5, 7 and 8 the usual review is enough. Their proofs are self-contained or rest on exact certificates
with public scripts that a referee can re-run. For paper 6, posting soon matters more than an expert's read, because
the area is moving fast.

## 4. How the candidates were selected

The task was to prepare each point that is new and has no stronger result already proved. "Stronger result" was
checked against the literature (searches logged in [`resources/references.md`](resources/references.md)) and against
the project's own corrections. Ranks refer to `README.md`.

| rank | point | new? | stronger result known? | decision |
|---|---|---|---|---|
| 1 | Theorem 2, R(k+1,k+1) ≤ 8000R(k,k)+1 | explicit constant: yes; boundedness alone may be folklore | only the project's own 4718 (via unrefereed Liu), now 50 | **paper 1**, with the constant 50 |
| 2 | Theorem 142 (Yu's problem 2.9) | yes; no citing paper resolves (2.9) | no | **paper 2** |
| 3 | Fekete-type lemmas (shrinking, fixed and averaged windows) | yes; they also answer Füredi–Ruzsa's §5 question | no | **paper 1** |
| 4 | Theorem 152 (zeros within 45°) | yes; the nearest result is π/3 ⇒ log-concave | no | **paper 3** |
| 5 | Robust Ramsey saturation | yes (no t ≥ 1 version found) | no | **paper 4** |
| 6 | BDC candidate 7 (mixed-Poisson admissibility) | the theorem is prior art (Mecke 1968; Kella–Löpker 2022) | — | cited in **paper 8**, §4, which settles its open question |
| 7 | Barriers survey | pieces new | Theorem 345A refuted (§5); other pieces stand | **papers 5 and 7**, split by topic |
| 8 | BDC candidate 5 (survey) | a survey, plus two short new results | its old bracket is superseded by Papailiopoulos | **paper 8**, rebuilt around the 2026 bounds |
| 10 | Remarks: Theorems F, I | yes | no | **paper 6** |

The points that were not viable (BDC candidates 1, 2, 3, 4, 6 and 8; Theorems N and B, the first-moment profile, the size caps and
floor-leaf results, Prop 400A, the withdrawn currency and Theorem 345A, and the dropped items) were removed from the candidate
list on 26 November 2026. [`README.md`](README.md#removed-and-on-hold) gives the reason for each and where it is kept.

**Combining and splitting.**
- Ranks 1 and 3 form paper 1, because the window lemmas need the bounded ratio to apply to Ramsey numbers.
- Rank 7 is split. The Ramsey-multiplicity results stand on their own (paper 7); the barriers form paper 5.
- Theorems 142 and 152 stay separate. Both concern coefficient sequences, but they answer different questions for different readers.
- Paper 8 follows the README's plan for the BDC survey.
  - It takes the remarks of candidates 2, 4 and 9.
  - It leaves out the project's own unreplayed numbers: the certified κ ≥ 0.12219 and κ ≥ 0.122205, and the pin on Soysal's certificate. Their computations are in the working repository, not here, and they are superseded.

## 5. Corrections found while preparing

| where | issue | effect |
|---|---|---|
| Prop 304A / **Theorem 345A** (log/45, log/47) | Dependent random choice gives E\|U\| ≥ N(1−1/D)^q, not N·e^{−q/D}. Corrected, D₀ = (1+o(1))/(1−2^{−γ²}). | The corrected incompatibility needs γ > 1, already excluded by limsup ≤ 3.8, so **345A is withdrawn**. "The route cannot give existence" still holds; it needs γ > 1.07. Paper 5, Remark 5.1. |
| Füredi–Ruzsa, proof of their Theorem 5 | The error-removal function a(n) + 3n Σ_{x≥n} f(x)/x² is not subadditive when f jumps exactly at n+m. | Evaluating f at 3x repairs it (paper 1, Lemma 2.2, Remark 2.1). |
| Theorem A (shrinking windows) | The rounding step was asserted; the shifted integration ranges were not controlled. | Both written out (paper 1, §3). |
| Theorem 1′ (averaged windows) | Only a sketch. | Follows from Theorem 1 applied to Cn − L(n) in the form the Ramsey application needs (paper 1, §5.3). |
| No-limit models (Theorems 156/163) | The property list had no cross-scale inequality. | Checked exactly up to parameter 80. Violations of known inequalities occur only at small parameters (min ≤ 11), and r(k+1,k+1) ≤ 50r(k,k) holds. Scope stated in paper 5, Remark 2.1. |
| Robust saturation note, §2 | "The blue neighbourhood contains a blue transversal" holds for one construction, not every grid. | Restricted to that construction in paper 4. |
| sat₁(4) | The bracket was [10, 13], and 13 was expected. | **sat₁(4) = 12** (paper 4). |
| Novelty log, Conlon | His "appears to be very difficult to solve explicitly" was read as referring to the ODE. | It refers to his recursion (his Theorem 4). Corrected in the log and made explicit in paper 7. |

## 6. Removed candidates

The excluded, withdrawn and dropped points are no longer candidates. The table in
[`README.md`](README.md#removed-and-on-hold) gives the reason for each and where its record is kept. Barrier XXVIII
appears in paper 5 only as a labelled remark, because its cancellation step was not re-derived.

On 26 November 2026 their BDC packages were removed from this repository: the reports of candidates 1, 2, 3, 4, 6 and 8, the
candidate 1 and 2 journal notes, and the `bdc-rld-onesidedness/` bundle. Byte-identical copies are in the working repository
`math-research/problems/` and in this repository's history at commit `4ed69ea`. The Erdős notes behind removed results stay in
`erdos77/` as part of the research record.

## 7. Cross-checks

No jobs are running.

- **Unsplit sat₁(4) cross-check for n = 11, Δ = 6 and 7.** Started on 26 October at 09:12 as an independent
  cross-check of paper 4's lower bound. Output is in `papers/04-robust-saturation/checks/run_V11_D6.log` and
  `run_V11_D7.log`, which are git-ignored.
  - **Δ = 7 finished** on 26 October after 25,025 s: NONE after 1647 CEGAR iterations, as expected.
  - **Δ = 6 did not finish**: its log is empty and no process is running. The split search remains the primary
    certificate for `sat₁(4) ≥ 12`; the Δ = 7 run is the independent cross-check.

## 8. Resources and reproduction

- **Papers.** `papers/NN-*/main.tex` (source) and `main.pdf` (compiled).
- **Polish and plain-language versions.** Every paper folder has `main-pl.tex` / `main-pl.pdf`, a Polish
  translation of the current English version (26 November 2026 for papers 1, 5, 6 and 8, 30 October for the others; the English text prevails), and `plain-language.md` /
  `plain-language-pl.md`, which explain the results without proofs in English and Polish.
  `python3 check-translation.py papers/<dir>` confirms that a translation keeps every formula, reference, label,
  bibliography entry and environment of the original.
- **Checks.** `papers/NN-*/checks/`: every script cited in a paper, with its output. All are exact-arithmetic or SAT, except the clearly marked floating-point ODE runs.
- **References.** [`resources/references.md`](resources/references.md): every citation with DOI or arXiv ID, the statement used, how it was checked, and the novelty-search log.
- **Literature.** `resources/literature/`: local copies of 12 key papers. Git-ignored.
- **Build.** `./build.sh [paper-dir]` runs pdflatex on every `main*.tex` (including translations such as `main-pl.tex`) in the image `docker.io/texlive/texlive:latest-medium` (2.2 GB; remove with `podman rmi docker.io/texlive/texlive:latest-medium`). The PDFs in `papers/` were built this way. Page counts: 13, 5, 5, 5, 7, 4, 7, 6.
- **Numbering.** In every paper, theorems, lemmas, propositions, corollaries and conjectures share one counter.
  Definitions, remarks, questions and examples each have their own. Sectioned papers number within sections. So
  results are numbered contiguously; paper 6, for example, reads Theorem 1, Theorem 2, Remark 1, Theorem 3, Remark 2.
- **Re-run on 26 November 2026, all passed:**
  - paper 5 `model163.py 124`;
  - paper 6 `counterexamples.py`;
  - paper 8 `bracket_arithmetic.py`;
  - `check-translation.py` for papers 1, 5, 6 and 8.

  The PDFs of papers 1, 5, 6 and 8 (English and Polish) were rebuilt with `build.sh`.
  - Papers 1 and 5 (English) have the same overfull-box warnings as a build of the 30 October sources, and papers 6 and 8 have none.
  - Page counts are unchanged, except paper 6's Polish version, which grew from 4 to 5 pages.
- **Last full re-run (30 October 2026), all passed:** paper 1 `ratio_bound.py 2 1500` (worst 47.627 at k = 1478) and
  `ratio_asymptotic.py`; paper 2 `yu_check.py`; paper 3 `sector_certificate.py` and `rc_closure_test.py`; paper 4
  `verify_sat1_k4_n12.py`; paper 5 `model163.py 124` and `cross_scale_check.py 80`; paper 6 `counterexamples.py`;
  paper 7 `conlon_exact.py` (the three expressions for C agree to 25 digits); paper 8 `bracket_arithmetic.py`. The
  other scripts, including the cubic certificate and the SAT searches, were not re-run; their stored outputs stand.

```sh
cd papers/01-ramsey-ratio-fekete/checks && python3 ratio_bound.py 2 1500 && python3 ratio_asymptotic.py
cd ../../02-yu-negative-binomial/checks && python3 yu_check.py 200
cd ../../03-sector-ratio-convexity/checks && python3 sector_certificate.py && python3 cubic_multiplier_certificate.py && python3 rc_closure_test.py
python3 rc_adversarial.py 48 rc_adversarial_best.json && python3 rc_adversarial_exact.py
cd ../../04-robust-saturation/checks && python3 verify_robustness.py && python3 robust_cegar_sb.py 4 1 10 5   # etc. for each (V, Delta)
python3 robust_cegar_split.py 4 1 11 6 16 && python3 robust_cegar_split.py 4 1 12 8 16 && python3 verify_sat1_k4_n12.py
cd ../../05-barriers-survey/checks && python3 model163.py 124 && python3 cross_scale_check.py 80
cd ../../07-conlon-multiplicity/checks && python3 conlon_exact.py && python3 conlon_ode.py && python3 g_values.py && python3 shift_check.py
```

Python 3 with `numpy`, `scipy`, `mpmath`, `sympy`, `networkx` and `python-sat`. The longest runs are:
- the cubic certificate, about 10 minutes;
- the adversarial closure search, a few minutes on 12 cores;
- the split robust-saturation search, about 3 minutes for n = 11 and 12 on 16 cores;
- the unsplit robust-saturation search, hours for n = 11.

## 9. Publishing: arXiv and journals

Checked on arXiv's own pages on 26 October 2026.

- **Order.** Post on arXiv first, which establishes priority and is the norm in mathematics, then submit the same
  version to a journal. Suggested order: paper 6 first, then 1 and 7, then 5 with or after them; the others in any order.
- **Endorsement.** "arXiv requires that users be endorsed before submitting their first paper to arXiv or a new
  category." An endorser must have authored papers in that subject area submitted between three months and five
  years ago. A claimed co-authored paper with an institutional address can give automatic endorsement
  (info.arxiv.org/help/endorsement).
- **AI use.** Authors "each individually take full responsibility for all its contents, irrespective of how the
  contents were generated"; "generative AI language tools should not be listed as an author"; text-to-text generative
  AI use should be reported (info.arxiv.org/help/moderation).
- **Review articles in computer science.** Under the practice announced on the arXiv blog on 31 October 2025, review articles and position papers in arXiv's CS
  category must first be accepted at a peer-reviewed journal or conference; research papers are not affected
  (blog.arxiv.org). Paper 8 goes to cs.IT. It contains two new results, so it is a research paper; its
  abstract and introduction should lead with them, so that moderators do not read it as a survey.
- **Categories.** math.CO for papers 1, 4, 5, 6 and 7; math.PR, cross-listed to math.CO, for paper 2; math.CA or
  math.CV for paper 3; cs.IT for paper 8.
- **Code.** Publish each `checks/` folder (for example GitHub plus a Zenodo DOI) and cite it in the paper.
- **Submission rate (confirmed on 30 November 2026).** arXiv's moderation page (info.arxiv.org/help/moderation) states that,
  from 1 October 2026, each submitter may make at most two new submissions per calendar month and have at most three active
  submissions at once. Rejected submissions count against the cap. News reports also mention one-year bans for unchecked
  AI-generated content; that was not checked at source. With paper 8 on hold, posting the other seven papers takes at least
  four months, so the order above decides what appears first.
