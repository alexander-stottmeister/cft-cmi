# R5 referee report — Section 6 (sec_optimality.tex) and Section 7 (sec_outlook.tex)
Referee REF-PM-5 (Opus), 2026-12-07. Stance: adversarial. No edits to the manuscript, no KB writes, no git.

## (A) Verdict table
| label | verdict | reason (line) |
|---|---|---|
Files: sec_optimality.tex (S6, 856 l.), sec_outlook.tex (S7, 210 l.). Build build_R5/main.log: 2 runs, 0 lines `^!`,
0 undefined refs/cites, 107 pp. (S6 = pp. 87-101, S7 = pp. 101-106).

| label | verdict | reason (line) |
|---|---|---|
| def:channel | STANDS | uniqueness of omega^alpha by sigma-weak density of span{xy} (l.27-32) checked |
| prop:petz-not-optimal | STANDS | (1) l.51-64, (2) two-sided leading order from thm:A, (3) = thm:global-bound, (2f2)^(-1/2)=pi sqrt6 recomputed |
| lem:opt-generic | STANDS | Fourier of (x-w)^-1, Plancherel (bilinear form), domination |f|(1+|x|)^-1 in L^1, identity thm (l.89-104) all checked |
| thm:two-chirality | STANDS | sign s_t=s*(1+e^{+2pi t}) re-derived independently (B5); Steps 1-4 checked; minor locator issues (B13) |
| prop:qf-channels | STANDS | (1) dilation V^*, slice map, symbol V(Q+Q_E)V^*; (2) identity t(1-t)(X0-X1)R(X0-X1)^*; (3) block identities (l.323-327); random tests R5/(D) |
| lem:opt-gram | STANDS | Schwarz via R^*R, Gram projection, U_phi commutes with Delta_B, Hille for the Bochner integral (l.349-388); transposition in the 3rd inequality implicit |
| thm:symbol-feasible | STANDS | D(S_B) cap p = P_sd q (BJL Prop 5.3/L.4.10 checked), ||X|| <= 1 from adding the two n=1 inequalities (l.414-418) |
| lem:single-observable | STANDS | sign x=1-eps O correct; algebra (1-2a)/(1-a) >= 1-2a; (2) via AU Thm 2(3) with FIXED phi-vector (as AU states); random tests R5/(B) |
| thm:all-channel | STANDS | (1) lower bound on exact -log F for every channel incl. the self-consistency trick of Step 3; (3) Sion hypotheses checked; text after it overclaims (B2) |
| lem:opt-duhamel | STANDS | integrator repair C_0:=-G: hypothesis of thm:index-zero is exactly lem:fer-Gamma's (same G_s), integral formula for all t (B4) |
| lem:opt-Q | STANDS | every block identity of (2) recomputed; Sigma'^n -> 0 strongly, compactness of pi, injectivity of E^cPE_I (l.668-702) |
| thm:UH | STANDS | finite-rank G, Z_e; S_2 limits, invertibility of PUP, thm:overlap hypotheses, inf over Ext = dist to closure (l.728-769) |
| thm:exact-upper | REPAIR | proofs of (1)-(3) correct; (2) as written is stronger than proved when theta_fr=1 (B1) |
| rem:theta-numerics | REPAIR | 0.384+-0.003 etc. match card; 0.0143 is from a TAPERED spectral model, has no uncertainty and its identification is not on a card (B6) |
| thm:km | STANDS | (1)-(5) checked line by line, incl. both sides of the mu-symmetry, lower-tail bound, strip argument |
| rem:km-recovery | REPAIR | "U_s not in A(I)" asserted without argument; last clause implies an unproved reduction (B3) |
| conj:s2 | STANDS | quantifiers/domain explicit; order of arguments as on card conj-s2; following paragraph needs repair (B3) |
| conj:2d | REPAIR | "two-dimensional CFT" is not defined anywhere; hypothesis c = cbar unused (B8) |
| conj:vwz | STANDS | setting of cor:vwz (r-component fermion); missing lower bound correctly described |
| rem:numerics | REPAIR | numbers match cards; item (3) attributes the low lattice exponents to the window alone, contradicted by petz_lattice.out [3] (B7); item 2 label (B9) |

## (B) Findings (failures first)
No FAILS. Repairs first, then minor.

B1 [REPAIR] sec_optimality.tex:784 (and sec_intro.tex:213-215) — thm:exact-upper(2) — "$\Phiopt(\zcr)\le(1-\thfr)\,\ftwo\zcr^2(1+o(1))$".
The proof (l.811-815) gives limsup_{z->0} z^-2 Phi_opt(z) <= (1-theta_fr) f2. theta_fr in [0,1] and theta_fr = 1 is not
excluded (theta_fr < 1 is only numerical); then the printed form reads Phi_opt(z) <= 0 * (1+o(1)) = 0, i.e. exact
recovery, which is not proved (only Phi_opt = o(z^2)). Repair: "$\limsup_{\zcr\to0}\zcr^{-2}\Phiopt(\zcr)\le(1-\thfr)\ftwo$",
same in the intro theorem and in rem:theta-numerics l.855.

B2 [REPAIR] sec_optimality.tex:594-596 — text after thm:all-channel — "Whether it is smaller is the question of the next
subsection, where it is answered for the exact fidelity rather than for $\gQ$." Nothing in ss:opt-exact answers it:
thm:exact-upper gives an UPPER bound with theta_fr >= 0, theta_fr > 0 iff EuE != 0, and EuE != 0 is numerical. Repair:
"... where an upper bound on $\Phiopt$ in exact fidelity is proved whose strict improvement on the compression is
equivalent to $EuE\ne0$ (\cref{thm:exact-upper})."
Related (outside S6, same direction issue): sec_intro.tex:205-207 "the best second-order bound obtained in this way
equals the minimum of a convex second-order functional over Cqf (thm:all-channel)". thm:all-channel(3) is an identity at
fixed configuration between sup_tau d_+^2/(8V) and min g_Q; the lower bounds of (1),(2) reach d^2/(8V)(1-o(1)) only for
families with sup||tau||_1^2/V < inf and d||tau||_1/V -> 0 (card compression-not-optimal-exact-fidelity: "CONDITIONAL on
a test family"). Repair: "... equals, at each configuration, the minimum ...; it bounds Phi_opt at second order for test
families satisfying the hypotheses of thm:all-channel(2)."

B3 [REPAIR] sec_outlook.tex:141-144 and 124-126 — "If $T(\fc)$ could be replaced by an operator affiliated with $\cA(I)$
that satisfies $(\mathrm U_\epsilon)$ and has the same image in $\cH/\overline{\cA(I)'_\sa\Omega}$, \cref{thm:km}(4) would give
$\dtwo=\frac12\gKM$". thm:km(4) expands S(omega||omega o Ad e^{isO}) along the orbit of O; it says nothing about the
recovery curve omega o Ad U_s. The step "same tangent modulo closure(A(I)'_sa Omega) => same second-order relative entropy"
is the relative-entropy analogue of thm:second-variation and is proved nowhere in the paper (card conj-s2 records that
no such conversion is known). Repair: "... and if, in addition, the second-order coefficient of the relative entropy
along a curve depended only on its tangent modulo $\overline{\cA(I)'_\sa\Omega}$ (for the fidelity this is
\cref{thm:second-variation}), \cref{thm:km}(4) would give ...". In rem:km-recovery, "$U_s\notin\cA(I)$" needs its
argument: f_c != 0 on (l_BC, 2 l_BC) subset I', so Ad U_s maps A(K), K subset (l_BC,2l_BC), onto A(Exp(s f_c)K) != A(K)
(H1), whereas an element of A(I) acts trivially by Ad on A(I)' = A(I') (Haag duality, def:net/CDIT); one sentence.

B6 [REPAIR] sec_optimality.tex:839-841 — rem:theta-numerics(1) — "In a spectral discretisation of the half-line problem,
a single computation gives $\norm{EuE}_2^2/\norm u_2^2=0.0143$." Source rigor/sdp_dual_certificate.tex l.839, 860, 910:
the value comes from the spectral model of S10 that carries an ULTRAVIOLET TAPER (the same model whose theta = 0.300 the
manuscript itself calls taper-suppressed, l.851); no uncertainty, mesh or regulator-free rerun is given (AGENTS 5). The
card compression-not-optimal-exact-fidelity states only "G = R_a gives theta_fr >= 0.0143", not this identification.
Repair: "In the spectral model with an ultraviolet taper used for the value 0.300 below, a single computation gives
$\norm{EuE}_2^2/\norm u_2^2\approx0.0143$ (no uncertainty estimate; its dependence on the taper is not established)."
Also l.849-850: the card says the linear fit is admissible at 1e-3 "for three families"; add these three words.

B7 [REPAIR] sec_outlook.tex:205-208 — rem:numerics(3) — "so the exponent in the limit is $2$ for every $t$, and the
smaller fitted exponents describe the window $\mathsf x\le0.1$, in which the branch ... is evaluated at recovery variables
that are not small." The first half is proved (limit f2((1+e^{2pi t})^2+(1+e^{-2pi t})^2), recomputed R5/(A)). The second
half is contradicted by the authors' own output numerics/lattice/petz_lattice.out block [3]: the CONTINUUM two-branch law
fitted in the same window x <= 0.1 has apparent exponents 1.999, 1.917, 1.785, 1.759 at lambda = 0, 0.5, 1, 1.5, against the
lattice 1.986, 1.912, 1.635, 1.151; at lambda = 1.5 most of the drop is a lattice effect (card two-branch-law-lattice:
lattice/two-branch ratio 0.613-0.799, no 1 - a/L law). Repair: "... so the exponent in the limit is 2 for every t; the
fitted values are apparent exponents of the window x <= 0.1 on chains of at most 72 sites and are not estimates of
this limit." (The continuum-window exponents are not on a card and may not be quoted.)

B8 [REPAIR] sec_outlook.tex:152-160 — conj:2d — "Let a two-dimensional conformal field theory have chiral nets $\cA$,
$\bar\cA$ with central charges $c=\bar c$". Neither "two-dimensional CFT" nor its double-cone algebras, vacuum or relation
to A, Abar is defined (def:net is chiral only), so the domain of the conjecture is undefined; c = cbar is never used (the
right side uses Phi_A and Phi_Abar separately); "for every t in R and every cross ratio z > 0" is implicit. Repair: state
the class (e.g. a local net on 1+1 Minkowski space containing A (x) Abar with the same vacuum, or exactly A (x) Abar),
drop c = cbar or say why it is needed, and write the quantifiers.

B9 [MINOR] sec_outlook.tex:192-197 — rem:numerics(2): 0.0837(5) is the midpoint of two TWO-point extrapolations
(0.0841 from kappa_c = 18.4, 25.3; 0.0833 from 25.3, 32.2; numerics/make_tables.py l.26, 34), checked. The windowed values
are lower bounds, the extrapolated value has no proved direction and (5) is a two-value spread, not a convergence
uncertainty from >= 3 resolutions. Add "no proved direction". Same for the boson s2 = 0.083(2) (tail-law dependent, as stated).

B10 [MINOR] sec_outlook.tex:148-150 — "for the free fermion this is $\Phi$ of \cref{def:Phi}, since $\Ad U_\zeta$ and
the map $\alpha_\zeta$ of \cref{thm:normal} agree on $\cF_r(I)$ by (H1) of \cref{thm:implementation}". thm:implementation
is stated for conformal nets (def:net); F_r is graded and has negative energy in the paper's orientation (only F_r^rho,
via Theta, is a graded conformal net; E1 T1). Repair: define Phi_{F_r} := Phi and cite thm:A for the asymptotics, or
route through prop:fermion-net(e) and lem:fermion-first-order as in the proof of thm:B.

B4 [OK, verification of the integrator repair] sec_optimality.tex:603-605, 627-630. lem:fer-Gamma (sec_fermion l.812-817)
defines G_s := P_+ - W~_s^* P_+ W~_s and proves s^-1 G_s -> G in S_2 as s -> 0 (two-sided, |s| <= 1); thm:index-zero
(l.969-975) assumes exactly s^-1(P_+ - U_s^*P_+U_s) -> C in S_2 for a strongly continuous unitary group (W~_s is one by
lem:implementer) and concludes G_s = int_0^s U^* C U for every s in R (Bochner in S_2). With C = G = -C_0 this is
W~_t^*PW~_t - P = int_0^t W~^* C_0 W~, and X -> <x,Xy> is a bounded functional on S_2, so (1) holds for all t; (2)-(4) use
only (1). Chart: both in the half-line chart with l_BC = 1. EC_0E = 0: W~_s = W_push(mu_s) = W^_s on h_BC (s >= 0) and W^_s
commutes with P_+ (lem:fer-J), so E(p_s - P)E = 0. Repair verified; (K) no longer appears.

B5 [OK, sign] thm:two-chirality(1) "nondecreasing" with s_t = s*(1+e^{+2pi t}). Independent check: with the paper's
f^(p) = int e^{-ipx} f and P_+ = 1_{(-inf,0)}(p), Gamma(T_a) acts on particles a^*(f)Omega (p > 0) by e^{-ipa} and on
holes a(g)Omega (p < 0) by e^{+ipa}, so the energy of x -> x+a is NEGATIVE (as E1 T1 records). In the reflected
(positive-energy) orientation B, BC share their RIGHT endpoint; in the chart y = -1/x they become right half-lines
(a',inf) subset (b',inf), and with Bisognano-Wichmann (Delta^{it} = dilation by e^{-2pi t} about the endpoint) and J =
reflection, u_t = Delta_N^{-it}J_NJ_MDelta_M^{it} acts as translation by d(1+e^{2pi t}), d the compression translation:
s_t = s*(1+e^{+2pi t}). Manuscript consistent. CARD MISMATCH: two-chirality-law [proved] says s_t^+ = lambda_0(1+e^{-2pi t})
and "nonincreasing in t" (convention of Note 5, other orientation, not stated on the card) -> NEEDS ORCHESTRATOR.
The Dirac law is even in t, so only thm:two-chirality(1)'s monotonicity direction is convention dependent.

B11 [MINOR] sec_outlook.tex:115 — "Direction: (3) is a lower bound valid for every $O$; the upper half
in (4) uses the identity (1) and no variational formula." Reads as an internal annotation (guideline 6.2). Replace by
"Item (3) holds for every O; item (4) follows from the identity (1)."

B12 [MINOR] notation (guideline 3), sec_optimality: alpha_s (s >= s*, compression family) and alpha_t (rotated Petz) in
the same statement prop:petz-not-optimal with "alpha_t coincide ... with alpha_{s_t}" (alpha_1 is ambiguous); sec_fermion
writes alpha^P_t — use it. alpha_zeta of thm:UH (with G, lambda) collides with alpha_zeta = alpha_s at s = zeta (lem:implementer)
used in the same proof of thm:exact-upper (l.795 vs l.811). Pi = projection onto {a(f)Omega}^- (l.337) and Pi = projection
onto closure(N_vis) (l.613). B = interval and B in H (lem:opt-Q, l.660); X = open set (lem:opt-generic), X = data
operator (Cqf), X := Eu*E (l.819), X := M - lambda P^perp G P (l.766), X_t (l.639); R = contraction datum of Cqf(R), R_O,
R(tau), R_zeta (unitary); V(tau), V_zeta, V^* (isometry); E = E_BC and E = energy bound of lem:single-observable(2) used in
thm:all-channel Step 2; u = Pi M, u_t, u, v in h_B, u_g. Rename within the section.

B13 [MINOR] literature locators: VWZ eq.(1.3) is on printed p.3 and Fig.5 on printed p.12 (PDF pp.4 and 13), cited as
"p.4"/"p.13" at sec_optimality.tex:245 and sec_outlook.tex:203-204; BJL Cor.2.5 is on p.7 and Cor.5.4(ii) (J) on p.23
(cited "p.22" at sec_optimality.tex:128); BJL Prop.3.4 gives cyclic/separating iff Pq, P(q^perp) dense in p, the
equivalence with the intersection conditions is BJL Lemma 3.3 (cite it at l.127). All statements themselves match.

## (C) Checklist items 2–8
### 2. Direction ledger
| statement | quantity | model | direction | proof gives it? |
|---|---|---|---|---|
| prop:petz-not-optimal(1) | exact -log F of alpha_s, Phi_opt | fermion, r components | identity Phi(zeta); Phi_opt <= Phi(z) <= Phi(z(1+e^{2pi t})) upper | yes |
| prop:petz-not-optimal(2) | ratio Phi(2z)/Phi(z) | fermion | limit 4 from two-sided asymptotics of both (not a ratio of one-sided bounds) | yes |
| prop:petz-not-optimal(3) | exact Phi | r=1 | upper, z < pi sqrt6 | yes (thm:global-bound) |
| thm:two-chirality | exact -log F | r=1 / Dirac | identity | yes; Step 4 proves both <= and >= |
| thm:all-channel(1) | exact -log F of EVERY recovery channel | r=1 | lower, explicit remainder factors (V' and (1 - d||tau||_1/V)) | yes; Step 3 handles channels with error > Phi(z) |
| thm:all-channel(2) | exact Phi_opt | r=1 | lower, asymptotic, conditional on the family hypotheses | yes |
| thm:all-channel(3) | second-order functionals only | r=1 | identity (sup = min) | yes; text l.518-520 says so |
| thm:UH(2),(3),(4) | exact -log F of alpha_zeta | r=1, finite-rank G, Z_e | upper | yes |
| thm:exact-upper(1) | (1/2)||u||^2 vs f2 | r=1 | equality from upper (UH) + lower (prop:one-particle) | yes |
| thm:exact-upper(2) | exact Phi_opt | r=1, half-line chart, transported l.828-834 | upper; see B1 for theta_fr = 1 | yes as limsup |
| thm:exact-upper(3) | theta_fr | r=1 | lower bound ||EuE||^2/||u||^2; iff | yes |
| rem:theta-numerics | theta_fr | discretisations | none (extrapolation, "no proved direction") | labelled correctly |
| thm:km(3),(4) | exact S(omega||omega_s) | any vNa, orbit of O in/affiliated with M | lower (3); asymptotic identity under (U_eps) (4) | yes |
No theorem asserts strict non-optimality: theta_fr > 0 appears only in rem:theta-numerics(1) as "indicates ... not proved"
and in the intro as conditional on EuE != 0. No sentence turns one-sided bounds into a value of the optimum; the only
overstatements are B1 (theta_fr = 1 edge), B2 ("answered"; intro "best second-order bound").

### 3. Strength
- thm:UH and the supremum defining theta_fr use exactly the same class (finite-rank G = EGE skew, finite-rank Z_e); the
  proof of thm:exact-upper(2) applies thm:UH(4) to each such G, and (3) uses finite-rank G_n -> EuE. Consistent.
- prop:qf-channels(1) is restricted to finite-dimensional k_1, k_2 and is used nowhere downstream (l.333 uses only the
  necessity argument, valid in general). Unused result (see item 8).
- thm:km (A_eps) only for bounded O (matches card km-exact-identity (b)); affiliated O covered by (1)-(4).
- B1 (edge case), B3 (unproved reduction stated as implication), B7 (explanation stated as fact).
- Unused hypothesis: conj:2d's c = cbar.
- thm:all-channel(1): the hypothesis d(tau) > 0 is needed only for R(tau) > 0 to be informative; used for R_O > 0. Fine.

### 4. Circularity
thm:exact-upper <- thm:UH <- lem:opt-duhamel <- {lem:fer-Gamma, thm:index-zero, lem:implementer, lem:fer-flow, lem:fer-J};
lem:opt-Q <- lem:opt-generic; thm:overlap; AU Thm 2(3); thm:exact-upper(1) <- {thm:A, prop:one-particle,
prop:petz-not-optimal(1)}; prop:petz-not-optimal <- {thm:normal, def:Phi, lem:moebius-ff, prop:petz-borchers,
lem:cross-ratio, prop:monotone, thm:A, thm:global-bound}; thm:all-channel <- {thm:symbol-feasible <- lem:opt-gram <- BJL,
lem:opt-generic; lem:single-observable <- AU; prop:petz-not-optimal; Sion}; thm:two-chirality <- {prop:petz-not-optimal,
prop:monotone, BJL, AU, FHSW}; thm:km <- def:relent. grep: no \cref from Sections 2-5 into any label of Sections 6-7.
thm:A's upper bound uses thm:overlap/prop:uhlmann-ff/lem:fer-Gamma, not Section 6. No cycle.
### 5. Literature (text extracted with pdftotext into R5/txt/, page footers used for page numbers)
- Sion Cor. 3.3, printed p.174: "M and N convex spaces one of which is compact, f quasi-concave-convex and u.s.c.-l.s.c.
  => sup inf = inf sup" (defs 2.4-2.7 p.172). Used with M = T (trace norm; L(.;X,Z) concave and norm-continuous => quasi-
  concave, u.s.c.) and N = C_qf (product WOT, locally convex; compact by Tychonoff + Riesz + closed positivity constraints;
  L(tau;.) affine and WOT-continuous => quasi-convex, l.s.c.). All four hypotheses hold. Attainment of the min proved
  separately (l.589-591). OK.
- AU Thm 2, p.6: (1) sqrt P = inf_{x>0} sqrt(nu(x) rho(x^-1)) over positive invertible x; (3) sqrt P = sup_psi |<psi,phi>|
  for EVERY fixed phi in S_pi(nu), any unital rep with both sets nonempty. Uses at l.226-235, 459, 480, 758 match (the
  fixed-vector form is what lem:single-observable(2) needs). OK.
- BJL: Thm 2.1 p.4 (a antilinear, a(f)^* = a(Gamma f), Fock rep c(P Gamma f)^* + c(Pf)) matches the self-dual form; Prop
  3.4 p.10; Lemma 4.10 p.16 (beta closed, dom = Pq); Prop 5.3 p.22 (S|p = beta, S reduces to n-particle spaces); Cor 5.4
  pp.22-23 (Delta, J on wedge powers, J reverses order); Prop 2.4 p.6 eq.(5) (tensor form with Z_0). Content OK; page
  details in B13.
- FHSW eq.(16) p.5 (V_sigma; identity for a common cyclic separating vector), eq.(21) p.5 (Petz), eq.(25) p.6 (rotated:
  sigma^B_{-t} o Petz o sigma^A_t) => u_t of eq:opt-rotated. OK. (Outside S6: sec_fermion l.57 cites "eqs.(8),(25),
  pp.5-6"; eq.(8) is on p.4.)
- VWZ eq.(1.3) (twirled Petz map rho_BC^{(1-i lam)/2} rho_B^{-(1+i lam)/2} . rho_B^{-(1-i lam)/2} rho_BC^{(1+i lam)/2}); Fig.5
  caption "Ising model with c = 1/2 ... slope p ~ 2.0, 1.9, 1.7, 1.2 for lam = 0, 0.5, 1, 1.5". The comparison in
  rem:numerics(3) is worded truthfully (Ising, not the free fermion). Page numbers: B13.
- PS Def 1.2 p.4 is cited in def:fermion (not in S6/S7).

### 6. Numbers (script R5/r5_checks.py, output R5/r5_checks.out; tolerances fixed in the script header)
Closed forms at 30 digits: f2 = 1/(12 pi^2) = 0.008443431970194814286989955267 (quoted 0.0084434 OK);
(2 f2)^(-1/2) = pi sqrt 6 = 7.695298980971184573264218158 (equal to 1e-25); g_B = 8 f2 = 2/(3 pi^2); 2 f2 = 1/(6 pi^2);
pi^2 f2 = 1/12 = 0.0833333...; limit of -log F/z^2 for Dirac at lambda = 0, 0.5, 1, 1.5: 0.0675474557616, 0.29738291285,
4.92979347113, 106.524882689; at lambda = 1.5 and x = 0.1 the large branch is at z(1+e^{1.5 pi}) = 12.48.
Random finite-dimensional tests (all 0 violations): lem:single-observable (1) and (2), 4000 trials each; thm:all-channel
Step 1 (two-point convention, Var = Tr(tau Q tau(1-Q)) to 1.8e-15, spectrum in an interval of length ||tau||_1), 60 Fock
spaces up to 4 modes; prop:qf-channels(3) 0 <= Q_rec <= 1, 3000 trials; convexity of C_qf(R), 2000 trials.
Card check, digit by digit: 0.384 +- 0.003, 0.616 +- 0.003, "below 0.38 (largest 0.3789)", "h, log(1/h), h^p; only h^p
at 1e-4; 0.3781-0.3810 at 1e-3" (card adds "for three families"), "0.300 taper", "single method", "no proved direction":
theta-value / compression-not-optimal-exact-fidelity, match. 0.0143: B6. 0.00844(2) vs 0.0084434, 0.083(2) vs 0.08333,
p free 0.0810-0.0824, p = 2 0.0782-0.0785: boson-check, match. 0.0837(5): conj-s2 (value), 0.0841/0.0833 make_tables.py
l.26/34, match. 1.986, 1.912, 1.635, 1.151; 72 sites; ball arithmetic: two-branch-law-lattice and petz_lattice.out [3]
column eta <= 0.1, match; VWZ 2.0, 1.9, 1.7, 1.2: Fig.5 caption, match.

### 7. Guideline conformity
Notation collisions: B12. Annotation-like phrasing: B11. "this positivity is not proved", "none of them enters a statement
above" (rem:theta-numerics) are status statements required for numerics: acceptable. No forbidden filler found. All
symbols defined before use, except "two-dimensional CFT" (B8). lem:opt-generic placed before first use: OK.

### 8. Economy (does not affect verdicts)
- prop:qf-channels(1) (l.256-260, 264-265, 283-312, ~0.8 p.) is used nowhere; cut or move to a remark.
- lem:opt-generic repeats the Fourier transform of (x-w)^-1 from lem:fer-J; cite it (~0.2 p.).
- lem:opt-duhamel(3), first two claims (C_0 self-adjoint, PC_0P = P^perp C_0 P^perp = 0), are in lem:fer-Gamma; cite (~0.1 p.).
- thm:two-chirality(1) restates prop:petz-not-optimal(1) + prop:monotone; merge (~0.15 p.).
- thm:km(5) could cite the standard analytic-vector criterion only if a source were in refs/; keep.
Estimated saving about 1.2 pages.

## (D) Not checked, and why
- No numerical rerun of theta, the boson or the lattice computations (brief: long jobs; numbers checked against cards and
  output files only). The 0.0143 run itself (S10 spectral model) not rerun.
- Proofs of the cited internal results of Sections 2-5 (thm:A, thm:normal, prop:petz-borchers, lem:fer-Gamma's kernel
  estimates, thm:overlap, prop:one-particle, lem:moebius-ff) were read only for their statements and hypotheses, except
  thm:index-zero and lem:fer-Gamma's convergence statement, which were checked (B4).
- BJL locators were read from the text layer, not page images (page numbers from the printed footers).
- Haag duality for the conformal nets of def:net (used in the repair text of B3) taken from def:net/CDIT, not re-read.
