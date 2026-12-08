# W2 notes (sec_fermion.tex) — not for the manuscript

## Compile
- Earlier drv_W2.tex lacked xcolor; the orchestrator fixed the drivers, drv_W2.tex now compiles directly.
- Final: drv_W2 22 pages (section alone, with title/abstract/bibliography), no `^!` lines. Undefined in the driver:
  labels of sec_prelim / sec_universality (resolved in main.tex: full compile main.tex -> 0 `^!`, 89 pages) and the
  citations Ahlfors, Kato, NF (bib entries requested below).
- Length: about 20 pages of section against a budget of 12 (+25% = 15). Proof completeness was given priority
  (ORCH 8). Candidates for cutting: lem:fer-positive detail, rem:fer-halfline, the evaluation integrals of
  prop:gB-fermion (could go to an appendix).

## Findings (with locators)
1. [BREAK, convention] Sign of the rotated Petz parameter. With the conventions of PLAN 4.3 / def:fermion
   (P_+ = 1_{(-inf,0)}(p), fhat(p) = int f e^{-ipx}, omega(a*(f)a(g)) = <g,Q f>), the Fock generator of the translations
   x -> x+a is NONPOSITIVE: positive energy holds for x -> x-a (proved in sec_fermion lem:fer-positive). Independent
   check: the half-line symbol Q_(0,inf) has eigenvalue 1/(1+e^{2 pi nu}) on x^{-1/2+i nu} (Mellin computation,
   confirmed by quadrature in scratch), so Delta^{it}_{(0,inf)} is the geometric dilation x -> e^{+2 pi t} x, opposite
   to PLAN 4.3's Bisognano-Wichmann convention Delta^{it} = U(delta(-2 pi t)). Consequently the Borchers group
   U_B(sigma) has POSITIVE generator (Borchers II.9 case (A)) and the rotated Petz map is Ad U_B(s_t) with
   s_t = s_*(1 + e^{+2 pi t}), not s_*(1 + e^{-2 pi t}) as in PLAN 3.B / card petz-zero-collar-channel.
   Source error: rigor/check_note4.tex lem:gen <1>6-<1>7 (l. 282-288) infers the sign of the FOCK generator from
   K >= 0 on Ran P_+ at the ONE-PARTICLE level; holes in Ran P_+ carry the negated generator. Its "cross-check by
   geometry" (l. 341-348) assumes BW in the right-moving orientation. Impact: prop:petz-borchers (written with
   e^{+2 pi t}, rem:fer-st explains the orientation dependence); W5's thm:two-chirality single-chirality clause
   ("Phi(z(1+e^{-2 pi t})), nonincreasing in t") flips to nondecreasing unless the convention is changed; the
   Dirac formula is even in t and unaffected. Also: the fermion as defined is positive-energy for LEFT translations,
   inconsistent with W1's <TT> ~ (x-y-i0)^{-4} and BW convention used for general nets (W3's c-linear value step
   compares the fermion with def:net). Orchestrator should fix ONE orientation (e.g. P_+ := 1_{(0,inf)}(p), kernel
   (2 pi i)^{-1}... sign flipped, or omega(a*(f)a(g)) = <g,(1-Q)f>) and then s_t flips back.
2. [BREAK in source, affects W1 lem:moebius-vacuum and W4] rigor/network_corner_calculus.tex lem:moebius-inv (l. 838):
   with V_g the POSITIVE-root half-density push-forward, [V_g, P] = 0 is false when g has a pole on R: the holomorphic
   root sqrt(ad-bc)/(a-cw) used in <1>3 changes sign across the pole x = a/c (its claim "boundary values positive up
   to a constant phase" is false for c != 0). The positive-root V_g differs from the commuting (Neveu-Schwarz) operator
   by multiplication with a sign step function, whose commutator with P_+ is not even Hilbert-Schmidt. True versions:
   (i) NS form (W f)(x) = (a-cx)^{-1} f(g^{-1}x), ad-bc = 1, commutes with P_+; (ii) restricted: on L^2(K) for an
   interval K not containing the pole of g, positive-root and NS forms agree up to a constant sign, so
   omega o Ad = omega on F_r(K). sec_fermion avoids the issue: lem:fer-J proves [J,P_+] = 0 for (Jf)(x) = x^{-1}f(-1/x)
   (NS form of x -> -1/x) by an elementary contour argument; U_B is built from J and translations.
3. [GAP, weakened] thm:normal: the clause "restriction to each positive-collar algebra is the rotated Petz map" rests on
   rigor/check_note4.tex lem:tens, which ASSUMES the graded split identification (GAP recorded there, l. 672-697:
   Klein twist and split property for the fermion net, no source in refs/). Not written. thm:normal states instead
   alpha_s|F(A) = id and alpha_s|F(BC) = Ad U_B(s) (= rotated Petz map of F(B) in F(BC) at s = s_t).
4. thm:normal stated for every s >= 0 (range in F(AB) iff s >= s_*): the PS/trace-norm proof is valid for all s >= 0,
   and def:Phi / thm:A need s -> 0 < s_*. Card states s >= lambda; lem:implementer (card c11-extension-implementer)
   covers s >= 0 in the half-line chart.
5. f_c is defined in sec_fermion (eq:fer-fc) because prop:ff-infimum (Sec. 3) needs it before W3's def:field (Sec. 4).
   W3's def:field should cite eq:fer-fc (cutoff b, support [0, 2 l_BC]).
6. Notation: rotated Petz maps written alpha^P_t (alpha^P = alpha^P_0), to avoid the clash alpha_s (compression) vs
   alpha_t. U_B(sigma) := Gamma(What_sigma), What_sigma := J* T_{-sigma/l_BC} J (NS form; equals W_{mu_sigma} on
   L^2(0,inf)). Local symbols: mu_sigma, J (calligraphic), T_a, What_sigma, ktilde_s, Wtilde_s, xi_s, R_s, b (cutoff).

## Locators not verified from a PDF (cited without theorem number)
- \cite{Ahlfors}: partial-fraction expansion tanh z = sum_{n>=0} 2z/(z^2+(n+1/2)^2 pi^2) (lem:fer-sinh, prop:gB-fermion).
- \cite{Kato}: Fredholm index additive under products and invariant under compact perturbations (thm:index-zero).
- Used without citation as textbook facts: Kaplansky density theorem (lem:fer-below, lem:fer-wick), Plancherel and
  convolution theorem, Picard-Lindeloef and differentiable dependence on initial data (lem:fer-flow), variation of
  constants for bounded perturbations of a unitary group (before thm:global-bound), dominated convergence/Tonelli.

## Changes in the final round (after the orchestrator's message)
- Section 3.4 rewritten route: the lower bound uses the Alberti-Uhlmann infimum formula with x = e^{eps Y}
  (lem:legendre is a variational LOWER bound, not the Legendre form of the SLD information: Huebner 1992 / Petz 1996
  are not in refs/). prop:one-particle is the one-particle bound for Y = dGamma(l), weak-derivative hypothesis.
- Modular frame proved in-text (lem:fer-sinh, lem:fer-modular, lem:fer-D1): Q_I is multiplication by
  q = (1+e^kappa)^{-1}; the kernel identity D1 = (q-q')v/(u(u^2+4pi^2)) is proved by a direct Fourier computation
  (no digamma functions); only |D1|^2 and N enter g_B, so orientation conventions do not affect the value.
- Modular coordinate renamed tau (xi is forbidden as coordinate).
- prop:ff-infimum: (1) inf over finite-rank h on h_{I'} of (1/2)||P_-(L_fc + i h)P_+||_2^2 = g_B/8, l_BC = 1, any r
  (W4 uses the larger class A'_I: its inf is <= ours, so W4's use is covered). (2) the T(f_c)Omega form for W3, stated
  under the HYPOTHESIS that e^{-isT}Omega represents omega o alpha_s on F_r(I) for s >= 0 and Omega in D(T); proof via
  thm:second-variation + thm:A. Reason: no section constructs the fermion's Virasoro representation U^0 or proves
  that e^{isT(f_c)} is (up to phase) Gamma(Wtilde_s) on H^0 (LX p.9 asserts Diff+(S^1) subset U_res via Pressley-Segal,
  not in refs/). W3's thm:B value needs this identification: NEEDS ORCHESTRATOR.
- thm:overlap: index hypothesis dropped (implied by ||V||,||A||<1); proof via W1's eq:pre-overlap.
- thm:index-zero/lem:group-bound: hypothesis is "s^{-1}(P_+ - U_s^* P_+ U_s) -> C in S_2" instead of PLAN's form condition
  on a core (avoids Nelson's theorem, not in refs/); proof by additivity of the Fredholm index (not the Tr G^3 formula).
- thm:global-bound via the groups e^{s(-L_fc + i h)} (Duhamel instead of the Dyson cocycle) and prop:ff-infimum(1).
- Upper bound of thm:A uses U_s = Wtilde_s e^{ish} (h finite rank) and lem:fer-Gamma (HS derivative of
  P_+ - Wtilde_s^* P_+ Wtilde_s), not the integral representation of the source.
- Not using W1's lem:moebius-vacuum (lem:moebius-ff uses its own NS construction); Borchers II.9 is used in
  prop:petz-borchers as W1 expects.

## Requests (macros, bib entries, labels)
- Bib entries: NF = L. Nasiri, S. Furuichi, "On a reverse of the Tan-Xie inequality for sector matrices and its
  applications", arXiv:2001.00683 (refs/OstrowskiTaussky_via_2001.00683.pdf, Lemma 3.1 p. 5); Ahlfors = L. V. Ahlfors,
  Complex Analysis (book, not in refs/); Kato = T. Kato, Perturbation Theory for Linear Operators (book, not in refs/).
- W3: def:field may cite eq:fer-fc (same field as eq:uni-fc, cutoff b vs beta).
- W1: def:fermion must state Reeh-Schlieder for F_r(K), the Hardy kernel, Q_K, Gamma(U) for [U,P_+]=0 and the
  implementability criterion (both off-diagonal blocks HS) with the vacuum overlap formula from [Derez, Thm 31].

## Repair round (R2 report)
Each item checked against the referee's argument before editing.
- B.1 (lem:fer-HS) applied. kappa is not continuous where gamma'' jumps: text now says |kernel| <= 3 eta_2/(2c) off the
  diagonal (bounded, not continuous). The excision step now compares {|gamma(x)-gamma(y)|>eps} with the symmetric
  excision {|x-y|>eps/gamma'(x)} (difference O(eps^2) at distance >~ eps) and then uses oddness of the PV kernel.
- B.2 (prop:monotone) applied. Relative-entropy monotonicity now cites eq:pre-relent-mono with its approximate-finiteness
  hypothesis, checked by the increasing CAR(h_n) of the proof of thm:qf-fidelity(2) (sec_prelim l.704-708).
- B.3 (FHSW locator) applied: eq. (8) p. 4 and eq. (25) p. 6, both checked in refs/ PDF.
- B.5/B.6 applied: finite-dim fidelity paragraph cites eq:pre-AU-sup; lem:fer-below cites lem:pre-fid-props(a) and eq:pre-AU-inf.
- B.7 applied, renames (labels unchanged):
  - lem:fer-HS, lem:fer-Gamma: kernel kappa, kappa_s -> \varkappa, \varkappa_s; Lambda (ess sup|gamma''|) -> eta_2;
    eta (||gamma-id||) -> eta_0; delta (||(gamma')^{1/2}-1||) -> eta_1; integration variable theta -> t.
    ("delta-function part of the kernel of P_+" kept: that is the Dirac delta.)
  - thm:trace-norm proof: alpha -> m_1, beta -> m_0, integration variable tau -> t (tau is the modular coordinate).
  - lem:fer-D1 proof: alpha, beta -> lambda, lambda' (= kappa/2pi, kappa'/2pi); S=(a+b)/2 -> w.
  - Fock spaces: Lambda h_0 -> \Fock(h_0) (macro of macros.tex); Lambda Z -> \Fock(Z); Lambda^n Z -> bigwedge^n Z.
  - thm:overlap proof: p, q -> p_U, q_U ("the operators p, q of def:fermion(iii)"), so q no longer collides with q_kappa.
  - lem:fer-below: clamp function theta -> cl; thm:linear-bound: eigenvalues theta_j of Xi -> t_j.
- B.8 (Ahlfors, Kato locators) not applied: both are books not in refs/; no locator can be verified.
- C.3 (general r) applied: thm:global-bound and cor:cubic now hold for every r>=1 with Phi_2 = r/(12 pi^2) (eq:f2) and
  range 0 <= zeta < (2 Phi_2)^{-1/2} = pi sqrt(6/r). Steps re-checked line by line:
  - lem:fer-Gamma: W~_s = W~_s^{(1)} (x) 1_{C^r}, P_+ likewise; every bound in its proof is componentwise, no r=1 used.
  - thm:index-zero, lem:group-bound: abstract statements on any h; no r.
  - U^h paragraph: h finite-rank self-adjoint on h_{I'} (C^r included); variation of constants and h h_I = 0 hold for all r.
  - prop:uhlmann-ff: uses thm:overlap and def:fermion(i) only; no r.
  - prop:ff-infimum(1): stated for all r, value g_B/8 = r/(12 pi^2); its proof uses lem:fer-wick, thm:three-faces and
    prop:gB-fermion (reduction to r=1 at l.755-758 multiplies by r). Hence inf ||P_-(L-ih)P_+||_2^2 = g_B/4 = r/(6 pi^2) = 2 Phi_2
    (h -> -h is a bijection).
  - def:Phi is defined for F_r(I) for every r; the half-line chart with lBC=1 gives s=zeta for every r.
- Places quoting the r=1 version (for the orchestrator; not edited by W2):
  - sec_intro.tex:101 "For $r=1$ and $0\le\zeta<\pi\sqrt6$" (introthm Global bounds) may now say every r, range pi sqrt(6/r).
  - sec_optimality.tex:46 "For $r=1$ and $0\le\zcr<\pi\sqrt6$" and l.70 (cites thm:global-bound): still correct as a special case.
  - sec_optimality.tex:783 "Let $r=1$, so that $\ftwo=1/(12\pi^2)$": correct special case.
  - sec_networks.tex:892 "$s\zeta_{\max}<\pi\sqrt3$" is prop:network-global's own hypothesis, not a quote of thm:global-bound.
- Symbols other sections may quote from sec_fermion (grep before integration): \varkappa, eta_0/eta_1/eta_2 (lem:fer-HS),
  p_U/q_U (thm:overlap). sec_networks.tex:633 cites lem:fer-Gamma only by label.
- sec_prelim.tex:942-946 quotes the lem:fer-HS kernel as \kappa_\gamma; for consistency with the rename it may become
  \varkappa_\gamma (W1/orchestrator; content unchanged and still correct: bounded, not claimed continuous).
