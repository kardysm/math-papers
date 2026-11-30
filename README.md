# Seven paper drafts on Ramsey numbers and related problems

These are paper drafts by Michał Kardyś from a research programme on Erdős problem #77, which asks whether lim R(k,k)<sup>1/k</sup> exists.
**None of them has been peer-reviewed, submitted or posted to arXiv.** Each paper states how AI assistants were used
(Claude and DeepSeek, as tools, not authors).

*State on 30 November 2026. The literature was last re-checked on 30 November 2026 ([`REVIEW-2026-11-30.md`](REVIEW-2026-11-30.md)).*

| # | paper | main result |
|---|---|---|
| 1 | [Fekete's lemma on narrow, off-centre and averaged windows, and the ratio of consecutive diagonal Ramsey numbers](papers/01-ramsey-ratio-fekete/main.pdf) | R(k+1,k+1) ≤ 50·R(k,k) for all k (lim sup ≤ 48.29); a sharp answer to Füredi–Ruzsa's question on o(n) windows |
| 2 | [Convolution powers of a log-concave sequence are log-concave relative to the negative binomial](papers/02-yu-negative-binomial/main.pdf) | an instance of Yu's open problem (2.9) |
| 3 | [Polynomials with zeros within 45° of the negative axis have convex coefficient ratios](papers/03-sector-ratio-convexity/main.pdf) | π/4 sector ⇒ convex coefficient ratios (sharp); a closure conjecture |
| 4 | [Robust Ramsey saturation](papers/04-robust-saturation/main.pdf) | a new problem; the grid lemma; sat₁(4) = 12 |
| 5 | [Three barriers for proving that lim R(k,k)<sup>1/k</sup> exists](papers/05-barriers-survey/main.pdf) | a relativisation barrier; twisted products fail; count-based deletion priced at 2.18 |
| 6 | [Two remarks on the diagonal conjecture for Ramsey numbers](papers/06-diagonal-conjecture/main.pdf) | DC holds for fixed s and large t; DC on the band t ≤ 1.366s ⇒ diagonal base 1.4498 > √2 |
| 7 | [Conlon's threshold recursion for Ramsey multiplicity](papers/07-conlon-multiplicity/main.pdf) | the exact one-sided exponent; Conlon's constant in closed form, C = 2<sup>g(1)</sup> |

Each paper folder holds:
- `main.tex` and `main.pdf`;
- a Polish translation (`main-pl.*`);
- plain-language explanations in English and Polish;
- `checks/`: the scripts and certificates the paper cites.

"Not found in the literature" means not found in the searches recorded in the reviews.

## Checking the claims

- **Scripts.** The commands are in [`REPORT.md`](REPORT.md) §8. They need Python 3; some also need `numpy`, `scipy`, `mpmath` or `python-sat`.
- **PDFs.** `./build.sh [paper-dir]` rebuilds them with TeX Live in a podman or docker container.
- **Translations.** `python3 check-translation.py papers/<dir>` confirms that the Polish version keeps every formula, reference and bibliography key.

## Status records

- [`REPORT.md`](REPORT.md): the publication report, covering what each paper proves, how it was checked and the posting plan.
- Literature re-checks:
  - [`REVIEW-2026-10-30.md`](REVIEW-2026-10-30.md)
  - [`REVIEW-2026-11-26.md`](REVIEW-2026-11-26.md)
  - [`REVIEW-2026-11-30.md`](REVIEW-2026-11-30.md)
- [`resources/references.md`](resources/references.md): every citation, with the novelty-search log.

These records were written for the private working copy. Where they mention the following, they are provenance, not links:
- `erdos77/`, the research record;
- the BDC folders;
- paper 8;
- the 23 October review.

## Removed and on hold

Earlier candidates from the programme that were refuted, made moot or judged too narrow are **not** published here. The
publication report (§4–§6) lists them with the reason for each.

**Paper 8 is on hold.** Its working title was "The high-deletion constant of the binary deletion channel". Its main new result is that the
Poisson-repeat route is exact as λ → 0. Aghajan and Duman proved this independently in arXiv:2611.36585 (26 November 2026, Corollary 6 and Lemma 2).
See [`REVIEW-2026-11-30.md`](REVIEW-2026-11-30.md) §2.

## Licence

No licence is granted yet. The drafts are public so that they can be read and checked. Please cite them as
unpublished drafts and do not redistribute them.
