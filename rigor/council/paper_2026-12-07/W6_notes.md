# W6 notes (introduction and abstract) — not for the manuscript

Build: `cd cft_cmi/paper_main && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build_W6 main.tex` (twice).
Final state: 0 lines `^!`, 0 undefined references/citations, 107 pages (whole manuscript); Introduction = pp. 1-7
(Section 2 starts on p. 8), i.e. ~6.5 pp. including title block and abstract (PLAN budget 5; brief "about 5-6").

## 1. Editorial decisions
- Theorems-in-the-introduction use four starred environments defined at the top of sec_intro.tex
  (`introA` = "Theorem A", `introB` = "Theorem B", `introthm` = "Theorem", `introconj` = "Conjecture").
  REQUEST: the orchestrator may move these four `\newtheorem*` lines to the preamble of main.tex.
  Their optional notes use `\Cref` (capitalised); running text uses `\cref` (the manuscript's lowercase style).
- Every intro statement is a restatement of a labelled result at the same strength: thm:A; thm:linear-bound,
  thm:global-bound, cor:cubic (r = 1 for the last two); thm:B + cor:B-finite (s -> 0, s -> 0^+ for finite
  configurations, class E(l_A)); thm:kernel + thm:network-ff + thm:network-c (fixed corner data, canonical-order
  product only for general nets); prop:petz-not-optimal + thm:two-chirality; thm:exact-upper (theta_fr > 0 iff EuE != 0;
  positivity only numerical, values from rem:theta-numerics with "single method, no proved direction");
  conj:s2 as a conjecture. thm:LX is quoted with r (number of fermion components), not c, because for the subnets
  (ii)-(iii) of thm:LX the identification r = c is not stated in the manuscript.
- Abstract: 214 tokens (math counted as one word each), about 200 words; no citations; "as numerics indicate" for EuE != 0.
  Network sentence restricted to "free fermion; canonically ordered chains in every conformal net". Rigidity omitted
  from the abstract (its hypothesis "last step keeps a non-empty part" does not fit in one clause).
- Positivity of CMI for general nets is NOT claimed (only computed for the nets of thm:LX); the intro says the
  finite-dimensional bounds are linear in CMI and hence of first order in z, without claiming that they apply to
  type III algebras.
- VWZ comparison: our Dirac value 2/(3 pi^2) = 0.0675 for the Petz map (thm:two-chirality(2) at t = 0 with thm:A;
  card const-f2 [proved]) vs VWZ's numerical 0.070 c in x^2 (their eq. (2.13), PDF p. 13). Stated only for the Dirac
  fermion; general 2D is conj:2d. VWZ's own symbol f_2 is not used (collides with Phi_2 notation).
- FHSW Sec. 4.2 is cited only qualitatively ("rotated Petz maps of half-sided modular inclusions are implemented by
  the translations"); eq. (167) is not quoted (ORCH decision 7).
- Orientation: the intro says F_r(B) in F_r(BC) is half-sided modular "for negative parameter" (prop:petz-borchers(2):
  t <= 0), while Wiesbrock's definition (p. 83) uses t >= 0.

## 2. Literature claims and their locators (checked against refs/ PDFs with pdftotext, 2026-12-07)
- LX Thm 3.18 p. 21 (MI of unions of intervals, free fermion, r G(I1)+...); Thm 4.2 p. 25 (finite-index subnets;
  extensions in the sentence after it); Rem 4.3 p. 25 (conjecture for rational nets with c).
- FR p. 1 (abstract: definition of Markov chain via reconstruction by an operation B -> BC); Thm 5.1 p. 15:
  2^{-I(A:C|B)/2} <= F(rho_ABC, (I_A (x) T_{B->BC})(rho_AB)), F = ||sqrt rho sqrt sigma||_1 (footnote 1), entropies in
  log2 -> in natural units -log F <= I/2; separable Hilbert spaces (type I).
- JP Thm 1 p. 7 (sufficiency <=> invariance under generalized conditional expectation, condition (v)); Sec. 6 p. 24
  (equality in SSA <=> sufficiency of B(H_A)(x)B(H_B) for {omega_ABC, omega_A (x) omega_BC}; finite entropies).
- JRSWW Cor 4.1 p. 16: I(A:C|B) >= -2 log F(rho_ABC, R_{B->BC}(rho_AB)), R = int beta_0(t) R^t_{rho_BC,tr_C} dt
  (finite dimensions; universal, depends on rho_BC only).
- FHSW Thm 1 p. 6 eq. (24)-(25) (general vN subalgebras, rotated Petz map); Sec. 4.2 p. 31 (hsm inclusions).
- Wies93a p. 83 (abstract: definition of half-sided modular inclusion). Borchers Thm II.9 p. 322 (as PLAN).
- VWZ: abstract and PDF p. 6 (universality via replica tricks); eq. (2.13) and Fig. 5 on PDF p. 13 (printed p. 12):
  -log F^(lambda=0) = f2 c eta^2 + O(eta^4), f2 ~ 0.070; exponents 2.0, 1.9, 1.7, 1.2; Sec. 5 heading PDF p. 44.
- CW Thm 4.4 p. 13 (essential self-adjointness on D_fin for sum |a_n||n|^{3/2} < inf), Prop 4.5 p. 14 (strong resolvent
  continuity). CDIT Sec. 4 (net definition, as in sec_prelim).
- SW Sec. IV p. 6 ("Fidelity between two fermionic Gaussian states").

## 3. Bibliography entries added to refs.tex (additions only, alphabetical)
- FR: O. Fawzi, R. Renner, title from refs/FR_1410.0664.pdf p. 1; journal data CMP 340 (2015) 575-611 as printed in
  the bibliography of refs/JRSWW_1509.07127.pdf, entry [8].
- JP: A. Jencova, D. Petz, title from refs/JencovaPetz06_math-ph-0412093.pdf p. 1; CMP 263 (2006) 259-276 as printed in
  refs/Hiai18_1805.02050.pdf [29] and refs/JRSWW_1509.07127.pdf [16].
- JRSWW: authors/title from refs/JRSWW_1509.07127.pdf p. 1; Ann. Henri Poincare 19 (2018) 2955-2978 as printed in
  refs/VWZ_2307.14434.pdf [21] (also FHSW [27]: vol. 19, no. 10, 2955).
- SW: B. G. Swingle, Y. Wang, title from refs/SwingleWang19_1811.04956.pdf p. 1; J. Math. Phys. 60 (2019) 072202 as
  printed in refs/VWZ_2307.14434.pdf [50].
- Wies93a: H.-W. Wiesbrock, CMP 157 (1993) 83-92, read from the journal header of refs/Wiesbrock93a_CMP157.pdf p. 1.
Not re-added (not cited by the intro): Araki71, CH, FH, Wies93b.

## 4. Open points for the orchestrator
- Move the four `\newtheorem*` definitions from sec_intro.tex to main.tex (cosmetic; compiles as is).
- Intro length ~6.5 pp. vs PLAN 5 pp.; can be shortened by dropping the proof sketches after Theorem A and B if needed.
- If referees weaken any of thm:A, thm:B, cor:B-finite, thm:network-c, thm:exact-upper, prop:petz-not-optimal, the
  corresponding intro statement and the abstract must be weakened in step (they quote the labels).
