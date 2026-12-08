# W4 notes (sec_networks.tex) — not for the manuscript

## Gaps / weakenings (with locator)
- thm:network-c, Step 4 (value of gB(eta_tot)/c): uses two fermion facts that no section states yet:
  (F1) BW for F_1 in the form Delta_I^{it} = Gamma(W_{delta_I(-2 pi t)}) (up to phase);
  (F2) fermion (H2): phases of Gamma(W~_sigma) can be chosen with ||Gamma(W~_sigma)^* Omega - Omega + i sigma T(f_c)Omega|| = o(sigma),
  T(f_c)Omega the vector of prop:ff-infimum. Source: PA lem:H2 / TB thm:value <2>2 (via NS thm:T6 <1>5).
  Without (F1),(F2) Steps 1-3 still prove: -log F = (s^2/8) gB(eta_tot) + o(s^2) and gB(eta_tot)/c net-independent;
  only the identification with c sum zeta zeta Lambda depends on (F1),(F2). Headline item -> reported to orchestrator.
- thm:network-c scope remark: for general nets, the identification of a protocol's step implementers with U(s)
  (canonical order, right compressions) is stated as in card network-law-c-linear; no implementer-level Moebius
  lemma for general c (NS verdictgap after T6).
- prop:network-global: the hypothesis s zeta_max < pi sqrt3 is kept because the card/PLAN state it, but the proof
  in the manuscript does not use it (lem:group-bound holds for all real s, PLAN 3.B). Orchestrator may drop it.
- lem:net-legendre / thm:network-ff work directly with r components (operators X (x) 1_r); no product-of-fidelities
  argument is used. prop:network-global uses det(1-V^*V) = det(1-V_1^*V_1)^r.
- thm:network-ff lower bound uses the four-point function of a gauge-invariant quasi-free state derived from
  def:fermion's determinant formula and the CAR (written out in the proof).
- Coverage of protocols: a protocol is the member s=1 of the family Psi_s (lem:net-frame); the s -> 0 law concerns
  scaling all corner masses at fixed positions. Card's "covers every protocol satisfying (H)" is stated in this form.
- cor:vwz: the identification of VWZ's lambda=0 Petz maps with the steps s = 2 l_C/l_B of def:protocol rests on
  sec_fermion (prop:petz-borchers / thm:normal); stated as "ordinary Petz map of def:protocol".

## Editorial decisions
- Hypothesis (H) of the sources renamed (N) (PLAN).
- lem:net-duhamel proved in the section (Duhamel formula for groups with HS commutator) instead of citing PA internals.
- lem:net-infimum: projection argument (L perp K, conjugation invariance) replaces the multi-step Wick reduction of
  NS prop:inf; needs only prop:ff-infimum for the single corner. Requires W2's admissible class to be contained in
  A'_I = {h' bounded s.a., h' = E_{I'} h' E_{I'}, P_- h' P_+ in S_2}.
- thm:kernel series/closed form derived by residues (rectangle contour) instead of Mittag-Leffler expansion.
- After W1's correction of lem:moebius-vacuum (signed unitary W~_M): sec_networks now defines, before lem:net-step,
  W_mu^K := eps_K W~_M for an open interval K not containing the pole (eps_K = sign of a - cy on mu(K); one-line
  proof that a - cy does not vanish on mu(K) since mu(x) = a/c would force ad = bc). W_mu^K agrees with W_mu on h_K
  and commutes with P_+. Affine maps (translations, dilations delta_I(t)) have W~_M = W_mu globally (c = 0, a > 0).
  Changed: paragraph before lem:net-step; lem:net-step proof (both Moebius steps); thm:state-schwarzian(2) proof;
  kernel setup (dilations: affine); lem:net-product(a),(b); lem:net-frame proof (W_{mu_K}^K, W_nu^{Psi_1(I)});
  cor:vwz lower bound (W_mu^{k_2(J)}). No statement had to be weakened: every use only needs the action on h_K and
  commutation with P_+, and the sign eps_K cancels in two-point functions (or is absorbed into W_mu^K so that
  Ad Gamma(W_mu^K) extends a(f) -> a(W_mu f) exactly).
- The official driver drv_W4.tex now compiles (xcolor loaded).

## Cross-section labels used beyond PLAN 3.1
- sec_prelim: ss:pre-nets (dilations delta_I), eq:pre-AU-inf, lem:pre-fid-props(a), def:bures, thm:three-faces,
  thm:second-variation, def:fidelity, def:fermion, lem:moebius-vacuum.
- sec_fermion: lem:implementer, thm:index-zero, lem:group-bound, thm:global-bound (its proof is cited for the
  hypothesis of thm:index-zero for the extension group -- W2 must verify it there), prop:ff-infimum, thm:overlap,
  prop:gB-fermion, thm:A, def:Phi, thm:normal, prop:petz-borchers, eq:zeta.
- sec_universality: thm:implementation (H1),(H2), lem:HT-reduces, thm:c-linear (Steps 1-5 of its proof), thm:B.
- Requests: W2's prop:gB-fermion should state the modular kernel of D^(1) (eq:net-D1 here, sign convention-free)
  and that D^(1) is the S_2-derivative of Q_I - Q~_sigma; the generator of W~_sigma is -L_{f_c} (W2 l. 810 agrees).

## Macro / notation requests
- \cite{Teschl} (refs/Teschl_MMQM.pdf) is used (Thm 5.1, pp. 123-124) but has no bibitem in refs.tex yet (W3 uses it too).
- The SLD weight is nu here (PLAN); sec_fermion writes N(kappa,kappa') for the same function: notation audit.
- none new; local symbols: Psi_s (canonical composite), W_tot, G_tot, b, C, b_tot, D_tot, A'_I, L, K, varpi,
  W_mu^K. kappa is used both as modular Fourier variable (ss:net-kernel) and, in thm:two-corner-uniform's proof, as
  the operator b_X; the latter could be renamed if the notation audit asks.

## Locators not verified from a PDF
- Teschl Thm 5.1 pp. 123-124 read from refs/Teschl_MMQM.pdf (verified).
- VWZ: eq. (5.9) on printed p. 47 (PDF p. 48); protocols on printed pp. 43-44, Fig. 24 (verified with pdftotext).
  PLAN says "p. 48": the manuscript uses the printed page 47.

## Repair round (R4, 2026-12-07)
Each item checked before editing; no disagreement with R4.
- (1)/B1+B9 applied: prop:network-global now derives the hypothesis of thm:index-zero (two-sided S_2 limit
  sigma^{-1}(P+ - e^{-sigma X}P+ e^{sigma X}) -> C_X) from lem:net-duhamel(a) before lem:group-bound;
  thm:two-corner-uniform Step 2 cites this. Hypothesis s*zeta_max < pi sqrt3 and the symbol zeta_max removed
  (unused in the proof; no other place in sec_*.tex, sec_intro.tex or abstract.tex quotes it).
- (2)/B2 applied: lem:net-infimum(c) gets the dilation V_l g = l^{-1/2} g(./l) transporting prop:ff-infimum(1).
- (3)/B3 applied: section opening and the closing remark restricted: general nets = canonical product U(s);
  protocol statements (lem:net-frame, cor:vwz) for the free fermion only.
- (4)/B4 applied: opening states rigidity as proved (class PM(K); last step keeps a non-empty part).
- (5)/B5 applied: U(s) defined for s in R; Steps 1, 2, 4 of thm:network-c two-sided (H2 and
  lem:fermion-first-order are two-sided), the s >= 0 restriction only where the vector represents omega_s.
- (6)/B6 applied: lem:pre-fid-props(c).
- (7)/B7 applied: e^{-a_n y} <= e^{-3y/2} (equality n=1, strict n>=2, so the final > stands); second-derivative
  domination (4/3) a_n e^{-a_n eps}. Decay constants of (c) unchanged: (8/3)/(24 pi^2) = 1/(9 pi^2),
  lower bound w(4-w^2)/(36 pi^2); they use d_n (formerly b_n), not derivatives.
- (8)/B8 applied: sign determined (+): D^(1) = lim (Q_I - Q~_s)/s = Dd^(1) of lem:fer-D1 (delta_zeta = Q_I - Q~_zeta,
  sec_fermion l. 656), frame M = F V at l_BC = 1, dilation-invariant; eq:fer-kernel cited.
- (9) renames in sec_networks.tex (no label renamed):
  c(s) -> \widehat U(s) (prop:network-global Step 2);
  Psi (thm:c-linear unitary, thm:network-c Step 3) -> \mathcal U;
  nu (Moebius map, lem:net-frame proof) -> chi;
  G_sigma, G_tot, G^{(k)} -> \mathfrak G_sigma, \mathfrak G_tot, \mathfrak G^{(k)} (as thm:index-zero); generator G kept;
  SL(2,R) matrix M=(a b; c d) -> \mathsf M with sans-serif entries, \widetilde W_{\mathsf M};
  interval endpoints b_pm -> e_pm (y_K, beta_K, lem:net-step, lem:net-frame);
  series coefficients b_n -> d_n (thm:kernel proof);
  kappa-operator (now \mathsf b after the integrator) -> \hat b, \hat b_j (thm:two-corner-uniform);
  approximation parameter delta -> varsigma; eta(sigma), theta(sigma) -> epsilon_1(sigma), epsilon_2(sigma);
  dummy vector eta in prop:network-global -> phi'; operator K_tau -> d Gamma(tau) (thm:network-ff).
  Kept: VWZ lengths a, b (used in sec_intro.tex l. 181-183 and conj:vwz in sec_outlook.tex); varpi = e^{-|y|/2}
  (used in sec_intro.tex l. 177; sec_fermion's varpi(a,b) has two arguments); Dirac delta_x vs dilations delta_k
  (standard, never in one formula); local a, phi, psi in the proof of lem:net-fiber; theta_y in thm:kernel(d).
- sec_intro.tex / abstract.tex: no sentence must change for the dropped hypothesis (never quoted there). Scope:
  abstract l. 9 and sec_intro l. 158-160, 173-174 already say "canonically ordered" / "canonical-order product";
  sec_intro l. 123 and l. 235 (Theorem B statements) are not network statements. sec_intro l. 181-183 (VWZ)
  is a free-fermion statement and is stated as such through cor:vwz.
