# W5 notes (sec_optimality.tex, sec_outlook.tex) — not for the manuscript

## Verification log (per inventory item)
- def:channel — OS def:admissible l.54 replaced: graded tensor product id⊗β is not rigorous for touching intervals;
  the definition now requires existence of a normal state omega^alpha with omega^alpha(xy)=omega(x alpha(y));
  uniqueness proved (sigma-weak density of span{xy}).
- prop:petz-not-optimal — re-derived from thm:normal, prop:petz-borchers, lem:cross-ratio, prop:monotone,
  thm:A, thm:global-bound (r=1). Only leading order two-sided.
- lem:opt-generic (new, auxiliary) — own Cauchy-integral proof of Hardy uniqueness; replaces EF lem:generic,
  which cites Rudin (not in refs/).
- thm:two-chirality — own proof: BJL one-particle structure (Prop 5.3/Cor 5.4 p.22, Lemma 4.10 p.16),
  Bogoliubov form of u_t, antiunitary C-hat for the left block (t -> -t), twisted product BJL Prop 2.4/Cor 2.5
  (p.6), fidelity factorisation via AU Thm 2(1),(3) p.6 (even-part reduction by operator convexity of x^{-1}).
  Minimum at t=0 NOT claimed.
- prop:qf-channels — (1) only for finite-dimensional one-particle spaces (as in OS prop:cp); dilation re-proved
  with an isometry V^* (no unitary completion needed) and a Jordan–Wigner slice map. (2),(3) for arbitrary
  Hilbert spaces; 0 <= Q_rec <= 1 proved (new). The "recovered symbol of a quasi-free channel" claim of
  OS lem:rec-symbol is not used and not stated.
- lem:opt-gram + thm:symbol-feasible — OA lem:gram/lem:proj/lem:domain/thm:range re-verified. Schwarz
  inequality proved inline (Choi 1974 not in refs/). Bound improved: ||X|| <= 1 (OA states ||X^*g||^2 <= 2||g||^2;
  adding the two Gram bounds gives <= ||g||^2).
- lem:single-observable — OA lem:single <1>1 has a SIGN ERROR (x = 1 + eps T gives F <= 1 + eps Delta/2 + ...);
  corrected to x = 1 - eps O. Statement strengthened to any 0 < Delta' <= Delta (needed for thm:all-channel(1)).
  (2) proved via the GNS direct sum and AU Thm 2(3) p.6 plus the pure-state trace distance (replaces the
  unsourced Fuchs–van de Graaf citation of OA lem:variance).
- thm:all-channel — (1) strengthened: -log F >= R(tau) for EVERY channel (apply Step 2 to the compression, whose
  error is exactly Phi(z), to get R <= Phi(z)); condition Delta||tau||_1 < V and factor (1 - Delta||tau||_1/V)
  (OA: 2 Delta ||t||_1 < V and factor with 2; ours is implied). MINOR: OA prop:red <1>1 claims
  ||T - m|| <= ||T|| "for m in the numerical range" (false in general); replaced by: spec(T) lies in an
  interval of length ||tau||_1 containing m. (2) stated with its family hypotheses. (3) Sion Cor 3.3, printed
  p.174 (page image checked), applied with the concave side = finite-rank tau (trace norm) and the compact side
  = C_qf in the product WOT; compactness via Tychonoff + Schur blocks; g_Q defined locally as the finite-rank
  Legendre sup, so no truncation-limit argument is needed. (3) is an identity of second-order functionals only.
- thm:UH (own simplified version of EF thm:UH/thm:UHall) — finite-rank G = E_BC G E_BC and Z_e = E_{I^c} Z_e E_{I^c};
  U_z = W~_z e^{-lambda z G} e^{z Z_e}; index zero for small z by invertibility of P U P (both blocks norm < 1);
  F >= |<Omega, Gamma(U)Omega>| by AU Thm 2(3); thm:overlap for the determinant. New lem:opt-duhamel: S_2-derivative
  of W~_t^* P W~_t at 0 from hypothesis (K) (form-sense [P,G_0] = C_0 in S_2), proof re-done from RS/index_zero.tex
  lem:gen; EC_0E = 0 from Moebius invariance (lem:fer-J). PLAN's "-(1/2) log det" bound is item (2).
- lem:opt-Q (= EF thm:Q + lem:L1(c),(d)) — two-projection proof re-verified line by line; generic-position input
  from my lem:opt-generic (replaces EF lem:generic / Rudin).
- thm:exact-upper — stated at the strength of the PROVED part of card compression-not-optimal-exact-fidelity
  (ORCH 1), half-line chart, r = 1, transported to finite configurations by the unitary of lem:moebius-ff.
  (1/2)||u||^2 = f_2 is proved here without SD prop:u: upper half from thm:UH(4)+thm:A, lower half from
  prop:one-particle with test operators 2*ell, ell = E_I ell E_I finite rank. E(u+u^*)E = 0 (SD lem:rigid) re-proved
  from lem:opt-Q(1) and EC_0E = 0. Added (proved): theta_fr >= ||EuE||_2^2/||u||_2^2 (SD cor:maximal eq:thetalb,
  approximated by finite-rank G_n -> EuE in S_2).
- rem:theta-numerics — numbers copied from cards theta-value and compression-not-optimal-exact-fidelity; 0.0143 from
  SD l.839-860 (spectral model). No theorem statement contains a numerical value.
- thm:km — KM source thm:exact, lem:cov, lem:welldef, lem:kms, thm:lower, lem:setwise, lem:uppertail, lem:UKM,
  thm:upper, lem:analytic, lem:AtoU, prop:unbounded re-verified and condensed. Order convention checked against
  def:relent (S(psi||phi) = -<Psi, log Delta_{Phi,Psi} Psi>, S_{Phi,Psi} x Psi = x^* Phi): S(omega||omega_s) =
  Tr rho(log rho - log rho_s). (A_eps) now requires NORM-analyticity (needed for the power series argument).
  Lemma analytic: identity theorem on the open strip suffices (no Schwarz reflection). Affiliated O: a = O Omega in
  D(S) with Sa = a shown by bounded truncations and closedness of S.
- rem:km-recovery — card km-exact-identity (c) and KM Gap QK2 (l.822).
- conj:s2, conj:2d, conj:vwz — statements from cards conj-s2, two-chirality-law-general-cft, vwz-protocol-ordering,
  network-remainder-uniformity; conj:2d uses Phi_A defined via thm:B's U_zeta.
- rem:numerics — boson-check card; fermion 0.0837(5) traced to numerics/fidelity_flint.py second_order() and
  numerics/make_tables.py l.26/34 (Kubo-Mori form of the first-order kernel in spectral windows, two-point 1/kappa_c
  extrapolations 0.0841 and 0.0833); lattice exponents from numerics/lattice/petz_lattice.out [3] (column eta<=0.1);
  VWZ exponents read from refs/VWZ_2307.14434.pdf Fig. 5 caption, p.13 (Ising model, c = 1/2 — NOT the free
  fermion; the card does not say so). VWZ eq. (1.3) is on p.4.

## Gaps and weakenings (with locators)
- thm:UH / thm:exact-upper rely on hypothesis (K) for the generator G_0 of W~_s (lem:implementer), stated in
  sec_optimality as "the hypothesis under which thm:index-zero is applied to W~_s in thm:global-bound". If W2's
  thm:global-bound does not verify (K) explicitly for G_0, ss:opt-exact has a gap there (W2/P0 to confirm).
- thm:UH restricted to FINITE-RANK G and Z_e (EF allows HS directions); sufficient for theta_fr as defined.
- prop:qf-channels(1) only for finite-dimensional one-particle spaces (the continuum quasi-free channel is not
  constructed; nothing downstream needs it).
- thm:two-chirality: minimum at t = 0 not claimed; general 2D CFT only as conj:2d.
- KM Gap QK1 ((KM) alone sufficient?) and QK3 (reverse Legendre duality) are not mentioned in the paper.
- MINOR source errors (not in the manuscript): OA lem:single <1>1 sign; OA prop:red <1>1 ||T-m|| <= ||T||;
  OA thm:range ||X^*g||^2 <= 2||g||^2 (true bound 1); OS def:admissible graded tensor product; EF lem:generic cites
  Rudin (not in refs/).

## Locators not verified from a PDF
- BJL p.16/p.22 locators were read from the PDF text layer (scratchpad extract), not from page images.
- Tychonoff's theorem and the Riesz representation of bounded sesquilinear forms are used by name, without a
  textbook locator (standard; no textbook in refs/). Also used by name without locator: identity theorem for
  analytic functions, Stone/spectral theorem, Bochner integral, elementary facts on closed operators and cores.
- JDelta J = Delta^{-1} (used in thm:km(2)) is taken from the modular theory of sec_prelim; not re-cited.
- All literature locators in my sections were read from PDFs (text layer): AU Thm 2 p.6; BJL Prop 2.4/Cor 2.5 p.6,
  Prop 3.4 p.10, Lemma 4.10 p.16, Prop 5.3/Cor 5.4 p.22, p.5 (c, c^*); FHSW eq.(16) p.5, eq.(25) p.6; Sion Cor 3.3
  p.174 (page image checked); VWZ eq.(1.3) p.4, Fig.5 p.13.

## Requests to P0 / orchestrator (macros, bib keys, cross-section labels)
- drv_W5.tex fails without xcolor ("Undefined color blue!50!black" from hyperref colorlinks); I compiled with
  \RequirePackage{xcolor} injected on the command line. The driver/main.tex needs \usepackage{xcolor}.
- CONVENTION CONFLICT: sec_prelim.tex l.253 sets s_t = s_*(1+e^{-2 pi t}); sec_fermion.tex prop:petz-borchers
  eq:fer-st and def:Phi set s_t = s_*(1+e^{2 pi t}) (proved there from Borchers Thm II.9 case (A)). Section 6
  follows sec_fermion (e^{+2 pi t}); sec_prelim must be aligned. PLAN 3.E thm:two-chirality uses the e^{-2 pi t}
  form for single chirality ("nonincreasing in t"); under sec_fermion's sign it is nondecreasing in t.
- def:fermion must contain the quasi-free (Wick) four-point formula
  omega(a*(f)a(g)a*(h)a(k)) = omega(a*(f)a(g))omega(a*(h)a(k)) + omega(a*(f)a(k))omega(a(g)a*(h)) and the existence
  of omega_Q for every 0 <= Q <= 1 (used in prop:qf-channels and thm:all-channel).
- sec_optimality/sec_outlook cite W2-internal labels not in the PLAN inventory: lem:fer-flow, lem:fer-J, eq:fer-What
  (sec_fermion), eq:gB-value (sec_universality). If renamed, update my references.
- sec_optimality uses \\cite{VWZ} for eq.(1.3) p.4 and Fig.5 p.13 (key exists in refs.tex).
- lem:opt-generic may duplicate generic-position / Reeh–Schlieder material of W1/W2; if an equivalent lemma exists
  there, it can replace mine.

## Editorial decisions
- Section 6 ~15 pp, Section 7 ~4.5 pp in the W5 driver (pages 1-15 and 16-20), well above the PLAN budget (+25%).
  Per ORCH 8 completeness has priority: every proof is complete and none is abbreviated. Candidates to shorten
  if needed: the dilation proof of prop:qf-channels(1) (not used downstream), the two-chirality proof (Steps 1-3),
  thm:km(5).
- Rotated-Petz sign: sec_fermion convention s_t = s_*(1+e^{2 pi t}) adopted (see Requests).
- thm:exact-upper and thm:UH stated in the half-line chart (r = 1); transport to finite configurations in a remark
  via the unitary of lem:moebius-ff.
- No numerical value appears in a theorem statement; theta_fr > 0 and 0.384 +- 0.003 only in rem:theta-numerics.
- All of Section 6 is for the free fermion (Dirac only in thm:two-chirality(2)); "single chirality" Phi = per
  chirality, c = r.

## Repair round (R5, 2026-12-07)
Files re-read after the integrator's E1 changes (C_0 := -G, the renames, s_t = s_*(1+e^{+2 pi t})). Full main.tex was
compiled twice after every edit into build_W5/. The last build has 0 `^!` lines, 0 undefined references or citations,
and 108 pp. One transient failure ("\fracm", undefined) came from a concurrent edit of sec_fermion.tex by another
seat. The same build passed unchanged a minute later.

### R5 items
- B1 APPLIED. thm:exact-upper(2) now reads limsup z^-2 Phi_opt <= (1-theta_fr) f2. The proof's no-G case cites
  thm:A. The numerical conclusion after rem:theta-numerics is in the same limsup form. The referee's argument
  checked: theta_fr = 1 is not excluded, and then the o(1) form would claim Phi_opt = o(z^2).
- B2 APPLIED. The bridge before ss:opt-exact now says that the subsection proves an upper bound in exact fidelity
  and that strictness is supported only numerically.
- B3 APPLIED, with the U_s claim REMOVED.
  - rem:km-recovery: "is not known to apply". "U_s notin A(I)" and "not affiliated" are replaced by "we have not
    shown that T(f_c) is affiliated with A(I)".
  - The two missing steps are named: a representative affiliated with A(I) that satisfies (U_eps), and the
    relative-entropy analogue of thm:second-variation (dependence on the tangent modulo the commutant).
  - The conj:s2 paragraph is conditional on both.
  - Why the claim was removed: a one-line proof of U_s notin A(I) needs, besides HD and (H1), that the interval
    J = (k(l_BC), l_BC) between Exp(s f_c)K and I carries a non-abelian algebra. A(J) would lie in the centre of
    A(K) and of A(I), and factoriality is not stated in def:net. So the brief's alternative "or remove" was taken.
- B10 APPLIED. Phi_{F_r} := Phi of def:Phi is a definition, with the asymptotics from thm:A. The (H1) argument is
  deleted.
- B6 APPLIED, verified in rigor/sdp_dual_certificate.tex l.838-910: 0.0143 comes from the spectral model of the
  "taper" family, a single value with no uncertainty. The text now says "with an ultraviolet taper ... no
  uncertainty estimate and no proved direction; suggests theta_fr >= 0.0143". "for three of the five families" is
  added (card theta-value: families A, C, C').
- B9 APPLIED. "no proved direction" is added to the boson 0.083(2) and the fermion 0.0837(5). For 0.0837(5) the
  text also says that the (5) is a two-value spread.
- B7 APPLIED, in the referee's wording. Only the lattice exponents are quoted, because the continuum-window
  exponents 1.999/1.917/1.785/1.759 of petz_lattice.out [3] are on no card (AGENTS 2). I checked that these values
  are in petz_lattice.out [3] and that they contradict the old sentence.
- B8 APPLIED. conj:2d is restricted to B(X) := A(X) (x) Abar(-X) for two nets of def:net, with the product vacuum.
  - c = cbar is dropped.
  - The quantifiers are explicit: all nets, all z > 0, all configurations, all t.
  - The existence of the recovered state is part of the conjecture.
  - An orientation sign sigma in {+1,-1} is fixed once for all nets. This is a weakening: the e^{+2 pi t} branch
    of the Dirac law belongs to the P_+ (negative-energy) component (E1 T1). No card writes out the conversion for
    a reflected positive-energy chirality, so the paper does not assert the sign.
  - Dirac is called the graded analogue.
- B11 APPLIED. The text uses the referee's wording.
- B13 APPLIED, from the PDF text dumps (printed page numbers taken from the page footers).
  - VWZ eq. (1.3): p. 3. VWZ Fig. 5: p. 12. Both places in sec_optimality and sec_outlook are fixed.
  - BJL: Lemma 3.3 and Prop. 3.4 are on p. 10, and Lemma 3.3 is cited with Prop. 3.4. Prop. 5.3 is on p. 22. Cor.
    5.4 is on pp. 22-23: its statement starts on p. 22 and (ii) is on p. 23. Prop. 2.4 is on p. 6 and Cor. 2.5 on
    p. 7.
- B12 APPLIED, renames in Section 6 (and conj:2d). In each case below, the new symbol was grepped first and is
  unused in other sections and in macros.tex, except where noted.
  - Rotated Petz map alpha_t -> alpha^P_t (as in sec_fermion), and its unitary u_t -> U^P_t (eq:opt-rotated,
    thm:two-chirality, prop:petz-not-optimal, conj:2d).
  - Channel of thm:UH: alpha_z -> alpha^U_z. alpha_zeta = alpha_s (lem:implementer) is kept.
  - Pi onto {a(f)Omega}^- -> Pi_a. Pi onto closure(N_vis) is kept.
  - Open set or interval X (lem:opt-generic, the BJL paragraph, the Dirac net, the two-chirality proof) ->
    \mathcal X. The algebra element X in the antiunitary C-hat step -> x.
  - Isometry V -> \mathsf W. V_z -> \mathsf V_z. V(tau) is kept.
  - R_z (unitary in thm:UH) -> \mathsf R_z. R (C_qf datum), R_O and \mathcal R(tau) are kept, since they are
    distinct by font or subscript.
  - X_t (lem:opt-duhamel) -> \mathsf Y_t.
  - X := M - lambda P^perp G P -> M_lambda.
  - X := E u* E -> Lambda_u. \Ker = Lambda is a different section and has no subscript.
  - Generic exponent X with integration variable u in thm:UH(2) -> \mathsf A and nu.
  - B in lem:opt-Q and in the definition of \mathcal H -> \mathfrak b.
  - Energy bound E (lem:single-observable(2), thm:all-channel Step 2) -> \mathsf e. E = E_BC is kept.
  - Vectors u, v, u_g in thm:symbol-feasible -> chi, chi', chi_g. Gauge u_phi -> \mathsf u_phi. u = Pi M is kept,
    because the introduction uses it.
- B5 (two-chirality-law card sign) is outside my files: NEEDS ORCHESTRATOR.
- Economy suggestions (cut prop:qf-channels(1), merge thm:two-chirality(1), and so on) are NOT APPLIED. They are
  not in the orchestrator's list and do not affect any verdict.

### What sec_intro.tex must change (not touched)
- l.215: Phi_opt <= (1-theta_fr) f2 z^2 (1+o(1)) -> limsup_{z->0} z^-2 Phi_opt <= (1-theta_fr) f2 (B1).
- l.205-207, "best second-order bound ... equals": the intro must say that Section 6.3 proves an upper bound in
  exact fidelity and that its strictness is only numerical (B2).
- l.221-223:
  - The 0.0143 needs "with an ultraviolet taper, single value, no uncertainty".
  - If the rotated Petz maps are named alpha_t in the intro, use alpha^P_t.
  - If conj:2d is mentioned, it is now restricted to tensor products of two chiral nets and carries an orientation
    sign sigma.
- If the intro says that thm:km "would give" d_2, add the second missing step: the relative-entropy analogue of
  thm:second-variation.
