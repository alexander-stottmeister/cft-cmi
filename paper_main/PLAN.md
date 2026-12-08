# PLAN — binding for seats W1–W6 (architect P0, 2026-12-07)

## 0. How to use this plan
- Binding for W1-W6. Labels in Sec. 3 are fixed: use them verbatim, never rename; add only local labels with
  the section prefix (e.g. `eq:fer-...`, `lem:fer-...`) for auxiliary results that support an inventory item.
- An auxiliary lemma you add must be a step of the proof of an inventory item whose card is cited there; it may
  not state a new result. Anything else goes to your `<seat>_notes.md` as a request.
- Strength: each statement in Sec. 3 is the MAXIMUM you may claim. If your verification supports less,
  weaken and record the gap in your notes file. Never strengthen.
- Notation: only the symbols of Sec. 4 and the macros of `macros.tex`. Translate every source symbol
  with the table of Sec. 4 (column "sources").
- Citations: only the keys of Sec. 5, with the locators given there (read from the PDFs). Keys marked
  NOT OBTAINED must not be cited for content.
- "Source" columns name internal documents for the AUTHORS ONLY. The manuscript never cites or mentions
  them (no "Note 5", no `rigor/`, no card ids, no "paper 1/2").
- Compile: `cd /Users/alex/Documents/claude-team/cft_cmi/paper_main && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build_<seat> drv_<seat>.tex`.

## 1. Title and contribution
Title (proposal): **Recovery of the vacuum across adjacent intervals in chiral conformal field theory:
a universal quadratic law**
Short title: Recovery of the vacuum in chiral CFT.

Contribution. For three adjacent intervals A, B, C on the light ray, the vacuum conditional mutual
information of a chiral conformal net is finite and, for the free fermion, equal to (c/6) log(1+z)
(Longo-Xu); it measures the failure of the vacuum to be a quantum Markov chain, i.e. of exact Petz recovery
of the vacuum on ABC from its restriction to AB. The paper determines the leading behaviour of the actual
recovery error. For the r-component free chiral fermion the rotated Petz maps of the inclusion
F(B) in F(BC) are Borchers translations; glued with the identity on A, the zero-collar member extends to a
normal *-isomorphism of F(ABC) onto F(AB) (a geometric compression), and its recovery error
Phi = -log F depends only on one cross ratio zeta and satisfies lim Phi/zeta^2 = c/(12 pi^2) (Theorem A),
with explicit global upper bounds. For every diffeomorphism-covariant conformal net the zero-collar
compression is implemented by exp(i s T(f_c)), and -log F = (c/(12 pi^2)) zeta^2 + o(zeta^2) (Theorem B):
the second-order coefficient is universal and linear in c, the constant being read off from the fermion.
For chains of compressions the recovery error is a positive-definite quadratic form in the corner strengths
with an explicit kernel (free fermion; for general nets for canonical-order products), and exact
recovery never occurs. The ordinary Petz map is worse than the compression by a factor 4 at second order;
every recovery channel is controlled by a quasi-free semidefinite programme; and the compression is not
second-order optimal in exact fidelity modulo one explicit nonvanishing condition (checked numerically).
The relative-entropy analogue is formulated as a conjecture (coefficient c/12), supported by an exact
identity on unitary orbits and by numerics.

## 2. Section outline, page budget, owners
Total target 50 pp (amsart, 11pt default). Sections in this order; files in parentheses.

| # | Section title (exact) | label | file | owner | pp |
|---|---|---|---|---|---|
| - | Abstract | - | `abstract.tex` | W6 | - |
| 1 | Introduction | `sec:intro` | `sec_intro.tex` | W6 | 5 |
| 2 | Preliminaries | `sec:prelim` | `sec_prelim.tex` | W1 | 8 |
| 3 | The free fermion: geometric compression and the quadratic law | `sec:fermion` | `sec_fermion.tex` | W2 | 12 |
| 4 | Universality for conformal nets | `sec:universality` | `sec_universality.tex` | W3 | 9 |
| 5 | Networks of compressions | `sec:networks` | `sec_networks.tex` | W4 | 8 |
| 6 | Optimality of the compression | `sec:optimality` | `sec_optimality.tex` | W5 | 6 |
| 7 | Relative entropy, conjectures and numerical evidence | `sec:outlook` | `sec_outlook.tex` | W5 | 3 |
| - | References | - | `refs.tex` | P0 | 2 |

Subsections (exact titles and labels; the stubs contain them):
- sec:intro: 1.1 Background and the Markov defect (`ss:intro-background`); 1.2 Main results
  (`ss:intro-results`); 1.3 Relation to the literature (`ss:intro-literature`); 1.4 Organisation
  (`ss:intro-organisation`).
- sec:prelim: 2.1 Conformal nets (`ss:pre-nets`); 2.2 Geometry and cross ratios (`ss:pre-geometry`);
  2.3 Fidelity, relative entropy and the Bures form (`ss:pre-fidelity`); 2.4 Conditional mutual information
  (`ss:pre-cmi`); 2.5 The free chiral fermion (`ss:pre-fermion`).
- sec:fermion: 3.1 Petz maps of the half-sided modular inclusion (`ss:fer-petz`); 3.2 The zero-collar
  compression (`ss:fer-compression`); 3.3 Fidelity of quasi-free states (`ss:fer-fidelity`); 3.4 The lower
  bound (`ss:fer-lower`); 3.5 The upper bound and Theorem A (`ss:fer-upper`); 3.6 Global bounds
  (`ss:fer-global`).
- sec:universality: 4.1 The extended compression field (`ss:uni-field`); 4.2 Implementation
  (`ss:uni-implementation`); 4.3 The two halves of the expansion (`ss:uni-halves`); 4.4 Linearity in c and
  Theorem B (`ss:uni-theoremB`); 4.5 Finite configurations (`ss:uni-moebius`).
- sec:networks: 5.1 Corner calculus (`ss:net-calculus`); 5.2 Rigidity (`ss:net-rigidity`); 5.3 The corner
  kernel (`ss:net-kernel`); 5.4 The second-order network law (`ss:net-law`).
- sec:optimality: 6.1 Recovery channels and the Petz map (`ss:opt-petz`); 6.2 Reduction to quasi-free
  channels (`ss:opt-quasifree`); 6.3 An upper bound in exact fidelity (`ss:opt-exact`).
- sec:outlook: 7.1 Relative entropy (`ss:out-km`); 7.2 Conjectures (`ss:out-conjectures`);
  7.3 Numerical evidence (`ss:out-numerics`).
No appendices. Numerical material appears only in 7.3 and in one numerical remark in 6.3.

## 3. Theorem inventory (dependency order)
Format: `label` (env) — statement (maximum strength) — card [status] — proof source (authors only) —
depends. Paths relative to `/Users/alex/Documents/claude-team/cft_cmi/`. RS = rigor/. Line numbers are
those of 2026-12-07. Notation is that of Sec. 4.

### 3.A sec:prelim (W1)
- `def:net` (definition) — conformal net (A,U,Omega) on S^1: axioms (1)-(5) and (10) of [CDIT, Sec. 4,
  p. 22], separable H, central charge c > 0; recall that (6) Reeh-Schlieder and (7) Haag duality hold
  automatically [CDIT, p. 22], and Bisognano-Wichmann from [BGL, Thm 2.3 and proof of Lemma 2.1 for d=1,
  p. 15]. Stress tensor T(f), U(Exp(t f d/dx)) = e^{itT(f)} up to phase. — thm-b-universality [refereed]
  — paper2/sec_setting.tex ss:standing; RS/universality_theorem_B.tex Sec. 2 — none.
- `eq:TT`, `lem:TT-norm` (lemma) — <Omega,T(x)T(y)Omega> = c/(8 pi^2) (x-y-i0)^{-4}; for real f with
  finite homogeneous 3/2-norm, ||T(f)Omega||^2 = (c/(48 pi^2)) int_0^inf p^3 |fhat(p)|^2 dp; T(f)Omega = 0
  for f in span{1,x,x^2}. — stress-tensor-normalisation [proved] — RS/check_notes_6_7.tex thm:TT (l. 69);
  paper2/app_conventions.tex eq:appnorm — def:net.
- `def:geometry` (definition) — lengths l_A,l_B,l_C>0, L = l_B+l_C; A=(-l_A,0), B=(0,l_B), C=(l_B,L),
  I = ABC = (-l_A,L); cross ratio z; compression map k_s (s>=0): identity on A, x -> Lx/(L+sx) on BC;
  image I_s = (-l_A, L/(1+s)); threshold s_* = l_C/l_B with I_{s_*} = AB; recovery variable
  zeta = l_A s/(l_A+L); half-line chart A=(-inf,0), BC=(0,L), I=(-inf,L), zeta = s. —
  mobius-reduction-cross-ratio [proved] — paper1/sec_setting.tex eq:geometry; paper1/app_conventions.tex
  eq:variables — none.
- `lem:cross-ratio` (lemma) — 1+zeta is the cross ratio of (-l_A, 0, L/(1+s), L); zeta = z iff s = s_*;
  1+z = (l_A+l_B)(l_B+l_C)/(l_B(l_A+l_B+l_C)). Elementary; give the computation. —
  mobius-reduction-cross-ratio [proved] — fidelity_recovered_quasifree.tex lem:mobius (l. 200) — def:geometry.
- `def:fidelity` (definition) — root fidelity F(phi,psi) of normal states, F^2 = Uhlmann transition
  probability; recall [AU, Thm 2 (1)-(3), p. 6]: F = inf_{x>0} (phi(x) psi(x^{-1}))^{1/2} and
  F = sup |<xi,eta>| over vector representatives in any representation (fixing one of them).
  Consequences stated with proof: monotonicity under restriction to subalgebras and under normal unital
  CP maps; F = 1 iff phi = psi. — second-variation-lemma [proved], vacuum-rigidity-exact-recovery
  [proved] (for F=1) — RS/lemma_second_variation.tex def:P (l. 754), cor:uhlmann (l. 806);
  RS/network_corner_calculus.tex lem:F1 (l. 1021) — none.
- `def:relent` (definition) — Araki relative entropy S(phi||psi) [Araki76, eq. (1.1), p. 809] with the
  explicit conversion to Araki's notation (Sec. 4.3 below); monotone under restriction [Araki76, Sec. 6-8].
  — km-exact-identity [proved] — RS/kubo_mori_second_variation.tex Sec. 2 — none.
- `def:bures` (definition) — for a von Neumann algebra M with cyclic separating Omega and xi in H with
  Im<Omega,xi> = 0: gB(xi) := 4 dist(xi, closure(M'_sa Omega))^2. — bures-three-faces [proved] —
  RS/lemma_second_variation.tex def:gB (l. 287) — none.
- `thm:three-faces` (theorem) — (1/4) gB(xi) = (1/2)||(1-J)(1+Delta)^{-1/2} xi||^2
  = dist(xi, closure(M'_sa Omega))^2 = sup_{K in M_sa} [ -2 Im<xi,K Omega> - Var_omega(K) ], no domain
  hypothesis on xi. — bures-three-faces [proved] — RS/lemma_second_variation.tex thm:three (l. 418),
  lem:realsub (l. 293), lem:proj (l. 317) — def:bures.
- `thm:second-variation` (theorem) — if omega_s = <xi_s, . xi_s>|M with unit vectors xi_s, xi_0 = Omega,
  norm-differentiable at s=0 (hypothesis (V)), eta := i xi_0' : -log F(omega,omega_s) = (s^2/8) gB(eta)
  + o(s^2). — second-variation-lemma [proved] — RS/lemma_second_variation.tex thm:main (l. 962),
  thm:lower (l. 871), thm:upper (l. 922) — def:fidelity, thm:three-faces.
- `def:cmi` (definition) — CMI_omega(A:C|B) as the Longo-Xu generalized combination [LX, Sec. 4, p. 21]. —
  longo-xu-cmi [proved] — paper1/sec_setting.tex ss. 2.3 — def:relent.
- `def:fermion` (definition) — one-particle space h = L^2(R; C^r), Fourier convention, P_+, P_-, E_K,
  Q_K = E_K P_+ E_K, CAR algebra, Fock vacuum, net F_r(K) (c = r), gauge-invariant quasi-free states
  with symbol, half-density push-forward W_gamma, second quantisation Gamma(U); implementability iff
  both off-diagonal blocks Hilbert-Schmidt and the vacuum overlap formula [Derez, Thm 31 (1)-(3),
  p. 32]; quasi-equivalence criterion [PS, Thm 5.1, p. 25]; twisted duality [BJL]. —
  petz-zero-collar-channel [proved] — paper1/sec_setting.tex, paper1/app_conventions.tex — def:geometry.
- `lem:moebius-vacuum` (lemma) — for g in PSL(2,R) (no pole in the closure of the relevant interval),
  [W_g, P_+] = 0, hence omega o Ad Gamma(W_g) = omega. — vacuum-rigidity-exact-recovery [proved] —
  RS/network_corner_calculus.tex lem:moebius-inv (l. 833) — def:fermion.
- `thm:LX` (theorem, cited with proof of the assembly) — for F_r, its finite-index subnets and the
  extensions of [LX, Thm 4.2], under strong additivity: CMI_omega(A:C|B) = (r/6) log(1+z). — longo-xu-cmi
  [proved] — paper1/sec_setting.tex thm:LX; adjacent_interval_cmi_longo_xu.tex eq:abc-formula; [LX,
  Thm 3.18 p. 21, Thm 4.1 p. 21-23, Thm 4.2 p. 25] — def:cmi, def:geometry, def:fermion.
- `rem:LX-conjecture` (remark) — [LX, Rem 4.3, p. 25] conjecture the formula with r -> c for every rational
  net; not used. — longo-xu-cmi-general-c [conjectural] — — thm:LX.

### 3.B sec:fermion (W2). Model: r-component free chiral fermion, c = r.
- `prop:petz-borchers` (proposition) — F_r(B) in F_r(BC) is half-sided modular with Borchers unitaries
  U_B(sigma) = Gamma(W_{x -> Lx/(L+sigma x)}); the Petz map of the vacuum is Ad U_B(2 s_*) and the rotated
  Petz map [FHSW, eq. (25)] is Ad U_B(s_t), s_t = s_*(1 + e^{-2 pi t}), t in R. Prove it in our conventions;
  do NOT import FHSW Sec. 4.2 eq. (167) (sign error there, see P0 notes). — petz-zero-collar-channel
  [proved] — RS/check_note4.tex prop:alpha0 (l. 385), prop:borchers (l. 312), thm:st (l. 424);
  [Wiesbrock93a, Thm 3, p. 85], [Borchers, Thm II.9, p. 322] — def:fermion, def:geometry.
- `thm:trace-norm` (theorem) — for the glued map k_s, zeta = l_A s/(l_A+L): ||Q_I - Qtilde_s||_1 =
  (r/(2 pi)) log(1+zeta), Qtilde_s the pulled-back symbol; (scalar endpoint kernel: (1/2) log(1+zeta)). —
  petz-zero-collar-channel [proved] — continuum_petz_free_fermion.tex thm:trace-norm (l. 670);
  RS/check_note4.tex thm:trace (l. 997) — def:fermion.
- `thm:normal` (theorem) — for every s >= s_* the CAR isomorphism a(f) -> a(W_{k_s} f) extends uniquely to
  a normal parity-preserving *-isomorphism alpha_s : F_r(I) -> F_r(I_s) in F_r(AB); for s = s_t its
  restriction to each positive-collar algebra is the rotated Petz map; alpha_{s_*} maps onto F_r(AB) (the
  zero-collar compression). Proof by [PS, Thm 5.1] / [Araki71] quasi-equivalence from thm:trace-norm and
  [PS, Lemma 4.1, p. 21]. — petz-zero-collar-channel [proved] — continuum_petz_free_fermion.tex
  thm:normal-extension (l. 730); RS/check_note4.tex thm:normal (l. 1133), cor:qe (l. 1115) —
  prop:petz-borchers, thm:trace-norm.
- `lem:implementer` (lemma) — half-line chart: the C^{1,1} extension ktilde_s (flow of f_c) has
  P_- W P_+ and P_+ W P_- Hilbert-Schmidt for W = W_{ktilde_s}, s >= 0; alpha_s = Ad Gamma(W) on F_r(I) and
  Gamma(W)^* Omega is a vector representative of omega o alpha_s. — c11-extension-implementer [proved],
  petz-zero-collar-channel [proved] — RS/uhlmann_upper_bound.tex def:ext (l. 104), lem:ext (l. 118),
  prop:HS (l. 284), cor:implementer (l. 367), prop:vector (l. 392) — thm:normal, [Derez, Thm 31].
- `def:Phi`, `lem:moebius-ff` (lemma) — F(omega, omega o alpha_s) on F_r(I) and S(omega || omega o alpha_s)
  depend on (l_A, L, s) only through zeta, including the half-line chart; Phi(zeta) := -log F(omega,
  omega o alpha_s), zeta in (0, inf). — mobius-reduction-cross-ratio [proved] — fidelity_recovered_quasifree.tex
  lem:mobius (l. 200, finite configurations only); RS/check_note5_theory.tex prop:closed (l. 894, half line)
  — lem:cross-ratio, lem:moebius-vacuum, thm:normal.
- `prop:monotone` (proposition) — Phi and zeta -> S(omega || recovered state) are nondecreasing on
  (0, inf). (Not strictly; continuity not claimed.) — phi-monotone-in-zeta [proved] —
  RS/check_note5_theory.tex prop:mono (l. 1233) — lem:moebius-ff, def:fidelity, def:relent.
- `thm:qf-fidelity` (theorem) — finite-dimensional h: -log F(omega_{Q1}, omega_{Q2}) = (1/2) sum log(1+t_i)
  + (1/2) sum log(1+s_i) - sum log(1+sqrt(tau_i)) (t, s, tau eigenvalues of G1, G2, G1^{1/2} G2 G1^{1/2},
  G = Q/(1-Q)); for two normal quasi-free states on F_r(K): -log F = lim_n of the finite formula on P_n h_K,
  nondecreasing in n. — quasi-free-fidelity-formula [proved] — fidelity_recovered_quasifree.tex
  thm:finite-fidelity (l. 225), thm:det-rep (l. 294); RS/check_note5_theory.tex thm:F (l. 265) — def:fermion.
- `thm:linear-bound` (theorem) — for zeta > 0 with varrho(zeta) := (r/(2 pi)) log(1+zeta) < 1:
  Phi(zeta) <= varrho/(1 - varrho). — phi-unconditional-linear-bound [proved] — RS/quadratic_limit.tex thm:upper
  (l. 807), first part ONLY — thm:qf-fidelity, thm:trace-norm.
- `lem:legendre` (lemma), `prop:one-particle` (proposition) — Legendre form of the SLD information and the
  one-particle Legendre bound. — thm-a-quadratic-law [refereed] — RS/quadratic_limit.tex lem:legendre
  (l. 294), prop:oneparticle (l. 329) — thm:qf-fidelity.
- `prop:gB-fermion` (proposition) — the one-particle Fisher form of the compression direction is
  gB = 2r int |D^(1)(kappa,kappa')|^2 / nu(kappa,kappa') dkappa dkappa' = 2r/(3 pi^2) (modular frame of I). — const-gb [proved] —
  RS/quadratic_limit.tex def:gB (l. 398), prop:gB (l. 492), lem:V (l. 503); RS/kernel_identity.tex thm:main
  (l. 106) — prop:one-particle.
- `thm:lower-A` (theorem) — liminf_{zeta -> 0} Phi(zeta)/zeta^2 >= gB/8. — thm-a-quadratic-law [refereed]
  — RS/quadratic_limit.tex thm:lower (l. 410) — lem:legendre, prop:one-particle, prop:gB-fermion.
- `thm:overlap` (theorem) — U unitary on h with P_- U P_+, P_+ U P_- Hilbert-Schmidt, both of norm < 1, and
  index(P_+ U P_+) = 0: |<Omega, Gamma(U) Omega>| = det(1 - V^*V)^{1/2}, V = P_- U P_+. —
  thm-a-quadratic-law [refereed] — RS/uhlmann_upper_bound.tex thm:det (l. 489); [Derez, Thm 31 (3), p. 32] —
  def:fermion.
- `prop:uhlmann-ff` (proposition) — for every admissible extension (both blocks Hilbert-Schmidt, index
  zero): Phi(zeta) <= -(1/2) log det(1 - V^*V) <= -(1/2) log(1 - ||V||_2^2). — thm-a-quadratic-law
  [refereed], uhlmann-upper-half-proved [proved] — RS/uhlmann_upper_bound.tex prop:uhlmann (l. 455),
  cor:master (l. 610); RS/exact_fidelity_upper_half.tex prop:uhl (l. 110) — lem:implementer, thm:overlap,
  def:fidelity.
- `prop:ff-infimum` (proposition) — half-line chart, r = 1: inf over admissible commutant generators h of
  (1/2)||P_-(L_{f_c} + i h)P_+||_2^2 = gB/8, equivalently 4 dist(T(f_c)Omega, closure(F_1(I)'_sa Omega))^2
  = 2/(3 pi^2). — thm-a-quadratic-law [refereed] — RS/uhlmann_upper_bound.tex lem:wick (l. 1162),
  prop:infimum (l. 1248) — thm:three-faces, prop:gB-fermion.
- `thm:A` (theorem) — Phi(zeta)/zeta^2 -> gB/8 = c/(12 pi^2) = f_2 as zeta -> 0+, c = r. — thm-a-quadratic-law
  [refereed] — RS/uhlmann_upper_bound.tex thm:main-upper (l. 1308), thm:A (l. 1329); paper1/sec_quadratic.tex
  thm:main — thm:lower-A, prop:uhlmann-ff, prop:ff-infimum, lem:moebius-ff.
- `thm:index-zero` (theorem) — U_s = e^{sG}, G^* = -G on h = L^2(R), [P_-,G] Hilbert-Schmidt in the form sense
  on a core: index(P_+ U_s P_+) = 0 for every real s, so P_- U_s P_+ and P_+ U_s P_- have the same nonzero
  singular values with multiplicities. — group-index-zero-large-s [proved] — RS/index_zero.tex lem:gen
  (l. 242), thm:path (l. 126), thm:sv (l. 186), thm:group (l. 225), lem:app-K (l. 305) — def:fermion.
- `lem:group-bound` (lemma) — same hypotheses: ||P_- U_s P_+||_2^2 <= s^2 ||P_- G P_+||_2^2 for all real s.
  — rate-of-remainder [proved] — RS/rate_of_remainder.tex lem:groupbound (l. 818) — thm:index-zero.
- `thm:global-bound` (theorem) — r = 1, the extension field of lem:implementer: Phi(zeta) <= -(1/2)
  log(1 - 2 f_2 zeta^2) for 0 <= zeta < (2 f_2)^{-1/2} = pi sqrt 6, f_2 = 1/(12 pi^2). — rate-of-remainder
  [proved], rrr-bound-small-zeta [proved], group-index-zero-large-s [proved] — RS/rate_of_remainder.tex
  thm:global (l. 180), prop:rrr (l. 848), Correction C3 (l. 1026-1079) — prop:uhlmann-ff, lem:group-bound,
  prop:ff-infimum.
- `cor:cubic` (corollary) — r = 1: Phi(zeta) - f_2 zeta^2 <= f_2^2 zeta^4/(1 - 2 f_2 zeta^2) on
  [0, pi sqrt 6); limsup_{zeta->0} (Phi - f_2 zeta^2)/zeta^3 <= 0. No lower bound with a rate. —
  rate-of-remainder [proved] — RS/rate_of_remainder.tex cor:c3sign (l. 247) — thm:global-bound, thm:A.

### 3.C sec:universality (W3). Model: every net of def:net.
- `def:field` (definition) — half-line chart; extension class E: real f, C^1 on S^1, smooth off 0, f = 0 on
  A, f(x) = -x^2/L on BC; f_c in E fixed (explicit cut-off); flow ktilde_s of f_c restricts to k_s on I for
  s >= 0 only. — implementer-hypotheses [refereed], c11-extension-implementer [proved] —
  RS/implementation_C11.tex def:gtot (l. 135), prop:flow (l. 152) — def:geometry.
- `thm:regularity` (theorem) — f_c has one jump of its second derivative (at 0), ||f_c||_{3/2} < inf
  (Carpi-Weiner norm), T(f_c)Omega in H with ||T(f_c)Omega||^2 as in lem:TT-norm. — implementer-hypotheses
  [refereed] — RS/implementation_C11.tex thm:reg (l. 173) — def:field, lem:TT-norm.
- `thm:implementation` (theorem) — U_s := exp(i s closure T(f_c)), s real: (H1) U_s A(K) U_s^* = A(ktilde_s K)
  for every interval K (no locality clause for non-smooth maps); (H2) ||U_s^*Omega - Omega + i s
  T(f_c)Omega|| = o(s) and (H2') T(f_c)Omega in H_T (closure of {T(f)Omega : f in C_c^inf real});
  (H3) first-order differentiability of omega_s on a *-strongly dense *-subalgebra. Cited inputs:
  [CW, Thm 4.4 p. 13, Prop 4.5 p. 14, Lemma 4.6 p. 14, Prop 5.4 p. 17], [CDIT, Prop 2.1 p. 5, Prop 2.2
  p. 5], [FH, Prop 5.1 p. 27], Stone and Trotter (NOT OBTAINED, Sec. 5). — implementer-hypotheses
  [refereed] — RS/implementation_C11.tex lem:dirsum (l. 416), lem:phase (l. 456), lem:loc-HT (l. 507),
  thm:H1 (l. 548), thm:H23 (l. 648), thm:main (l. 790) — thm:regularity.
- `lem:ext-indep` (lemma) — for f, f' in E and s >= 0: omega o Ad U_s = omega o Ad U'_s on A(I). (False
  claim for s < 0 not made.) — implementer-hypotheses [refereed] — RS/implementation_C11.tex thm:H1 <1>7;
  paper2/sec_setting.tex lem:ext — thm:implementation.
- `prop:lower-B` (proposition) — under (H1), (H3), (RS): -log F(omega, omega_s) >= (s^2/8) gB + o(s^2),
  gB := 4 dist(T(f_c)Omega, closure(A(I)'_sa Omega))^2. — thm-b-universality [refereed] —
  RS/universality_theorem_B.tex thm:albertiupper (l. 296), prop:H3 (l. 306) — def:fidelity, thm:three-faces.
- `prop:upper-B` (proposition) — under (H1), (H2), (RS): -log F <= (s^2/8) gB + o(s^2); uses gauge freedom
  (real fields localised in I') and geometric trial unitaries. — thm-b-universality [refereed] —
  RS/universality_theorem_B.tex lem:gauge (l. 243), thm:uhllower (l. 398), prop:H2 (l. 408), prop:geom
  (l. 444) — def:fidelity, thm:three-faces.
- `lem:HT-reduces` (lemma) — under (BW), H_T reduces Delta_I and J_I; Delta_I^{it}, J_I act geometrically on
  T(f)Omega. — thm-b-universality [refereed] — RS/universality_theorem_B.tex def:HT (l. 505), lem:aInHT
  (l. 516), lem:reduce (l. 535), prop:reduce (l. 587) — def:net.
- `thm:c-linear` (theorem) — for two nets satisfying (BW), (H2), (H2'), gB/c is the same number gamma_0
  (depends only on f_c and the geometry). Uses neither (HD) nor (RS); applies to the graded free fermion
  (twisted duality, Klein twist Upsilon). — thm-b-universality [refereed] — RS/universality_theorem_B.tex
  thm:linear (l. 612); paper2/sec_universality.tex rem:graded — lem:HT-reduces, lem:TT-norm.
- `thm:B` (theorem) — every net of def:net (separable H, central charge c), half-line chart, U_s of
  thm:implementation: -log F(omega, omega o Ad U_s|A(I)) = (s^2/8) gB + o(s^2) as s -> 0, with
  gB = 4 dist(T(f_c)Omega, closure(A(I)'_sa Omega))^2 = 2c/(3 pi^2); hence f_2 = c/(12 pi^2). For s >= 0 the
  left side does not depend on the choice of f_c in E (lem:ext-indep). The value of gamma_0 = 2/(3 pi^2) is
  taken from the fermion (prop:ff-infimum) through thm:c-linear. Covers card const-gb-general-nets. —
  thm-b-universality [refereed], implementer-hypotheses [refereed], const-gb-general-nets [proved] —
  RS/universality_theorem_B.tex thm:value (l. 752), thm:B (l. 875) — prop:lower-B, prop:upper-B,
  thm:c-linear, thm:implementation, prop:ff-infimum.
- `rem:additivity` (remark) — f_2 is additive under tensor products of nets (c additive); gB is a distance,
  not a norm, so this is not a consequence of additivity of ||T(f_c)Omega||^2 alone. — thm-b-universality
  [refereed] — paper2/sec_universality.tex cor:tensor — thm:B.
- `prop:moebius-cov` (proposition) — for g in PSL(2,R) and real f in H^2(S^1) with ||f||_{3/2} < inf AND
  ||g_* f||_{3/2} < inf (both hypotheses): U(g) closure T(f) U(g)^* = closure T(g_* f). — moebius-reduction-general-nets
  [proved] — RS/moebius_reduction_general_nets.tex lem:push (l. 216), lem:Th2 (l. 242), prop:cov (l. 268);
  [CDIT, Prop 2.1] — thm:implementation.
- `thm:moebius-general` (theorem) — finite configuration (l_A, L, s), fields in the class E(l_A, L):
  (a) for every real s, omega o Ad U_s on A(I) equals the half-line state at zeta composed with Ad U(g),
  g(x) = (l_A+L)x/(L(x+l_A)); (b) for s >= 0 that half-line state is independent of the extension;
  (c) F(omega, omega_s) on A(I) equals the half-line fidelity at zeta. — moebius-reduction-general-nets
  [proved] — RS/moebius_reduction_general_nets.tex lem:geom (l. 160), cor:conj (l. 316), lem:ext (l. 340),
  thm:main (l. 374) — prop:moebius-cov, lem:ext-indep, thm:B.
- `cor:B-finite` (corollary) — finite configuration: -log F(omega, omega_s) = (c/(12 pi^2)) zeta^2 + o(zeta^2)
  as s -> 0+ (both signs for the explicit extension). Fidelity only: no statement on relative entropy. —
  moebius-reduction-general-nets [proved] — thm:main (c) there — thm:moebius-general, thm:B.

### 3.D sec:networks (W4). Free fermion unless stated; thm:network-c for every net of def:net.
Source abbreviations: NC = RS/network_corner_calculus.tex, NS = RS/network_second_order.tex.
- `def:protocol` (definition) — chain of adjacent intervals; one-sided zero-collar protocol (each step the
  vacuum Petz-type compression of its own inclusion, parabolic parameter sigma_j); composite point map
  gamma_net = k_1 o ... o k_N (first step outermost); class PM; corner strength in the modular frame of I:
  zeta = sigma beta_I(x); hypothesis (H). — corner-calculus [proved] — NC def:strength (l. 358), def:PM
  (l. 472), def:H (l. 614) — thm:normal, def:geometry.
- `lem:pm-schwarzian` (lemma) — the Schwarzian of a PM map is a sum of point masses, a parabolic corner has
  mass -2 sigma; two C^1 PM maps with equal Schwarzian differ by a global Moebius map without pole on the
  OPEN interval. — corner-calculus [proved] — NC lem:masses (l. 481), lem:jump (l. 516), lem:compose
  (l. 538), Lemma at l. 569 — def:protocol.
- `thm:general-rule` (theorem) — no hypothesis: gamma_net is C^1 piecewise Moebius and
  {gamma_net} = -2 sum_j sigma_j G_j'(x_j) delta_{x_j}, G_j := k_{j+1} o ... o k_N, x_j = G_j^{-1}(corner
  of step j); corners outside the range of G_j are absent. — corner-calculus [proved] — NC thm:general
  (l. 622) — lem:pm-schwarzian.
- `thm:corner-calculus` (theorem) — under (H): {gamma_net} = -2 sum_k m_k delta_{x_k} over interior
  junctions, m_k the sum of the sigma_j with corner x_k; order independent. Sufficient conditions for (H);
  single-interval conditioning alone is not sufficient (give the counterexample). — corner-calculus
  [proved] — NC thm:corner (l. 658), prop:H-suff (l. 712) — thm:general-rule.
- `thm:state-schwarzian` (theorem) — the composite algebra map is a normal *-isomorphism onto its range,
  equal to Ad Gamma(W_{gamma_net}) as a CAR map; the recovered state depends on gamma_net only through its
  Schwarzian measure; a single corner gives a state depending only on zeta (not on the side). —
  corner-calculus [proved] — NC lem:comp-W (l. 814), thm:state (l. 870), cor. at l. 926 —
  lem:pm-schwarzian, lem:moebius-vacuum, thm:normal.
- `thm:rigidity` (theorem) — (a) a C^1 map gamma: J -> R with gamma' > 0 and
  sqrt(gamma'(x) gamma'(y))/(gamma(x) - gamma(y)) = 1/(x - y) for all x != y in J is a global Moebius map;
  (b) omega o alpha_{gamma} = omega on F_r(I) iff gamma Moebius iff its Schwarzian vanishes; (c) every
  non-empty one-sided protocol whose last step keeps a non-empty part has -log F > 0 (no exact recovery).
  Degenerate steps conditioning on the whole block are excluded explicitly. — vacuum-rigidity-exact-recovery
  [proved] — NC lem:2pt (l. 973), lem:F1 (l. 1021), thm at l. 1044 — thm:state-schwarzian, def:fidelity.
- `thm:kernel` (theorem) — Lambda(y) := g_Q(D_0, D_y)/c, the real polarisation of the second-order form g_Q on the
  single-corner first-order defect D_0 and its y-translate D_y: Lambda(y) = int rho(p) cos(p y) dp with rho(p) = tanh(pi p)/(48 pi^2
  p (1+p^2)) > 0; Lambda(0) = 1/(12 pi^2); for y != 0 Lambda(y) = (1/(12 pi^2))[cosh(y/2) - sinh^2(y/2) log
  coth(|y|/4)]; with x = e^{-|y|/2}: x(4-x^2)/(36 pi^2) <= Lambda <= x/(9 pi^2); Lambda > 0, strictly
  decreasing in |y|, strictly positive definite, C^1 not C^2 at 0. — corner-kernel-closed-form [proved] —
  NS thm:T4 (l. 749), lem:lorentz (l. 823) — prop:gB-fermion. (The symbol x here is local; rename to
  `\varpi` in the manuscript to avoid the coordinate x.)
- `thm:network-ff` (theorem) — corners x_1 < ... < x_M in I, masses m_k > 0, strengths zeta_k =
  m_k beta_I(x_k), modular positions y_k; canonical composite of right compressions with corner measure
  s sum m_k delta_{x_k}: Phi_net(s) = s^2 c sum_{j,k} zeta_j zeta_k Lambda(y_j - y_k) + o(s^2) at FIXED
  configuration; covers every protocol satisfying (H) (via thm:corner-calculus, thm:state-schwarzian).
  Remainder not claimed uniform in separations. — network-law-free-fermion [proved] — NS lem:frame (l. 289),
  lem:canon (l. 318), lem:implementer (l. 355), lem:Dtot (l. 395), lem:polar (l. 432), lem:taylor (l. 450),
  thm:T1 (l. 491), lem:prodexp (l. 545), prop:inf (l. 576), thm:T2 (l. 603), cor:law (l. 633) — thm:A,
  thm:kernel, thm:corner-calculus, thm:state-schwarzian, prop:uhlmann-ff, lem:legendre.
- `prop:network-global` (proposition) — zeta_Sigma := sum zeta_k, zeta_max := max zeta_k: for s >= 0 with
  2 s^2 zeta_Sigma^2/(12 pi^2) < 1 and s zeta_max < pi sqrt 3: Phi_net(s) <= -(c/2) log(1 - 2 s^2 zeta_Sigma^2/(12 pi^2)). —
  network-global-bound-coincident [proved] — NS lem:nogroup (l. 664), thm:T3 (l. 688) — lem:group-bound,
  thm:index-zero.
- `thm:two-corner-uniform` (theorem) — M = 2: for compact cal-Z in (0,inf)^2 and eps > 0 there is s_eps > 0 with
  Phi_net(s) <= s^2 c [Lambda(0)(zeta_1^2 + zeta_2^2) + 2 zeta_1 zeta_2 Lambda(y_2 - y_1) + eps] for all
  0 < s <= s_eps, (zeta_1,zeta_2) in cal-Z, ALL y_1 < y_2 (upper bound only). Corollary `cor:vwz`: in the
  symmetric four-interval setting of [VWZ, eq. (5.9), p. 48] (ordinary Petz maps):
  1 <= liminf Phi(2)/Phi(1) <= limsup Phi(2)/Phi(1) <= 2 as l_A/l_B -> 0. — network-upper-uniform-two-corners
  [proved] — NS lem:onegroup (l. 955), thm:T5 (l. 982), cor:vwz (l. 1037) — thm:network-ff,
  prop:network-global, thm:kernel.
- `thm:network-c` (theorem) — every net of def:net: corners implemented by U^(k)(s) = Delta_I^{i tau_k}
  e^{i s zeta_k T(f_c)} Delta_I^{-i tau_k}, tau_k = -y_k/(2 pi), U(s) = U^(1)(s)...U^(M)(s):
  -log F(omega, omega o Ad U(s)|A(I)) = s^2 c sum zeta_j zeta_k Lambda(y_j - y_k) + o(s^2), fixed
  configuration. Covers right compressions in the canonical order only (all L->R chains of geometric
  compressions); NOT protocols with left compressions or other orders. — network-law-c-linear [proved] —
  NS thm:T6 (l. 1104) — thm:B, thm:implementation, thm:c-linear, thm:network-ff, thm:kernel.

### 3.E sec:optimality (W5). Free fermion, per chirality, z -> 0 unless stated.
Source abbreviations: OS = RS/optimality_second_order.tex, OA = RS/optimality_all_channels.tex,
EF = RS/exact_fidelity_upper_half.tex, SD = RS/sdp_dual_certificate.tex.
- `def:channel` (definition) — recovery channel: linear, CP, unital, normal, even map
  alpha: F_r(BC) -> F_r(B); recovered state omega^alpha on F_r(I); Phi_opt(z) := inf_alpha -log F(omega,
  omega^alpha). — petz-not-optimal [proved] — OS def:admissible (l. 54), def:Eopt (l. 68) — def:fermion.
- `prop:petz-not-optimal` (proposition) — the compression is a recovery channel with -log F = Phi(z) =
  f_2 z^2 (1+o(1)), and Phi(z) <= -(1/2) log(1 - 2 f_2 z^2) for z < pi sqrt 6 (r = 1); the Petz map gives
  Phi(2z) = 4 f_2 z^2 (1+o(1)); among the rotated Petz maps and the compression the infimum is at the
  compression (monotonicity). No two-sided O(z^3) remainder. — petz-not-optimal [proved] (its Statement's
  "conjectural" range is stale: use thm:global-bound) — OS prop:convex (l. 83) — thm:A, thm:global-bound,
  prop:monotone, prop:petz-borchers.
- `thm:two-chirality` (theorem) — massless Dirac fermion in 1+1 dimensions (c = 1 per chirality), rotated
  Petz map with parameter t of F(O_B) in F(O_BC): factorises into the chiral halves with s^{+-} =
  s_*(1 + e^{-+2 pi t}); -log F_t = Phi(z(1 + e^{-2 pi t})) + Phi(z(1 + e^{2 pi t})); even in t; equals
  2 Phi(2z) at t = 0. Single chirality: -log F = Phi(z(1 + e^{-2 pi t})), nonincreasing in t, >= Phi(z).
  NOT claimed: minimum at t = 0 for the Dirac fermion; any general 2D CFT. — two-chirality-law [proved] —
  RS/check_note5_theory.tex prop:chirality <1>1-<1>7 (l. 1369; NOT step <1>8), fidelity_recovered_quasifree.tex
  cor:collapse (l. 409) — prop:petz-borchers, lem:moebius-ff, prop:monotone.
- `prop:qf-channels` (proposition) — gauge-invariant quasi-free channels have data (X, Y): CP iff Y >= 0 and
  XX^* + Y <= 1; in (X, Z = X Q_BB X^* + Y) the feasible set C_qf = {X Q_BB X^* <= Z <= 1 - X(1 - Q_BB)X^*} is
  convex, the recovered symbol affine. — quasi-free-sdp [proved] — OS prop:cp (l. 187), lem:rec-symbol
  (l. 240), thm:convex-set (l. 277) — def:channel.
- `thm:symbol-feasible` (theorem) — every recovery channel's recovered symbol equals Q_rec(X, Z) for some
  (X, Z) in C_qf. — all-channels-symbol-feasible [proved] — OA lem:gram (l. 174), lem:proj (l. 225),
  lem:domain (l. 268), thm:range (l. 284); [BJL, Prop 5.3 p. 22, Cor 5.4 p. 22, Lemma 4.10 p. 16] —
  prop:qf-channels.
- `lem:single-observable` (lemma) — phi, psi normal, T = T^* in M, m = phi(T), Delta = phi(T) - psi(T),
  N = ||T - m||: for V' >= psi((T-m)^2) with 0 < Delta N < 2V': -log F(phi,psi) >= Delta^2/(8V')
  (1 - Delta N/V'). — single-observable-bound [proved] — OA lem:alberti (l. 51), lem:single (l. 61) —
  def:fidelity.
- `thm:all-channel` (theorem) — OA thm:main items (1) and (3) only: the explicit lower bound for every
  channel and finite-rank t with Delta_z(t) > 0; strong duality D_z = min over C_qf of g_Q [Sion, Cor 3.3,
  p. 5]. State item (2) only with its family hypotheses. — all-channel-equals-quasi-free [proved] — OA
  prop:red (l. 114), thm:main (l. 325) — thm:symbol-feasible, lem:single-observable, prop:qf-channels.
- `thm:UH` (theorem) — isometric quasi-free channel, admissible extensions (both blocks Hilbert-Schmidt,
  index zero): -log F <= -(1/2) log det(1 - V^*V); optimised over exterior extensions the second-order
  bound is (1/2) dist(P^perp Z_0 P, Ext)^2; closure(Ext) = N_vis^perp; for product families
  limsup s^{-2}(-log F) <= (1/2)||Pi P^perp (generator) P||_2^2. — uhlmann-upper-half-proved [proved],
  exterior-exhaust-invisible [proved] — EF prop:uhl (l. 110), lem:column (l. 346), thm:reduction (l. 385),
  thm:Q (l. 496), lem:group (l. 652), thm:UH (l. 677), thm:UHall (l. 737) — thm:overlap, thm:index-zero.
- `thm:exact-upper` (theorem) — Phi_opt(z) <= (1 - theta_fr) f_2 z^2 (1+o(1)), theta_fr := sup cos^2 of the
  angle between the Riesz vector u of the compression direction and v_G over finite-rank anti-self-adjoint G
  = E_BC G E_BC with v_G != 0; theta_fr > 0 iff E_BC u E_BC != 0. Uses ||u||_2^2 = gB/4. —
  compression-not-optimal-exact-fidelity [numerical; this proved part only], uhlmann-upper-half-proved
  [proved], kkt-certificate [proved] — EF thm:main (l. 781); SD prop:u (l. 338), lem:rigid (l. 795),
  cor:maximal (l. 834) — thm:UH, thm:A.
- `rem:theta-numerics` (remark, numerical) — ||E_BC u E_BC||_2^2/||u||_2^2 = 0.0143 (numerical, single
  computation; hence theta_fr > 0 numerically); theta = 0.384 +- 0.003 is an extrapolation in the mesh
  width h, single method, not a bound, no proved direction (every taper-free finite-mesh value < 0.38).
  — theta-value [numerical], compression-not-optimal-exact-fidelity [numerical] — SD l. 839-860;
  numerics/optimality_all/theta_three_fits.out — thm:exact-upper.

### 3.F sec:outlook (W5)
- `thm:km` (theorem) — M with cyclic separating Omega, A = A^* in M bounded (or affiliated with Omega in
  D(A)), u_s = e^{isA}, omega_s = omega o Ad u_s: S(omega || omega_s) = ||h(Delta)^{1/2}(u_s - 1)Omega||^2,
  h(l) = l - 1 - log l (check the order convention against def:relent!); liminf s^{-2} S >= gKM/2,
  gKM = -2<A Omega, log Delta A Omega>; S = (s^2/2) gKM + o(s^2) under (U_eps) (bounded A: implied by
  modular analyticity). — km-exact-identity [proved] — RS/kubo_mori_second_variation.tex thm:exact
  (l. 215), lem:kms (l. 264), thm:lower (l. 310), lem:AtoU (l. 524), thm:main (l. 616), prop:unbounded
  (l. 774) — def:relent.
- `rem:km-recovery` (remark) — thm:km does not apply to the recovery curve: T(f_c) is not affiliated with
  A(I). — km-exact-identity [proved] (c) — l. 822 there — thm:km, thm:implementation.
- `conj:s2` (conjecture) — every net of def:net, half-line chart: S(omega || omega_s) = (c/12) s^2 + o(s^2),
  i.e. d_2 = gKM/2 = c/12. — conj-s2 [conjectural] — — thm:km, thm:B.
- `conj:2d` (conjecture) — two-chirality law of thm:two-chirality for a 2D CFT with c = cbar. —
  two-chirality-law-general-cft [conjectural] — — thm:two-chirality.
- `conj:vwz` (conjecture) — in the setting of cor:vwz, Phi(2)/Phi(1) -> 2 as l_A/l_B -> 0 (follows from a
  uniform lower bound in thm:two-corner-uniform, which is open). — vwz-protocol-ordering [conjectural],
  network-remainder-uniformity [open] — — thm:two-corner-uniform.
- `rem:numerics` (remark, numerical; the only numerical subsection 7.3) — boson check (U(1) current,
  c = 1): f_2 = 0.00844(2) against 0.0084434; d_2 estimates: fermion 0.0837(5), boson 0.083(2) (the latter
  rests on a p = 1 tail law; free p gives 0.0810-0.0824); lattice rotated-Petz exponents 1.986, 1.912,
  1.635, 1.151 at VWZ lambda = 0, 0.5, 1, 1.5 (hopping chain, up to 72 sites). Each with method and range
  as on the cards; no claim beyond. — boson-check [numerical], conj-s2 [conjectural], two-branch-law-lattice
  [numerical] — numerics/boson/boson_recovery.out; numerics/lattice/ — conj:s2, thm:two-chirality.

### 3.G sec:intro (W6)
Informal restatements only of: thm:LX, thm:A, thm:global-bound, thm:B, cor:B-finite, thm:network-ff,
thm:network-c, thm:rigidity, prop:petz-not-optimal, thm:exact-upper, conj:s2. Each restatement keeps the
model, range and direction of the labelled result and cites it by \cref.

### 3.1 Cross-section citation rules
The dependency graph above is acyclic and each label is stated after everything it depends on, in the
section order 2 < 3 < 4 < 5 < 6 < 7. A section may `\cref` only labels of earlier sections and its own;
the introduction (sec:intro, written last) may cite any label. Exhaustively, the cross-section labels used:
- sec:fermion -> sec:prelim: def:geometry, lem:cross-ratio, def:fidelity, def:relent, def:bures,
  thm:three-faces, def:fermion, lem:moebius-vacuum.
- sec:universality -> sec:prelim: def:net, eq:TT, lem:TT-norm, def:geometry, def:fidelity, def:bures,
  thm:three-faces, thm:second-variation; -> sec:fermion: prop:gB-fermion, prop:ff-infimum, thm:A,
  lem:moebius-ff (for the remark that the fermion satisfies the hypotheses used by thm:c-linear).
- sec:networks -> sec:prelim: def:geometry, def:fidelity, def:fermion, lem:moebius-vacuum, def:net;
  -> sec:fermion: thm:normal, lem:implementer, prop:gB-fermion, lem:legendre, prop:one-particle,
  prop:uhlmann-ff, prop:ff-infimum, thm:A, lem:group-bound, thm:index-zero;
  -> sec:universality: thm:implementation, thm:c-linear, thm:B.
- sec:optimality -> sec:prelim: def:fidelity, def:fermion, def:geometry; -> sec:fermion:
  prop:petz-borchers, thm:normal, lem:moebius-ff, prop:monotone, thm:qf-fidelity, thm:overlap,
  prop:uhlmann-ff, thm:A, thm:index-zero, lem:group-bound, thm:global-bound, prop:gB-fermion.
- sec:outlook -> any earlier label listed in its inventory entries, plus cor:vwz, thm:two-corner-uniform.
A label not listed here may still be cited if it is in an earlier section and the citing step genuinely uses
it; record such uses in your notes file. Never cite a label of a later section.
Equation labels inside theorems that others need: `eq:TT` (W1), `eq:zeta` (W1, the definition of zeta),
`eq:z` (W1, the definition of z), `eq:f2` (W2, f_2 = c/(12 pi^2) in thm:A), `eq:gB-value` (W3, in thm:B).

## 4. Notation table
One symbol per object; no symbol for two classes. "Sources" = what paper1/paper2/rigor write (translate!).
Forbidden letters in the manuscript (because sources overload them): eta (any cross ratio), lambda as the
compression threshold, D as a region, beta for a recovery map, J for an interval, xi as a coordinate.

| class | symbol (macro) | meaning | sources |
|---|---|---|---|
| intervals (regions) | A, B, C, I, K, I_s | A,B,C as def:geometry; I = ABC; K generic interval; I_s = k_s(I) | D = BC, J_s, X |
| interval BC | BC | union, no own letter | D |
| lengths | l_A, l_B, l_C, l_BC (`\lA \lB \lC \lBC`) | lengths; l_BC = l_B + l_C (plan text: L) | a, b, c, L |
| net algebras | A(K) (`\cA`) | conformal net | same |
| fermion algebras | F_r(K) (`\cF_r`) | r-component free fermion net | F_r, F |
| generic vN algebras | M, N (`\cM \cN`) | | same |
| Hilbert spaces | H (`\cH`), h, h_K (`\hh`) | net space; one-particle L^2(R;C^r), L^2(K;C^r) | H, H_I, h |
| Fock space | Gamma_a(h) (`\Fock`) | antisymmetric Fock space | F_a |
| stress-tensor subspace | H_T (`\HT`) | closure of T(f)Omega | same |
| states | omega, phi, psi; omega_s; omega^alpha | vacuum, generic, recovered | omega^beta, omega-tilde |
| vectors | Omega, xi, eta_c, xi_s | vacuum; generic; eta_c := T(f_c)Omega; xi_s := U_s^*Omega | Psi_s, a |
| tangent functional | omega-dot (`\dot\omega`) | d/ds omega_s at 0 | phi(K) |
| CAR operators | a(f), a^*(f) | annihilation/creation | same |
| one-particle projections | P_+, P_- (`\Pp \Pm`); E_K | Hardy projection (vacuum symbol); multiplication by 1_K | Pi_-+ (paper2, swapped!), P_+-  |
| symbols | Q_K (`\QK`), Q-tilde_s | interval vacuum symbol E_K P_+ E_K; pulled-back symbol | same |
| symbol defects | D_zeta, D^(1) (`\Dd`) | Q-tilde - Q; first order | delta_zeta, D^(1), ddelta |
| push-forward | W_gamma (`\Wpush`) | half-density unitary | W_phi, W_k, V_s |
| second quantisation | Gamma(U) | Fock implementer | same |
| off-diagonal block | V = P_- U P_+ | Hilbert-Schmidt block | V, V_s |
| vector-field generator | L_f (`\Lie f`) = f d/dx + f'/2 | one-particle generator of the flow of f | D, D_chi, K |
| anti-self-adjoint generator | G; G_0, G_e | generic; channel generator; exterior generator | K, Z, Z_0, Z_e, G |
| vector fields / test fns | f, h; f_c (`\fc`) | real fields; compression field | g_tot, -chi, g, h' |
| point maps | gamma; k_s, k-tilde_s; gamma_net (`\gnet`) | diffeos; compression; extension; composite | phi, h_s, Phi, Psi_s |
| Moebius maps | mu in PSL(2,R); mu_* f push-forward of fields | | g, m, g_* |
| diffeomorphism group | Diff^+(S^1), U(gamma) | | same |
| implementers (nets) | U_s, U^(k)(s) | exp(i s T(f_c)) | same |
| stress tensor | T(f) | | T, 2 pi T (BPZ) |
| modular objects | Delta_K, J_K | of (A(K), Omega) | Delta, J; S, F avoided |
| Klein twist | Upsilon (`\Klein`) | (1 + i Gamma(-1))/(1+i) | Z, V |
| recovery maps | alpha_s (`\alphas`), alpha^P (Petz), alpha_t (rotated) | | beta_s, beta-bar_s, alpha_t, gamma_s |
| Borchers unitaries | U_B(sigma) (`\Bor{\sigma}`) | Gamma(W) of x -> Lx/(L + sigma x); translation = Ad U_B(sigma) | gamma_s, U(s) |
| fidelity | F(phi,psi) (`\Fid`) | root fidelity | F, P_M = F^2 |
| relative entropy | S(phi||psi) (`\relent`) | Araki, convention 4.3 | D(.||.), S(phi/psi) |
| CMI | CMI_omega(A:C|B) (`\CMI`) | | I_omega(A:C|B) |
| recovery errors | Phi(zeta), Phi_net(s), Phi_opt(z); Phi_P1, Phi_P2 | single corner; network; optimum; VWZ protocols 1, 2 | Phi, Phi_tot, E_rec, Phi(1), Phi(2) |
| Bures/Fisher form | gB (`\gB`); gKM (`\gKM`); g_Q (`\gQ`) | Bures; Kubo-Mori; SLD form on defects | g_B, g_KM, g_Q |
| second-order constants | Phi_2 (`\ftwo`), d_2 (`\dtwo`), gamma_0 | c/(12 pi^2) (plan text: f_2); conjectural c/12; gB/c | f2, s2 |
| central charge, components | c, r | c = r for F_r | c_cft |
| cross ratio | z (`\zcr`) | eq:z | z; eta, eta_V, x (convert, 4.1) |
| recovery variable | zeta (`\zeta`) | eq:zeta | zeta |
| deformation parameter | s >= 0; s_* (`\sstar`) | compression; threshold l_C/l_B | s; lambda |
| rotation parameter | t in R | FHSW modular rotation | t; VWZ lambda = 2t |
| modular frame of I | y; beta_I(x) (`\betaI`) | y = log((x+l_A)/(L-x)); beta_I = dx/dy | xi, beta(x) |
| modular modes | kappa; q_kappa = (1+e^kappa)^{-1}; nu(kappa,kappa') | label, occupation, SLD weight | kappa, N(kappa,kappa') |
| network data | x_j, m_j, zeta_j, y_j (j = 1..M); sigma_n (n = 1..N) | corners, masses, strengths, positions; step n parameter | q_k, p, kappa_k, sigma_m |
| corner kernel | Lambda(y) (`\Ker`) | | Ghat(Delta), G(Delta) |
| Schwarzian | {gamma, x} (`\Schw{\gamma}`) | Schwarzian derivative / measure | S(Phi) |
| channel data | X, Y, Z; C_qf (`\Cqf`) | quasi-free channel; feasible set | X, Y, Z; F |
| optimality vectors | u; v_G; N_vis, Ext (`\Nvis \Ext`); Pi | Riesz vector; visible space | same |
| gain constants | theta, theta_fr (`\thfr`) | | same |
| Fourier variable | p | f-hat(p) = int f(x) e^{-ipx} dx | k, p |
| Sobolev norms | ||f||_{3/2} (CW), ||f||_{dot H^{3/2}} | | same |
| Schatten classes | S_1, S_2 (`\Sone \Stwo`) | trace, Hilbert-Schmidt | same |
| linear bound variable | varrho(zeta) (`\varrho`) | (r/(2 pi)) log(1+zeta), thm:linear-bound only | tau |
| test operators (optimality) | tau (finite-rank, self-adjoint on h_I) | dual test operator | t |
| observables | O = O^* in M | lem:single-observable, thm:km | T, A |
| Dirac measure | delta_x | point mass | delta_x |
| Virasoro generators | L_n, L_0 | conformal Hamiltonian L_0 | same |
| 2D regions | diamond_B, diamond_BC (`\diamond_B`) | double cones over B, BC (thm:two-chirality) | O_B, O_BC |

### 4.1 Cross-ratio / recovery-parameter convention and conversions
THE convention of the manuscript (W1 fixes it in def:geometry as `eq:z`, `eq:zeta`):
  z := l_A l_C / (l_B (l_A + l_B + l_C)) in (0, inf);   zeta := l_A s/(l_A + L), s >= 0, L = l_B + l_C.
  1 + z = (l_A+l_B)(l_B+l_C)/(l_B(l_A+l_B+l_C)) is the cross ratio of (-l_A, 0, l_B, L);
  1 + zeta is the cross ratio of (-l_A, 0, L/(1+s), L) (lem:cross-ratio).
  Special values: compression s = s_* = l_C/l_B gives zeta = z; ordinary Petz map s = 2 s_* gives zeta = 2z;
  rotated Petz map s_t = s_*(1 + e^{-2 pi t}) gives zeta_t = z(1 + e^{-2 pi t}); half-line chart
  (l_A = inf) gives zeta = s.
Conversions (write the needed one out in the text where a source or the literature is compared):
- paper1 / Note 1 eta := l_B(l_A+l_B+l_C)/((l_A+l_B)(l_B+l_C)) = 1/(1+z);  z = 1/eta - 1.
- VWZ eta [VWZ, eq. (1.8), p. 5] (= rigor's eta_V = Note 3's x) = L_A L_C/((L_A+L_B)(L_B+L_C)) = z/(1+z);
  z = eta_V/(1 - eta_V). Leading order: eta_V = z + O(z^2), so second-order coefficients in eta_V^2 and z^2
  agree; those in zeta^2 for the Petz map differ by the factor 4 (zeta = 2z).
- Longo-Xu CMI: (r/6) log(1+z) = -(r/6) log eta = -(r/6) log(1 - eta_V). VWZ's (c/3) log... in (1.8) is
  the non-chiral 2D value (two chiralities).
- VWZ rotation parameter lambda [VWZ, eq. (1.3), p. 4] = 2t; so -log F^(lambda) = Phi(z(1+e^{-pi lambda}))
  + Phi(z(1+e^{pi lambda})) reads -log F_t = Phi(z(1+e^{-2 pi t})) + Phi(z(1+e^{2 pi t})).
- VWZ four-interval eta [VWZ, eq. (5.9), p. 48] = L_A(L_C+L_D)/((L_A+L_B)(L_B+L_C+L_D)); symmetric setting
  L_A = L_D = a, L_B = L_C = b: eta = a/(a+2b). (Used only in cor:vwz; there write lengths l_A, l_B.)
- Source lengths (a, b, c) = (l_A, l_B, l_C); source lambda = c/b = s_*; source J_s = I_s; source D = BC.
- Half-line chart: sources set L = 1 and a = inf; then zeta = s. Modular coordinate of I = (-inf, L):
  y = -log(1 - x/L), beta_I(x) = L - x (sources' T0 frame y = -log(1-x) at L = 1). Finite I:
  y = log((x+l_A)/(L-x)), beta_I(x) = (x+l_A)(L-x)/(l_A+L), beta_I(0) = l_A L/(l_A+L) (sources: xi, beta).
- Network strengths: zeta_k = m_k beta_I(x_k) (sources: zeta = sigma beta_I(p), kappa_k masses).

### 4.2 Index letters and local renamings (binding; the inventory text above uses source letters)
- Corner index j, j' in {1,...,M}; step index n in {1,...,N} (never k: k_s is the compression map).
  Hence write x_j, m_j, zeta_j, y_j, sigma_n; the tails of the composite are gamma_n := k_{n+1} o ... o k_N
  (inventory: G_j); in thm:network-c write t_j := -y_j/(2 pi) and U_j(s) := Delta_I^{i t_j} e^{i s zeta_j
  T(f_c)} Delta_I^{-i t_j} (inventory: tau_k, U^(k)(s)).
- thm:kernel: the spectral density is the Fourier transform Lambda-hat(p) (inventory: rho(p)).
- lem:single-observable: write the observable O, its mean phi(O), the difference phi(O) - psi(O), the norm
  ||O - phi(O)|| and a variance bound b >= psi((O - phi(O))^2) without new letters (inventory: T, m, Delta,
  N, V'). thm:all-channel: test operator tau, linear functional cal-L_z(tau), variance Var(tau), dual value
  Phi_opt^(2)(z) (inventory: t, Delta_z(t), V(t), D_z).
- thm:UH / thm:exact-upper: P = P_+, P^perp = P_- (EF's P, P^perp); generators G_0, G_e (EF's Z_0, Z_e).
- thm:km: observable O (not A, an interval), unitaries e^{isO} written out (not u_s: u is the Riesz vector),
  the function lambda -> lambda - 1 - log lambda written out (not h: h is a vector field).
- Modular time / rotation parameters are t, t_j (one class); s, s_*, s_t are deformation parameters.
- The plan text writes L for the length of BC, f_2 for the constant c/(12 pi^2), g for Moebius maps,
  Phi(1), Phi(2) for the VWZ protocol errors, P_n for finite-rank truncations and (H) for the network
  hypothesis. In the manuscript write l_BC (`\lBC`), Phi_2 (`\ftwo`), mu, Phi_P1 and Phi_P2, "an
  increasing sequence of finite-dimensional subspaces h_n of h_K" (no projection letter), and (N).
  Reason: L_n are Virasoro generators; f, h are vector fields; g_B, g_KM, g_Q are metrics; P_+- are the
  Hardy projections; (H1)-(H3) are the implementation hypotheses.

### 4.3 Other fixed conventions
- Inner products conjugate-linear in the FIRST argument.
- Fourier: fhat(p) = int f(x) e^{-ipx} dx. Vacuum symbol P_+ := 1_{(-inf,0)}(p), kernel
  P_+(x,y) = (2 pi i)^{-1} (x - y - i0)^{-1} = (1/2) delta(x-y) - (i/(2 pi)) p.v. 1/(x-y) (paper1 eq:hardy);
  omega(a^*(f) a(g)) = <g, Q_K f>. Paper2 writes Pi_+ for 1_{(0,inf)}(p) = our P_-: paper2's
  V = Pi_- W Pi_+ is our P_+ W P_-; the Hilbert-Schmidt norms agree because index(P_+ W P_+) = 0
  (thm:index-zero). RS/uhlmann_upper_bound.tex uses P_+ = 1_{k>0} after x -> -x: translate.
- Stress tensor: <Omega,T(x)T(y)Omega> = (c/(8 pi^2))(x-y-i0)^{-4}, U(Exp(t f d/dx)) = e^{itT(f)}
  (up to phase); BPZ field = 2 pi T.
- Bisognano-Wichmann: Delta_K^{it} = U(delta_K(-2 pi t)), delta_K the dilations of K.
- Root fidelity F (not its square); -log F expansions: -log F = (s^2/8) gB + o(s^2) defines the gB
  normalisation; S = (s^2/2) gKM + o(s^2) defines gKM; f_2 = gB/8, d_2 = gKM/2.
- Relative entropy: S(psi || phi) := -<Psi, log Delta_{Phi,Psi} Psi> = Araki's S(phi/psi)
  [Araki76, eq. (1.1)-(1.2), p. 809]; in finite dimensions Tr rho_psi (log rho_psi - log rho_phi).
  (W1: the OCR of p. 809 is garbled; confirm the order on the page image before writing.)
- Schwarzian {gamma, x} = (gamma''/gamma')' - (1/2)(gamma''/gamma')^2.
- Second-order constants are always quoted per chirality and in zeta^2 unless stated.

## 5. Citation table
PDF = `refs/<file>`. Page = page of the PDF file (arXiv preprints: also the printed page; for journal scans
the printed page is given when it differs). Locators read with pdftotext on 2026-12-07. Use ONLY these.

| key | PDF | locator | used for |
|---|---|---|---|
| AU | AlbertiUhlmann02_math-ph-0202038.pdf | Thm 2 (1)-(3), p. 6 | F = inf; F = sup over vector representatives |
| Araki71 | Araki71.pdf | quasi-equivalence of quasifree states, abstract p. 385 | thm:normal (with PS) |
| Araki76 | Araki76_PRIMS11.pdf | eq. (1.1)-(1.2), printed p. 809 (PDF p. 1); monotonicity Secs. 6-8 (PDF pp. 18-24) | def:relent |
| BGL | BGL93_funct-an-9302008.pdf | Thm 2.3 (ii) and the d = 1 case in the proof of Lemma 2.1, p. 15 | Bisognano-Wichmann for nets on S^1 |
| BJL | BJL_twisted_duality_math-ph-0204029.pdf | Lemma 4.10 p. 16; Prop 5.3 p. 22; Cor 5.4 p. 22 | thm:symbol-feasible; twisted duality |
| Borchers | Borchers92_CMP143.pdf | Thm II.9, printed p. 322 (PDF p. 8) | Borchers commutation relations |
| CDIT | CDIT_1808.02384.pdf | Sec. 4 axioms (1)-(10), p. 22 (RS, HD automatic, ibid.); Prop 2.1 p. 5; Prop 2.2 p. 5 | def:net; thm:implementation; prop:moebius-cov |
| CW | P1_CarpiWeiner_math-0407190.pdf | Thm 4.4 p. 13; Prop 4.5 p. 14; Lemma 4.6 p. 14; Prop 5.4 p. 17 | essential self-adjointness, energy bounds |
| CH | CasiniHuerta09_0903.5284.pdf | eq. (35) and the eigenvectors, p. 6 | modular Hamiltonian of intervals (context, sec:fermion) |
| Derez | Derezinski_CCRCAR_math-ph-0511030.pdf | Thm 31 (1)-(3), p. 32 (and Prop 1 there) | implementability; vacuum overlap |
| FH | FewsterHollands05_math-ph-0412028.pdf | Prop 5.1, p. 27 | scalar phase of U(Exp(tf)) |
| FHSW | FHSW20_2006.08002.pdf | eq. (16) p. 5; Thm 1 with eq. (24)-(25) p. 6; Sec. 4.2 p. 31 (context only; eq. (167) there is not used) | rotated Petz maps; recovery bound |
| FR | FR_1410.0664.pdf | Thm 5.1, p. 15 | intro: approximate Markov chains |
| JP | JencovaPetz06_math-ph-0412093.pdf | Thm 1, p. 7 | intro: sufficiency and exact recovery |
| JRSWW | JRSWW_1509.07127.pdf | Thm 2.1, p. 5 | intro: universal recovery |
| LX | LongoXu_1712.07283.pdf | Thm 3.18 p. 21; Thm 4.1 pp. 21-23; Thm 4.2 p. 25; Rem 4.3 p. 25 | thm:LX, rem:LX-conjecture |
| PS | PowersStormer70.pdf | Thm 5.1 p. 25 (printed p. 25); Lemma 4.1 p. 21 | quasi-equivalence; ||A^{1/2} - B^{1/2}||_2^2 <= ||A - B||_1 |
| Sion | Sion1958_minimax.pdf | Cor 3.3, printed p. 174 (PDF p. 5) | thm:all-channel (3) |
| Uhl76 | Uhlmann76.pdf | definition of the transition probability, pp. 273-274 | def:fidelity (history) |
| VWZ | VWZ_2307.14434.pdf | eq. (1.3) p. 4; eq. (1.8) p. 5; eq. (5.9) p. 48 | intro; cor:vwz; conversions |
| Wies93a | Wiesbrock93a_CMP157.pdf | Thm 1 (Borchers, restated) p. 84; Thm 3 p. 85 (printed; PDF pp. 2-3) | half-sided modular inclusions |
| Wies93b | Wiesbrock93b_CMP158.pdf | Thm 1 p. 538 (printed; PDF p. 2) | hsm inclusions in conformal nets |

Check before use: the printed page numbers of PS, Sion, Wies93a/b are inferred from the running heads in the
text layer; confirm on the page image when you cite a page.

NOT OBTAINED (do not cite for content until the orchestrator supplies a source in refs/):
- Reed-Simon, Methods of Modern Mathematical Physics I: Thm VIII.21, VIII.25(a), VIII.31 (Trotter product
  formula), Stone's theorem — used by RS/implementation_C11.tex and paper2 lem:ext. Not in refs/.
- Petz 1986/1988 (sufficiency; Petz88 paywalled); Ohya-Petz book; Alberti 1983; Araki-Raggio 1982.
- Shale-Stinespring (covered by [Derez, Thm 31] — cite that instead).
- Literature for the U(1)-current check and for lattice methods beyond VWZ: not needed (numbers come from
  cards).

## 6. Dropped or demoted items
- Dropped: certified enclosures, D-hat quadrature, large-zeta values, tail bound and tail constants
  (`certified-numerics`, `large-zeta-values`, `tail-bound`, `tail-constants-numerical`,
  `phi-below-0085-zeta2-numerical`): uncertified inputs and length; at most one sentence in 7.3 is NOT
  allowed either (keep the numerical section short).
- Dropped: c3/c4 values (`remainder-c3-c4-values` [heuristic]), Hellinger coefficient h2, lemma lem:H gap.
- Dropped: lattice, thermal, gapped, massive laws, VWZ protocol ratios on the lattice (all numerical), except
  the exponents in rem:numerics.
- Dropped: KKT certificate as a theorem (`kkt-certificate`), tangent problem H1-H3, theta as a Wiener-Hopf
  constant, all-channel optimum value (all conditional or numerical); only the facts used in
  thm:exact-upper (||u||^2 = gB/4, E_BC u E_BC anti-self-adjoint) are proved inside 6.3.
- Dropped: sequential recovery bounds (`sequential-recovery-bound-type-iii`): outside the main line.
  `sequential-recovery-angle-form-under-u` is vacuous and must not be used anywhere.
- Dropped: the bracket 0.034c <= liminf <= limsup <= 0.924c for the REVERSED relative entropy (both ends
  conditional); the modular-frame (Mellin) evaluation of gB (a prescription, not a proof); the
  variational 3/2-norm form of gB (has a gap).
- Demoted to remarks: additivity of f_2 (rem:additivity); Longo-Xu general-c (rem:LX-conjecture);
  the uniformity question of the network remainder (inside conj:vwz).
- Demoted to conjectures: s_2 = c/12 as d_2 = c/12 (conj:s2), general 2D two-chirality law (conj:2d),
  the limit Phi(2)/Phi(1) -> 2 (conj:vwz). The minimum at t = 0 of the Dirac error is NOT stated
  (its only proof step used a refuted claim); it may be mentioned as open in one sentence.
- Not dropped but restricted: thm:global-bound and cor:cubic for r = 1 only (as the cards); prop:petz-not-optimal
  per chirality, no 2D clause; thm:network-c for canonical-order products only; cor:B-finite for fidelity only.
