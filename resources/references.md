# References used by the paper candidates

Each entry was checked against Crossref (DOI), the arXiv API, zbMATH or the source itself on 24 October 2026.
"Used for" names the exact statement a paper relies on. **Read at source** means the statement was checked in the
paper's text; local copies of the open-access ones are in [`literature/`](literature/) (not committed).

Paper numbers: 1 Fekete + Ramsey ratio · 2 Yu's problem · 3 zeros within 45° · 4 robust saturation ·
5 barriers · 6 diagonal conjecture · 7 Conlon multiplicity · 8 BDC high-deletion constant (added 26 October 2026).

## Ramsey theory

| reference | identifier | used in | used for | checked |
|---|---|---|---|---|
| Erdős, *Some remarks on the theory of graphs*, Bull. AMS 53 (1947) 292–294 | — | 1, 5 | R(k,k) > 2^{k/2} (k ≥ 3); first-moment bound | standard |
| Erdős–Szekeres, *A combinatorial problem in geometry*, Compositio Math. 2 (1935) 463–470 | — | 1, 5, 6, 7 | R(s,t) ≤ C(s+t−2, s−1) | standard |
| Erdős–Szemerédi, *On a Ramsey type theorem*, Period. Math. Hungar. 2 (1972) 295–299 | doi:10.1007/BF02018669 | 1 | qualitative bounded ratio (context only) | Crossref |
| Liu, *Remarks on a theorem of Erdős and Szemerédi*, arXiv:2602.03865 | arXiv | 1 | explicit ES theorem → the earlier 4718 constant (comparison only) | arXiv API |
| Campos–Griffiths–Morris–Sahasrabudhe, Ann. of Math. 203(3) (2026) 869–932 | doi:10.4007/annals.2026.203.3.4 | 1, 5 | upper bound (4−ε)^k | Crossref |
| Gupta–Ndiaye–Norin–Wei, arXiv:2407.19026 v2 (29 Aug 2026), **preprint** (no journal ref on arXiv or elsewhere, checked 26 Nov 2026) | arXiv | 1, 5 | upper bound 3.7992^{k+o(k)} (context and model property (A6) only) | arXiv API |
| Grinsztajn, *Proof note and verifier for a diagonal Ramsey upper bound below 3.792*, GitHub (Jul 2026), unrefereed | github.com/maaxgrin/ramsey-3792-bound | 1, 5 | 3.79199 (context only) | GitHub API (created 1 Jul 2026) |
| Lu–Wang, *Retained-set descent for diagonal Ramsey numbers*, arXiv:2609.14525 v1 (13 Sep 2026), unrefereed | arXiv; Lean + certificates at github.com/sichen-wang/diagonal-ramsey-numbers | 1, 5 | 3.69507 (context only) | arXiv API, v1 only on 26 Nov 2026 |
| Zhao–Booth-Clibborn–Schwahn, *R(k,k) ≤ 3.4986238^k*, Lean 4 development and preprint, GitHub (8 Oct 2026); AI-agent output, "humans have not reviewed this" | github.com/w2ll2am/diagonal-ramsey | 1 | 3.4986 (context only) | README and GitHub API, 26 Nov 2026 |
| Canli, *R(k,k) ≤ (3.4827+o(1))^k, unconditionally…*, GitHub (19 Nov 2026); written by AI agents, AI internal referees, "not peer review" | github.com/arhancanli/quantavane-diagonal-ramsey | 1, 5 | 3.4827, the smallest claim on 26 Nov 2026 (context; model (A6) check) | README and GitHub API, 26 Nov 2026 |
| Burr–Erdős–Faudree–Schelp, Utilitas Math. 35 (1989) 115–118 | Zbl 0678.05039 | 1, 5, 6 | R(k,l) ≥ R(k,l−1)+2k−3 (k,l ≥ 3) | zbMATH; DS1 item 2.3(e) |
| Walker, *Dichromatic graphs and Ramsey numbers*, J. Combin. Theory 5 (1968) 238–243 | doi:10.1016/S0021-9800(68)80070-5 | 1, 5, 6 | R(k,k) ≤ 4R(k,k−2)+2 | Crossref; DS1 item 2.3(b), read at source |
| Liang–Radziszowski–Xu, *On a diagonal conjecture…*, Discrete Appl. Math. 267 (2019) 195–200 | doi:10.1016/j.dam.2019.07.006, arXiv:1810.11386 | 1, 5, 6 | DC statement; proved cases s ≤ 4; "does not resolve any concrete DC(s,t) instances" (item f) | **read at source** |
| Radziszowski, *Small Ramsey numbers*, EJC Dynamic Survey DS1, rev. #18 (24 Apr 2026) | EJC DS1 | 5, 6 | items 2.3(b),(e),(f),(g),(h),(i); R(5,5) ≤ 46 | **read at source** |
| Bradač, *Off-diagonal Ramsey numbers*, arXiv:2605.28793 v3 (Jun 2026), unrefereed | arXiv | 5, 6 | Thm 1.1: r(s,k) ≥ c_s k^{s−1}/(log k)^{2s−4}; Thm 1.3; Thm 1.4: r(s,Cs) ≥ (2^{1−1/(2C)})^s | **read at source** |
| Ma–Shen–Xie, *An exponential improvement for Ramsey lower bounds*, arXiv:2507.12926 | arXiv | 5, 6 | r(ℓ,Cℓ) ≥ (p_C^{−1/2}+ε)^ℓ | arXiv API |
| Hunter–Milojević–Sudakov, *Gaussian random graphs and Ramsey numbers*, arXiv:2512.17718 | arXiv | 5, 6 | simpler proof of MSX | arXiv API |
| Lin–Niu, *Sharper Ramsey lower bounds from refined Gaussian estimates*, arXiv:2605.25843 | arXiv | 5, 6 | improved ε(C) | arXiv API |
| Hefty–Horn–King–Pfender, *Improving R(3,k) in just two bites*, arXiv:2510.19718 | arXiv | 5 | R(3,k) ≥ (½+o(1))k²/log k | arXiv API |
| Li–Rousseau–Zang, *Asymptotic upper bounds for Ramsey functions*, Graphs Combin. 17 (2001) 123–128 | doi:10.1007/s003730170060 | 5 | fixed-s upper bound | Crossref |
| Bohman–Keevash, *The early evolution of the H-free process*, Invent. Math. 181 (2010) 291–336 | — | 6 | t^{(s+1)/2} lower bound (context) | cited by LRX and OpenAI note |
| Morris, *Some recent results in Ramsey theory*, arXiv:2601.05221 | arXiv | 5 | exponential saving e^{−δs} off the diagonal | arXiv API; no mention of DC (checked) |
| *On the ratio of R(k,ℓ) and R(k,ℓ+1)* (OpenAI note, 2026) | cdn.openai.com PDF | 1, 5 | fixed-k ratio → 1 (Erdős #1014); degree-floor + DRC mechanism | **read at source** (again 26 Nov 2026) |
| OpenAI, *Sharp logarithmic exponents for fixed off-diagonal Ramsey numbers*, OpenAI Math Release preprint (24 Sep 2026), unrefereed | github.com/openai/math, preprints/Sharp-Logarithmic-Exponents-…-September-24-2026 | 5, 6 | r(s,t) = t^{s−1}/(log t)^{s−2+o(1)} for fixed s ≥ 6 (Thm 1.1) | **read at source** 26 Nov 2026 (53 pp.); cites Bradač Thm 1.1 as established; no mention of DC or LRX |
| OpenAI, *The sharp logarithmic exponent of r(5,t)*, OpenAI Math Release preprint (24 Sep 2026), unrefereed | github.com/openai/math, preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026 | 5, 6 | r(5,t) = t^4/(log t)^{3+o(1)} | **read at source** 26 Nov 2026 (abstract, introduction; no mention of DC) |
| Lin–Zhang, *The logarithmic exponent of the Ramsey number r(4,t)*, arXiv:2610.17891 v1 (13 Oct 2026) | arXiv | 5, 6 | r(4,t) ≥ t^3/(log t)^{2+o(1)} | arXiv API (abstract only) |
| Chen, *A note on the logarithmic exponent of Ramsey number r(4,t)*, arXiv:2610.15293 v1 (11 Oct 2026), informal note | arXiv | 6 | r(4,t) = t^3/(log t)^{2+o(1)} from the OpenAI preprints | **read at source** (full text); no mention of DC |
| Erdős Problems #77, #1030, #1014 | erdosproblems.com | 1, 5 | status (open); Erdős–Sós lower-ratio question | web |

## Ramsey multiplicity and saturation

| reference | identifier | used in | used for | checked |
|---|---|---|---|---|
| Conlon, *On the Ramsey multiplicity of complete graphs*, Combinatorica 32 (2012) 171–186; arXiv:0711.4999 | arXiv | 5, 7 | Theorems 1, 3, 4; the ODE for C ≈ 2.18; §4 path estimate | **read at source** (v1) |
| Conlon–Fox–Sudakov, *Recent developments in graph Ramsey theory*, Surveys in Combinatorics 2015 | — | 7 | context | — |
| Damásdi–Keszegh–Malec–Tompkins–Wang–Zamora, Europ. J. Combin. 95 (2021) 103321; arXiv:2004.06097 | arXiv | 4 | Theorem 1: sat(k,l) = (k−1)(l−1) | arXiv API; read at source by the project (Round 582) |
| Tran, *Two problems in graph Ramsey theory*, arXiv:2008.07367 | arXiv | 4 | multicolour saturation question | citation list |
| Attwa–Mattheus–Szabó–Verstraëte, arXiv:2510.09068 | arXiv | 4 | multicolour semisaturation (context) | arXiv API |
| Przybocki–Mackey–Heule–Subercaseaux, *Doubly saturated Ramsey graphs*, arXiv:2604.21187 | arXiv | 4 | related edge-flip maximality notion | arXiv API |

## Subadditive sequences and recurrences

| reference | identifier | used in | used for | checked |
|---|---|---|---|---|
| de Bruijn–Erdős, *Some linear and some quadratic recursion formulas II*, Indag. Math. 14 (1952) 152–163 | doi:10.1016/S1385-7258(52)50021-0 | 1 | Fekete with error f, Σf/n² < ∞, window [n,2n] | Crossref |
| Füredi–Ruzsa, *Nearly subadditive sequences*, Acta Math. Hungar. 161 (2020) 401–411; arXiv:1810.11723 | doi:10.1007/s10474-020-01071-0 | 1, 5 | Thm 5 (window [1,µ]); the §5 question on o(n) windows; the error-removal function (which needs f at 3x; see paper 1, Remark 2.1) | **read at source** |
| Gwynne–Holden–Sun, PTRF 173 (2019) 931–997; arXiv:1606.01214 | doi:10.1007/s00440-018-0846-9 | 1 | Lemma 5.3 (complementary regime) | Crossref; read at source by the project |
| Roura, J. ACM 48 (2001) 170–205 | doi:10.1145/375827.375837 | 1 | D&C master theorems (context) | Crossref |
| Drmota–Szpankowski, J. ACM 60(3) (2013) 1–49 | doi:10.1145/2487241.2487242 | 1 | lattice/non-lattice dichotomy for D&C equalities | Crossref |

## Log-concavity and coefficient sequences

| reference | identifier | used in | used for | checked |
|---|---|---|---|---|
| Yu, *Relative log-concavity and a pair of triangle inequalities*, Bernoulli 16 (2010) 459–470; arXiv:1010.2043 | arXiv | 2 | definition of ≤_lc; open problem (2.9), p. 466 | **read at source** |
| Liggett, *Ultra logconcave sequences and negative dependence*, JCTA 79 (1997) 315–325 | doi:10.1006/jcta.1997.2790 | 2, 3 | ULC closure under convolution | Crossref |
| Davenport–Pólya, *On the product of two power series*, Canad. J. Math. 1 (1949) 1–5 | doi:10.4153/CJM-1949-001-1 | 2 | the nb(k,r) ≤_lc instance of (2.9) | Crossref |
| Hoggar, *Chromatic polynomials and logarithmic concavity*, JCTB 16 (1974) 248–254 | doi:10.1016/0095-8956(74)90071-9 | 2, 3 | LC closed under convolution | Crossref |
| Whitt, J. Appl. Probab. 22 (1985) 619–633 | doi:10.2307/3213865 | 2 | the ≤_lc order | Crossref |
| Pemantle, J. Math. Phys. 41 (2000) 1371–1390 | — | 2, 3 | ULC definition | Yu's reference list |
| Walkup, J. Appl. Probab. 13 (1976) 76–85 | doi:10.2307/3212667 | 3 | ULC(∞) closure (binomial convolution) | Crossref |
| Bahls–Devitt-Ryder–Nguyen, *The location of roots of logarithmically concave polynomials*, preprint (2011) | PDF (Clemson) | 3 | zeros in the π/3 sector ⇒ log-concave | **read at source** |
| Medina–Straub, Ann. Comb. 20 (2016) 125–138 | doi:10.1007/s00026-015-0292-7 | 3 | cites BDN as preprint (2011) | **read at source** |
| Handelman, Rocky Mountain J. Math. 43 (2013) 149–177 | doi:10.1216/RMJ-2013-43-1-149 | 3 | converse direction (coefficients ⇒ sector) | Crossref |
| Kurtz, Amer. Math. Monthly 99 (1992) 259–263 | doi:10.1080/00029890.1992.11995845 | 3 | real-rootedness from coefficient ratios | Crossref |
| Hardy–Littlewood–Pólya, *Inequalities* | — | 3 | Newton's inequalities | standard |
| Shaked–Shanthikumar, *Stochastic Orders* (2007) | — | 2 | lr order ⇒ st order | standard |

## Binary deletion channel (paper 8, checked 26 October 2026)

| reference | identifier | used for | checked |
|---|---|---|---|
| Dalai, ISIT 2011, 499–502 | doi:10.1109/isit.2011.6034177, arXiv:1004.0400v2 | c = lim C(d)/(1−d) exists and equals inf; lim ≤ 0.4143; convexity question | Crossref; arXiv abstract |
| Rahmati–Duman, IEEE T-IT 61(1) (2015) 146–156 | doi:10.1109/tit.2014.2368553 | Theorem 1: C(d)/(1−d) ≤ C(d′)/(1−d′) for d = λd′+1−λ; 0.4143 for d > 0.65 | Crossref; quoted in RC23 and Pap26 |
| Mitzenmacher–Drinea, IEEE T-IT 52(10) (2006) 4657–4660 | doi:10.1109/tit.2006.881844 | Poisson simulation C(d)/(1−d) ≥ C_λ/λ; 1/9 | Crossref; CR21 §5 |
| Drinea–Mitzenmacher, IEEE T-IT 53(8) (2007) 2693–2714 | doi:10.1109/tit.2007.901221 | 0.1185 | Crossref; Dalai abstract |
| Kirsch–Drinea, IEEE T-IT 56(1) (2010) 86–102 | doi:10.1109/tit.2009.2034883 | lower-bound method (context) | Crossref |
| Diggavi–Mitzenmacher–Pfister, ISIT 2007, 1716–1720 | doi:10.1109/isit.2007.4557469 | 0.7918 as d → 1 | Crossref; Che19 §1 text |
| Fertonani–Duman, IEEE T-IT 56(6) (2010) 2753–2765 | doi:10.1109/tit.2010.2046210 | limsup ≤ 0.49 | Crossref; Dalai abstract |
| Rubinstein–Con, ISIT 2023, 927–932 | doi:10.1109/isit54713.2023.10206626, arXiv:2305.07156v1 | 0.1221 (λ₀ = 0.19), 0.3745 for d ≥ 0.68; Table 2 PRC column; §4.2 "involves infinite sums"; code public | **read at source** (PDF) |
| Pinto–Ribeiro, ISIT 2026 | doi:10.1109/isit62367.2026.11653776, arXiv:2604.05867v1 | 0.3578 for d ≥ 0.64 | Crossref; arXiv abstract |
| Soysal, arXiv:2609.13351v2 (15 Sep 2026), unrefereed | arXiv | (1−d)/4 for d ≥ 13/20; exact integers; Lean; §11 no optimality claim | arXiv abstract; saved full text in the working repo |
| Papailiopoulos, arXiv:2609.19412v1 (16 Sep 2026), unrefereed | arXiv | Table 3 endpoints; Cor. 9.8 α★ = 0.125150570101; Lemma 11.1 (Rahmati–Duman); MPFR/Arb, 4,931 cells, replay 15 Sep 2026 | **read at source** (HTML); still v1 on 26 Oct |
| Khodaiemehr–Feng–Duman, arXiv:2609.24908v2 (26 Sep 2026), unrefereed | arXiv | truncation of the DM sums only lowers it; interval arithmetic; C(0.8) ≥ 0.02901, C(0.9) ≥ 0.01322 | arXiv abstract; saved v2 text (working repository `math-research/problems/bdc-rld-onesidedness/notes/paper_2609.24908v2.html.txt`; the review copy of that bundle was removed on 26 Nov 2026) |
| Cheraghchi, J. ACM 66(2) (2019) 1–79 | doi:10.1145/3281275, arXiv:1711.01630v4 | (1−d) log₂φ for d ≥ 1/2 | Crossref; **read at source** (PDF) |
| Cheraghchi–Ribeiro, IEEE T-IT 67(6) (2021) 3207–3232 | doi:10.1109/tit.2020.2997329, arXiv:1910.07199v2 | survey; inequality (33) inf_d C(d)/(1−d) ≥ sup_λ C_λ/λ | Crossref; **read at source** (PDF) |
| Mitzenmacher, Probab. Surveys 6 (2009) 1–33 | doi:10.1214/08-ps141 | survey | Crossref |
| Kanoria–Montanari, IEEE T-IT 59(10) (2013) 6192–6219 | doi:10.1109/tit.2013.2262020 | small-d behaviour (context) | Crossref |
| Kella–Löpker, Indag. Math. 34(5) (2023) 1121–1145 | doi:10.1016/j.indag.2022.09.003, arXiv:2202.10296v3 | Theorem 1: thinnings for every s = mixed Poisson | Crossref; project report 07 |
| Mecke, Z. Wahrsch. verw. Gebiete 11 (1968) 74–81 | doi:10.1007/BF00538387 | Satz 4.2 (point-process version) | Crossref; project review 23 Oct |
| Dobrushin, Problems Inform. Transmission 3(4) (1967) 11–26 | Math-Net.Ru ppi1919 | information capacity = operational capacity | Math-Net.Ru record |
| Kazemi–Duman, ISIT 2023, 1196–1201 | doi:10.1109/isit54713.2023.10206866, arXiv:2410.02342 | side information plus its entropy for PRC bounds at fixed λ (technique of Prop. 4.2) | Crossref; **read at source** (PDF) |
| Tian–Narayanan, arXiv:2610.25490 v2 (6 Nov 2026; v1 18 Oct) | arXiv | AI-assisted research in information theory; Pap26 as a case; report analytical and numerical verification separately | **read at source** (PDF) |

## Novelty searches (what was looked for, and what turned up)

| claim | searches (24 Oct 2026) | closest results | verdict |
|---|---|---|---|
| explicit R(k+1,k+1) ≤ D·R(k,k) | web; erdosproblems #77, #1030, #1014; DS1 rev 18 | OpenAI note (fixed-k off-diagonal ratio → 1); BEFS lower differences; nothing explicit for the diagonal ratio | not found |
| FR's o(n)-window question answered | Semantic Scholar citations of FR (13 papers); web | Goswami 2025 (approximate subadditivity, no windows) | not found |
| Yu's (2.9) with identical summands / nb reference | Semantic Scholar citations of Yu 2010 (17 papers, abstracts read); web | Mao–Xia–Hu 2018 (preservation of log-concavity, no ≤_lc instance); Xia–Lv 2024 (compound distributions) | not found |
| π/4 sector ⇒ ratio convexity; RC closed under convolution | web; Medina–Straub; Handelman; Cardon et al. | BDN π/3 ⇒ LC; Liggett/Walkup ULC closure | not found |
| robust (t ≥ 1) Ramsey saturation | citations of DKMTWZ (11 papers); web | PMHS 2026 (doubly saturated graphs: a different notion) | not found |
| DC for fixed s and large t; DC ⇒ base > √2 | Bradač v3 full text; LRX full text; Morris survey; web | LRX list fixed-s large-t only as evidence | not found |
| closed form for Conlon's constant | web; Conlon v1 full text | Conlon gives only the ODE. His "appears to be very difficult to solve explicitly" (§3, after Theorem 4) refers to the recursion, not the ODE | not found |
| c ≤ 0.2217654 stated anywhere; c = lim_{λ→0} C(PRC_λ)/λ (paper 8) | arXiv listing "deletion channel" (25 newest); Pap26 HTML ("0.2217" absent); CR21 and Che19 full text | Pap26 states C(d)/(1−d) non-increasing but not the bound on c; CR21 (33) states only the inequality | not found |

### Broader search, 26 October 2026 (second pass)

Tools:
- OpenAlex: full-text phrase search over indexed works, and complete forward-citation lists with abstracts;
- Semantic Scholar: citation lists;
- zbMATH Open;
- MathOverflow, through the StackExchange API;
- the arXiv API and full texts;
- erdosproblems.com, including the #77 forum thread;
- web search.

Not reachable from here: MathSciNet, paywalled full texts, theses behind ProQuest.

| paper | what was searched | what turned up | verdict |
|---|---|---|---|
| 1 | all 63 OpenAlex citers of Erdős–Szemerédi 1972 (title + abstract filter); Füredi–Ruzsa citers (8 OpenAlex, 13 Semantic Scholar, two new since 24 Oct); full text "consecutive diagonal Ramsey numbers", "ratio of consecutive Ramsey numbers", "Füredi and Ruzsa"; zbMATH; MathOverflow; Erdős #77 page and its 3 forum comments; web | Kratsch, arXiv:1107.3704 (2011), §5: "a general result for additive or even multiplicative gaps that holds for any pair of consecutive (diagonal) Ramsey numbers is not known". This concerns lower bounds on the gap and supports novelty. No explicit upper bound on R(k+1,k+1)/R(k,k) and no window version of Fekete's lemma found. Paper 1 already credits boundedness to Erdős–Szemerédi. | not found |
| 2 | all citers of Yu 2010 (18 OpenAlex, 17 Semantic Scholar), abstracts read; full text "log-concave relative to", "relatively log-concave", "ultra log-concave" + "negative binomial"; zbMATH; MathOverflow; web (coefficients of A(z)^N over binom(N+j−1, j)) | Closest: arXiv:2203.12008 (log-concavity of initial segments of powers of series near (1−z)^{−1}), Xia–Lv 2024, Mao–Xia–Hu 2018, preservation papers 2017 and 2020. None states f^{*N} ≤_lc NB(N, r). | not found |
| 3 | Medina–Straub citers (4); web | Only the known Handelman (1+√2 ⇒ π/4) and BDN π/3 results | not found |
| 4 | Damásdi et al. citers (7 OpenAlex, 11 Semantic Scholar); abstracts | Saturation variants (sequences, ordered graphs, 0-1 matrices, PMHS doubly saturated); no t-robust version | not found |
| 6 | LRX citers (2 OpenAlex, 4 Semantic Scholar); all 14 Semantic Scholar citers of Bradač (Sep–Oct 2026); full texts of the six closest | Nobody states DC for fixed s and large t. Bradač's construction is already built on (r(5,t) ≥ t^{7/4}, arXiv:2610.06969; r(4,t), arXiv:2610.15293, 2610.17891). | not found; the area is very active |
| 7 | Conlon 2012 citers (38 OpenAlex), filtered; web | No improvement of c_t ≥ C^{−(1+o(1))t²} and no closed form for C; 2206.04036 still calls Conlon's bound the best known | not found |
| 8 | citers of Papailiopoulos (3), Soysal (1) and Mitzenmacher–Drinea (70, filtered); Kazemi–Duman full text; Tian–Narayanan full text | Kazemi–Duman, ISIT 2023 (arXiv:2410.02342): PRC bounds by side information plus its entropy, at fixed λ, with no λ → 0 statement. Now cited in paper 8 for the technique. Tian–Narayanan, arXiv:2610.25490: discusses Pap26 as an AI-assisted case; no bound on c. Now cited. | Prop. 3.1 and Prop. 4.2 not found |

**Re-checked on 26 October 2026:**
- Bradač, arXiv:2605.28793: still v3 (16 Jun 2026).
- Conlon, arXiv:0711.4999: only v1 exists. The Combinatorica version (doi:10.1007/s00493-012-2465-x) is behind a login and was not read.
- Web searches for an explicit solution of Conlon's ODE, and for the diagonal conjecture with fixed s and large t, found nothing new.

**Re-checked on 26 November 2026** (record: [`../REVIEW-2026-11-26.md`](../REVIEW-2026-11-26.md)):
- arXiv API `id_list` for all 29 cited arXiv IDs: only Tian–Narayanan changed (v2, 6 Nov 2026; it still discusses Pap26 and still
  recommends reporting analytical verification separately from numerical certification). Bradač still v3; Lu–Wang,
  Papailiopoulos still v1; Soysal, Khodaiemehr–Feng–Duman still v2.
- arXiv topic sweeps since 26 October (Ramsey titles, "diagonal Ramsey", R(k,k), deletion channel, deletion + capacity,
  relative/ultra log-concavity, log-concave order, sector zeros + coefficients, Ramsey multiplicity, monochromatic cliques,
  Fekete, Ramsey + saturation): nothing that states or improves any paper's result.
- Erdős Problems database (`teorth/erdosproblems`, `data/problems.yaml`, last commit 24 Nov 2026): #77 open, entry unchanged
  since 31 Aug 2025. erdosproblems.com itself refused automated fetches (HTTP 403).
- GitHub: diagonal-bound claims below 3.5 (ZBS 8 Oct; "EvolvingPrograms" 1 Nov, known only from Canli's README; Canli 19 Nov),
  none on arXiv. `openai/math` (761 preprints on 26 Nov) scanned by title for every paper's topic: only the two
  off-diagonal preprints above are relevant; both were read for the diagonal conjecture and do not state it.

