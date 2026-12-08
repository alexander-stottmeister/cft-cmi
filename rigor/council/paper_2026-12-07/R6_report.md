# R6 report — re-review of the repaired mathematics (referee REF-PM-6)

Manuscript as of 2026-12-07 after the repair round and the final edit (F1). Build: paper_main/build_R6, two runs,
0 lines '^! [A-Z]', 0 undefined references/citations, 113 pages.

## (A) Verdict table (checklist items 1-10)
| # | Item | Verdict | Reason (file:line) |
|---|---|---|---|
| 1 | thm:global-bound, cor:cubic (r>=1); prop:petz-not-optimal(3) | STANDS | r enters only via h=L^2(R;C^r); range = (2Phi_2)^{-1/2} = pi sqrt(6/r) exact (fermion l.1043-1071; optimality l.46,70); MINOR M1 l.849, M4 |
| 2 | lem:fer-HS; prop:monotone | STANDS | bounded kernel (<= eta_2/lambda_0), excision complete (fermion l.341-368); Araki76 (1.6) Case gamma read (l.463-478) |
| 3 | thm:LX, Step 1; rem:LX-conjecture | STANDS | both LX kernels printed p.10-11, both cases handled; Rem 4.3 wording matches (prelim l.804-865) |
| 4 | RS paragraph; prop:fermion-net; prop:fermion-BW Steps 1,3 | STANDS | CKL07 axioms 1-4 from (a),(b) only; no cycle (prelim l.712-719, 1011-1073, 1256-1287) |
| 5 | lem:moebius-vacuum; lem:cross-ratio(b); kernel bounds; c>=0; L_n via CKLW | STANDS | all re-derived (prelim l.10-110, 255-277, 743-802, 953-998); consequence in Sec. 5: M2 |
| 6 | lem:uni-cklw(a); lem:ext-indep; lem:HT-reduces; thm:c-linear; rem:additivity; cor:H1-finite; cor:B-finite | STANDS | universality l.95-128, 219-233, 290-337, 408-458, 496-519, 626-656; thm:B and eq:gB-value hold for every c>=0 |
| 7a | prop:network-global; thm:two-corner-uniform Step 2; lem:net-infimum(c); thm:kernel(d); eq:net-D1 | STANDS | networks l.935-993, 1019-1026, 839-863, 556-574, 420-436; sign + verified numerically |
| 7b | thm:network-c | STANDS WITH REPAIR | Step 3 (networks l.1148-1154) divides by c_k / needs c_k>0; def:net admits c=0 (M2) |
| 8 | thm:exact-upper(2); Sec. 6.3 passages; rem:km-recovery; conj:2d; rem:theta-numerics; rem:numerics | STANDS | optimality l.606-610, 796-883; outlook l.121-236; numbers match the cards digit by digit |
| 9 | F1 changes | STANDS | 7 refs fixed; one more leftover (M3); 20 renames spot-checked, two leftovers (M1, M5) |
| 10 | Global dependency order | STANDS | no cycle; 15 forward references, all to results proved from earlier material |

## (B) Findings (failures first)
No FAILS.

M2 [REPAIR] sec_networks.tex:1148-1154 — thm:network-c Step 3 — "let $\mathcal U\colon\HT^{(1)}\to\HT^{(2)}$ be the unitary of
Steps~1--4 of the proof of \cref{thm:c-linear}. It satisfies $\mathcal U\eta_c^{(1)}=(c_1/c_2)^{1/2}\eta_c^{(2)}$ ... gives
$\gB^{(1)}(\eta^{(1)}_{\rm tot})/c_1=\gB^{(2)}(\eta^{(2)}_{\rm tot})/c_2$" — that unitary is constructed in thm:c-linear only
after "we assume c_1,c_2>0" (universality l.418-420), and the displayed identity divides by c_k. def:net now allows c = 0
(prelim l.76-78), and thm:network-c is stated "for every conformal net of def:net". The theorem stays true for c = 0
(H_T = {0}, so eta_tot = 0 and both sides of the theorem vanish), but the proof does not say so. F1's OPEN item 1 ("no proof
assumes c > 0") missed this. Repair: replace the conclusion of Step 3 by "...gives $c_2\,\gB^{(1)}(\eta^{(1)}_{\rm tot})=
c_1\,\gB^{(2)}(\eta^{(2)}_{\rm tot})$. If $c_k=0$, then $\HT^{(k)}=\{0\}$ (proof of \cref{thm:c-linear}), so
$\eta^{(k)}_{\rm tot}=0$ and this identity holds trivially; otherwise $\mathcal U$ is defined as above." In Step 4 the
conclusion is unchanged (take N_2 = F_1^rho, c_2 = 1).

M1 [MINOR] sec_fermion.tex:849 — proof of lem:fer-Gamma — "and $c\ge C^{-1}$" — rename leftover (F1 F-3 item 4: lem:fer-HS
calls inf gamma' lambda_0, and c is the central charge). Repair: "and $\lambda_0\ge C^{-1}$".

M3 [MINOR] sec_networks.tex:224 — "A unitary $V$ commuting with $\Pp$ has an implementer $\Gamma(V)$ ... (\cref{def:fermion})"
— def:fermion defines second quantisation (prelim l.655-656) but does not give its existence; existence is item (i) of the
implementability paragraph (prelim l.664-671). This is an eighth leftover of the kind F1 corrected (F-2 item 6). Repair:
replace "(\cref{def:fermion})" by "(item (i) of the implementability paragraph in \cref{ss:pre-fermion})".

M4 [MINOR, strength; no error] sec_fermion.tex:1043-1058 vs sec_networks.tex:935-993 — thm:global-bound gives, for r >= 2, a
weaker bound on a smaller range than the manuscript proves elsewhere: prop:network-global with M = 1, y_1 = 0, zeta_1 = 1
(where Phi_net(s) = Phi(s)) gives Phi(zeta) <= -(r/2) log(1 - zeta^2/(6pi^2)) for 0 <= zeta < pi sqrt 6, every r. By
Bernoulli this is <= -(1/2) log(1 - 2 Phi_2 zeta^2) (R6/r6_constants.out C3). The range pi sqrt(6/r) comes from bounding
||V||_2^2 = r ||V_1||_2^2 instead of using det(1-V^*V) = det(1-V_1^*V_1)^r. The authors may restate thm:global-bound,
cor:cubic, prop:petz-not-optimal(3) and the intro accordingly; as stated they are correct.

M5 [MINOR, notation] sec_outlook.tex:103-105 — proof of thm:km(5) — "$\Phi(w):=\ip{\Delta^{-i\bar w}\chi}{x\Omega}$ ...
$\Psi(w):=\ip\chi{\sigma_w(x)\Omega}$" — the local functions collide with Phi of def:Phi (used in the same section,
l.157-178) and with Psi_s of Section 5 (guideline 3). Repair: rename them, e.g. $h_1(w)$, $h_2(w)$.

Card discrepancy (NEEDS ORCHESTRATOR; the manuscript is correct): card compression-not-optimal-exact-fidelity (status
numerical) still states "E_rec <= (1 - theta_fr) f2 z^2 (1+o(1))", which is stronger than what the proof gives when
theta_fr = 1, and "the explicit admissible HS direction G = R_a gives theta_fr >= 0.0143" without the caveat that 0.0143 is a
single tapered computation with no proved direction. thm:exact-upper(2) and rem:theta-numerics(1) state the correct weaker
forms.

## (C) Item details
### 1 (sec_fermion l.835-1073; sec_optimality l.34-71)
- Where r enters: only through the one-particle space h = L^2(R;C^r). W~_s, P_+, the kernel varkappa_s (lem:fer-HS,
  lem:fer-Gamma l.846-858) act as (scalar operator) (x) 1_{C^r}; C in lem:fer-Gamma is a generic constant, so the HS
  norms scale by r and no step uses r=1. thm:index-zero (l.1002-1020) and lem:group-bound (l.1022-1035) are abstract
  (any h, any group); re-derived: G_{s+t}=G_s+U_s^*G_tU_s; X_{s+t}=X_sX_t+P_+U_sP_-U_tP_+ (compact term);
  ||G_s||_2^2=2||V_s||_2^2 via equal singular values; ||C||_2^2=2||P_-CP_+||_2^2 (C=C^*, vanishing diagonal blocks). OK.
- U^h paragraph (l.1037-1042): recomputed d/ds(U^h_s)^*P_+U^h_s at 0 with generator -L+ih, L^*=-L:
  C = P_+(L-ih)-(L-ih)P_+ = G + i[h,P_+], P_-CP_+ = -P_-(L-ih)P_+. Matches the text (sign included). U^h_s f = W~_s f
  for f in h_I, s>=0 (h h_I = 0, W~_t h_I in h_I). OK.
- prop:uhlmann-ff (l.875-893): no r; needs ||V||<1, implied by ||V||_2^2 <= zeta^2 ||P_-(L-ih)P_+||_2^2 < 1. OK.
- prop:ff-infimum(1) (l.931-963): inf over finite-rank h on h_{I'} (all r components, mixing allowed) of
  (1/2)||P_-(L+ih)P_+||_2^2 = g_B/8 = r/(12 pi^2) via thm:three-faces and prop:gB-fermion (r enters only via g_B = 2r/(3pi^2)).
  Recomputed the identity -2 Im<xi, iota(P_- l P_+)> = -Tr(G l) (xi = -i iota(b)). With h -> -h: inf ||P_-(L-ih)P_+||_2^2
  = g_B/4 = r/(6 pi^2) = 2 Phi_2. OK.
- thm:global-bound (l.1043-1058): for zeta^2 * 2Phi_2 < 1 a minimising sequence of h is eventually admissible; the bound
  -1/2 log(1 - zeta^2 x) is continuous increasing in x, so the limit gives the claim. Range: 2Phi_2 zeta^2 < 1
  iff zeta < (2Phi_2)^{-1/2} = (r/(6pi^2))^{-1/2} = pi sqrt(6/r): exact (R6/r6_constants.out, items C1-C3). At the boundary
  the bound is +infinity (no claim). def:Phi (l.454-461) is defined for every r. cor:cubic (l.1060-1071): series bound
  re-derived; OK.
- MINOR (rename leftover, F1 F-3 item 4): sec_fermion l.849 "and $c\ge C^{-1}$" in the proof of lem:fer-Gamma still uses
  c for inf k~_s' (lem:fer-HS now calls it lambda_0; c is the central charge). Repair: "$\lambda_0\ge C^{-1}$".
- prop:petz-not-optimal(3) (sec_optimality l.46, proof l.70): r is the fixed number of components of F_r; Phi_2=c/(12pi^2),
  c=r; the statement is thm:global-bound at zeta=z. STANDS.
Verdict: STANDS (with the one-word MINOR above).

### 2 (sec_fermion l.335-369, 463-478; sec_prelim l.953-969, 718-726)
- lem:fer-HS bound |varkappa| <= 3 eta_2/(2 lambda_0): re-derived the sharper |varkappa| <= eta_2/lambda_0 (sec_prelim l.958-962
  proves exactly this: geometric mean and mean of gamma' both in [min,max] of gamma' on the segment, oscillation <= eta_2|d|),
  so the stated bound holds. Far field (l.359-365): identity and the factor 1/2 re-derived (|x-y| >= 2eta_0+1). Kernel vanishes
  for x,y outside K. Sign: P_+ kernel = 1/2 delta - (i/2pi) p.v.(x-y)^{-1} (from eq:pre-Pplus-kernel), hence
  P_+ - W^*P_+W has kernel +(i/2pi) varkappa. OK.
- Variable-radius excision (l.349-355): deformed set {|gamma(x)-gamma(y)|>eps} vs {|x-y|>eps/gamma'(x)}: for fixed x they differ
  in a set of measure O(eps^2) at distance >= c eps, integrand O(1/eps), so O(eps) per x, uniformly (gamma'' bounded); the
  symmetric excision of radius rho(x) <= eps/lambda_0 differs from the PV limit by <= 2||g'||_inf rho(x). Complete.
- Later uses need only boundedness: lem:fer-Gamma (|varkappa_s| <= C|s| on K x K_1: eta_2/lambda_0 <= C|s|), lem:pre-pushforward
  (uniform domination), lem:implementer (HS only). None uses continuity. OK.
- prop:monotone: configurations (l_A^(i),1,s) with l_A = zeta_i/(s-zeta_i) re-derived from zeta = l_A s/(l_A+l_BC) (l.436-439);
  k_s agrees on I^(1). Araki76 eq.(1.6) Case gamma read in refs/Araki76_PRIMS11.pdf (pdftotext l.59-67): "approximately finite
  (i.e. generated by an increasing net of finite dimensional subalgebras)" - matches eq:pre-relent-mono; sec_prelim l.721-726
  supplies the AF property of F_r(E) for open E. Faithfulness of omega o alpha_s: alpha_s iso onto F_r(I_s) + (RS). OK.
Verdict: both STAND.

### 3 (sec_prelim l.804-865; refs/LongoXu_1712.07283.pdf)
- LX p.10-11 (pdftotext l.463-490): Cayley unitary Uf(x)=pi^{-1/2}(x+i)^{-1}f(V(x)); "P f = 1/2 f + i/(2pi) int f(y)/(x-y)"
  and "(7) C(x,y) = 1/2 delta - i/(2pi) 1/(x-y)" - two different kernels are indeed printed; with our
  P_+ = 1/2 delta - (i/2pi) p.v. the first is P_-, (7) is P_+. Both cases handled; reflection R P_+ R = P_- correct.
  Robustness: whether LX's symbol convention is a^*a or aa^*, their state is omega_{P_+} or omega_{P_-}; both cases covered.
- Step 2: G(E1)+G(E2)-G(E1 u E2) re-derived = (1/6) log[(a2-a1)(b2-b1)/((a2-b1)(b2-a1))]; invariance under
  (a1,b1,a2,b2) -> (-b2,-a2,-b1,-a1) checked; the two MI values and their difference and the eps->0 limit re-derived
  (l_BC(l_A+l_B) - l_B(l_A+l_BC) = l_A l_C). Def. 3.17/Thm 3.18 p.21 verified (pdftotext l.1024-1040). OK.
- rem:LX-conjecture: Thm 4.1(3),(4),(6) pp.21-22, Thm 4.2(1) p.25 ("6r ln|b-a|" as extracted), "same for C" after Thm 4.2,
  Rem. 4.3 p.25 ("We conjecture that the above theorem is true for any rational conformal net, where r is replaced by the
  central charge") - all verified. Only gloss: Thm 4.2 says "subnet ... finite index" (the "graded" comes from 4.1(6)); and
  the CMI consequence is labelled "would give". Worded as what LX state. STANDS.
Verdict: STANDS.

### 4 (sec_prelim l.712-719, 1011-1073, 1244-1287; refs/CKL07_0705.3609.pdf)
- CKL07 pp.5-6 (pdftotext l.216-291): axioms 1 (strongly cont. unitary rep of Mob^(inf), covariance), 2 (positive energy),
  3 (unique invariant vector, cyclic for the join), grading = involutive gauge automorphism, 4 (graded locality, disjoint
  intervals). Thm 1 p.7: RS for each A(I). Thm 2(i) p.7: Delta_I^{it} = U(Lambda_I(-2 pi t)). Each axiom is supplied by
  prop:fermion-net(a),(b) exactly as listed in prop:fermion-BW Step 1 (l.1257-1263).
- Dependency order (written out): Derez Thm 28 (irreducibility) + lem:moebius-vacuum + lem:pre-restricted + lem:pre-Theta
  -> prop:fermion-net(a),(b),(e) [cyclicity for the JOIN only, by irreducibility, l.1048-1051] -> prop:fermion-BW Step 1
  (verification only) -> CKL07 Thm 1 -> RS paragraph (l.712-719) -> prop:fermion-BW Step 3 (l.1280) and the "graded conformal
  net" sentence (l.1031). grep of l.720-1243 for cyclic/separating/modular/Reeh: only irreducibility-based uses (l.821, 928,
  1050). prop:fermion-net(c),(d) do not use RS. No cycle. eq:pre-twisted-duality (BJL Thm 7.1) precedes and is independent.
Verdict: STANDS.

### 5 (sec_prelim l.10-110, 225-277, 743-802, 933-998)
- lem:moebius-vacuum(a): product rule, factorisation M = T(a/c) Sigma diag(c,1/c) T(d/c), Fourier transforms of g_w,
  W~_Sigma g_w = w^{-1} g_{-1/w}, density of {g_w} all re-derived. (b) half-lines: a/c = mu(inf) not in mu(K), mu(K) an interval
  of R. OK.
- lem:cross-ratio(b) for s>0 and the s=0 continuity remark: algebra re-derived. OK.
- Kernel bounds (l.953-969): (i) eta_2/lambda_0, (ii), (iii), antisymmetry re-derived; lem:pre-pushforward domination uniform in n
  (limit gamma has the same Lipschitz constant). OK.
- c >= 0 (l.76-78): [L_2,L_{-2}] = 4L_0 + c/2, L_2 Omega = 0 (lem:TT-norm(a), proof independent of c): OK.
- L_n via CKLW Thm 3.4 p.19 (pdftotext CKLW l.861-873): the theorem is for the universal cover of Diff+(S^1); a projective rep of
  Diff+(S^1) composed with the covering map is one, and H_fin is dense since L_0 has pure point spectrum (U is a rep of PSL(2,R)).
  Uniqueness: "one-to-one after restricting to ... H_fin = V". OK.
- Later uses of c>0: thm:c-linear treats c_k=0 (sec_universality l.418-420). BUT thm:network-c Step 3 (sec_networks
  l.1148-1154) still divides by c_k and uses the unitary of thm:c-linear Steps 1-4, which exists only for c_1,c_2>0:
  "\cref{thm:three-faces} gives $\gB^{(1)}(\eta^{(1)}_{\rm tot})/c_1=\gB^{(2)}(\eta^{(2)}_{\rm tot})/c_2$". With def:net now
  admitting c=0 this step is undefined for c=0 (the theorem is still true: H_T={0}, eta_tot=0). See finding M2.
Verdict: items STAND; consequence in Sec. 5 needs REPAIR (M2).
### 6 (sec_universality.tex)
- lem:uni-cklw(a) (l.95-117): CKLW Thm 3.4 p.19 read (universal cover; uniqueness for V = H_fin); eq.(25) p.18 gives
  Ad U(Exp F) = Ad e^{iT(F)}; the scalar argument is correct. STANDS.
- lem:ext-indep (l.219-233): K with closure in I is bounded with max K < l_BC; K^f_s in K u (0, max K] is compact in I, inside
  the interior of {f=f'}; lem:uni-local + additivity (CDIT (8)). STANDS.
- lem:HT-reduces (l.290-337): lift argument phi_0 -> -phi_0(-.) preserves C^k norms; tilde U satisfies def:net(6) on A(K_1)
  via CKLW (30),(31); irreducibility CKLW p.5 l.165-166 ("irreducible iff Omega unique U-invariant") read; Thm 6.10 then
  identifies tilde U = U modulo phases. upsilon = 0 argument correct. STANDS (CKLW Thm 6.10 not re-read; R3 read it).
- thm:c-linear (l.408-458): c_k = 0 handled before Step 1: Step 1's Gram identity <L_{-n}Omega, L_{-m}Omega> =
  (c/12)(n^3-n)delta_{nm} holds for every c, so c_k = 0 gives H_T = {0}, eta_c = 0 by (H2'), g_B = 0; both sides vanish.
  For c_1,c_2>0 Steps 2-5 unchanged. No division by c remains in thm:c-linear. STANDS.
- thm:B / eq:gB-value (l.460-488): thm:c-linear with N_2 = F_1^rho (c_2 = 1) gives 1 * g_B = c * 2/(3pi^2) for every c >= 0,
  including c = 0. Follows for every net of def:net. STANDS.
- rem:additivity (l.496-519): proved: (1)-(4) factorwise, (5) via E_0^(k) = C Omega_k (CKLW Sec.3.3 item (6) p.20, read:
  "A is irreducible iff Ker(L_0) = C Omega"), (6) on elementary tensors then by weak continuity; ASSUMED (stated as "If it
  is moreover strongly continuous"): strong continuity of the projective tensor representation. c = c_1+c_2 derivation
  re-derived (F = cos 2alpha: ||T(F)Omega||^2 = (c/12)*6*(1/4) = c/8). Conditional wording correct. STANDS.
- cor:H1-finite (l.626-639): Ad e^{isT(f)} = Ad U(mu_A)^* o Ad e^{i zeta T(f^)} o Ad U(mu_A) re-derived from the
  covariance step; mu_A o mu_s o mu_A^{-1} = mu_zeta verified algebraically (fixed point 0, derivative 1, image of l_BC) and
  numerically for s of both signs (R6/r6_kernel.out, M1, 9 points, tol 1e-12). (H1) for f^ in E holds for every real
  zeta. STANDS.
- cor:B-finite (l.641-656): from thm:moebius-general(c) (s >= 0 for all f; all s for f^flat) and thm:B (two-sided). STANDS.
Verdict: all STAND.

### 7 (sec_networks.tex)
- prop:network-global (l.935-993): hypothesis now 2 s^2 zeta_Sigma^2/(12pi^2) < 1, i.e. s zeta_Sigma < pi sqrt 6, for EVERY r
  (bound per component, det(1-V^*V) = det(1-V_1^*V_1)^r). Checked: form identity for X = -L+ih' gives C_X = C + i[P_-,h'],
  b_X = b + i P_- h' P_+ = -P_-(L - ih')P_+ (consistent with thm:global-bound's C); lem:net-duhamel(a) applies (core D(X),
  e^{sigma X}D(X) = D(X)) and gives the S_2-derivative two-sided, i.e. the hypothesis of thm:index-zero; Step 2 subadditivity
  of off-diagonal HS norms for unitaries re-derived; Step 3: inf ||(b_X)_1||_2^2 = 2/(12pi^2) (lem:net-infimum(c), r=1).
  The bound is on the exact quantity Phi_net (-log F), for all s in the stated range. STANDS.
  Observation (MINOR, strength): at M = 1, y_1 = 0, zeta_1 = 1, Phi_net(s) = Phi(s), so the manuscript itself proves
  Phi(zeta) <= -(r/2) log(1 - zeta^2/(6pi^2)) for zeta < pi sqrt 6 and every r, which is <= the bound of thm:global-bound and
  has a larger range for r >= 2 (Bernoulli (1-x)^r >= 1-rx; R6/r6_constants.out C3). thm:global-bound is correct but weaker
  than available.
- thm:two-corner-uniform Step 2 (l.1019-1026): cites lem:group-bound with the hypothesis verified as in prop:network-global.
  STANDS.
- lem:net-infimum(c) (l.839-863): V_l commutes with P_+, maps h_(1,inf) onto h_{I'}, conjugates W~_sigma (f_c scales as
  l f(x/l), so the flows are conjugate with the same sigma), hence b; HS norms invariant. r-component bound r * 2/(12pi^2)
  correct. STANDS.
- thm:network-c (l.1114-1174): U(s) for s in R; Step 1 two-sided ((H2) two-sided); Step 2 hypotheses of
  thm:second-variation for every s_0; restriction to s>=0 only where xi_s represents omega_s. STANDS WITH REPAIR (M2): Step 3
  (l.1148-1154) uses the unitary of thm:c-linear Steps 1-4 and the identity g_B^(1)(eta^(1))/c_1 = g_B^(2)(eta^(2))/c_2, which
  presuppose c_1, c_2 > 0; def:net now admits c = 0. The restricted remark after the proof (l.1176-1188) is accurate.
- thm:kernel(d) (l.556-574): e^{-a_n y} <= e^{-3y/2}, equality n=1, strict n>=2 (y>0); sum_{n>=1}(a_n^2-1)^{-1} = 4/3;
  domination (4/3)a_n e^{-a_n eps}; derivative inequality verified numerically at 5 points (K3). (c) constants:
  (8/3)/(24pi^2) = 1/(9pi^2) and w(4-w^2)/(36pi^2), |.| <= w^3/(36pi^2), verified (K0, K2). Closed form, series and Fourier
  representation agree (K1, 30 digits / 1e-12). STANDS.
- eq:net-D1 sign +: identical to eq:fer-kernel with kappa_+ = v, kappa_- = u; frame M = F V at l_BC = 1 and M V_l = F V
  re-derived. Independent check (R6/r6_kernel.out D1, S1): (i) first-order kernel of Q_I - Q~_zeta derived directly from the
  P_+ kernel (1/2pi i)(x-y-i0)^{-1} equals (i/2pi)(-xy)/(y-x)^2 (tol 1e-5); (ii) the 2D Fourier transform of K of lem:fer-D1(1),
  both blocks, computed by quadrature equals eq:fer-kernel at 4 points to < 3e-17 (tol 1e-6), imaginary part 0. STANDS.
Verdict: STAND except thm:network-c (REPAIR, M2).

### 8 (sec_optimality.tex l.590-883; sec_outlook.tex l.118-236)
- thm:exact-upper(2) (l.800, proof l.827-834): limsup <= (1/2)min_lambda||u - lambda v_G||^2 for each G, then inf over G gives
  (1-theta_fr)Phi_2; the no-G case uses thm:A. (3): Re Tr(u^* v_G) = -Tr(EuE G) re-derived (E(u+u^*)E = 0, EuE skew).
  Direction ledger: Phi_opt <= exact error of the channel alpha^U (upper bound, exact quantity); the compression's error has
  the two-sided limit Phi_2 (thm:A); hence "not optimal at second order if EuE != 0" (intro l.221) has the right direction.
  STANDS.
- l.606-610 (what Sec. 6.3 proves): accurate. rem:km-recovery (outlook l.121-134) and the paragraph after conj:s2
  (l.147-154): conditional on two named missing steps; no unproved claim. STAND.
- conj:2d (l.164-180): all objects defined (B(X), omega_2, Phi_A via thm:B, rotated Petz map of B(B) in B(BC), existence of the
  recovered state included), quantifiers explicit, sigma fixed once for all pairs; for A = A-bar the sign drops out. Well posed.
- rem:theta-numerics vs cards theta-value and compression-not-optimal-exact-fidelity: 0.384 +- 0.003, 0.616 +- 0.003, five
  families, largest taper-free finite-mesh value 0.3789 (card: 0.37893), tolerance 1e-4 chosen after the data, 0.3781-0.3810 at
  1e-3 for three families, 0.300 with taper, no closed form: all digit-for-digit on the cards. 0.0143: on the card; the
  manuscript's wording is weaker than the card (correct direction). STANDS.
- rem:numerics vs cards boson-check, conj-s2, two-branch-law-lattice: 0.00844(2), 0.083(2), 0.0810-0.0824, 0.0782-0.0785 (boson);
  0.0837(5) covering 0.08337 and 0.08410 (conj-s2 Notes); exponents 1.986/1.912/1.635/1.151 vs VWZ 2.0/1.9/1.7/1.2, 72 sites,
  ball arithmetic (card); the window eta <= 0.1 is not on the card but is the column header of
  numerics/lattice/petz_lattice.out [3] l.287. STANDS.
- Card discrepancy (for the orchestrator; not a manuscript error): compression-not-optimal-exact-fidelity (status numerical)
  still states "E_rec <= (1 - theta_fr) f2 z^2 (1+o(1))", the form that is stronger than the proof when theta_fr = 1
  (R5 B1), and "G = R_a gives theta_fr >= 0.0143" without the taper caveat.
Verdict: all STAND.

### 9 (F1 changes)
- The seven def:fermion cross-references now point to existing text: sec_fermion l.124 (RS paragraph), l.388 (items
  (i),(ii)), l.836 (rem:pre-fermion-c defines Lie f), l.867 (item (iii)), l.889 (item (i)); sec_networks l.709; sec_optimality
  l.750. Verified against sec_prelim l.593-726 (def:fermion ends at l.657). OK.
- One leftover of the same kind (MINOR M3): sec_networks l.224 "has an implementer $\Gamma(V)$ ... (\cref{def:fermion})";
  def:fermion only defines a second quantisation (l.655-656); existence is item (i) of the implementability paragraph
  (l.664-671).
- Renames spot-checked (20 sites): v in lem:pre-fid-props(b) (l.333-335); chi in thm:km(5) (outlook l.103-108); varkappa_gamma,
  eta_0/eta_1/eta_2, lambda_0 (prelim l.953-969, fermion l.342-365); beta_s (prelim l.1205); sans-serif a,b,c,d,c_0
  (networks l.111-141); frak G (networks l.658-672); calligraphic X,Y (optimality l.253, 335); P sf R_z P (l.745-766);
  sf L_u (l.838-841); X in prop:upper-B proof (universality l.268-270); p_U,q_U (fermion l.867); m_0,m_1 (l.213-218); cl (l.503);
  q_A, mu_A, upsilon, C_L (universality); hat b (networks l.1010); d_n (l.533-551). No rename changed a formula's meaning.
  Leftovers: M1 (fermion l.849 "c >= C^{-1}"); M5 (outlook l.103-105: local functions Phi(w), Psi(w) in the proof of
  thm:km(5) collide with Phi of def:Phi and with Psi_s of Sec. 5; guideline 3).
- OPEN items: (1) "no proof assumes c > 0" is not accurate: thm:network-c Step 3 does (M2). (2) Lambda_K local: agreed MINOR.
  (3) "a tolerance chosen after the data were known" is on the card theta-value; a factual description of method. OK.

### 10 Global dependency order (labels; -> = "is used by")
Literature/definitions: CDIT def, CW Sec.4, CKLW Thm 3.4/6.10, BGL, Borchers, Derez Thm 28/31/43, PS, BJL Thm 7.1, CKL07
Thm 1/2, Araki76, LX, Teschl, Sion -> def:net, def:geometry, def:fidelity, def:relent, def:bures, def:fermion.
Sec. 2: lem:TT-norm, lem:cross-ratio, lem:pre-fid-props, thm:three-faces, thm:second-variation; lem:moebius-vacuum,
lem:pre-Theta, lem:pre-restricted -> prop:fermion-net(a),(b),(e) -> [CKL07 Thm 1] RS paragraph -> prop:fermion-BW;
lem:pre-pushforward (uses lem:fer-HS, which uses only eq:pre-Pplus-kernel) -> prop:fermion-net(c),(d);
prop:fermion-stress, lem:fermion-first-order (use lem:fer-flow, lem:implementer of Sec. 3, which use only Sec. 2 items up to
l.726). lem:uni-cklw (Sec. 4) is cited in Sec. 2 l.70 for the definition of L_n; its proof uses CKLW/CW only.
Sec. 3: thm:normal (RS, PS); lem:fer-HS -> lem:implementer -> lem:moebius-ff -> def:Phi -> prop:monotone (Araki76);
prop:gB-fermion (lem:fer-D1, lem:fer-modular) -> thm:lower-A; lem:fer-Gamma, thm:overlap, prop:uhlmann-ff, lem:fer-wick
(twisted duality) -> prop:ff-infimum(1) (thm:three-faces) -> thm:A -> prop:ff-infimum(2) (thm:second-variation);
thm:index-zero -> lem:group-bound -> thm:global-bound (prop:uhlmann-ff, prop:ff-infimum(1)) -> cor:cubic.
Sec. 4: thm:regularity -> thm:implementation (lem:uni-cklw, lem:uni-local) -> lem:ext-indep, prop:lower-B/upper-B;
lem:HT-reduces (BW) -> thm:c-linear -> thm:B (prop:fermion-net, prop:fermion-stress(d), prop:ff-infimum(2)) ->
thm:moebius-general -> cor:H1-finite, cor:B-finite.
Sec. 5: thm:kernel (prop:gB-fermion, lem:fer-D1) -> lem:net-infimum (prop:ff-infimum(1)) -> thm:network-ff;
prop:network-global (lem:net-duhamel, thm:index-zero, lem:group-bound, thm:overlap); thm:two-corner-uniform -> cor:vwz;
thm:network-c (thm:implementation, thm:second-variation, thm:c-linear Steps 1-4, prop:fermion-BW, thm:network-ff).
Sec. 6-7: prop:petz-not-optimal (thm:normal, prop:petz-borchers, prop:monotone, thm:A, thm:global-bound); thm:two-chirality;
thm:all-channel (Sion); thm:UH -> thm:exact-upper (thm:A, prop:one-particle, lem:fer-Gamma); thm:km.
Every forward cross-section reference (15, listed by script: sec_prelim l.70, 954, 997, 1031, 1100, 1157-1291) points to a
result whose proof uses only material before the citing point; prop:fermion-BW l.1286 cites prop:petz-borchers(2) only as a
consistency remark. No cycle found.

## (D) Numbers recomputed (R6/)
- R6/r6_constants.py -> r6_constants.out (mpmath 30 digits; tolerances 1e-25 closed forms, 1e-12 quadrature): pi sqrt(6/r)
  = 7.6952989809711845733 (r=1), 5.4413980927026535518 (2), 4.4428829381583662470 (3), 3.8476494904855922866 (4); boundary
  2 Phi_2 zeta^2 = 1 exactly; g_B/4 = 2 Phi_2; network-global vs global-bound (C3); Lambda(0) = 1/(12pi^2), sum d_n = 2,
  sum 1/(a_n^2-1) = 4/3, 1/(9pi^2), Khat(0) = 1/(48pi); closed form = series = Fourier integral at y = 0.1, 0.5, 1, 3, 10;
  bounds of thm:kernel(c),(d); eq:net-Vint at a = 0.7, 2; int tanh(u/2)/(u(u^2+4pi^2)) = 1/pi^2. All pass. One diagnostic:
  the first run's Fourier check failed (|diff| up to 2e-7) because plain mp.quad mishandles the oscillatory tail; with
  mp.quadosc all agree to < 1e-30. The failure was in my quadrature, not in the manuscript.
- R6/r6_kernel.py -> r6_kernel.out (numpy/scipy): eq:fer-kernel = eq:net-D1 (sign +) from the direct 2D Fourier transform of K
  (4 points, < 3e-17); first-order defect sign from the P_+ kernel (3 points); mu_A mu_s mu_A^{-1} = mu_zeta (9 points);
  |varkappa| <= eta_2/lambda_0 on a sample gamma. All pass.
Reproduce: PYTHON=<venv>/bin/python; $PYTHON rigor/council/paper_2026-12-07/R6/r6_constants.py; same for r6_kernel.py.

## (E) Not checked, and why
- Unchanged proofs outside the ten items (e.g. prop:fermion-net(c),(d), thm:two-corner-uniform Steps 3-4, thm:UH, thm:km):
  out of scope; refereed in round 1.
- CKLW Thm 6.10 p.54, BGL, Borchers, Derez, PS, BJL locators: not re-read (round-1 referees did); CKLW Thm 3.4 and Sec.3.3(6),
  CKL07 axioms/Thm 1/Thm 2, LX pp.9-25, Araki76 (1.6) were re-read from the PDFs.
- Numerical values in remarks: checked against cards and petz_lattice.out only; no long job rerun.
- The analytic steps of lem:fer-D1(2) were checked numerically at 4 points, not line by line.

## Second re-review (after F2's fixes; build_R6, 114 pages)

### S1 lem:Phi-additive (sec_fermion l.1004-1028): STANDS
- Sequence of subspaces: thm:qf-fidelity(2) (l.532-536) allows ANY increasing finite-dimensional h_n with dense union in
  h_K, K an open interval. h_n = h^1_n (x) C^r is increasing with dense union in h^1_I (x) C^r = h_I (finite sums of simple
  tensors are dense). K = I: def:Phi (l.456-460) lets one take a finite configuration, where I is an open interval, and the
  lemma fixes one configuration for every r, so the same I serves both r and r = 1; configuration independence is
  lem:moebius-ff, cited in def:Phi.
- Block structure: the P+ kernel (eq:pre-Pplus-kernel) is (scalar kernel) x 1_r, and E_I and the half-density push-forward act
  componentwise. Hence Q_I = Q^1_I (x) 1 and Q~_s = Q~^1_s (x) 1, the compressions are Q^1_i (x) 1 because E_n = E^1_n (x) 1, and
  the G_i and G_1^{1/2}G_2G_1^{1/2} are Y (x) 1 by the functional calculus. The expression factorises exactly (multiplicity r).
- Faithfulness: the lemma cites the proof of thm:linear-bound (l.560-561: Omega separating for F_r(I) and F_r(I_s), alpha_s
  normal), and that argument holds for every r, including r = 1.
- Limit: by thm:qf-fidelity(2), -log F of the states on F_r(I), i.e. Phi(zeta) itself, is the monotone limit along h_n.
  No extra interchange is needed: one limit is r times the other termwise.
- Numerical (R6/r6_second.py, .out; TOL = 1e-9 fixed in the header):
  - Fock-space Tr|rho^1/2 sigma^1/2| (Jordan-Wigner, d = 2, 3) equals the thm:qf-fidelity(1) formula, max dev 1.7e-15;
  - Q (x) 1_r for r = 2, 3 gives exactly r times the one-block value, both on Fock space (dim up to 2^9) and in the formula,
    max dev 9.1e-15;
  - compressions along nested h^1_n (x) C^r, n = 1..6, d = 6, equal r times the r = 1 value (max dev 1.1e-14), and the
    one-block value is nondecreasing in n.
  ALL PASS.
- MINOR: "used for every r" relies on the configuration (interval I, map k_s) not depending on r. It does not, but the
  lemma could say so in four words ("the geometric data do not depend on r").
- KB: the lemma is a new result with no card (F2 OPEN 8); it is refereed here only as part of the manuscript.

### S2 thm:global-bound and its quotations: STANDS
- Proof (sec_fermion l.1078-1087): reduces to r = 1 by lem:Phi-additive. At r = 1: Phi2 = 1/(12 pi^2),
  g_B/4 = 1/(6 pi^2) = 2 Phi2, and (2 Phi2)^{-1/2} = pi sqrt6. The rest is the round-1 argument at r = 1, which I checked
  there (thm:index-zero, lem:group-bound, prop:uhlmann-ff, prop:ff-infimum(1)). The bound is r times the r = 1 bound: correct.
- cor:cubic (l.1089-1101): with x = zeta^2/(6 pi^2), -(r/2)log(1-x) <= rx/2 + r x^2/(4(1-x)), rx/2 = Phi2 zeta^2 and
  r x^2/4 = Phi2^2 zeta^4/r. All three checked symbolically and at 20 points (R6/r6_second_bound.py, .out, TOL = 1e-25).
- prop:petz-not-optimal(3) (sec_optimality l.44, proof l.68) and sec_intro l.95-105 quote the same bound and range, and
  cite lem:Phi-additive for the reduction. They agree word for word with the theorem.
- Sentence after prop:network-global (sec_networks l.995-997): the network bound
  -(r/2)log(1 - s^2 zeta_Sigma^2/(6 pi^2)) (Step 3, l.982-993; 2/(12 pi^2) = 1/(6 pi^2)) with zeta_Sigma = 1, s = zeta, is
  the same function on the same range zeta < pi sqrt6. The identification is correct. The two proofs are independent: the
  network one uses det(1-V_1^*V_1)^{r/2} directly and no lem:Phi-additive.
- Direction: new <= old wherever the old form is defined, because (1-x)^r >= 1 - rx (Bernoulli), with equality at r = 1.
  The range grows from pi sqrt(6/r) to pi sqrt6.
  - Example, r = 3, zeta = 3: 0.247280 (new) vs 0.304353 (old).
  - At r = 8, zeta = 3 the old form is undefined; the new one is 0.659413.
  So the theorem is a strict improvement for r >= 2.
- M4 of my first report (the strength of thm:global-bound) is resolved.
### S3 kernel bound |kappa| <= eta_2/lambda_0: STANDS
- Re-derivation (lem:fer-HS proof, sec_fermion l.341-349): with d = x-y,
  kappa = ((gamma'(x)gamma'(y))^{1/2} - mbar)/(mbar d), where mbar = int_0^1 gamma'(y+td)dt >= lambda_0.
  - Both the geometric mean and mbar lie in [min, max] of gamma' on the segment.
  - gamma' is Lipschitz with constant ess sup|gamma''| = eta_2, so max - min <= eta_2|d|.
  - Hence |kappa| <= eta_2|d|/(lambda_0|d|) = eta_2/lambda_0.
  The constant is right. The old 2 eta_2/lambda_0 was valid but not sharp.
- Sign: the P+ kernel 1/2 delta - (i/2pi) pv(x-y)^{-1} gives P+ - W*P+W = +(i/2pi) kappa, consistent with the round-1 check in
  R6/r6_kernel.out. The far-field bound (iii) needs |x-y| >= 2 eta_0 + 1, and y not in K_1 guarantees it.
- Section 2 (sec_prelim l.962-969) restates (i)-(iii) with the same constants and cites "lem:fer-HS and its proof, which uses
  only eq:pre-Pplus-kernel".
- Circularity: the proof of lem:fer-HS (sec_fermion l.340-374) cites only eq:pre-Pplus-kernel (sec_prelim l.608, in
  def:fermion) and the push-forward of def:fermion. Neither lem:pre-pushforward nor anything after sec_prelim l.962 is used.
  No cycle.

### S4 c = 0: STANDS
- lem:TT-norm(d) (sec_prelim l.211-231): the Sobolev approximation now runs through the net-independent identity
  int p^3|g^|^2 = 4 pi^2 sum (n^3-n)|G_n|^2. This is (b) = (c) with the factor c removed:
  c/12 * 48 pi^2/c = 4 pi^2, i.e. the factor is cancelled before any division. Then (b) is applied, and there is no
  division by c.
- thm:network-c Step 3 (sec_networks l.1150-1160):
  - c_k = 0 gives eta_c^(k) = 0, hence eta_tot^(k) = 0 and both sides of c_2 g^(1) = c_1 g^(2) vanish;
  - otherwise c_1, c_2 > 0 and (c_1/c_2)^{1/2} is defined.
  This closes M2 of my first report.
- sec_intro l.174 "c Lambda(0) = Phi2": with Lambda(0) = g_Q/c defined for the fermion (c = r >= 1, sec_networks l.478), this
  is a multiplication. Correct.
- After thm:B (sec_universality l.486-487): "g_B is c times a number ... one model with c > 0 ... fixes this number" is
  correct. The c = 0 case is covered by thm:c-linear (l.416).
- Grep (all sec_*.tex and abstract.tex) for "/c", "c^{-1}", "c>0", "\frac{..}{c}", "c^{1/2}":
  - every remaining division by c sits where c > 0 is assumed (sec_universality l.416, 429-453; sec_networks l.1154-1158),
    is c = r >= 1 (sec_networks l.478), or is a Moebius coefficient (sans-serif c, sec_prelim l.778-794,
    sec_networks l.111);
  - "g_B/c ... with c > 0" (sec_intro l.134, sec_universality l.407) is explicitly restricted.
  No uncovered case.
- MINOR: sec_universality l.488 "the same in every net up to the factor c^{1/2}" is literally true for c = 0 (both are zero),
  so no repair is needed.
### S5 F2's renames: STANDS (two MINOR)
Six serious cases (M8 a-f):
- (a) frak V_O: sec_fermion l.907-957, 8 occurrences, all the closed real subspace; frak V is used nowhere else.
- (b) lem:fer-wick (l.909-931): X, X', X_k are operators and X_0 is in F_r(I')_sa. The old b is gone from the lemma, so b is
  again only the Fock annihilator of sec_prelim l.644-645 (used at l.917 in that sense). Correct.
- (c) sec_optimality l.74-122: sans-serif K = complex conjugation, with K P+ K = P-. The remaining C's (l.611-638:
  C_0 = -frak G and the C of thm:index-zero) are the generator, so the old clash is gone.
- (d) thm:all-channel (l.503-545): the index is j throughout (n_j, tau_j, f_j, sum_{j,q}); r = 1 is the component number
  only.
- (e) frak H := S_2(Ph, P^perp h) at sec_optimality l.612, 619, 627, 666, used nowhere else. Fock space cH is kept. (F2's notes
  name it \mathfrak H.)
- (f) sec_outlook l.79-109: nu_s is the spectral measure, g_1 = g_2 by the identity theorem, and sigma_w is now only the
  modular flow. M5 of my first report is resolved.

Further occurrences checked (more than ten):
- f^mu and I^mu: sec_universality l.566-616, 648.
- sans-serif F: sec_fermion l.663-781 and sec_networks l.424-426. (F g)(kappa) = (2pi)^{-1} int e^{-i kappa tau/2pi} g dtau
  is unitary; I checked the normalisation by substituting u = tau/2pi.
- cal U in thm:c-linear Steps 2-5 (sec_universality l.428-453) and thm:network-c Step 3 (sec_networks l.1154-1158): the
  same object, cited consistently.
- eta_{\mathrm c}: no plain eta_c remains (grep).
- lem:fer-sinh: lambda, with no stray omega in l.667-690. The identity int_0^infty sin(lambda t)/sinh t dt = (pi/2)tanh(pi
  lambda/2) is correct.
- lem:uni-local (l.130-136): f, g, with no stray f'.
- Klein = Upsilon (macros.tex l.31): used in lem:fer-wick l.928-931.
- cal F: still the graded net in sec_universality l.339-356. A different font from the Fourier sans-serif F and from the
  circle function F; no collision.
- Psi: the UCP map in sec_optimality l.350 and the canonical composite in sec_networks l.592-611. Different sections, each
  defined locally.
I found no changed formula meaning and no new collision.

Cross ratio vs four-point ratio is consistent:
- "four-point ratio" occurs only at sec_prelim l.266 (the definition) and sec_intro l.11 ("1+z is the four-point ratio");
- zeta-cr is "the cross ratio" everywhere else (sec_prelim l.243; sec_optimality l.22, 150, 504, 607, 716, 844-845;
  sec_outlook l.167; abstract l.2; sec_intro l.10, 265).

MINOR (lem:fer-wick):
- n means two things in one proof: the word length (l.917 "a word of length n") and the finite-rank operator
  (l.923 "l = 1/2(n+n^*)").
- X_0 (the element of F_r(I')) sits next to the Kaplansky sequence X_k, and reads like its 0th term.
- Suggested repair: rename the finite-rank operator m and X_0 to Y.
### S6 g_Q defined twice (F2 OPEN 1): the definitions AGREE; one sentence closes the item (STANDS WITH REPAIR, notational)

The two definitions:
- (N) sec_networks l.404-406: g_Q(X) = (r/4) Re iint |X(k,k')|^2/nu, for hermitian HS X with iint |X|^2/nu < infinity,
  where X(k,k') is the modular kernel.
- (O) sec_optimality l.495-496: g_Q(delta) = sup_{tau in T} (Tr tau delta)^2/(8V(tau)), with
  V(tau) = Tr(tau Q tau(1-Q)), r = 1 (the section works in F_1(I)), for any bounded self-adjoint delta, with values in
  [0, infinity].

Claim: for r = 1 and every hermitian HS delta with iint |delta|^2/nu < infinity, (O) = (N). For every other bounded
self-adjoint delta, (O) = +infinity, so (O) is the extension of (N) by +infinity.

Proof:
1. For tau in T and t in R, max_t [2t Tr(tau delta) - t^2 V(tau)] = (Tr tau delta)^2/V(tau), because V(tau) > 0 for
   tau != 0 (sec_optimality l.499-501). T is closed under real scaling, so
   sup_{tau != 0} (Tr tau delta)^2/V(tau) = sup_{tau in T} [2 Tr(delta tau) - V(tau)].
2. By lem:net-legendre (sec_networks l.773-784, with r = 1, A = delta), the right side is 8 g_Q^(N)(delta).
   Dividing by 8 gives (O) = (N).
3. Other delta:
   - if delta is HS with iint |delta|^2/nu = infinity, the truncations used in the proof of lem:net-legendre give values
     that tend to infinity;
   - if delta is not HS, take tau_n = P_n delta P_n with finite-rank P_n increasing strongly to 1. Then
     Tr(tau_n delta) = ||P_n delta P_n||_2^2 and V(tau_n) = ||Q^{1/2} tau_n (1-Q)^{1/2}||_2^2 <= ||tau_n||_2^2, so the
     ratio is at least ||P_n delta P_n||_2^2/8, which tends to infinity.
   Steps 1-2 are exact; step 3 is a sketch, which is enough for the remark below.

Numerical check (R6/r6_gQ.py, .out; relative TOL = 1e-10 fixed in the header):
- (O) is computed by brute force: the Gram matrix of V on a basis of hermitian matrices, giving b^T M^{-1} b/8, with no
  eigenbasis. (N) is computed in the eigenbasis of a generic non-diagonal Q.
- They agree to relative 3.6e-15 at n = 2, 3, 5.
- For Q (x) 1_r, delta (x) 1_r with r = 2, 3, (O) over ALL hermitian tau on C^{nr} equals (r/4) sum |X|^2/nu (rel 2.6e-15).
  So the factor r in (N) is consistent with (O).
- A random search of 2e4 tau stays below (O).
ALL PASS.

Which statements use which:
- (O) is used only in sec_optimality: thm:all-channel(3) (l.519), its proof (l.590-594) and the remark after it
  (l.598-600, "g_Q of the compression defect").
- (N) is used only in sec_networks: l.478 (Lambda), lem:net-legendre, l.732-1020 (thm:network-law, prop:network-global
  Step 3, thm:two-corner-uniform).
- No statement combines the two. sec_intro, sec_outlook, sec_universality and sec_fermion do not use g_Q.
- sec_networks precedes sec_optimality (main.tex l.47-48), so the forward citation needed below is a backward one.
- No statement needs restricting.

Text that closes the item (to insert after "...\in[0,\infty]." in sec_optimality l.496):
  "If $\delta$ is Hilbert--Schmidt and its modular kernel satisfies $\iint\abs\delta^2/\nu<\infty$, this is
  \eqref{eq:net-gQ} with $r=1$: replacing $\tau$ by $t\tau$ and maximising over $t\in\RR$ gives
  $\sup_{\tau\ne0}(\Tr\tau\delta)^2/V(\tau)=\sup_\tau[2\Tr(\delta\tau)-V(\tau)]$, which is $8\gQ(\delta)$ by
  \cref{lem:net-legendre}. Otherwise the supremum is $+\infty$."
  If the "Otherwise" sentence is wanted with a proof, add step 3 above. Without it, write "For such $\delta$ the two
  definitions agree."
### S7 numerical remarks: rem:theta-numerics(2) STANDS WITH REPAIR; rem:numerics(1) STANDS WITH REPAIR (MINOR)

rem:theta-numerics(2) (sec_optimality l.861-874), checked against card theta-value, F3_RESULTS.md and
theta_three_fits.out. The following match digit for digit: 0.384 +- 0.003; 0.616 +- 0.003; five families; largest
taper-free finite-mesh value 0.3789 (card: 0.37893, circle Galerkin L = 2048); linear fit admissible at 1e-3 for three
families with 0.3781-0.3810 (out: C 0.37812, C' 0.37865, A 0.38046 raw / 0.38101 ycorr); 0.300 taper-suppressed, no
direction. Three problems:
- [REPAIR] l.866-868 "only h^p has residuals within 1e-4 ...; with it the five families extrapolate to 0.3835--0.3847" joins
  two different computations:
  - the h^p fits of numerics/optimality_all/theta_three_fits.out (SUMMARY lines) give 0.38388-0.38445 (raw) and
    0.38393-0.38436 (y-corrected);
  - 0.3835-0.3847 is F3_RESULTS.md l.170, "Spread over families and fit windows" of the geometric-increment extrapolation
    theta(h_min) + Delta rho/(1-rho) (table l.161-168, family values 0.38369-0.38444).
  The interval is true as an enclosure of the h^p results, but the sentence gives the wrong origin (F2 OPEN 9; the card
  Statement has the same juxtaposition).
- [REPAIR] "the stated uncertainty refers to these extrapolations" does not say what +-0.003 covers. Per F3_RESULTS.md
  l.170-172 it is set by the convergence-ratio sensitivity (rho in [0.55, 0.62] moves family A over [0.3831, 0.3854])
  together with the family spread. It does NOT cover the choice of fit law: the 1e-3 linear fits, 0.3781-0.3810, lie
  below 0.381 = 0.384 - 0.003 except at the endpoint.
- [REPAIR] The card says the 1e-4 tolerance was "fixed after the data were known"; the manuscript omits this. Under
  PAPER_BRIEF/AGENTS §5 (tolerance fixed before the run) the omission makes the admissibility test read stronger than it is.
- Proposed text for l.866-870:
  "Of the fits in $h$, $\log(1/h)$ and $h^p$, only $h^p$ has residuals within $10^{-4}$ at the three finest meshes, a
  tolerance chosen after the data were known; it gives $0.3839$--$0.3845$ for the five families. A geometric extrapolation of
  the mesh increments gives $0.3835$--$0.3847$ over families and fit windows, and $0.3831$--$0.3854$ when the increment ratio
  is varied over $[0.55,0.62]$; the stated uncertainty covers these. It does not cover the choice of fit law: with the
  residual tolerance $10^{-3}$ the linear fit in $h$ is also admissible for three of the five families and gives
  $0.3781$--$0.3810$, below the stated interval."

rem:numerics(1) (sec_outlook l.207-214) and sec_intro l.242-245, checked against card boson-check and
numerics/boson/boson_recovery.out l.41-42, 55-56, 69-70:
- Digits match:
  - 0.00844(2) against 0.0084434;
  - 0.083(2) against 0.08333;
  - p = 1: s2 = 0.08417, 0.08375, 0.08383, inside 0.083(2);
  - free p: 0.08099, 0.08240, 0.08213, i.e. 0.0810-0.0824 as stated;
  - p = 2: 0.07846, 0.07817, 0.07825, i.e. 0.0782-0.0785 as stated;
  - intro "from 0.0782 to 0.0824" is correct.
- The sentence about s2 is accurate: the uncertainty excludes the tail law, and free p gives a range that does not
  contain 1/12.
- [MINOR] The same tail-law dependence affects 0.00844(2), and the remark does not say so:
  - f2 with free p is 0.0084257, 0.0084377, 0.0084375;
  - with p = 1 it is 0.0085633, 0.0085543, 0.0085549, and with p = 2 it is 0.0084569, 0.0084508, 0.0084519, both outside
    0.00844(2);
  - the two coefficients use different tail laws (free p for f2, p = 1 for s2), and no reason is given. For s2 the chosen
    law (p = 1) is the one closest to 1/12; for f2 it is not (p = 2 is equally close). The card has the same omission.
  Proposed addition: "The first value uses a freely fitted tail exponent; with $p=1$ or $p=2$ it becomes $0.00855$--$0.00856$
  or $0.00845$--$0.00846$, and the tail law used for each value is not derived."
- [MINOR] Neither remark says what the "(2)" in 0.083(2) covers. The p = 1 spread over the three configurations is 4e-4,
  and the remark could name the remaining source.
### S8 counts and not checked
Verdicts on the seven items: 4 STAND, 3 STAND WITH REPAIR, 0 FAIL.
- STAND: S1 lem:Phi-additive, S2 thm:global-bound with its quotations, S3 kernel bound, S4 c = 0.
- STAND WITH REPAIR:
  - S6 g_Q (the definitions agree; one sentence closes it, and no statement needs restricting);
  - S7 rem:theta-numerics(2) (origin of 0.3835-0.3847; what +-0.003 covers; the tolerance was chosen after the data);
  - S7 rem:numerics(1) (MINOR: the tail-law dependence of 0.00844(2)).
- S5 renames STAND, with 2 MINOR in lem:fer-wick (n used twice; X_0 next to X_k).
- Scripts, all ALL PASS:
  - R6/r6_second.py (.out): lem:Phi-additive, Fock space vs formula, r = 2, 3;
  - R6/r6_second_bound.py (.out): new vs old global bound, cor:cubic algebra;
  - R6/r6_gQ.py (.out): the two g_Q definitions, r = 1, 2, 3.
- Build: paper_main/build_R6, 114 pages, no "^!" and no undefined references/citations in the log.
- Not checked:
  - lem:moebius-ff (configuration independence of Phi), which lem:Phi-additive relies on: refereed in round 1, not re-read;
  - the round-1 r = 1 chain of thm:global-bound: not re-derived;
  - step 3 of S6 (the +infinity extension): sketched, not written out;
  - renames outside the lists in F2_notes.md E;
  - F2 OPEN 2-7: not in scope;
  - no numerics rerun for theta or the boson (saved outputs only).
- KB: lem:Phi-additive (new result) and the g_Q remark have no card (F2 OPEN 8). The theta-value and boson-check card
  Statements carry the same wording issues as S7.
