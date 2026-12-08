# W3 notes (seat W3, sec_universality.tex) — not for the manuscript

## Editorial decisions (proof routes differ from the sources; all re-verified)
- Phase of U(Exp f) vs e^{iT(f)} on the reducible vacuum space: lem:phase of rigor/implementation_C11.tex uses
  Mather-Thurston-Epstein (not in refs/). Replaced by CKLW18 Thm 3.4 p. 19 with eq. (25) p. 18
  (refs/CKLW18_1503.01260.pdf, fetched): lem:uni-cklw(a).
- CW05 Sect. 4 (Lemma 4.1 p. 11, Thm 4.4 p. 13, Prop 4.5 p. 14) holds for any positive-energy rep (CW p. 10), so
  C11's direct-sum lemma is not needed.
- Trotter (Reed-Simon VIII.31, NOT OBTAINED; Teschl Thm 5.10 needs A+B s.a. on D(A)∩D(B)) is avoided: (H1)(i),(ii)
  and lem:ext-indep follow from lem:uni-local (smooth approximants agreeing near the trajectories, def:net(6),
  CKLW (25), CW Prop 4.5, CDIT additivity (8) p. 22). No Haag duality in lem:ext-indep.
- Stone: Teschl, Mathematical Methods in QM (refs/Teschl_MMQM.pdf, fetched), Thm 5.1 pp. 123-124; Lemma 4.5 p. 116,
  Cor 4.6 p. 116, Lemma 4.9 p. 117, eq. (2.94) p. 79, Lemma 2.24 p. 80, Thm 3.7 p. 96, unitary equivalence remark after
  eq. (3.52) p. 106, Lemma 6.36 p. 155 (all page numbers = printed pages, read from the PDF).
- prop:lower-B / prop:upper-B: both are W1's thm:second-variation applied to xi_s = U_s^* Omega with (H2). The
  gauge lemma and geometric trial unitaries of PLAN 3.C (prop:upper-B) are not used.
- lem:HT-reduces, J on H_T: new proof via CKLW Thm 6.10 p. 54 (uniqueness of diffeomorphism symmetry for
  IRREDUCIBLE conformal nets) applied to gamma -> J U(j gamma j) J, with CKLW (30),(31) p. 19; irreducibility from
  def:net(5) and CKLW p. 5. This replaces my earlier plan (Virasoro subnet + CW Thm 3.3).
- Graded case (free fermion): def:uni-graded + lem:uni-graded: reduce to the even net A^0 on H^0 (reduced von
  Neumann algebra by Jones, Von Neumann Algebras, Sec. 3.4 EP7 pp. 20-21; refs/Jones_vNA.pdf, fetched), identify
  modular objects by S^0 = S|_{H^0}. DLR and BJL are NOT used (no twisted duality needed).
- thm:c-linear: explicit orthonormal basis e_n of H_T (L_{-n}Omega), unitary Psi, functional calculus via Teschl.
- (H3) proved on all of A(I) (PLAN asked only for a dense subalgebra): stronger, proved.
- thm:moebius-general uses mu(x) = (l_A+l_BC)x/(x+l_A) (fixes l_BC), not the source's map with L -> 1, so that the
  half-line chart is that of def:geometry; zeta = kappa s, kappa = l_A/(l_A+l_BC).
- prop:moebius-cov: H^2 enters only via the bound ||T(G)v|| <= r(1+k)||G||_{H^2}||v|| on L_0-eigenvectors
  (orthogonality of L_n v and CW Lemma 4.1), plus Teschl Lemma 6.36; H^2 does NOT embed into the 3/2-norm space,
  hence both 3/2-norm hypotheses.

## Gaps and weakenings
- thm:B, value 2c/(3 pi^2): depends on (i) W1's def:fermion establishing that F_1 is a graded conformal net in the
  sense of def:uni-graded with central charge 1 (in particular: Omega cyclic for every F(K); U(R(2pi)) = Gamma;
  graded locality; the projective Diff+ representation U^0 on the even subspace with def:net(6) for even
  elements), and (ii) W2's prop:ff-infimum. Neither was written when this section was finished; if either is not
  delivered, the value in eq:gB-value is unsupported (the expansion with gB itself is not affected).
- rem:additivity is conditional: it assumes the tensor-product net is a conformal net of def:net; the statement
  that its Virasoro operators are L^(1) x 1 + 1 x L^(2) is argued in one line, not proved in detail.
- lem:HT-reduces: continuity of gamma -> j gamma j on Diff+(S^1) is asserted (conjugation by a fixed
  diffeomorphism), not proved from a source.
- Length: the driver PDF has 13 pages against a budget of 9 (PLAN Sec. 2); +44%, above the +25% allowed by
  ORCH_DECISIONS 8. Proof completeness was given priority; candidates for cutting: rem:uni-H3, the paragraph after
  thm:B.

## Inputs required from other sections (cross-section)
- def:net (W1): W1 cites CW eq. (10) p. 7 for "e^{iT(F)} = U(Exp F) up to phase", which CW state for irreducible
  V_(c,h) only; my section uses CKLW Thm 3.4/(25). Recommend W1 cite CKLW for the reducible case.
- def:fermion (W1): must deliver the graded-net properties listed under Gaps (i), with T(F) the stress tensor of
  the even-subspace representation.
- prop:ff-infimum (W2): must be stated with f_c of eq:uni-fc (half-line chart, any l_BC) and with T(f_c)Omega the
  vector of the fermion's Virasoro representation.
- Labels of sec_prelim used beyond PLAN 3.1's list: lem:pre-fid-props, eq:pre-AU-inf, eq:pre-three-sup,
  eq:pre-vir, eq:pre-energy-bound, eq:pre-line-field, ss:pre-nets, eq:zeta.

## Locators not verified from a PDF
- none.

## Requests (macros, bibliography, notation)
- Bibliography keys (not in refs.tex): CKLW (refs/CKLW18_1503.01260.pdf; S. Carpi, Y. Kawahigashi, R. Longo,
  M. Weiner, From vertex operator algebras to conformal nets and back, Mem. Amer. Math. Soc. 254 (1213) (2018), data
  as printed in CDIT's bibliography [CKLW18], refs/CDIT_1808.02384.pdf); Teschl (refs/Teschl_MMQM.pdf; G. Teschl,
  Mathematical Methods in Quantum Mechanics, Graduate Studies in Mathematics 99, Amer. Math. Soc., Providence, RI,
  2009; page numbers above are those of the author's web edition in refs/); Jones (refs/Jones_vNA.pdf; V. F. R.
  Jones, Von Neumann Algebras, lecture notes, version of October 1, 2009, from the title page; fetched from
  math.berkeley.edu/~vfr/VonNeumann2009.pdf). DLR is no longer needed.
- Local symbols: f_mu, \mathcal E, \mathcal E(\lA), \widetilde k_s, eta_c, xi_s, U^f_s, Q^f_s, H^0, A^0, F^0,
  Gamma, j_K, kappa, mu (Moebius map of Sec. 4.5), varrho_k (mollifiers).

## Build
- drv_W3.tex fails with "Undefined color blue!50!black" (hyperref options need xcolor; not loaded by any driver or
  main.tex). Built through paper_main/build_W3/wrap_W3.tex (\RequirePackage{xcolor} then \input{drv_W3}).

## Repair round (R3_report.md), 2026-12-07
Each item checked against the source before editing; all R3 arguments confirmed, no disagreement.
1. lem:uni-cklw(a): L_n = images under pi of CKLW Thm 3.4 (U = U_pi); CW Sec. 4 (Thm 4.4, Prop 4.5) rests on the
   Virasoro relations, L_n^* = L_{-n}, core H_fin and CW Lemma 4.1 (stated for any positive-energy rep, CW p. 10-11);
   CKLW Prop 3.2 eq. (17) p. 17 read (estimate for every positive-energy unitary Vir rep). Consistent with
   sec_prelim l. 81-85 as it now stands.
2. lem:ext-indep: R3 right (closure of K in (0,l_BC) is moved to [mu_s(a), b]); replaced by the inclusion
   K^f_s ⊂ K ∪ (0, max K], compact in I.
3. lem:HT-reduces: continuity of gamma -> rho gamma rho by the lift argument (phi_0 -> -phi_0(-.)) with CKLW Sec. 3.1
   p. 13 (Diff+ a Lie group, C^infty topology); "modulo phases" locator -> CKLW Sec. 3.2 p. 16 (checked: page footer).
4. Teschl: "after eq. (3.52)" is printed p. 97 (pdf p. 109), fixed twice; lem:uni-cklw(b) now cites Thm 5.1(ii)
   pp. 123-124 for "a unitary group determines its generator" (Stone is Thm 5.2, not used).
5. rem:additivity: (1)-(5) of def:net proved for the tensor product (irreducibility via CKLW p. 5 and Sec. 3.3 item (6)
   p. 20); (6) proved on elementary tensors; c = c1 + c2 proved via T(F)Omega = T1 Omega1 x Omega2 + Omega1 x T2 Omega2
   and lem:TT-norm(b) with F = cos 2 alpha. WEAKENED: strong continuity of gamma -> U1(gamma) x U2(gamma) as a
   projective representation is kept as a hypothesis (no source in refs/ for continuity of tensor products of
   projective representations in U(H)/T).
6. thm:c-linear now states c2 gB^(1) = c1 gB^(2) and treats c_k = 0 in the proof (H_T = {0}, eta_c = 0, gB = 0);
   thm:B writes gB = c * 2/(3 pi^2). No division by c remains.
7. Renames (no label renamed): f_mu -> f_{rm M} (Moebius field -x^2/l_BC; mu_s kept = eq:fer-mu); chart map of
   Sec. 4.5 mu -> mu_A (mu_ch of sec_fermion is a different normalisation, l_BC -> 1); kappa (ratio) -> q_A;
   kappa (character exponents in lem:uni-cklw(b), lem:HT-reduces, rem:additivity) -> upsilon; Lambda (Lipschitz) ->
   C_{rm L}; K' in A(I)'_sa -> X'; reflection j, j_K -> rho, rho_K (= rho(x) = -x of sec_prelim ss:pre-fermion, same
   push-forward convention rho_* f(x) = -f(-x)); lift a, b of Step 2 (prop:moebius-cov) -> w, psi; endpoints (a,b),
   a_k, b_k in (H1) proof -> (u_-,u_+), u_{pm,k}; alpha := Ad U(mu) in thm:moebius-general(c) removed (alpha reserved);
   gamma' and h in the continuity argument -> gamma_0, phi_0; the second mu in lem:HT-reduces (delta_K) removed.
8. Final defensive sentence after cor:B-finite deleted.
9. New cor:H1-finite (before cor:B-finite): (H1) for f in E(l_A), from the covariance step and (H1) for hat f,
   with mu_A mu_s mu_A^{-1} = mu_zeta.
Not done (economy suggestions of R3 Sec. 8, optional): merging prop:lower-B/upper-B, deleting rem:uni-H3/(H3).
Build: main.tex via build_W3, two runs: 0 errors, 0 undefined refs/citations, 109 pages. During the round one
run stopped on a "Double superscript" error in sec_optimality.tex l. 141 (another seat's concurrent edit); it
was gone in the next run. Note: the log contains a line "! []$ ..." from an overfull-box dump (sec_networks,
l. 670-694), which matches ^! without being an error.
For the orchestrator: sec_prelim l. 74 "for a number c > 0" is not justified for the trivial net H = C Omega
(def:net does not exclude it); Section 4 no longer needs c > 0, but def:net should exclude H = C Omega or the
sentence should read c >= 0.
