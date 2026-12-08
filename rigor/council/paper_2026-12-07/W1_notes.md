# W1 notes (sec_prelim.tex) — not for the manuscript

## Gaps and verification limits
- (BW) sign: BGL Thm 2.3(ii) p. 15 gives Delta^{it} = U(Lambda_t); the d = 1 case is reduced in the proof of
  Lemma 2.1 (p. 15) to a chiral 2D net, and Lambda_t for the wedge W1 is the boost with matrix
  (cosh 2pi t, -sinh 2pi t; ...) on p. 9, i.e. x_+ -> e^{-2 pi t} x_+. I checked by hand that with
  delta_K defined through an orientation-preserving Moebius map, both light-ray coordinates give
  Delta_K^{it} = U(delta_K(-2 pi t)); and that this agrees with Borchers Thm II.9(A) (p. 322) for translations
  with positive generator. I did NOT trace BGL's identification of the S^1 orientation with the light-ray
  orientation in the d = 1 tensor-product construction line by line; the Borchers consistency check is
  what fixes the sign in the text.
- lem:TT-norm is proved for general conformal nets from the Virasoro relations (CW pp. 6-7, 10-11) by an
  explicit Cayley-transform computation (eq. (c) of the proof). The card stress-tensor-normalisation proves
  the constant only for the fermion (c = 1) and calls the general c "standard BPZ"; the manuscript proof is
  independent of that card and covers every c. Part (d) is stated for real continuous compactly supported f
  whose circle field has finite CW 3/2-norm — WEAKER than PLAN's "real f with finite homogeneous 3/2-norm"
  (T(f) is only defined when the circle field has finite CW norm). W3 (thm:regularity) must check that f_c
  has compact support on the line and ||F_c||_{3/2} < infinity (circle field F = 2f/(1+x^2)).
- The identification "CW's L_0 (Virasoro) = generator of rotations of U" and positivity L_0 >= 0 are taken from
  CW pp. 6, 10-11 (positive-energy representation of Diff^+(S^1)). Reducible representations: CW p. 10-11
  ("the construction ... works in general"), plus eq. (10) of CW p. 7 (stated in the irreducible preliminaries).
  The general-case validity of eq. (10) is asserted by CW p. 11 only implicitly ("satisfying all the properties
  already listed in subsection 2.2"). CDIT Prop 3.14 (p. 21) gives the decomposition into irreducibles.
- Relative entropy: Araki76 defines S only for FAITHFUL normal functionals; def:relent is stated for faithful
  states with cyclic separating representatives. Monotonicity is quoted only for approximately finite
  subalgebras (Araki76 (1.6) Case gamma, Sec. 8). W2's prop:monotone needs: the subalgebras used are
  approximately finite (true for F_r(K): increasing finite-dim CAR algebras of an ONB of L^2(K;C^r); I state this
  in ss:pre-fermion) and faithfulness of the recovered states.
- Order convention of relative entropy confirmed on the page image of Araki76 p. 809:
  S(phi/psi) = -(Psi, log Delta_{Phi,Psi} Psi), finite dim. tr(rho_psi log rho_psi) - tr(rho_psi log rho_phi);
  our S(psi||phi) := S(phi/psi). Relative modular operator convention (S: x Psi -> x^* Phi) is not stated in
  Araki76 (it refers to [3]); I fixed it by the finite-dimensional check written in the text.
- thm:second-variation: the upper bound on -log F uses only the definition of F (vector representatives
  e^{isK'}Omega), not the Uhlmann/Bratteli-Robinson "sup over U(M')" corollary of the source; no textbook input.

## Editorial decisions
- Added auxiliary local labels: eq:pre-cayley, eq:pre-vir, eq:pre-energy-bound, eq:pre-line-field,
  eq:pre-TT-circle, eq:pre-TT-norm, lem:pre-fid-props, eq:pre-AU-inf, eq:pre-AU-sup, eq:pre-relent-mono,
  lem:pre-realsub, eq:pre-three, eq:pre-three-sup, eq:pre-three-expand.
- Local notation (not in PLAN Sec. 4): R_M, R_{M'} (closures of M_sa Omega, M'_sa Omega); Y_0, Y_1 (functions of
  Delta) inside the proof of thm:three-faces; S_{Phi,Psi}, Delta_{Phi,Psi} (relative modular objects);
  S_pi(phi) (vector representatives); cr(x1..x4) (cross ratio); Var_omega. Avoided u, v, m (clash with Riesz
  vector u and masses m_j).
- thm:three-faces: the identity with dist and (1-J)(1+Delta)^{-1/2} holds for every xi; the sup form is stated
  under Im<Omega,xi> = 0 (as needed).
- def:bures is stated for all xi in H (PLAN: "with Im<Omega,xi> = 0"); the restriction is only needed for the
  sup face, where it is a hypothesis.

## Locators not verified from a PDF / citations outside the PLAN table
- CKLW = refs/CKLW18_1503.01260.pdf, Sec. 2.3 pp. 12-13 (Tomita-Takesaki facts: closability, F = S^*,
  S = J Delta^{1/2}, J Delta^{1/2} J = Delta^{-1/2}, J Omega = Omega, Delta Omega = Omega, Thm 2.3 JMJ = M').
  Read from the PDF. Not in PLAN's citation table: REQUEST bib entry (below).
- Additional locators of PLAN keys, read from the PDFs: CW Def 2.1 p. 6, p. 5 (vector field convention),
  eq. (7) p. 6, eq. (8)-(10) p. 7, pp. 10-11, Thm 4.4 p. 13, Prop 4.5 p. 14, Lemma 4.6 p. 14;
  BGL p. 9 (Lambda_t for the wedge); Borchers Thm II.9(A) p. 322; AU Def 2 p. 4; Uhl76 eq. (1) p. 273,
  eq. (4) p. 274; Araki76 eq. (1.3) and (1.6) p. 810, Sec. 2 pp. 810-811, Sec. 8 pp. 832-833.

## Requests (macros, bib, PLAN)
- Bib entry: \bibitem{CKLW} S. Carpi, Y. Kawahigashi, R. Longo, M. Weiner, From vertex operator algebras to
  conformal nets and back, arXiv:1503.01260 [math.OA] (v4, 8 Oct 2018). (Data from p. 1 of the PDF; journal
  data not shown in the PDF.)
- Driver drv_W1.tex: hyperref colour "blue!50!black" needs xcolor; the driver fails with "Undefined color".
  I compile with: pdflatex ... -jobname=drv_W1 '\RequirePackage{xcolor}\input{drv_W1.tex}'. main.tex likely
  has the same problem (P0/orchestrator).

## ss:pre-fermion (added after the first part)
- SOURCE ERROR / PLAN wording (lem:moebius-vacuum): rigor/network_corner_calculus.tex lem:moebius-inv <1>3 claims the
  boundary values of sqrt(ad-bc)/(a-cw) are positive up to a constant phase; false for c != 0 (sign flips at
  y = a/c). The positive-root push-forward W_mu does NOT commute with P_+ when mu has a pole on R. Counterexample:
  mu(x) = -1/x, f = 1/(x-i) in P_+h: W_mu f = -sgn(y)/(1+iy) has a jump at 0, so it is not in P_+h.
  Manuscript: lem:moebius-vacuum is stated with the SIGNED unitary \widetilde W_M f(y) = (a-cy)^{-1} f(mu^{-1}y),
  M in SL(2,R) (a representation commuting with P_+), and (b) \widetilde W_M = eps W_mu on h_K when mu has no pole
  in closure(K). sec_networks.tex (W4) l. 210-214, 275, 395 call W_mu "a unitary of h commuting with P_+" for a
  Moebius map / W_{delta_I(t)} globally: must be replaced by \widetilde W_M (or restricted to h_K). Also the
  source's "Hardy space of the upper half-plane": with our Fourier convention Ran P_+ = H^2 of the LOWER half-plane.
- Symbol \widetilde W_M is new (not in PLAN Sec. 4; V is taken by the off-diagonal block). Request to add.
- thm:LX and rem:LX-conjecture are placed at the end of ss:pre-fermion (they need def:fermion), not in ss:pre-cmi.
- def:cmi is the gap-limit form: CMI = lim_{eps->0} [I(A_eps:BC) - I(A_eps:B)], A_eps = (-l_A,-eps); this is LX's
  regularisation (Thm 4.1(5) p. 22, pp. 23-24) with the middle interval B.
- Identification of LX's A_r with F_r: via LX pp. 10-11 (Cayley unitary, covariance C = P_+, checked against our kernel
  (2 pi i)^{-1}(x-y-i0)^{-1}) and GNS uniqueness. RS for F_r from LX Thm 2.3 p. 6. Bisognano-Wichmann for F_r is NOT
  stated in sec_prelim: LX Thm 2.4 gives it for LX's Moebius representation, which LX take from [28]/[32]
  (Pressley-Segal, Wassermann; NOT OBTAINED), so it cannot be identified with Gamma(\widetilde W_M) from obtained
  sources. sec_fermion (W2) uses Borchers Thm II.9 instead (fine).
- Twisted duality: BJL Thm 7.1 p. 27 via the self-dual translation a_sd(f + conj g) = a(f) + a^*(g), basis projection
  P_- + conj(P_+); BJL twist (1+iZ)/(1+i) = our Upsilon (= LX's Z^*; LX use (1-i Gamma)/(1-i)).
- c = r: NO obtained source shows that F_r is diffeomorphism covariant with central charge r (LX p. 9 only:
  graded Moebius covariant, citing [28],[32] not obtained; CKLW, CDIT, CW do not treat the fermion). The manuscript
  only writes "c := r" and proves the one-particle identity ||P_- L_f P_+||_2^2 = (r/48 pi^2) int_0^oo k^3 |f^|^2
  (rem:pre-fermion-c). GAP for W3: thm:B's proof uses F_1 as a graded conformal net with central charge 1
  (sec_universality.tex l. 457-459); that input is not established in sec_prelim.
- thm:LX: hypothesis "strongly additive" kept for (ii),(iii) as in PLAN. LX Thm 4.1(4) prints "G(a,b) = 6r ln|b-a|"
  (typo for r/6, cf. Def 3.17); the manuscript uses Def 3.17 / Thm 3.18 for case (i) and the chord-length form
  for (ii),(iii). LX "Remark 3.2" refers to a Lemma 3.1(3) that does not exist in the PDF: not used; approximate
  finiteness of F_r(E) is proved directly (PS p. 3 matrix algebras).
- Additional locators read from PDFs: Derez Thm 28 p. 29, (54) p. 30, Thm 30 p. 31, Prop 1 and Thm 31 p. 32;
  PS Def 1.2 p. 4, p. 3 (matrix algebras), Lemma 4.1 p. 21 (page image checked), Thm 5.1 p. 25; BJL Thm 2.1 p. 4,
  (2) p. 4, (7)-(8) p. 7, Thm 7.1 p. 27; LX p. 6 (axiom 3, Thm 2.3), p. 9, Def 3.3 and Lemma 3.1(1) p. 10,
  pp. 10-11 (Cayley, C), Prop 3.4 p. 12, Def 3.17/Thm 3.18 p. 21, Thm 4.1 pp. 21-22, (13) p. 23, Thm 4.2 and
  Rem 4.3 p. 25.
- Symbol clash (MINOR): the constant of the CW energy bound eq:pre-energy-bound is called r (as in W3's use), which
  clashes with r = number of fermion components. Rename (e.g. C_c) in both sections if P0 agrees.
- Length: sec_prelim alone is 17 pp in the driver against the 8 pp budget (10 pp with 25%). Completeness of proofs
  was given priority (ORCH decision 8). Candidates to shorten or move to an appendix: lem:TT-norm(c) proof,
  thm:three-faces proof, lem:moebius-vacuum(a) proof, the fermion structure paragraphs.

## Repair round (R1 report)
- F1 applied: ss:pre-nets now cites CKLW Thm 3.4 p.19 and eq. (25) p.18 (Ad U(Exp F) = Ad e^{iT(F)} on B(H); CKLW
  pi(f d/dtheta) = iL(f), L(f) closure of sum f^_n L_n with the same Fourier convention (19)-(20) p.17).
- F2 applied, and extended: thm:LX now covers F_r only. Case (iii) is not supported by LX (referee). Case (ii) was also
  moved to rem:LX-conjecture: after F3 the identification of LX's vacuum with omega_{P_+} is open (LX p.11 prints the
  kernels of P_- and of P_+), so in the P_- case our configuration corresponds to LX's reflected configuration, where the
  gap is closed by moving the LEFT endpoint of the right interval; LX (13) is stated only for the right endpoint of the
  left interval (fixed a1 and C), so the subnet argument would need a reflected form of (13) that LX do not state.
  Case (i) is reflection-invariant (explicit formula), so it stands in both cases.
  => NEEDS ORCHESTRATOR: sec_intro.tex l.24-25 "For these nets one obtains (thm:LX)" must become "For the free fermion".
- F3 applied: RS paragraph now: Omega cyclic for the CAR algebra by irreducibility (Derez Thm 28); prop:fermion-net(a),(b)
  + CKL07 Thm 1 p.7 (axioms 1-4 pp.5-6) give RS for every F^rho_r(K), K in I, hence for F_r(K) = F^rho_r(rho K) (bounded
  intervals and half-lines). prop:fermion-net(a) now states cyclicity for the JOIN only, proved by irreducibility (no RS);
  the "Thus ... graded conformal net" sentence now cites (a)-(d) and the RS paragraph; prop:fermion-BW Step 1 uses the
  join, Step 3 uses the RS paragraph (twist unitary Z removed). The LX identification moved into thm:LX Step 1, both
  kernel cases treated (R reflection, R P_+ R = P_-).
- F4 applied in rem:LX-conjecture (coefficient r/6, printed 6r in Thm 4.1(4), 4.2(1); displayed formula in Thm 4.1(4)
  and Def 3.17/Thm 3.18 give r/6).
- F5 applied: lem:moebius-vacuum(b) covers intervals and half-lines, proof as in the report (checked: infinity not in K
  => a/c = mu(infinity) not in mu(K); mu(K) an interval of R since the pole is not in K); (a) states that M -> W~_M is a
  unitary representation of SL(2,R), W~_{-1} = -1.
- F6 applied: lem:cross-ratio(b) for s > 0, with the continuity remark at s = 0.
- F7 applied: the bounds (|kappa| <= Lambda/inf gamma', vanishing outside, far-field 2 delta/|x-y| + 2 eta/|x-y|^2) are
  proved in sec_prelim; only the kernel formula is cited, from the first paragraph of the proof of lem:fer-HS.
- Renames (sec_prelim only):
  * Abel parameter r -> lambda (lem:TT-norm(c) proof, incl. h_r -> h_lambda); phase lambda(t) -> nu(t) in (a);
    coefficients m(y), n(y) -> \mathsf m, \mathsf n.
  * self-adjoint K, K' -> X, X' in ss:pre-fidelity (lem:pre-fid-props(c), Var, thm:three-faces, thm:second-variation),
    consistent with sec_universality (H3) (X, \dot\omega). Other sections still write K for these in paraphrases:
    sec_universality.tex l.262 ("x=1+sK, K in A(I)_sa") and l.264 ("K' in A(I)'_sa"); sec_fermion.tex l.929
    ("sup_{K in M_sa} ... Var_omega(K)") -> orchestrator may align to X, X'.
  * tangent functional theta(y) -> \dot\omega(y) (PLAN notation table) in thm:second-variation.
  * spectral resolution E_lambda -> Pi_lambda (def:relent).
  * matrix entries a,b,c,d of M in SL(2,R) -> \mathsf a,\mathsf b,\mathsf c,\mathsf d (ss:pre-nets l.45, lem:moebius-vacuum,
    M^rho, lem:pre-Theta, prop:fermion-net(b),(c) proofs); sec_networks.tex l.211-215 still uses italic a,b,c,d and a-cy
    for the same M (local definition there; align if wanted).
  * matrix S -> Sigma (lem:moebius-vacuum); finite set S -> \mathcal P (proof of prop:fermion-net(c)).
  * Derezinski's operators c, d -> \mathfrak c, \mathfrak d (implementability paragraph).
  * covering map q -> pr (prop:fermion-net, prop:fermion-BW); off-diagonal q (Derezinski) kept.
  * energy eigenvalue E -> \mathsf e (proof of prop:fermion-net(b)).
  * HS operator m in iota(m) -> \mathcal T (before prop:fermion-stress).
  * twist unitary Z removed from prop:fermion-BW Step 3; Cayley map V(x) removed with thm:LX Step 3.
  No label renamed.
